#!/usr/bin/python3
"""Hourly ntpviz job; repository inputs and current-run state only.

Native service limits remain mandatory. Budget polling is an abort boundary,
not an aggregate filesystem quota. Publication never precedes verification.
"""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import signal
import stat
import subprocess
import sys
import time
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipeline
import resource_admission
from job import resources

MIB = 1024 ** 2
BUDGET = 1024 * MIB
REPORT = 128 * MIB
SUMMARY = 32 * MIB


def atomic(path, value, mode=0o644):
    path = Path(path)
    if os.path.lexists(path):
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.geteuid():
            raise ValueError('unsafe status destination')
    fd, name = tempfile.mkstemp(prefix='.' + path.name + '-', dir=path.parent)
    temporary = Path(name)
    os.fchmod(fd, mode)
    try:
        with os.fdopen(fd, 'w') as stream:
            json.dump(value, stream, sort_keys=True)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        parent = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(parent)
        finally:
            os.close(parent)
    finally:
        temporary.unlink(missing_ok=True)


def write_status(path, result):
    """Publish only monitoring scalars; command output stays in private records."""
    keys = ('schema', 'started_epoch', 'finished_epoch', 'last_success_epoch',
            'latest_input_epoch', 'success', 'cleanup_ok', 'previous_healthy',
            'previous_cleanup_ok', 'phase')
    public = {key: result[key] for key in keys if key in result}
    if 'error' in result:
        public['error'] = str(result.get('phase', 'job')) + ' failed; inspect private summary'
    atomic(path, public)


def read(path):
    return json.loads(pipeline.regular(path, 65536))


def boot():
    return Path('/proc/sys/kernel/random/boot_id').read_text().strip()


class AccountingChanged(RuntimeError):
    """A traversal was incomplete; its partial totals must never be accepted."""


def usage(root, deadline=None):
    """Measure a complete owned tree without following links or hiding walk errors."""
    root = Path(root).absolute()
    logical = allocated = 0

    def expired():
        if deadline is not None and time.monotonic() >= deadline:
            raise TimeoutError('storage measurement exceeded command deadline')

    def identity(info):
        return info.st_dev, info.st_ino

    def safe(info, path, device):
        if (info.st_uid != os.geteuid() or info.st_dev != device or
                not (stat.S_ISDIR(info.st_mode) or
                     (stat.S_ISREG(info.st_mode) and info.st_nlink == 1))):
            raise ValueError('unsafe owned tree object: ' + str(path))

    def walk(fd, path, device):
        nonlocal logical, allocated
        expired()
        before = os.fstat(fd)
        # Names are relative to an open directory, not a possibly renamed path.
        for name in os.listdir(fd):
            expired()
            info = os.stat(name, dir_fd=fd, follow_symlinks=False)
            child_path = path / name
            safe(info, child_path, device)
            logical += info.st_size
            allocated += info.st_blocks * 512
            if stat.S_ISDIR(info.st_mode):
                child = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                                dir_fd=fd)
                try:
                    if identity(os.fstat(child)) != identity(info):
                        raise AccountingChanged('directory replaced: ' + str(child_path))
                    walk(child, child_path, device)
                    if identity(os.stat(name, dir_fd=fd, follow_symlinks=False)) != identity(info):
                        raise AccountingChanged('directory replaced: ' + str(child_path))
                finally:
                    os.close(child)
        after = os.fstat(fd)
        if (before.st_mtime_ns, before.st_ctime_ns) != (after.st_mtime_ns, after.st_ctime_ns):
            raise AccountingChanged('directory entries changed: ' + str(path))

    try:
        expired()
        before = root.lstat()
        safe(before, root, before.st_dev)
        if not stat.S_ISDIR(before.st_mode) or root.resolve() != root:
            raise ValueError('existing direct directory required: ' + str(root))
        fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            if identity(os.fstat(fd)) != identity(before):
                raise AccountingChanged('accounting root replaced: ' + str(root))
            walk(fd, root, before.st_dev)
            if identity(root.lstat()) != identity(before):
                raise AccountingChanged('accounting root replaced: ' + str(root))
        finally:
            os.close(fd)
    except FileNotFoundError as error:
        raise AccountingChanged('accounting path disappeared under ' + str(root) +
                                ': ' + str(error.filename)) from error
    return dict(logical_bytes=logical, allocated_bytes=allocated)


