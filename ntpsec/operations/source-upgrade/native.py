#!/usr/bin/python3
"""Host-local stages for one reviewed source upgrade."""
import contextlib
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import socket
import stat
import subprocess
import sys
import tarfile
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / 'scripts'
BASE = Path('/var/lib/ntp-fleet')
ACCEPTED = BASE / 'accepted.json'
ACTIVE = BASE / 'active'
UNIT = 'timeservice.service'
BOOT = Path('/proc/sys/kernel/random/boot_id')
PYTHON = '/usr/bin/python3'


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(*args):
    return subprocess.run(args, check=True, timeout=120, stdin=subprocess.DEVNULL)


def protected(path):
    for parent in (path, *path.parents):
        info = parent.lstat()
        if info.st_uid or info.st_mode & 0o022 or stat.S_ISLNK(info.st_mode):
            raise ValueError(f'unsafe upgrade input: {parent}')


def prepare(host, out):
    if not os.geteuid():
        raise ValueError('use an unprivileged native builder')
    c = load('clockmaker')
    predecessor = sha(ACCEPTED)
    old = c.read_release(ACCEPTED, predecessor)
    c.target_identity(host)
    if old['hostname'] != host:
        raise ValueError('wrong predecessor host')
    out.mkdir(mode=0o700)
    cache = out / 'cache'
    asset_path = ROOT / 'configs/installation-assets.json'
    assets = json.loads(asset_path.read_bytes())
    signed = {row['filename']: row for row in assets['assets'] if 'signature' in row and 'sources' in row['groups']}
    recipe = (ROOT / 'configs/source-build-recipe.json').read_bytes()
    for source in json.loads(recipe)['sources'].values():
        row = signed[source['archive']]
        if (source['sha256'], source['origin']) != (row['sha256'], row['url']):
            raise ValueError('release recipe differs from signed source selection')
    load('fetch-installation-assets').run(asset_path, cache, ['sources'], False)
    generator = load('prepare-fleet-inputs')
    inputs = generator.observed_build_host(host, recipe, out / 'inputs')
    profile = c.prepare(Path(inputs['path']), inputs['sha256'], out / 'prepared', cache)
    path = Path(profile['profile'])
    data = json.loads(path.read_bytes())
    data['helpers'] = old['helpers'].copy()
    if 'shm-access.c' in data['helpers']:
        data['helpers']['shm-access.c'] = sha(SCRIPTS / 'shm-access.c')
    path.write_text(json.dumps(data, sort_keys=True))
    release = c.build(path, sha(path), out / 'candidate', updating=True, artifact_cache=cache, predecessor=old)
    manifest = Path(release['manifest'])
    value = json.loads(manifest.read_bytes())
    value['previous_release_sha256'] = predecessor
    manifest.write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')
    print(sha(manifest), manifest)


def stage(host, digest):
    """Consume an unprivileged tar stream into a new protected candidate."""
    if not re.fullmatch('[a-f0-9]{64}', digest):
        raise ValueError('invalid submitted manifest digest')
    destination = BASE / 'candidate'
    if destination.exists() or ACTIVE.exists():
        raise ValueError('previous candidate or operation still present')
    with tempfile.TemporaryDirectory(dir=BASE) as temp:
        root = Path(temp)
        with tarfile.open(fileobj=sys.stdin.buffer, mode='r|') as archive:
            first = archive.next()
            if not first or first.name != 'release.json' or not first.isfile() or first.size > 4_000_000:
                raise ValueError('missing bounded release manifest')
            manifest = root / 'release.json'
            manifest.write_bytes(archive.extractfile(first).read())
            expected = load('clockmaker').read_release(manifest, digest)['files']
            seen = set()
            total = 0
            while (entry := archive.next()) is not None:
                name = entry.name.removeprefix('stage/')
                if entry.isdir() and (entry.name == 'stage' or entry.name.startswith('stage/')):
                    continue
                if entry.name != 'stage/' + name or name not in expected or name in seen:
                    raise ValueError('unexpected candidate payload')
                # A declared symlink may never serve as a directory.
                if any(str(parent) in expected for parent in Path(name).parents):
                    raise ValueError('payload nested beneath another payload')
                seen.add(name)
                target = root / 'stage' / name
                target.parent.mkdir(parents=True, exist_ok=True)
                item = expected[name]
                if entry.isfile() and item['type'] == 'file':
                    total += entry.size
                    if total > 1024**3:
                        raise ValueError('candidate exceeds 1 GiB')
                    with target.open('xb') as stream:
                        shutil.copyfileobj(archive.extractfile(entry), stream)
                    target.chmod(item['mode'])
                    if sha(target) != item['sha256']:
                        raise ValueError('candidate payload mismatch')
                elif entry.issym() and item['type'] == 'symlink' and entry.linkname == item['target']:
                    target.symlink_to(entry.linkname)
                else:
                    raise ValueError('candidate type mismatch')
            if seen != set(expected):
                raise ValueError('incomplete candidate')
        facts(manifest, host)
        root.rename(destination)


