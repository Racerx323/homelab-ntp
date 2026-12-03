#!/usr/bin/python3
"""Operation-bound, write-ahead NTP0 permission grant and stopped-consumer restore."""
import hashlib
import json
import os
from pathlib import Path
import pwd
import grp
import stat

KEY = 0x4e545030
FIELDS = ('key', 'seq', 'size', 'cpid', 'cuid', 'cgid', 'uid', 'gid', 'mode', 'ctime')
IDENTITY = ('shmid', 'key', 'seq', 'size', 'cpid', 'cuid', 'cgid')


def sha(raw): return hashlib.sha256(raw).hexdigest()


class Access:
    def __init__(self, tx):
        self.tx = tx
        self.path = tx.root/'shm-access-state.json'
        self.binary = tx.root/'shm-access-native'

    def read(self):
        value = json.loads(self.tx.h.read(self.path))
        if value['boot_id'] != self.tx.s['boot_id'] or value['spec_sha256'] != sha(
                (json.dumps(self.tx.s, sort_keys=True)+'\n').encode()):
            raise ValueError('SHM receipt operation/boot mismatch')
        return value

    def save(self, value):
        self.tx.write(self.path.name, value)

    def native(self, value, operation='inspect', expected=None):
        raw = self.tx.h.read(self.binary)
        info = self.binary.lstat()
        if (sha(raw) != value['binary_sha256'] or not stat.S_ISREG(info.st_mode)
                or info.st_uid or info.st_gid or stat.S_IMODE(info.st_mode) != 0o700):
            raise ValueError('SHM native helper drift')
        argv = [str(self.binary), operation, str(value['before']['shmid'])]
        if expected is not None:
            argv.extend(str(expected[k]) for k in FIELDS)
            argv.append(str(value['ntp_gid']))
        row = json.loads(self.tx.run(argv, timeout=5))
        if set(row) != {'shmid', 'nattch', *FIELDS} or any(type(v) is not int or v < 0 for v in row.values()):
            raise ValueError('SHM native metadata schema')
        return row

    def prepare(self):
        if self.path.exists() or self.binary.exists():
            raise ValueError('SHM preparation collision')
        recipe = self.tx.s['recipe']
        user, group = pwd.getpwnam('ntp'), grp.getgrnam('ntp')
        if (user.pw_uid != recipe['ntp_uid'] or user.pw_gid != recipe['ntp_gid']
                or group.gr_gid != recipe['ntp_gid'] or user.pw_uid == 0 or group.gr_gid == 0):
            raise ValueError('validated ntp account/group required')
        inventory = self.tx.a.shm_inventory(self.tx.rf['prior-shm-after.txt'])
        rows = [r for r in inventory.values() if int(r['key']) == KEY]
        if len(rows) != 1:
            raise ValueError('one accepted NTP0 segment required')
        row = rows[0]
        if any(row[k] != v for k, v in {'size': '96', 'uid': '0', 'gid': '0',
                                      'cuid': '0', 'cgid': '0', 'perms': '600'}.items()):
            raise ValueError('accepted root:root 0600 NTP0 required')
        source = self.tx.root/'shm-access.c'
        if self.tx.h.read(source) != self.tx.f['shm-access.c']:
            raise ValueError('SHM source drift')
        compiler = Path('/usr/bin/cc').resolve(strict=True)
        self.tx.h.ancestors(compiler.parent)
        compiler_hash = sha(self.tx.h.read(compiler, limit=16*1024**2))
        self.tx.run([str(compiler), '-std=c11', '-O2', '-Wall', '-Wextra', '-Werror',
                     str(source), '-o', str(self.binary)], timeout=30)
        if sha(self.tx.h.read(compiler, limit=16*1024**2)) != compiler_hash:
            raise ValueError('SHM compiler changed during build')
        os.chmod(self.binary, 0o700)
        with self.binary.open('rb') as stream: os.fsync(stream.fileno())
        self.tx.h.sync(self.tx.root)
        value = {'boot_id': self.tx.s['boot_id'], 'spec_sha256': sha(
            (json.dumps(self.tx.s, sort_keys=True)+'\n').encode()),
            'ntp_gid': group.gr_gid, 'compiler': str(compiler), 'compiler_sha256': compiler_hash,
            'source_sha256': sha(self.tx.f['shm-access.c']),
            'binary_sha256': sha(self.tx.h.read(self.binary)), 'before': {'shmid': int(row['shmid'])},
            'phase': 'prepared'}
        actual = self.native(value)
        if (actual['nattch'] or any(actual[k] != int(row[k]) for k in row if k != 'perms')
                or actual['mode'] != int(row['perms'], 8)):
            raise ValueError('fresh NTP0 differs from accepted metadata')
        value['before'] = actual
        self.save(value)

    def identity(self, value, actual):
        if any(actual[k] != value['before'][k] for k in IDENTITY):
            raise ValueError('NTP0 segment replaced')

    def grant(self):
        value = self.read()
        if value['phase'] != 'prepared': raise ValueError('one SHM grant required')
        actual = self.native(value)
        if actual != value['before']: raise ValueError('SHM pre-grant drift')
        value['phase'] = 'grant_pending'; self.save(value)
        after = self.native(value, 'grant', actual)
        self.identity(value, after)
        if (after['uid'], after['gid'], after['mode'], after['nattch']) != (0, value['ntp_gid'], 0o660, 0):
            raise ValueError('SHM grant postcondition')
        value.update(phase='granted', after=after); self.save(value)

    def expected_inventory(self):
        value = self.read()
        if value['phase'] != 'granted': raise ValueError('confirmed SHM grant required')
        actual = self.native(value)
        value['last_observed'] = actual; self.save(value)
        if any(actual[k] != value['after'][k] for k in ('shmid', *FIELDS)):
            raise ValueError('granted SHM drift')
        inventory = self.tx.a.shm_inventory(self.tx.rf['prior-shm-after.txt'])
        inventory[str(actual['shmid'])].update(gid=str(value['ntp_gid']), perms='660')
        return inventory

    def restore(self):
        # Invoked only after the stage's daemon-idle check. Kernel also requires nattch=0.
        if not self.path.exists():
            if self.tx.state()['phase'] != 'staged':
                raise ValueError('missing SHM recovery receipt')
            return  # Preparation failed before any grant.
        value = self.read(); actual = self.native(value)
        value['last_observed'] = actual; self.save(value)
        self.identity(value, actual)
        if actual['nattch']: raise ValueError('SHM consumers still attached')
        if value['phase'] not in ('prepared', 'grant_pending', 'granted', 'restore_pending', 'restored'):
            raise ValueError('SHM recovery phase')
        original = (actual['uid'], actual['gid'], actual['mode']) == (0, 0, 0o600)
        if original:
            expected = value.get('restored', value['before'])
            # Interrupted IPC_SET may have restored perms before its receipt was saved.
            if value['phase'] not in ('restore_pending',) and actual['ctime'] != expected['ctime']:
                raise ValueError('SHM original metadata drift')
            if value['phase'] == 'granted': raise ValueError('SHM grant disappeared')
        else:
            if value['phase'] not in ('grant_pending', 'granted', 'restore_pending'):
                raise ValueError('unexpected SHM grant')
            if (actual['uid'], actual['gid'], actual['mode']) != (0, value['ntp_gid'], 0o660):
                raise ValueError('SHM recovery permission drift')
            if 'after' in value and actual['ctime'] != value['after']['ctime']:
                raise ValueError('SHM recovery change-time drift')
            value['phase'] = 'restore_pending'; self.save(value)
            actual = self.native(value, 'restore', actual)
            self.identity(value, actual)
        if (actual['uid'], actual['gid'], actual['mode'], actual['nattch']) != (0, 0, 0o600, 0):
            raise ValueError('SHM restoration postcondition')
        value.update(phase='restored', restored=actual); self.save(value)