def bounded(root, maximum, deadline=None):
    value = usage(root, deadline)
    if max(value.values()) > maximum:
        raise ValueError(f'storage budget exceeded: {root}: observed={value}, maximum={maximum}')
    return value


def runtime_usage(state, web, work, deadline=None):
    """One entire pass; callers discard it on any incomplete traversal."""
    sizes = dict(state=bounded(state, BUDGET, deadline),
                 reports=bounded(web / 'releases', 3 * REPORT, deadline),
                 work=bounded(work, pipeline.ARCHIVE_LIMIT + 2 * MIB, deadline))
    if max(sizes['state'].values()) + max(sizes['reports'].values()) > BUDGET:
        raise ValueError('aggregate runtime budget exceeded: ' + str(sizes))
    sizes['generations'] = {}
    try:
        for path in (web / 'releases').iterdir():
            info = path.lstat()
            if info.st_uid != os.geteuid() or not (stat.S_ISDIR(info.st_mode) or
                    (stat.S_ISREG(info.st_mode) and info.st_nlink == 1)):
                raise ValueError('unsafe generation object: ' + str(path))
            if stat.S_ISDIR(info.st_mode):
                sizes['generations'][path.name] = bounded(path, REPORT, deadline)
        for path, limit in [(work / 'input.tar', pipeline.ARCHIVE_LIMIT),
                            *[(work / name, MIB) for name in
                              ('ssh.stderr', 'render.stderr', 'render.stdout')]]:
            try:
                info = path.lstat()
            except FileNotFoundError:
                # These outputs may not have been created yet. The work-tree
                # measurement above is still mandatory, including at completion.
                continue
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.geteuid():
                raise ValueError('unsafe command output: ' + str(path))
            if info.st_size > limit:
                raise ValueError(f'command output budget exceeded: {path}: {info.st_size} > {limit}')
    except FileNotFoundError as error:
        raise AccountingChanged('generation enumeration changed: ' + str(error.filename)) from error
    return sizes


def measure_runtime(state, web, work, result, deadline=None):
    # Only active commands permit rescanning; cleanup and publication stay strict.
    attempts = 3 if deadline is not None else 1
    for attempt in range(1, attempts + 1):
        result['accounting'] = dict(complete=False, attempts=attempt)
        try:
            sizes = runtime_usage(state, web, work, deadline)
        except AccountingChanged as error:
            observed = dict(phase=result['phase'], attempt=attempt, complete=False,
                            error=str(error)[-1024:])
            result['accounting_last_incomplete'] = observed
            result['accounting_rescans'] = result.get('accounting_rescans', 0) + 1
            print(json.dumps(dict(storage_measurement=observed)), flush=True)
            if attempt == attempts:
                raise
            if time.monotonic() + .01 >= deadline:
                raise TimeoutError('storage rescan exceeded command deadline') from error
            time.sleep(.01)
        else:
            result['accounting'] = dict(complete=True, attempts=attempt, sizes=sizes)
            return


def remove_owned(parent, path):
    parent = pipeline.directory(parent)
    path = Path(path)
    if path.parent != parent or path.name in ('', '.', '..'):
        raise ValueError('cleanup outside owned parent')
    usage(path)  # No symlink traversal, foreign ownership or extra hardlinks.
    if path.stat().st_uid != os.geteuid():
        raise ValueError('foreign cleanup root')
    shutil.rmtree(path)


