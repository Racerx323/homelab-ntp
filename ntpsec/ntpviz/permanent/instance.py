#!/usr/bin/python3
"""Native instance-specific steps of the permanent ntpviz runbook.

Run one reviewed step at a time. Publication, denial evidence and export use
their existing owner procedures. The operation directory must be root-private.
"""
import argparse
import base64
import grp
import hashlib
import json
import os
from pathlib import Path
import pwd
import socket
import stat
import subprocess
import sys


def checked(condition, reason):
    if not condition:
        raise ValueError(reason)


def identity(path):
    s = path.lstat()
    return [s.st_dev, s.st_ino, s.st_uid, s.st_gid, s.st_mode]


def record(path, value):
    with path.open('x') as stream:
        json.dump(value, stream)
        stream.flush()
        os.fsync(stream.fileno())


def run(*argv):
    print(json.dumps([str(x) for x in argv]), flush=True)
    subprocess.run(argv, check=True, stdin=subprocess.DEVNULL)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', choices=('j2-svntp', 'j2-svntp1'))
    parser.add_argument('role', choices=('node', 'master'))
    parser.add_argument('step', choices=('bootstrap', 'keygen', 'authorize', 'revoke', 'enable', 'stop',
                                         'withdraw-key', 'withdraw-account'))
    parser.add_argument('--operation', type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o077)
    permanent = Path(__file__).resolve().parent
    peer = args.profile == 'j2-svntp1'
    master = args.role == 'master'
    profile_dir = permanent if peer else permanent / args.profile
    profile_file = profile_dir / ('svmf.json' if peer else 'master-profile.json')
    cfg = json.loads(profile_file.read_bytes())
    checked(cfg['node'] == args.profile, 'profile identity mismatch')
    suffix = '' if peer else '-' + args.profile
    account = 'ntpviz' + suffix if master else 'ntpviz-read'
    home = Path('/var/lib') / account
    unit = 'ntpviz-render' + suffix if master else 'ntpviz-spool'
    key = Path(cfg['key'])
    web = Path(cfg['web'])
    status = Path(cfg['status']).parent
    checked(Path(cfg['state']) == Path('/var/lib/ntpviz' + suffix)
            and key == Path(cfg['state']) / 'id_ed25519'
            and web == Path('/var/www/ntpviz' + suffix)
            and cfg['status'] == '/var/lib/ntpviz-status' + suffix + '/status.json',
            'profile paths differ from instance')
    checked(os.geteuid() == 0 and socket.gethostname() ==
            ('J1-SVMF' if master else args.profile), 'wrong host or user')
    op = args.operation
    checked(op.is_absolute() and op.resolve(strict=True) == op
            and op.stat().st_uid == 0 and stat.S_IMODE(op.stat().st_mode) == 0o700,
            'unsafe operation directory')
    for parent in op.parents:
        checked(parent.stat().st_uid == 0 and not parent.stat().st_mode & 0o022,
                'unsafe operation ancestor')
    receipt = op / 'instance.json'
    binding = [args.profile, args.role, account, unit, hashlib.sha256(profile_file.read_bytes()).hexdigest(),
               Path('/proc/sys/kernel/random/boot_id').read_text().strip()]
    if master:
        dirs = [(home, 0o700), (home/'snapshots', 0o700), (home/'summaries', 0o700),
                (web, 0o755), (web/'releases', 0o755), (status, 0o755)]
    else:
        dirs = [(home, 0o755), (home/'.ssh', 0o755),
                (Path('/usr/local/lib/ntpviz'), 0o755), (Path('/var/lib/ntpviz-spool'), 0o2750)]
    if args.step == 'bootstrap':
        for lookup in (pwd.getpwnam, grp.getgrnam):
            try:
                lookup(account)
            except KeyError:
                continue
            raise ValueError('account or group exists')
        checked(all(not os.path.lexists(p) for p, _ in dirs), 'instance directory exists')
        record(op/'bootstrap-intent.json', binding)
        run('useradd', '--system', '--user-group', '--home-dir', home, '--no-create-home',
            '--shell', '/usr/sbin/nologin' if master else '/bin/sh', '--password', '*', account)
        user = pwd.getpwnam(account)
        for p, mode in dirs:
            p.mkdir(mode=0o700)
            os.chown(p, user.pw_uid if master else 0,
                     user.pw_gid if master or mode == 0o2750 else 0)
            p.chmod(mode)
        record(receipt, dict(binding=binding, uid=user.pw_uid, gid=user.pw_gid,
                             directories={str(p): identity(p) for p, _ in dirs}))
        return

    saved = json.loads(receipt.read_bytes())
    user = pwd.getpwnam(account)
    checked(saved['binding'] == binding and (user.pw_uid, user.pw_gid, user.pw_dir) ==
            (saved['uid'], saved['gid'], str(home)) and grp.getgrnam(account).gr_gid == user.pw_gid,
            'instance receipt mismatch')
    for p, _ in dirs:
        checked(identity(p) == saved['directories'][str(p)], 'directory drift: ' + str(p))
    keyfiles = [key, key.with_suffix('.pub')]
    if args.step in ('authorize', 'revoke'):
        checked(not master, 'authorization belongs on source node')
        sys.path.insert(0, str(permanent.parent))
        import publication
        auth_record = op / 'reader-authorization'
        if args.step == 'revoke':
            publication.restore(Path('/'), auth_record)
            return
        pubfile = op / 'reader.pub'
        fields = publication.snapshot(pubfile)[0].decode('ascii').split()
        checked(len(fields) == 3 and fields[0] == 'ssh-ed25519'
                and fields[2] == args.profile + '-statistics', 'unexpected instance public key')
        blob = base64.b64decode(fields[1], validate=True)
        checked(len(blob) == 51 and blob[:19] == bytes.fromhex('0000000b') +
                b'ssh-ed25519' + bytes.fromhex('00000020'), 'invalid Ed25519 key')
        command = '/usr/bin/python3 -I -B /usr/local/lib/ntpviz/pipeline.py serve --file /var/lib/ntpviz-spool/current.tar'
        entry = f'restrict,from="{cfg["source"]}",command="{command}" ' + ' '.join(fields) + '\n'
        publication.publish(Path('/'), str(home/'.ssh/authorized_keys'), entry.encode(),
                            'absent', auth_record)
    elif args.step == 'keygen':
        checked(master and all(not os.path.lexists(p) for p in keyfiles), 'foreign key or wrong role')
        record(op/'key-intent.json', binding)
        run('runuser', '-u', account, '--', 'ssh-keygen', '-q', '-t', 'ed25519', '-N', '',
            '-f', key, '-C', args.profile + '-statistics')
        checked(stat.S_IMODE(key.stat().st_mode) == 0o600, 'private key mode')
        record(op/'key.json', [identity(p) for p in keyfiles])
    elif args.step in ('enable', 'stop'):
        for ext in ('timer', 'service'):
            name = unit + '.' + ext
            expected = profile_dir/name
            if not master and ext == 'service':
                expected = permanent/name
            installed = Path('/etc/systemd/system')/name
            checked(not installed.is_symlink() and installed.read_bytes() == expected.read_bytes(),
                    'installed unit differs: ' + name)
            for prop, wanted in [('FragmentPath', str(installed)), ('DropInPaths', '')]:
                observed = subprocess.check_output(['systemctl', 'show', '-p', prop, '--value', name], text=True)
                checked(observed.strip() == wanted, 'unexpected effective unit: ' + name)
        if args.step == 'enable':
            run('systemctl', 'enable', '--now', unit + '.timer')
        else:
            run('systemctl', 'disable', '--now', unit + '.timer')
            run('systemctl', 'stop', unit + '.service')
    elif args.step == 'withdraw-key':
        checked(master and [identity(p) for p in keyfiles] == json.loads((op/'key.json').read_bytes()),
                'foreign key or wrong role')
        # The runbook supplies the retained result of the revoked-key SSH probe.
        sys.path.insert(0, str(permanent.parent))
        from acceptance import authentication_denied
        authentication_denied(json.loads((op/'revoked-key-result.json').read_bytes()),
                              'ntpviz-read@' + cfg['address'])
        for p in keyfiles:
            p.unlink()
    else:
        owned = {p for p, _ in dirs}
        for p in owned:
            checked(all(child in owned for child in p.iterdir()), 'export and retire owned contents first')
        for p, _ in reversed(dirs):
            p.rmdir()
        run('userdel', account)


if __name__ == '__main__':
    main()
