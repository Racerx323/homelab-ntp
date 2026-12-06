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
    '/etc/ntpviz-j2-svntp.json', '/etc/ntpviz-j2-svntp-known-hosts',
    '/etc/systemd/system/ntpviz-render-j2-svntp.service',
    '/etc/systemd/system/ntpviz-render-j2-svntp.timer',
    '/etc/munin/munin-conf.d/ntpviz-j2-svntp',
    '/etc/munin/plugin-conf.d/ntpviz-j2-svntp',
    '/usr/local/munin/lib/plugins/ntpviz_health_j2_svntp',
    '/etc/systemd/system/ntpviz-spool.service', '/etc/systemd/system/ntpviz-spool.timer',
    '/etc/systemd/system/ntpviz-render.service', '/etc/systemd/system/ntpviz-render.timer',
    '/var/lib/ntpviz-read/.ssh/authorized_keys',
    '/etc/apache2/sites-available/002-ntpviz.local.theama.co-ssl.conf',
    '/etc/munin/munin.conf', '/etc/munin/plugin-conf.d/ntpviz',
    '/usr/local/munin/lib/plugins/ntpviz_health',
    '/usr/local/libexec/munin-ntp-mailrise.py',
    '/var/lib/munin-ntp-contact-control/enabled.json',
}
# Fixed NTP maintenance destinations share the same backup and restoration semantics.
MAINTENANCE_MODES = {
    '/usr/local/libexec/ntp-maintenance-success.py': 0o644,
    '/usr/local/sbin/needrestart.sh': 0o755,
    '/usr/local/libexec/fleet/observe-needrestart.py': 0o755,
    '/etc/systemd/system/ntpleapfetch.service': 0o644,
    '/etc/systemd/system/ntpleapfetch.timer': 0o644,
    '/etc/logrotate.d/ntpstats-retention': 0o644,
    '/etc/cron.d/needrestart_check': 0o644,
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


def destination(root, name, scope="ntpviz"):
    root = Path(root).absolute()
    if scope == "munin-contact":
        if name not in {"/usr/local/libexec/munin-ntp-contact-gate.py", "/var/lib/munin-ntp-contact-control/enabled.json"}:
            raise ValueError("destination outside contact repair scope")
    elif scope == 'maintenance':
        if name not in MAINTENANCE_MODES:
            raise ValueError('destination outside NTP maintenance scope')
    elif scope != 'ntpviz':
        raise ValueError('unknown publication scope')
    elif (not name.startswith('/') or '..' in Path(name).parts or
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


REPLACEMENT_INCLUDE = '/etc/munin/munin-conf.d/ntpviz-j2-svntp'


def replacement_includes(root):
    """Fingerprint the main file and every filename Munin reads from includedir."""
    main = Path(root) / 'etc/munin/munin.conf'
    directory = Path(root) / REPLACEMENT_INCLUDE.lstrip('/')
    directory = directory.parent
    parents(Path(root), directory)
    # The master config is also the protected Munin publisher's hardlink proof.
    # Read it here without treating it as a replaceable publication destination.
    def fingerprint(path):
        fd = os.open(path, os.O_NOFOLLOW | os.O_NONBLOCK | os.O_RDONLY)
        with os.fdopen(fd, 'rb') as stream:
            st = os.fstat(fd)
            if (not stat.S_ISREG(st.st_mode) or st.st_uid != os.geteuid() or
                    st.st_mode & 0o022 or st.st_size > LIMIT):
                raise ValueError(f'unsafe Munin configuration: {path}')
            raw = stream.read(st.st_size + 1)
            after = path.lstat()
            if (len(raw) != st.st_size or not os.path.samestat(st, after)
                    or st.st_ctime_ns != after.st_ctime_ns):
                raise ValueError(f'Munin configuration changed: {path}')
            return raw, dict(sha256=digest(raw), dev=st.st_dev, ino=st.st_ino,
                             nlink=st.st_nlink, mode=stat.S_IMODE(st.st_mode),
                             uid=st.st_uid, gid=st.st_gid)

    raw, main_info = fingerprint(main)
    directives = [line.split(b'#', 1)[0].split() for line in raw.splitlines()]
    if [x for x in directives if x[:1] == [b'includedir']] != [
            [b'includedir', b'/etc/munin/munin-conf.d']]:
        raise ValueError('unexpected effective Munin include directory')
    before = directory.stat()
    members = {}
    for path in sorted(directory.iterdir()):
        if not path.name.startswith('.') and not path.name.endswith('~'):
            members[path.name] = fingerprint(path)[1]
    if before.st_ctime_ns != directory.stat().st_ctime_ns:
        raise ValueError('Munin include directory changed during inspection')
    return dict(main=main_info, directory=dict(dev=before.st_dev, ino=before.st_ino,
                mode=stat.S_IMODE(before.st_mode), uid=before.st_uid, gid=before.st_gid),
                members=members)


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


def publish(root, name, raw, expected, record, mode=0o644, scope="ntpviz"):
    if len(raw) > LIMIT or mode not in (0o644, 0o755):
        raise ValueError('publication size or mode outside contract')
    target = destination(root, name, scope)
    if scope == "maintenance" and mode != MAINTENANCE_MODES[name]:
        raise ValueError("unexpected maintenance file mode")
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


def restore(root, record, scope="ntpviz"):
    record = Path(record).absolute()
    parents(Path(root).absolute(), record)
    if record.stat().st_mode & 0o077:
        raise ValueError('private restoration record required')
    state = json.loads(snapshot(record/'record.json')[0])
    target = destination(root, state['target'], scope)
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
    parser.add_argument('--scope', choices=['ntpviz', 'maintenance', 'munin-contact'], default='ntpviz')
    parser.add_argument('--source-sha256')
    args = parser.parse_args()
    if args.root == Path('/') and os.geteuid() != 0:
        raise SystemExit('production publication requires root')
    if args.action == 'restore':
        print(json.dumps(restore(args.root, args.record, args.scope)))
    else:
        if not all((args.target, args.source, args.expected)):
            parser.error('publish requires target/source/expected')
        raw = args.source.read_bytes()
        if (args.scope in ('maintenance', 'munin-contact') or args.source_sha256) and digest(raw) != args.source_sha256:
            parser.error('candidate SHA-256 mismatch')
        print(json.dumps(publish(args.root, args.target, raw, args.expected, args.record, args.mode, args.scope)))


if __name__ == '__main__':
    main()
