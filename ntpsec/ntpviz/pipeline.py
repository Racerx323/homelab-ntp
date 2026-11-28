#!/usr/bin/python3
"""Bounded statistics snapshots and immutable static reports. No installation."""
import argparse
import datetime as dt
import fcntl
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import stat
import socket
import subprocess
import sys
import tarfile
import tempfile
import time

STREAM = re.compile(r'(loopstats|peerstats|clockstats|protostats)\.(\d{8})\Z')
FILE_LIMIT = 16 * 1024**2
TOTAL_LIMIT = 64 * 1024**2
ARCHIVE_LIMIT = TOTAL_LIMIT + 1024**2
COUNT_LIMIT = 256

def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encoded(obj):
    return (json.dumps(obj, sort_keys=True) + '\n').encode()


def regular(path, limit):
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as f:
        before = os.fstat(f.fileno())
        if not stat.S_ISREG(before.st_mode) or before.st_size > limit:
            raise ValueError('regular bounded input required')
        raw = f.read(limit + 1)
        after = os.fstat(f.fileno())
        if len(raw) > limit or (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise ValueError('input changed or exceeded bound')
    return raw


def directory(path):
    path = Path(path).absolute()
    if path.resolve() != path or not path.is_dir():
        raise ValueError('existing direct directory required')
    return path


def statistics_identity(root_fd, name, stream, observed):
    """Allow a dated file alone or its exact same-directory active hardlink."""
    named = os.stat(name, dir_fd=root_fd, follow_symlinks=False)
    identity = (observed.st_dev, observed.st_ino)
    if not stat.S_ISREG(named.st_mode) or (named.st_dev, named.st_ino) != identity:
        raise ValueError('dated statistics identity changed: ' + name)
    if observed.st_nlink == 1:
        return
    if observed.st_nlink == 2:
        try:
            alias = os.stat(stream, dir_fd=root_fd, follow_symlinks=False)
        except FileNotFoundError as error:
            raise ValueError('active alias missing for linked statistics: ' + name) from error
        if (stat.S_ISREG(alias.st_mode) and alias.st_nlink == 2
                and (alias.st_dev, alias.st_ino) == identity):
            return
    raise ValueError(f'unexpected statistics links: {name}; links={observed.st_nlink}')


def snapshot(root, output, now=None):
    """Forced-command exporter: dated streams only, no caller paths or remote shell."""
    if os.environ.get('SSH_ORIGINAL_COMMAND', 'stats-v1') != 'stats-v1':
        raise ValueError('only stats-v1 is permitted')
    root = directory(root)
    now = time.time() if now is None else now
    cutoff = dt.datetime.fromtimestamp(now, dt.timezone.utc).date() - dt.timedelta(days=31)
    today = dt.datetime.fromtimestamp(now, dt.timezone.utc).date()
    records, data, total = [], [], 0
    # Cap all directory entries as well as selected files.
    root_fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        with os.scandir(root_fd) as entries:
            for index, entry in enumerate(entries):
                if index >= 512:
                    raise ValueError('directory entry bound exceeded')
                match = STREAM.fullmatch(entry.name)
                if not match:
                    continue
                date = dt.datetime.strptime(match[2], '%Y%m%d').date()
                if not cutoff <= date <= today:
                    continue
                # Concurrent append is handled by reading the initial prefix, not retrying.
                with os.fdopen(os.open(entry.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=root_fd), 'rb') as f:
                    before = os.fstat(f.fileno())
                    if not stat.S_ISREG(before.st_mode) or before.st_size > FILE_LIMIT:
                        raise ValueError('unsupported statistics file')
                    statistics_identity(root_fd, entry.name, match[1], before)
                    raw = f.read(before.st_size)
                    after = os.fstat(f.fileno())
                    if len(raw) != before.st_size or after.st_size < before.st_size:
                        raise ValueError('statistics truncated during capture')
                    statistics_identity(root_fd, entry.name, match[1], after)
                    if after.st_size == before.st_size and after.st_mtime_ns != before.st_mtime_ns:
                        raise ValueError('statistics rewritten during capture')
                raw = raw[:raw.rfind(b'\n') + 1]
                total += len(raw)
                if total > TOTAL_LIMIT or len(records) >= COUNT_LIMIT:
                    raise ValueError('snapshot bound exceeded')
                records.append(dict(name=entry.name, bytes=len(raw), sha256=digest(raw),
                                    source_mtime_ns=before.st_mtime_ns))
                data.append((entry.name, raw))
        current = root.stat(follow_symlinks=False)
        opened = os.fstat(root_fd)
        if (current.st_dev, current.st_ino) != (opened.st_dev, opened.st_ino):
            raise ValueError('statistics directory changed during capture')
    finally:
        os.close(root_fd)
    for stream in ['loopstats', 'peerstats']:
        if not any(x['name'].startswith(stream+'.') and x['bytes'] for x in records):
            raise ValueError('required statistics missing: ' + stream)
    manifest = encoded(dict(schema=1, captured_epoch=now, files=records,
                            hostname=socket.gethostname(),
                            boot_id=Path("/proc/sys/kernel/random/boot_id").read_text().strip()))
    with tarfile.open(fileobj=output, mode='w|') as archive:
        for name, raw in [('manifest.json', manifest)] + data:
            info = tarfile.TarInfo(name); info.size = len(raw); info.mode = 0o600
            archive.addfile(info, io.BytesIO(raw))


def spool(root, destination, admission=None):
    """Local confined copy job; replace a complete read-only spool without source ACLs."""
    destination = directory(destination)
    with (destination/'.spool.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if admission is not None:
            admission(destination)
        fd, name = tempfile.mkstemp(prefix='.snapshot-', dir=destination)
        try:
            with os.fdopen(fd, 'wb') as output:
                snapshot(root, output)
                output.flush()
                os.fsync(output.fileno())
                os.fchmod(output.fileno(), 0o640)
            os.replace(name, destination/'current.tar')
        finally:
            Path(name).unlink(missing_ok=True)


def serve(path, output):
    """SSH forced command: one fixed private spool, with no caller-selected paths."""
    if os.environ.get('SSH_ORIGINAL_COMMAND') != 'stats-v1':
        raise ValueError('only stats-v1 is permitted')
    path = Path(path)
    directory(path.parent)
    raw = regular(path, ARCHIVE_LIMIT)
    if time.time() - path.stat().st_mtime > 600:
        raise ValueError('spool is stale')
    output.write(raw)


def receive(archive_path, snapshots):
    """Validate every tar member before publishing an immutable raw snapshot."""
    snapshots = directory(snapshots)
    raw = regular(archive_path, ARCHIVE_LIMIT)
    entries, total = {}, 0
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as archive:
        for member in archive:
            if not member.isfile() or member.name in entries or not (member.name == 'manifest.json' or STREAM.fullmatch(member.name)):
                raise ValueError('unsafe or duplicate archive member')
            if member.size > (65536 if member.name == 'manifest.json' else FILE_LIMIT) or len(entries) > COUNT_LIMIT:
                raise ValueError('archive member bound exceeded')
            total += member.size
            if total > TOTAL_LIMIT + 65536:
                raise ValueError('archive byte bound exceeded')
            entries[member.name] = archive.extractfile(member).read()
    manifest = json.loads(entries.pop('manifest.json'))
    if manifest['schema'] != 1 or not isinstance(manifest['captured_epoch'], (int, float)):
        raise ValueError('invalid snapshot manifest')
    names = [x['name'] for x in manifest['files']]
    if len(names) != len(set(names)) or set(names) != set(entries):
        raise ValueError('manifest member mismatch')
    for row in manifest['files']:
        b = entries[row['name']]
        if row['bytes'] != len(b) or row['sha256'] != digest(b):
            raise ValueError('snapshot digest mismatch')
    for stream in ['loopstats', 'peerstats']:
        if not any(n.startswith(stream+'.') and b for n,b in entries.items()):
            raise ValueError('missing required stream')
    target = snapshots / digest(raw)
    if target.exists():
        raise FileExistsError('snapshot already present')
    with tempfile.TemporaryDirectory(prefix='.receive-', dir=snapshots) as tmp:
        tmp = Path(tmp)
        for name,b in entries.items(): (tmp/name).write_bytes(b)
        (tmp/'manifest.json').write_bytes(encoded(manifest))
        os.rename(tmp, target)
    return target


def coverage(snapshot):
    values = []
    for p in snapshot.glob('loopstats.*'):
        for line in regular(p, FILE_LIMIT).splitlines():
            parts = line.split()
            try: value = int(parts[0])*86400 + float(parts[1]) - 3506716800
            except (ValueError, IndexError): continue
            if not (value > 0 and value < time.time()+300):
                raise ValueError('invalid sample timestamp')
            values.append(value)
    if not values: raise ValueError('no valid loop statistics')
    return min(values), max(values)


def render(snapshot_path, releases, command, name, timeout=900):
    """Render all windows privately; expose no raw files or partial generations."""
    snapshot_path, releases = directory(snapshot_path), directory(releases)
    if not re.fullmatch(r'[A-Za-z0-9._-]{1,64}',name): raise ValueError('invalid node label')
    if not command or not all(isinstance(x,str) for x in command): raise ValueError('explicit renderer argv required')
    first,last = coverage(snapshot_path)
    generated = time.time()
    if generated-last > 1800: raise ValueError('statistics stale before rendering')
    generation = str(time.time_ns())
    # One process owns all three renders; the service bounds total wall time/resources.
    with (releases/'.render.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with tempfile.TemporaryDirectory(prefix='.render-',dir=releases) as tmp:
            stage = Path(tmp)
            for days in [1,7,30]:
                dest=stage/str(days)
                argv=command+['-d',str(snapshot_path),'-o',str(dest),'-n',name,'-p',str(days),'-e',dt.datetime.fromtimestamp(last,dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S'),'-g']
                try:
                    result = subprocess.run(argv, check=False, timeout=timeout, stderr=subprocess.PIPE,
                                   env={'PATH':'/usr/bin:/bin','LC_ALL':'C.UTF-8','TZ':'UTC','PYTHONDONTWRITEBYTECODE':'1'})
                except subprocess.TimeoutExpired as error:
                    sys.stderr.buffer.write(error.stderr or b'')
                    raise
                sys.stderr.buffer.write(result.stderr)
                sys.stderr.buffer.flush()
                result.check_returncode()
                if b'WARNING: plot returned' in result.stderr:
                    raise ValueError('gnuplot failed: '+result.stderr.decode(errors='replace')[-4096:])
                required = ['local-offset.png','local-jitter.png','local-stability.png','peer-offsets.png','peer-jitters.png']
                if not (dest/'index.html').is_file():
                    raise ValueError('renderer did not produce an index')
                for image in required:
                    raw = regular(dest/image, 128*1024**2)
                    if len(raw) < 32 or not raw.startswith(b'\x89PNG\r\n\x1a\n'):
                        raise ValueError('invalid required graph: '+image)
            facts=dict(node=name, generated_epoch=generated, first_input_epoch=first,
                       latest_input_epoch=last, snapshot_sha256=snapshot_path.name,
                       actual_span_days=(last-first)/86400)
            (stage/'status.json').write_bytes(encoded(facts))
            label=html.escape(name)
            text=f'<h1>{label}</h1><p>UTC input coverage: {dt.datetime.fromtimestamp(first,dt.timezone.utc).isoformat()} to {dt.datetime.fromtimestamp(last,dt.timezone.utc).isoformat()}. Shorter history and gaps are not a complete 30-day baseline.</p><p>Generated UTC: {dt.datetime.fromtimestamp(generated,dt.timezone.utc).isoformat()}</p>'
            (stage/'index.html').write_text('<!doctype html><meta charset="utf-8">'+text+'<ul>'+''.join(f'<li><a href="{d}/index.html">{d}-day view</a></li>' for d in [1,7,30])+'</ul>')
            for p in stage.rglob('*'):
                if p.is_symlink() or not (p.is_dir() or (p.is_file() and p.suffix in ['.html','.png','.css','.json','.csv','.txt','.svg','.ico'])):
                    raise ValueError('unexpected rendered artifact: '+str(p.relative_to(stage)))
                p.chmod(0o755 if p.is_dir() else 0o644)
            stage.chmod(0o755)
            os.rename(stage,releases/generation)
    return releases/generation


def publish(releases, generation, current):
    releases=directory(releases);generation=directory(generation);current=Path(current).absolute()
    if generation.parent != releases or not re.fullmatch(r'\d+',generation.name):
        raise ValueError('generation must be an owned numeric release')
    if current.parent.resolve() != current.parent or current.name!='current':
        raise ValueError('direct publication parent and current name required')
    if current.exists() and not current.is_symlink():raise ValueError('refuse non-symlink publication')
    if current.is_symlink() and current.resolve().parent!=releases:raise ValueError('foreign publication target')
    for part in ['index.html','status.json','1/index.html','7/index.html','30/index.html']:
        regular(generation/part,FILE_LIMIT)
    old=os.readlink(current) if current.is_symlink() else None
    temp=current.parent/('.current-'+str(time.time_ns()))
    try:
        temp.symlink_to(generation)
        os.replace(temp,current)
        fd = os.open(current.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try: os.fsync(fd)
        finally: os.close(fd)
    finally:
        if temp.is_symlink():temp.unlink()
    return old


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True)
    e=sub.add_parser('export');e.add_argument('--root',type=Path,required=True)
    e=sub.add_parser('spool');e.add_argument('--root',type=Path,required=True);e.add_argument('--destination',type=Path,required=True)
    e=sub.add_parser('serve');e.add_argument('--file',type=Path,required=True)
    r=sub.add_parser('receive');r.add_argument('--archive',type=Path,required=True);r.add_argument('--snapshots',type=Path,required=True)
    r=sub.add_parser('render');r.add_argument('--snapshot',type=Path,required=True);r.add_argument('--releases',type=Path,required=True);r.add_argument('--name',required=True);r.add_argument('command',nargs=argparse.REMAINDER)
    r=sub.add_parser('publish');r.add_argument('--releases',type=Path,required=True);r.add_argument('--generation',type=Path,required=True);r.add_argument('--current',type=Path,required=True)
    a=p.parse_args();os.umask(0o077)
    if a.action=='export':
        import sys
        snapshot(a.root,sys.stdout.buffer)
    elif a.action=='spool': spool(a.root,a.destination)
    elif a.action=='serve':
        import sys
        serve(a.file,sys.stdout.buffer)
    elif a.action=='receive': print(receive(a.archive,a.snapshots))
    elif a.action=='render':print(render(a.snapshot,a.releases,a.command[1:] if a.command[:1]==['--'] else a.command,a.name))
    else:print(json.dumps({'previous':publish(a.releases,a.generation,a.current)}))

if __name__=='__main__': main()
