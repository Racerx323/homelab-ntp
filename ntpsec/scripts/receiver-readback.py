#!/usr/bin/python3
"""One .51 receiver readback, launched from a reviewed, protected host stage."""
import fcntl
import importlib.util
import json
import os
from pathlib import Path
import re
import select
import socket
import stat
import sys
import termios
import time

HERE = Path(__file__).resolve().parent
loader = importlib.util.spec_from_file_location('acquisition', HERE / 'run-gpsd-acquisition.py')
acq = importlib.util.module_from_spec(loader)
loader.loader.exec_module(acq)
files = acq.load(HERE / 'foundation-install.py')
receiver = acq.load(HERE / 'inspect-receiver-runtime.py')
BOOT = Path('/proc/sys/kernel/random/boot_id')
SERVICE = 'timeservice.service'
SYSTEMCTL = '/usr/bin/systemctl'
STTY = ['/usr/bin/stty', '-F', '/dev/serial0']
# Only poll forms. The last seven selectors request rates, never new values.
POLLS = {
    'MON-VER': receiver.QUERY,
    'CFG-PRT': bytes.fromhex('b562060000000618'),
    'CFG-RATE': bytes.fromhex('b562060800000e30'),
    'CFG-TP5': bytes.fromhex('b562063101000038e5'),
    'CFG-GNSS': bytes.fromhex('b562063e000044d2'),
    'CFG-NMEA': bytes.fromhex('b562061700001d5d'),
    'NAV-PVT': bytes.fromhex('b562060102000107113a'),
    'GGA': bytes.fromhex('b56206010200f000f911'),
    'GLL': bytes.fromhex('b56206010200f001fa12'),
    'GSA': bytes.fromhex('b56206010200f002fb13'),
    'GSV': bytes.fromhex('b56206010200f003fc14'),
    'RMC': bytes.fromhex('b56206010200f004fd15'),
    'VTG': bytes.fromhex('b56206010200f005fe16'),
}


def response(name, data):
    """Parse accumulated UART bytes. An unfinished UBX frame needs another read."""
    expected = POLLS[name][2:4]
    reply = None
    acknowledged = False
    offset = 0
    while True:
        pos = data.find(b'\xb5\x62', offset)
        if pos < 0:
            if len(data) > offset and data.endswith(b'\xb5'):
                return None
            return reply
        if len(data) < pos + 6:
            return None
        header = data[pos+2:pos+4]
        size = int.from_bytes(data[pos+4:pos+6], 'little')
        if size > 1024 or header not in (expected, b'\x05\x01', b'\x05\x00'):
            raise ValueError(f'{name}: unexpected UBX header or length')
        offset = pos + size + 8
        if len(data) < offset:
            return None
        packet = bytes(data[pos:offset])
        first = second = 0
        for byte in packet[2:-2]:
            first = (first + byte) % 256
            second = (second + first) % 256
        if packet[-2:] != bytes((first, second)):
            raise ValueError(f'{name}: checksum mismatch')
        if header == b'\x05\x00':
            raise ValueError(f'{name}: receiver NAK')
        if header == b'\x05\x01':
            if acknowledged or packet[6:-2] != expected:
                raise ValueError(f'{name}: duplicate or unrelated ACK')
            acknowledged = True
            continue
        if reply is not None:
            raise ValueError(f'{name}: ambiguous reply')
        validate_reply(name, packet)
        reply = packet


def validate_reply(name, packet):
    poll = POLLS[name]
    size = len(packet) - 8
    if name == 'MON-VER':
        identity = receiver.version_response(packet)
        extensions = {x.replace(' ', '') for x in identity['extensions']}
        if (identity['hardware'] != '00080000' or identity['software'] != 'ROM CORE 3.01 (107888)'
                or not {'PROTVER=18.00', 'FWVER=SPG3.01'} <= extensions):
            raise ValueError(f'receiver mismatch: {identity}')
        return
    body = packet[6:-2]
    lengths = {'CFG-PRT': (20,), 'CFG-RATE': (6,), 'CFG-TP5': (32,),
               'CFG-NMEA': (4, 12, 20)}
    if name == 'CFG-GNSS':
        if size < 4 or size != 4 + 8 * body[3]:
            raise ValueError('CFG-GNSS: invalid block count')
    elif size not in lengths.get(name, (3, 8)) or not body.startswith(poll[6:-2]):
        raise ValueError(f'{name}: invalid response length or selector')
    if name == 'CFG-PRT' and (body[0] not in (1, 2) or int.from_bytes(body[8:12], 'little') != 115200):
        raise ValueError('unexpected UART or baud, review port response')


def poll_once(root, fd, name, deadline):
    request = POLLS[name]
    start = time.monotonic()
    limit = min(deadline, start + (10 if name == 'MON-VER' else 3))
    files.create(root / (name + '.intent'), acq.encoded({'utc': time.time(), 'request': request.hex()}))
    if time.monotonic() >= limit or os.write(fd, request) != len(request):
        raise ValueError(f'{name}: deadline or short write')
    raw = bytearray()
    packet = None
    try:
        while len(raw) < 65536:
            left = limit - time.monotonic()
            if left <= 0:
                break
            # A read ending exactly at the reply can precede a separate ACK.
            wait = min(left, 0.05) if packet else left
            if not select.select([fd], [], [], wait)[0]:
                if packet and time.monotonic() <= limit:
                    files.create(root / (name + '.ubx'), packet)
                    return
                break
            chunk = os.read(fd, min(4096, 65536 - len(raw)))
            if not chunk:
                raise ValueError(f'{name}: UART EOF')
            raw.extend(chunk)
            packet = response(name, raw)
        raise ValueError(f'{name}: time or byte limit, received {len(raw)} bytes')
    finally:
        files.create(root / (name + '.capture'), bytes(raw))