def controlled(argv, output, error, timeout, check, active_check=None):
    """Retain both streams and terminate the entire child group on rejection."""
    start = time.monotonic()
    with output.open('xb') as out, error.open('xb') as err:
        child = subprocess.Popen(argv, stdout=out, stderr=err, start_new_session=True)
        try:
            while child.poll() is None:
                if active_check is None:
                    check()
                else:
                    active_check(start + timeout)
                if time.monotonic() - start > timeout:
                    raise TimeoutError('native command deadline exceeded')
                time.sleep(0.1)
            if time.monotonic() - start > timeout:
                raise TimeoutError('native command deadline exceeded')
            check()
            if time.monotonic() - start > timeout:
                raise TimeoutError('native command deadline exceeded')
            if child.returncode:
                raise subprocess.CalledProcessError(child.returncode, argv)
        finally:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()
            atomic(output.with_name(output.name + '.command.json'),
                   {'argv': argv, 'returncode': child.returncode,
                    'elapsed_seconds': time.monotonic() - start})


def load_config(path):
    value = read(path)
    expected = {'schema', 'node', 'address', 'source', 'host_key_alias',
                'state', 'web', 'status', 'key', 'known_hosts', 'renderer'}
    if set(value) != expected or value['schema'] != 1:
        raise ValueError('configuration schema mismatch')
    for name in ('node', 'address', 'source', 'host_key_alias'):
        if not isinstance(value[name], str) or not re.fullmatch(r'[A-Za-z0-9.:_-]+', value[name]):
            raise ValueError('invalid host input: ' + name)
    for name in ('state', 'web', 'status', 'key', 'known_hosts', 'renderer'):
        if not isinstance(value[name], str) or not Path(value[name]).is_absolute():
            raise ValueError('absolute configured path required: ' + name)
    return value


def ssh(config):
    return ['/usr/bin/ssh', '-F', '/dev/null', '-b', config['source'],
            '-o', 'BatchMode=yes', '-o', 'IdentitiesOnly=yes',
            '-o', 'StrictHostKeyChecking=yes', '-o', 'UserKnownHostsFile=' + config['known_hosts'],
            '-o', 'HostKeyAlias=' + config['host_key_alias'], '-o', 'ConnectTimeout=10',
            '-o', 'ConnectionAttempts=1', '-o', 'ServerAliveInterval=10',
            '-o', 'ServerAliveCountMax=2', '-i', config['key'],
            'ntpviz-read@' + config['address'], 'stats-v1']


def accepted(web):
    """Current page is authoritative after a crash between publication and status."""
    current = web / 'current'
    if not current.is_symlink():
        if current.exists():
            raise ValueError('foreign publication')
        return []
    target = current.resolve(strict=True)
    releases = pipeline.directory(web / 'releases')
    if target.parent != releases or not target.name.isdecimal():
        raise ValueError('foreign current target')
    status = read(target / 'status.json')
    previous = status.get('previous_generation')
    keep = [target]
    if previous is not None:
        if not isinstance(previous, str) or not previous.isdecimal():
            raise ValueError('invalid previous generation')
        older = releases / previous
        pipeline.directory(older)
        keep.append(older)
    return keep


def prune(state, web):
    """Only dedicated lifecycle directories; never delete current or rollback."""
    keep = accepted(web)
    snapshots = {read(item / 'status.json')['snapshot_sha256'] for item in keep}
    if any(not re.fullmatch('[0-9a-f]{64}', value) for value in snapshots):
        raise ValueError('unsafe retained snapshot identifier')
    for child in (web / 'releases').iterdir():
        if child.name == '.render.lock':
            pipeline.regular(child, 1024)
            continue
        if not (child.name.isdecimal() or child.name.startswith('.render-')):
            raise ValueError('unknown release object')
        if child not in keep:
            remove_owned(web / 'releases', child)
    for child in (state / 'snapshots').iterdir():
        if not (re.fullmatch('[0-9a-f]{64}', child.name) or child.name.startswith('.receive-')):
            raise ValueError('unknown snapshot object')
        if child.name not in snapshots:
            remove_owned(state / 'snapshots', child)
    return keep