def facts(path, host):
    protected(path)
    checkout = ROOT.parent
    paths = ['ntpsec/scripts', 'ntpsec/configs', 'ntpsec/operations/source-upgrade']
    changes = subprocess.check_output(['git', '-C', checkout, 'status', '--porcelain', '--', *paths])
    if changes:
        raise ValueError('reviewed checkout has local input changes')
    revision = subprocess.check_output(['git', '-C', checkout, 'rev-parse', 'HEAD'], text=True).strip()
    if socket.gethostname() != host:
        raise ValueError('wrong host')
    c = load('clockmaker')
    old_hash, new_hash = sha(ACCEPTED), sha(path)
    c.inspect_installed(ACCEPTED, old_hash)
    old = c.read_release(ACCEPTED, old_hash)
    new = c.read_release(path, new_hash)
    if (new['hostname'] != host or new['operation'] != 'update'
            or new.get('previous_release_sha256') != old_hash):
        raise ValueError('candidate is not bound to installed predecessor')
    if old['helpers'].keys() != new['helpers'].keys() or any(
            new['helpers'][key] != val for key, val in old['helpers'].items() if key != 'shm-access.c'):
        raise ValueError('unreviewed change to service helpers')
    if new['sources'] != json.loads((ROOT / 'configs/source-build-recipe.json').read_bytes())['sources']:
        raise ValueError('candidate source pins differ from reviewed checkout')
    for name, source in new['sources'].items():
        before = tuple(map(int, old['sources'][name]['version'].split('.')))
        after = tuple(map(int, source['version'].split('.')))
        if after < before:
            raise ValueError('candidate would downgrade ' + name)
    for helper, checksum in new['helpers'].items():
        directory = 'bin' if helper in ('clockmaker.py', 'pinup.py', 'clockmaker-service.py') else 'libexec'
        if new['files'][f'usr/local/{directory}/{helper}'].get('sha256') != checksum:
            raise ValueError('helper payload differs from its recorded source')
    if 'shm-access.c' in new['helpers'] and new['helpers']['shm-access.c'] != sha(SCRIPTS / 'shm-access.c'):
        raise ValueError('candidate SHM source differs from reviewed checkout')
    if new['sources'] == old['sources'] and new['helpers'] == old['helpers']:
        raise ValueError('reviewed source pins and helper source already installed')
    state = c.inspect_install(path, new_hash, ACCEPTED, old_hash)
    if any(state['files'][key] is not None for key in new['files'].keys() - old['files'].keys()):
        raise ValueError('candidate would claim an existing unmanaged file')
    stage = path.parent / 'stage'
    protected(stage)
    for name, item in new['files'].items():
        src = stage / name
        protected(src.parent)
        if item['type'] == 'file':
            protected(src)
    c.installation_inputs(path, new, state)
    return {'hostname': host, 'boot': BOOT.read_text().strip(), 'candidate': new_hash,
            'previous': old_hash, 'before': {k: v['version'] for k, v in old['sources'].items()},
            'after': {k: v['version'] for k, v in new['sources'].items()},
            'helper': new['helpers'].get('shm-access.c'), 'previous_helper': old['helpers'].get('shm-access.c'),
            'revision': revision, 'operator_sha256': sha(Path(__file__)), 'clockmaker_sha256': sha(SCRIPTS / 'clockmaker.py'),
            'configuration': {str(p): sha(p) for p in (Path('/etc/ntp.conf'), Path('/etc/ntpsec-timeservice.json'))}}


def guard_id(digest):
    return 'ntp-source-recovery-' + digest[:16]