def state():
    return acq.run([SYSTEMCTL, 'show', '-p', 'ActiveState', '--value', SERVICE]).strip()


def capture(root, admission):
    if state() != 'active' or acq.serial_identity() != admission['identity']:
        raise ValueError('initial service or device drift')
    files.create(root / 'stop.intent', acq.encoded(admission))
    acq.run([SYSTEMCTL, 'stop', SERVICE], timeout=30)
    acq.idle()
    if state() != 'inactive' or acq.serial_identity() != admission['identity']:
        raise ValueError('service still active or device changed')
    saved = {'identity': admission['identity'], 'termios': acq.run(STTY + ['-g']).strip()}
    files.create(root / 'serial-before.json', acq.encoded(saved))
    acq.run(STTY + ['raw', '115200', 'cs8', '-parenb', 'clocal', '-cstopb', '-crtscts'])
    identity = saved['identity']
    fd = os.open(identity['target'], os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK | os.O_NOFOLLOW)
    try:
        info = os.fstat(fd)
        if not stat.S_ISCHR(info.st_mode) or (info.st_rdev, info.st_ino) != (identity['rdev'], identity['ino']):
            raise ValueError('opened UART identity mismatch')
        fcntl.ioctl(fd, termios.TIOCEXCL)
        try:
            acq.idle()
            deadline = time.monotonic() + 46
            for name in POLLS:
                poll_once(root, fd, name, deadline)
        finally:
            fcntl.ioctl(fd, termios.TIOCNXCL)
    finally:
        os.close(fd)
    files.create(root / 'polls-complete.json', acq.encoded({'end': time.time()}))


def recover(root, admission):
    if not (root / 'stop.intent').exists():
        return
    if BOOT.read_text().strip() != admission['boot_id'] or acq.serial_identity() != admission['identity']:
        raise ValueError('recovery held for boot or device drift')
    current = state()
    deadline = time.monotonic() + 20
    while current == 'deactivating' and time.monotonic() < deadline:
        time.sleep(1)
        current = state()
    if current == 'active' and not (root / 'serial-before.json').exists():
        return
    if current not in ('inactive', 'failed'):
        raise ValueError('reconcile service state before recovery: ' + current)
    acq.idle()
    if (root / 'serial-before.json').exists():
        acq.restore(files, {'stage': str(root), 'boot_id': admission['boot_id']})
    files.create(root / 'start.intent', acq.encoded({'utc': time.time()}))
    acq.run([SYSTEMCTL, 'start', SERVICE], timeout=35)
    if state() != 'active':
        raise ValueError('service did not return to active')
    files.create(root / 'service-started.json', acq.encoded({'utc': time.time()}))


def unit_command(root):
    """Use one fresh root-owned stage. Cleanup runs even after worker timeout."""
    script = HERE / 'receiver-readback.py'
    return ['/usr/bin/systemd-run', '--quiet', '--unit=ntp-receiver-readback',
            '--property=Type=exec', '--property=Restart=no', '--property=UMask=0077',
            '--property=KillMode=control-group', '--property=RuntimeMaxSec=120',
            '--property=StandardOutput=append:' + str(root / 'worker.log'),
            '--property=StandardError=inherit',
            '--property=TimeoutStopSec=110', '--property=LimitFSIZE=8388608',
            f'--property=WorkingDirectory={root}',
            f'--property=ExecStopPost=/usr/bin/python3 -I -B {script} recover',
            '/usr/bin/python3', '-I', '-B', str(script), 'capture']


def main(mode):
    root = Path.cwd()
    files.ancestors(root)
    if (os.geteuid() or socket.gethostname() != 'j2-svntp1'
            or root.parent != Path('/var/lib/ntp-fleet')
            or root != HERE or not re.fullmatch(r'receiver-readback-[a-z0-9-]+', root.name)
            or stat.S_IMODE(root.stat().st_mode) != 0o700):
        raise ValueError('protected .51 operation directory required')
    if mode == 'launch':
        if (root.parent / 'active').exists() or state() != 'active':
            raise ValueError('outstanding operation or inactive service')
        if set(p.name for p in root.iterdir()) != {
                'receiver-readback.py', 'foundation-install.py',
                'inspect-receiver-runtime.py', 'run-gpsd-acquisition.py'}:
            raise ValueError('fresh four-file stage required')
        files.create(root / 'worker.log', b'')
        admission = {'boot_id': BOOT.read_text().strip(), 'identity': acq.serial_identity()}
        files.create(root / 'admission.json', acq.encoded(admission))
        acq.run(unit_command(root))
        return
    admission = json.loads(files.read(root / 'admission.json'))
    if not os.environ.get('INVOCATION_ID'):
        raise ValueError('transient unit required')
    if mode == 'capture':
        if BOOT.read_text().strip() != admission['boot_id']:
            raise ValueError('admitted boot required')
        capture(root, admission)
    elif mode == 'recover':
        recover(root, admission)
    else:
        raise ValueError('unknown worker action')


if __name__ == '__main__':
    action = sys.argv[1]
    try:
        main(action)
    except Exception:
        print(time.time(), action, 'failed', flush=True)
        raise
    print(time.time(), action, 'completed', flush=True)