def restore(config, generation):
    """Restore the retained page under the same lock, leaving monitoring failed."""
    state, web = pipeline.directory(config['state']), pipeline.directory(config['web'])
    with (state / 'job.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        keep = accepted(web)
        target = web / 'releases' / generation
        if len(keep) != 2 or target != keep[1]:
            raise ValueError('only the retained previous generation may be restored')
        report = read(target / 'status.json')
        report['previous_generation'] = keep[0].name
        atomic(target / 'status.json', report)
        pipeline.publish(web / 'releases', target, web / 'current')
        now = time.time()
        atomic(config['status'], dict(schema=1, started_epoch=now, finished_epoch=now,
               success=False, cleanup_ok=True, phase='restoration',
               error='last-good restored; fresh scheduled acceptance pending',
               last_success_epoch=report.get('generated_epoch'),
               latest_input_epoch=report['latest_input_epoch']))


def summaries(root, now):
    entries = []
    for path in root.iterdir():
        if not re.fullmatch(r'\d+\.json', path.name):
            raise ValueError('unexpected summary object')
        value = read(path)
        entries.append((path, value))
    failures = [p for p, v in entries if not v['success']]
    latest_failure = max(failures, key=lambda p: int(p.stem), default=None)
    for path, value in sorted(entries, key=lambda row: int(row[0].stem)):
        if path == latest_failure:
            continue
        if value['finished_epoch'] < now - 30 * 86400 or max(usage(root).values()) > SUMMARY:
            path.unlink()
    bounded(root, SUMMARY)


def reserves(state, web):
    memory = dict(line.split(':', 1) for line in Path('/proc/meminfo').read_text().splitlines())
    observed = {'memory_available_bytes': int(memory['MemAvailable'].split()[0]) * 1024,
                'filesystems': {}}
    for path in (state, web):
        available = os.statvfs(path)
        observed['filesystems'][str(path)] = {
            'available_bytes': available.f_bavail * available.f_frsize,
            'free_inode_fraction': available.f_favail / available.f_files if available.f_files else 0}
    return observed


def run(config):
    state, web = pipeline.directory(config['state']), pipeline.directory(config['web'])
    status_path = Path(config['status'])
    pipeline.directory(status_path.parent)
    for path in (state / 'snapshots', state / 'summaries', web / 'releases'):
        pipeline.directory(path)
    with (state / 'job.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            atomic(status_path.with_name('overlap.json'), {'epoch': time.time(), 'error': 'overlapping job'})
            raise
        start = time.time()
        started_monotonic = time.monotonic()
        admitted_boot = boot()  # Fresh each invocation; not a historical boot pin.
        result = dict(schema=1, started_epoch=start, boot_id=admitted_boot,
                      success=False, cleanup_ok=False, phase='admission')
        result.update(last_success_epoch=None, latest_input_epoch=None)
        work = state / 'work'
        try:
            old = read(status_path) if status_path.exists() else {}
            result['previous_healthy'] = old.get('success') is True and old.get('cleanup_ok') is True
            result['previous_cleanup_ok'] = old.get('cleanup_ok') is True
            result['last_success_epoch'] = old.get('last_success_epoch')
            result['latest_input_epoch'] = old.get('latest_input_epoch')
            write_status(status_path, result)
            resource_admission.admit(64, lambda report: result.update(resource_admission=report))
            keep = prune(state, web)
            if work.exists():
                remove_owned(state, work)
            work.mkdir(mode=0o700)
            summaries(state / 'summaries', start)
            result['reserve_observation'] = reserves(state, web)
            if (result['reserve_observation']['memory_available_bytes'] < 2 * 1024**3 or
                    any(v['available_bytes'] < 12 * 1024**3 or v['free_inode_fraction'] < .05
                        for v in result['reserve_observation']['filesystems'].values())):
                raise ValueError('resource admission floor failed; expected 2 GiB memory, 12 GiB disk, 5% inodes')

            def check(deadline=None):
                if boot() != admitted_boot:
                    raise ValueError('master boot changed during invocation')
                measure_runtime(state, web, work, result, deadline)
            result['phase'] = 'collection'
            archive = work / 'input.tar'
            controlled(ssh(config), archive, work / 'ssh.stderr', 120, check, check)
            snapshot = pipeline.receive(archive, state / 'snapshots')
            manifest = read(snapshot / 'manifest.json')
            result['input'] = {key: manifest.get(key) for key in ('hostname', 'boot_id', 'captured_epoch')}
            result['input']['snapshot_sha256'] = snapshot.name
            if (manifest['hostname'] != config['node'] or
                    not start - 600 <= manifest['captured_epoch'] <= time.time() + 30):
                raise ValueError('source hostname or freshness rejected')
            result['source_boot_id'] = manifest['boot_id']
            result['phase'] = 'render'
            argv = ['/usr/bin/python3', '-I', '-B', str(Path(__file__).with_name('pipeline.py')),
                    'render', '--snapshot', str(snapshot), '--releases', str(web / 'releases'),
                    '--name', config['node'], '--', '/usr/bin/python3', '-I', '-B', config['renderer']]
            controlled(argv, work / 'render.stdout', work / 'render.stderr', 900, check, check)
            generation = Path((work / 'render.stdout').read_text().splitlines()[-1])
            if generation.parent != web / 'releases' or not generation.name.isdecimal():
                raise ValueError('invalid renderer result')
            report = read(generation / 'status.json')
            report['previous_generation'] = keep[0].name if keep else None
            atomic(generation / 'status.json', report)
            result.update(resources())
            result['elapsed_seconds'] = time.monotonic() - started_monotonic
            if result['elapsed_seconds'] > 300 or result['memory_peak_bytes'] > 512 * MIB:
                raise ValueError('publication time or memory gate failed')
            check()
            result['phase'] = 'publication'
            pipeline.publish(web / 'releases', generation, web / 'current')
            result.update(last_success_epoch=time.time(), latest_input_epoch=report['latest_input_epoch'],
                          generation=generation.name)
            prune(state, web)
            result['success'] = True
        except BaseException as error:
            result['error'] = str(error)[-4096:]
            raise
        finally:
            # Preserve bounded diagnostics even when native commands fail or are interrupted.
            result['commands'] = {}
            for name in ('input.tar.command.json', 'render.stdout.command.json'):
                path = work / name
                if path.exists():
                    result['commands'][name] = read(path)
            result['diagnostics'] = {}
            for name in ('ssh.stderr', 'render.stdout', 'render.stderr'):
                path = work / name
                if path.is_file() and not path.is_symlink():
                    with path.open('rb') as stream:
                        stream.seek(max(0, path.stat().st_size - 4096))
                        result['diagnostics'][name] = stream.read(4096).decode(errors='replace')
            try:
                if work.exists():
                    remove_owned(state, work)
                prune(state, web)
                result['cleanup_ok'] = True
            except BaseException as error:
                result['cleanup_error'] = str(error)[-4096:]
                result['success'] = False
            result['finished_epoch'] = time.time()
            write_status(status_path, result)
            atomic(state / 'summaries' / (str(time.time_ns()) + '.json'), result, mode=0o600)
            summaries(state / 'summaries', time.time())
        if not result['cleanup_ok']:
            raise ValueError('cleanup failed; see retained status')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    parser.add_argument('--restore-generation')
    args = parser.parse_args()
    os.umask(0o027)
    # systemd timeout sends TERM first; preserve failure before KillMode kills survivors.
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(InterruptedError('service stopped')))
    config = load_config(args.config)
    if args.restore_generation:
        restore(config, args.restore_generation)
    else:
        run(config)


if __name__ == '__main__':
    main()