def finish(label, op):
    candidate = BASE / 'candidate'
    if candidate.exists() and sha(candidate / 'release.json') == op['candidate']:
        candidate.rename(ACTIVE / 'candidate')
    ACTIVE.rename(BASE / (label + '-' + str(time.time_ns())))
    # A guard racing this rename must recheck its digest under the same lock.
    subprocess.run(['systemctl', 'stop', guard_id(op['candidate']) + '.timer'], check=False)


def recovery(digest):
    if not ACTIVE.exists():
        return
    op = json.loads((ACTIVE / 'operation.json').read_bytes())
    if op['candidate'] != digest or op['boot'] != BOOT.read_text().strip():
        raise ValueError('unrelated operation or unexpected reboot')
    c = load('clockmaker')
    if sha(ACCEPTED) == digest:
        # Commit already published the accepted manifest before guard cleanup.
        finish('accepted', op)
        return
    receipt = ACTIVE / 'install/receipt.json'
    if receipt.exists():
        run('systemctl', 'stop', UNIT)
        value = json.loads(receipt.read_bytes())
        if value.get('backups_complete'):
            c.rollback(receipt, sha(receipt))
    c.inspect_installed(ACCEPTED, op['previous'])
    run('/usr/sbin/ldconfig', '-X')
    run('systemctl', 'start', UNIT)
    finish('restored', op)


def apply(host, path, approval):
    op = facts(path, host)
    if token(op) != approval:
        raise ValueError('candidate or admission changed since preview')
    c = load('clockmaker')
    run('systemctl', 'is-active', '--quiet', UNIT)
    ACTIVE.mkdir(mode=0o700)
    c.write_record(ACTIVE / 'operation.json', op)
    journal = ACTIVE / 'install'
    try:
        run('systemd-run', '--unit=' + guard_id(op['candidate']), '--on-active=45min',
            PYTHON, '-IB', str(Path(__file__).resolve()), 'recover', host, op['candidate'])
        run('systemctl', 'stop', UNIT)
        state = c.preflight(path, op['candidate'], 'install', previous_path=ACCEPTED, previous_hash=op['previous'])
        state_path = ACTIVE / 'state.json'
        c.write_record(state_path, state)
        c.install(path, op['candidate'], state_path, sha(state_path), journal, ACCEPTED, op['previous'])
        c.inspect_installed(path, op['candidate'])
        run('/usr/sbin/ldconfig', '-X')
        run('systemctl', 'start', UNIT)
    except BaseException:
        recovery(op['candidate'])
        raise


def commit(host, path, digest):
    op = json.loads((ACTIVE / 'operation.json').read_bytes())
    if (op['hostname'] != host or op['candidate'] != digest or sha(path) != digest
            or op['boot'] != BOOT.read_text().strip() or sha(ACCEPTED) != op['previous']):
        raise ValueError('acceptance inputs changed')
    for name, checksum in op['configuration'].items():
        if sha(Path(name)) != checksum:
            raise ValueError('service configuration changed')
    load('clockmaker').inspect_installed(path, digest)
    run('systemctl', 'is-active', '--quiet', UNIT)
    replacement = ACTIVE / 'accepted.json'
    shutil.copyfile(path, replacement)
    replacement.chmod(0o644)
    replacement.replace(ACCEPTED)
    finish('accepted', op)


def token(op):
    return hashlib.sha256(json.dumps(op, sort_keys=True).encode()).hexdigest()


def main():
    mode, host, *args = sys.argv[1:]
    if host != socket.gethostname():
        raise ValueError('wrong target')
    if mode == 'prepare':
        prepare(host, Path(args[0]))
        return
    protected(BASE)
    protected(ACCEPTED)
    if mode == 'recover':
        if not re.fullmatch('[0-9a-f]{64}', args[0]):
            raise ValueError('invalid recovery identity')
    else:
        path = BASE / 'candidate/release.json'
    with contextlib.ExitStack() as stack:
        if mode != 'preview':
            lock = stack.enter_context((BASE / 'lock').open('a'))
            fcntl.flock(lock, fcntl.LOCK_EX)
        if mode == 'stage':
            stage(host, args[0])
        elif mode == 'preview':
            op = facts(path, host)
            if ACTIVE.exists():
                raise ValueError('another upgrade requires reconciliation')
            print(json.dumps(op))
        elif mode == 'apply':
            apply(host, path, args[0])
        elif mode == 'commit':
            commit(host, path, args[0])
        elif mode == 'recover':
            recovery(args[0])
        else:
            raise ValueError('unknown upgrade operation')


if __name__ == '__main__':
    main()