# The fleet supervisor uses the same grant/restore state machine above. Its
# inputs come from this boot's kernel, not a previous deployment's inventory.
class FleetAccess(Access):
    ROOT = Path('/var/lib/ntpsec-startup')

    def __init__(self, root=None, binary=None):
        import fcntl
        import uuid
        self.root = root or self.ROOT
        self.binary = binary or Path(__file__).with_name('shm-access-native')
        self.root.mkdir(mode=0o700, exist_ok=True)
        for path in (self.root, *self.root.parents):
            info = path.lstat()
            if not stat.S_ISDIR(info.st_mode) or info.st_uid or info.st_mode & 0o022:
                raise ValueError('protected SHM state ancestors required')
        if stat.S_IMODE(self.root.stat().st_mode) != 0o700:
            raise ValueError('private SHM state directory required')
        self.lock = os.open(self.root/'lock', os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
        try:
            fcntl.flock(self.lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.boot = str(uuid.UUID(Path('/proc/sys/kernel/random/boot_id').read_text().strip()))
            self.directory = self.root/self.boot
            if not self.directory.exists() and len(list(self.root.iterdir())) >= 9:
                raise ValueError('startup evidence boot bound reached; export/retire explicitly')
            self.directory.mkdir(mode=0o700, exist_ok=True)
            info = self.directory.lstat()
            if not stat.S_ISDIR(info.st_mode) or info.st_uid or stat.S_IMODE(info.st_mode) != 0o700:
                raise ValueError('private boot evidence directory required')
            self.path = self.directory/'shm-access-state.json'
        except BaseException:
            self.close()
            raise

    def close(self):
        if self.lock is not None:
            os.close(self.lock)
            self.lock = None

    @staticmethod
    def write(path, value):
        raw = (json.dumps(value, sort_keys=True)+'\n').encode()
        if len(raw) > 512*1024:
            raise ValueError('startup evidence size bound')
        temporary = path.with_name(path.name+'.new')
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(raw); stream.flush(); os.fsync(stream.fileno())
        os.replace(temporary, path)
        fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try: os.fsync(fd)
        finally: os.close(fd)

    def read(self):
        info = self.path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_uid or stat.S_IMODE(info.st_mode) != 0o600 or info.st_size > 65536:
            raise ValueError('protected bounded SHM receipt required')
        value = json.loads(self.path.read_bytes())
        if value['boot_id'] != self.boot:
            raise ValueError('SHM receipt boot mismatch')
        return value

    def save(self, value):
        self.write(self.path, value)

    def binary_bytes(self):
        fd = os.open(self.binary, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, 'rb') as stream:
            info = os.fstat(stream.fileno())
            if (not stat.S_ISREG(info.st_mode) or info.st_uid or info.st_gid
                    or info.st_nlink != 1 or stat.S_IMODE(info.st_mode) != 0o755 or info.st_size > 16*1024**2):
                raise ValueError('root-owned installed SHM helper required')
            return stream.read(16*1024**2 + 1)

    def invoke(self, argv):
        import subprocess
        self.binary_bytes()
        try:
            result = subprocess.run([str(self.binary), *argv], capture_output=True,
                                    timeout=5, env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C'})
        except subprocess.TimeoutExpired as error:
            self.last_native = {'argv': argv, 'returncode': None, 'timed_out': True,
                'stdout': (error.stdout or b'')[-4096:].decode(errors='replace'),
                'stderr': (error.stderr or b'')[-4096:].decode(errors='replace')}
            raise
        self.last_native = {'argv': argv, 'returncode': result.returncode,
            'stdout': result.stdout[-4096:].decode(errors='replace'),
            'stderr': result.stderr[-4096:].decode(errors='replace')}
        if result.returncode:
            raise ValueError('SHM native failure: ' + json.dumps(self.last_native, sort_keys=True))
        row = json.loads(result.stdout)
        if set(row) != {'shmid', 'nattch', *FIELDS} or any(type(v) is not int or v < 0 for v in row.values()):
            raise ValueError('SHM native metadata schema')
        return row

    def native(self, value, operation='inspect', expected=None):
        if sha(self.binary_bytes()) != value['binary_sha256']:
            raise ValueError('SHM native helper drift')
        argv = [operation, str(value['before']['shmid'])]
        if expected is not None:
            argv += [str(expected[k]) for k in FIELDS] + [str(value['ntp_gid'])]
        return self.invoke(argv)

    def restore(self):
        if os.path.lexists(self.path):
            super().restore()

    def prepare(self, uid, gid):
        # Handles a supervisor killed after IPC_SET but before receipt update.
        self.restore()
        user, group = pwd.getpwuid(uid), grp.getgrgid(gid)
        if not user.pw_uid or not group.gr_gid:
            raise ValueError('unprivileged configured NTP account/group required')
        before = self.invoke(['ensure'])
        self.save({'boot_id': self.boot, 'ntp_gid': group.gr_gid,
                   'binary_sha256': sha(self.binary_bytes()),
                   'before': before, 'phase': 'prepared'})

    def new_attempt(self):
        import time
        if len(list(self.directory.glob('attempt-*.json'))) >= 64:
            raise ValueError('startup evidence attempt bound reached; export/retire explicitly')
        path = self.directory/f'attempt-{time.monotonic_ns()}-{os.getpid()}.json'
        self.write(path, {'phase': 'preparing', 'boot_id': self.boot, 'supervisor_pid': os.getpid()})
        return path
