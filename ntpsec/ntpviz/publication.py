#!/usr/bin/python3
"""Single-file compare-and-replace with a durable current-operation backup.

No SSH, service commands, account creation, key generation or retries.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import tempfile

PREFIXES = ('/opt/ntpviz/', '/usr/local/lib/ntpviz/')
FILES = {
    '/etc/ntpviz.json', '/etc/ntpviz-known-hosts',
    '/etc/systemd/system/ntpviz-spool.service', '/etc/systemd/system/ntpviz-spool.timer',
    '/etc/systemd/system/ntpviz-render.service', '/etc/systemd/system/ntpviz-render.timer',
    '/var/lib/ntpviz-read/.ssh/authorized_keys',
    '/etc/apache2/sites-available/002-ntpviz.local.theama.co-ssl.conf',
    '/etc/munin/munin.conf', '/etc/munin/plugin-conf.d/ntpviz',
    '/usr/local/munin/lib/plugins/ntpviz_health',
    '/usr/local/libexec/munin-ntp-mailrise.py',
    '/var/lib/munin-ntp-contact-control/enabled.json',
}
LIMIT = 32 * 1024**2


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sync(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def destination(root, name):
    root = Path(root).absolute()
    if (not name.startswith('/') or '..' in Path(name).parts or
            not (name in FILES or any(name.startswith(p) for p in PREFIXES))):
        raise ValueError('destination outside ntpviz publication scope')
    path = root / name.lstrip('/')
    parents(root, path.parent)
    return path


def parents(root, directory):
    directory.relative_to(root)
    for parent in (directory, *directory.parents):
        info = parent.lstat()
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid() or info.st_mode & 0o022:
            raise ValueError('unsafe publication parent: ' + str(parent))
        if parent == root:
            break


def snapshot(path):
    if not os.path.lexists(path):
        return None, None
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or
                info.st_uid != os.geteuid() or info.st_mode & 0o022 or info.st_size > LIMIT):
            raise ValueError('unsafe existing publication file')
        raw = stream.read(LIMIT + 1)
        after = os.fstat(stream.fileno())
    if len(raw) > LIMIT or (info.st_size, info.st_mtime_ns, info.st_ctime_ns) != (after.st_size, after.st_mtime_ns, after.st_ctime_ns):
        raise ValueError('publication input changed')
    return raw, dict(sha256=digest(raw), mode=stat.S_IMODE(info.st_mode), uid=info.st_uid, gid=info.st_gid)


def atomic(path, raw, mode, uid, gid):
    fd, name = tempfile.mkstemp(prefix='.ntpviz-publish-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            os.fchown(stream.fileno(), uid, gid)
            os.fchmod(stream.fileno(), mode)
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
        sync(path.parent)
    finally:
        Path(name).unlink(missing_ok=True)


def publish(root, name, raw, expected, record, mode=0o644):
    if len(raw) > LIMIT or mode not in (0o644, 0o755):
        raise ValueError('publication size or mode outside contract')
    target = destination(root, name)
    before, meta = snapshot(target)
    if ('absent' if meta is None else meta['sha256']) != expected:
        raise ValueError('publication baseline drift')
    record = Path(record).absolute()
    parents(Path(root).absolute(), record.parent)
    record.mkdir(mode=0o700)  # Exclusive operation record: no retry/adoption.
    sync(record.parent)
    state = dict(target=name, before=meta, candidate_sha256=digest(raw), mode=mode)
    if before is not None:
        atomic(record/'before', before, 0o600, os.geteuid(), os.getegid())
    atomic(record/'record.json', (json.dumps(state, sort_keys=True)+'\n').encode(), 0o600, os.geteuid(), os.getegid())
    # Recheck after the backup is durable, before replacing anything.
    _, current = snapshot(target)
    if current != meta:
        raise ValueError('publication changed after backup')
    atomic(target, raw, mode, os.geteuid(), os.getegid())
    if snapshot(target)[1]['sha256'] != state['candidate_sha256']:
        raise ValueError('publication readback mismatch')
    return state


def restore(root, record):
    record = Path(record).absolute()
    parents(Path(root).absolute(), record)
    if record.stat().st_mode & 0o077:
        raise ValueError('private restoration record required')
    state = json.loads(snapshot(record/'record.json')[0])
    target = destination(root, state['target'])
    _, actual = snapshot(target)
    before = state['before']
    if actual == before:
        return 'already-before'  # Safe reconciliation after interruption.
    if (actual is None or actual['sha256'] != state['candidate_sha256'] or
            actual['mode'] != state['mode'] or actual['gid'] != os.getegid()):
        raise ValueError('restoration refuses unreviewed drift')
    if before is None:
        target.unlink()
        sync(target.parent)
    else:
        raw, _ = snapshot(record/'before')
        if digest(raw) != before['sha256']:
            raise ValueError('backup digest mismatch')
        atomic(target, raw, before['mode'], before['uid'], before['gid'])
    if snapshot(target)[1] != before:
        raise ValueError('restoration readback mismatch')
    return 'restored'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['publish', 'restore'])
    parser.add_argument('--root', type=Path, default=Path('/'))
    parser.add_argument('--record', type=Path, required=True)
    parser.add_argument('--target')
    parser.add_argument('--source', type=Path)
    parser.add_argument('--expected')
    parser.add_argument('--mode', type=lambda s: int(s, 8), default=0o644)
    args = parser.parse_args()
    if args.root == Path('/') and os.geteuid() != 0:
        raise SystemExit('production publication requires root')
    if args.action == 'restore':
        print(json.dumps(restore(args.root, args.record)))
    else:
        if not all((args.target, args.source, args.expected)):
            parser.error('publish requires target/source/expected')
        print(json.dumps(publish(args.root, args.target, args.source.read_bytes(), args.expected, args.record, args.mode)))


if __name__ == '__main__':
    main()
