"""Bounded .51 short trial components. No launcher or fleet admission authority."""
from contextlib import contextmanager
from decimal import Decimal
from datetime import datetime, timezone
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import select
import socket
import stat
import subprocess
import termios
import time

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('readback', HERE / 'receiver-readback.py')
rb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rb)
acq, files = rb.acq, rb.files
rates = acq.load(HERE / 'receiver-rates.py')
BLOCKS = tuple(rb.POLLS)[:6]
SERIAL = '/dev/serial0'


def remaining(deadline):
    seconds = deadline - time.monotonic()
    if seconds <= 0:
        raise TimeoutError('phase deadline')
    return seconds


def packets(buf):
    """Consume complete GPSD JSON, NMEA and UBX packets, retaining partial tails."""
    while buf:
        if buf.startswith(b'\xb5'):
            if len(buf) < 6:
                return
            size = int.from_bytes(buf[4:6], 'little') + 8
            if buf[1] != 98 or size > 1032:
                raise ValueError(f'bad UBX header {buf[:6].hex()}')
            if len(buf) < size:
                return
            packet = bytes(buf[:size])
            if packet != rates.frame(packet[2:4], packet[6:-2]):
                raise ValueError('bad UBX checksum')
        elif buf[0] in b'${':
            size = buf.find(b'\n') + 1
            if not size:
                if len(buf) > 65536:
                    raise ValueError('line limit')
                return
            packet = bytes(buf[:size]).strip()
        else:
            # An exclusive UART can open in the middle of an existing sentence.
            del buf[0]
            continue
        del buf[:size]
        yield packet


def sentence(packet):
    body, sep, check = packet[1:].partition(b'*')
    checksum = 0
    for byte in body:
        checksum ^= byte
    if not sep or check.upper() != f'{checksum:02X}'.encode():
        raise ValueError('invalid NMEA checksum')
    return body.decode('ascii').split(',')


def identity():
    return {'boot': rb.BOOT.read_text().strip(), 'device': acq.serial_identity()}


def put(root, name, data):
    # A killed writer may leave an incomplete temporary file. Only committed
    # names authorize a subsequent command or recovery decision.
    pending = root / (name + '.pending')
    files.create(pending, data if isinstance(data, bytes) else acq.encoded(data))
    os.link(pending, root / name, follow_symlinks=False)
    pending.unlink()
    files.sync(root)


def get(root, name):
    pending = root / (name + '.pending')
    if pending.exists() and (root / name).exists() and pending.samefile(root / name):
        pending.unlink()
        files.sync(root)
    return json.loads(files.read(root / name, limit=16384))


class Port:
    def __init__(self, root, fd, host, deadline):
        self.root, self.fd, self.host, self.deadline = root, fd, host, deadline
        self.buf = bytearray()
        self.count = 0
        self.pending = None

    def request(self, name, request, *, setter=False):
        if identity() != self.host:
            raise ValueError('host or device drift')
        end = min(self.deadline, time.monotonic() + (10 if name == 'MON-VER' else 3))
        self.count += 1
        prefix = f'{self.count:03}-{name}'
        put(self.root, prefix + '.request', dict(utc=time.time(), hex=request.hex()))
        raw, reply = bytearray(), bytearray()
        try:
            remaining(end)
            if os.write(self.fd, request) != len(request):
                raise OSError('short UART write')
            complete = False
            while len(raw) < 65536:
                wait = remaining(end)
                if not select.select([self.fd], [], [], min(.05, wait) if complete else wait)[0]:
                    remaining(end)
                    if complete:
                        return bytes(reply) if setter else bytes(rb.response(name, reply))
                    raise TimeoutError(name)
                chunk = os.read(self.fd, min(4096, 65536 - len(raw)))
                if not chunk:
                    raise OSError('UART EOF')
                raw.extend(chunk)
                self.buf.extend(chunk)
                for packet in packets(self.buf):
                    if packet.startswith(b'$'):
                        continue
                    if packet.startswith(b'\xb5\x62\x01\x07') and len(packet) == 100:
                        continue
                    reply.extend(packet)
                if setter and reply:
                    rates.inspect_capture(bytes(reply))
                    complete = True
                elif not setter:
                    complete = rb.response(name, reply) is not None
                if self.buf.startswith(b'\xb5'):
                    complete = False
            raise ValueError('UART byte limit')
        finally:
            put(self.root, prefix + '.capture', bytes(raw))

    def snapshot(self):
        blocks, vectors = dict(self.host), {}
        for name, poll in rb.POLLS.items():
            packet = self.request(name, poll)
            if name in BLOCKS:
                blocks[name] = packet.hex()
            else:
                vectors[name] = packet[6:-2]
        return blocks, vectors

    def active_nmea(self):
        end = min(self.deadline, time.monotonic() + 6)
        raw, seen, epochs = bytearray(), set(), []
        self.count += 1
        try:
            while len(raw) < 65536:
                if not select.select([self.fd], [], [], remaining(end))[0]:
                    return False
                chunk = os.read(self.fd, min(4096, 65536 - len(raw)))
                if not chunk:
                    raise OSError('UART EOF')
                raw.extend(chunk)
                self.buf.extend(chunk)
                for packet in packets(self.buf):
                    if packet.startswith(b'$'):
                        fields = sentence(packet)
                        kind = fields[0][-3:]
                        seen.add(kind)
                        if kind == 'RMC':
                            if fields[2] != 'A':
                                return False
                            epochs.append(datetime.strptime(fields[9] + fields[1][:6],
                                                            '%d%m%y%H%M%S'))
                if len(epochs) >= 2 and set(rates.MESSAGES[1:]) <= seen:
                    return (epochs[-1] - epochs[-2]).total_seconds() == 1
            return False
        finally:
            put(self.root, f'{self.count:03}-traffic.capture', bytes(raw))

    def intent(self, before, after, name, packet):
        if self.pending is not None:
            raise ValueError('unconsumed intent')
        put(self.root, f'step-{before}.json', dict(before=before, intended=after,
                                                 name=name, packet=packet.hex(), utc=time.time()))
        self.pending = name, packet

    def exchange(self, packet):
        name, planned = self.pending
        self.pending = None
        if packet != planned:
            raise ValueError('intent mismatch')
        return self.request(name, packet, setter=True)

    def uncertain(self, name, reason):
        put(self.root, name + '-uncertain.json', dict(name=name, reason=reason[:256]))


@contextmanager
def exclusive(root, host, deadline):
    """Stop the original owner, preserve termios and leave a durable restart obligation."""
    if identity() != host or rb.state() not in ('active', 'inactive', 'failed'):
        raise ValueError('unsafe service or device state')
    put(root, 'stop.intent', host)
    if rb.state() == 'active':
        acq.run([rb.SYSTEMCTL, 'stop', rb.SERVICE], timeout=30)
    acq.idle()
    if identity() != host or rb.state() not in ('inactive', 'failed'):
        raise ValueError('UART not released')
    put(root, 'serial-before.json', dict(identity=host['device'],
                                        termios=acq.run(rb.STTY + ['-g']).strip()))
    acq.run(rb.STTY + ['raw', '-echo', '115200', 'cs8', '-parenb', 'clocal', '-cstopb', '-crtscts'])
    dev = host['device']
    fd = os.open(dev['target'], os.O_RDWR | os.O_NOFOLLOW | os.O_NOCTTY | os.O_NONBLOCK)
    try:
        info = os.fstat(fd)
        if not stat.S_ISCHR(info.st_mode) or (info.st_rdev, info.st_ino) != (dev['rdev'], dev['ino']):
            raise ValueError('opened device mismatch')
        fcntl.ioctl(fd, termios.TIOCEXCL)
        try:
            acq.idle()
            yield Port(root, fd, host, deadline)
        finally:
            fcntl.ioctl(fd, termios.TIOCNXCL)
    finally:
        os.close(fd)


def restart(root, host):
    if identity() != host:
        raise ValueError('original host required')
    if rb.state() == 'active':
        if (root / 'serial-before.json').exists() and not (root / 'restoration.json').exists():
            raise ValueError('unverified active service')
        return
    acq.idle()
    if (root / 'serial-before.json').exists():
        acq.restore(files, {'stage': str(root), 'boot_id': host['boot']})
    put(root, 'start.intent', host)
    acq.run([rb.SYSTEMCTL, 'start', rb.SERVICE], timeout=35)
    if rb.state() != 'active':
        raise ValueError('restart failed')
    put(root, 'service-started.json', dict(utc=time.time()))


def gps_window(root, raw, timing, shm_fd, deadline, mixed):
    """Bounded two-WATCH capture. The serial-only stream carries binary and NMEA."""
    watches = {raw: dict(enable=True, raw=2, device=SERIAL, json=False),
               timing: dict(enable=True, json=True, pps=True)}
    for stream, policy in watches.items():
        stream.settimeout(min(3, remaining(deadline)))
        stream.sendall(b'?WATCH=' + json.dumps(policy).encode() + b';\n')
    streams = {raw: 'raw', timing: 'timing', shm_fd: 'shm'}
    buffers = {fd: bytearray() for fd in streams}
    data = {fd: bytearray() for fd in streams}
    acks, nmea, buckets, arrivals = set(), set(), {}, []
    try:
        while True:
            ready = select.select(list(streams), [], [], remaining(deadline))[0]
            for fd in ready:
                chunk = os.read(fd if fd == shm_fd else fd.fileno(), 8192)
                stamp = time.time_ns()
                if not chunk:
                    raise OSError(f'{streams[fd]} EOF')
                data[fd].extend(chunk)
                if len(data[fd]) > 4 * 1024 * 1024 or len(arrivals) >= 32768:
                    raise ValueError('GPSD capture limit')
                arrivals.append((streams[fd], len(data[fd]), stamp))
                if fd == shm_fd:
                    continue
                buffers[fd].extend(chunk)
                for packet in packets(buffers[fd]):
                    if packet.startswith(b'{'):
                        row = json.loads(packet)
                        kind = row['class']
                        if kind == 'WATCH':
                            if any(row.get(k) != v for k, v in watches[fd].items()):
                                raise ValueError('GPSD watch mismatch')
                            acks.add(fd)
                        if kind == 'ERROR':
                            raise ValueError('GPSD error')
                        if kind not in ('TOFF', 'PPS'):
                            continue
                        if fd != timing:
                            raise ValueError('unexpected timing stream')
                        second = row['real_sec'] + (row['real_nsec'] >= 500000000)
                    elif fd == raw and packet.startswith(b'$'):
                        fields = sentence(packet)
                        if not mixed or (fields[0].endswith('RMC') and fields[2] != 'A'):
                            raise ValueError('unexpected NMEA traffic or invalid fix')
                        nmea.add(fields[0][-3:])
                        continue
                    elif fd == raw and packet.startswith(b'\xb5\x62\x01\x07') and len(packet) == 100:
                        second = int(datetime(int.from_bytes(packet[10:12], 'little'),
                                              *packet[12:17], tzinfo=timezone.utc).timestamp())
                        row = {'class': 'NAV-PVT', 'device': SERIAL, 'frame': packet}
                    else:
                        raise ValueError('unexpected GPSD packet')
                    if fd not in acks:
                        continue
                    buckets.setdefault(second, []).append(dict(row, arrival_ns=stamp))
            if len(acks) == 2 and len(buckets) >= 64:
                break
        if mixed and not set(rates.MESSAGES[1:]) <= nmea:
            raise ValueError('missing original NMEA sentences')
        # Drop boundary seconds and leave a full second for late delivery.
        start = min(buckets) + 1
        epochs = []
        required = set()
        for second in range(start, start + 60):
            rows = buckets.get(second, [])
            epochs.append(rates.join_epoch(second, rows, epochs[-1] if epochs else None))
            for row in rows:
                if row['class'] != 'NAV-PVT':
                    required.add((row['shm'], row['clock_sec'] * rates.NS + row['clock_nsec'],
                                  row['real_sec'] * rates.NS + row['real_nsec']))
        samples = data[shm_fd].rpartition(b'\n')[0].decode()
        matched = set()
        for line in samples.splitlines():
            cols = line.split()
            if cols[:1] == ['sample'] and len(cols) == 7 and cols[5] == '0':
                matched.add((cols[1], int(Decimal(cols[3])*rates.NS),
                             int(Decimal(cols[4])*rates.NS)))
        if len(required) != 120 or not required <= matched:
            raise ValueError(f'missing paired epochs: {len(required - matched)}')
        remaining(deadline)
        put(root, 'epochs.json', epochs)
    finally:
        for fd, label in streams.items():
            put(root, label + '.capture', bytes(data[fd]))
        put(root, 'arrivals.json', arrivals)


def observe(root, mixed):
    with socket.create_connection(('127.0.0.1', 2947), 3) as raw, \
            socket.create_connection(('127.0.0.1', 2947), 3) as timing:
        with subprocess.Popen(['/usr/local/bin/ntpshmmon', '-t', '95'], stdout=subprocess.PIPE,
                              env=acq.ENV) as child:
            try:
                gps_window(root, raw, timing, child.stdout.fileno(), time.monotonic() + 90, mixed)
                if child.poll() is not None:
                    raise ValueError('SHM observer exited early')
            finally:
                child.terminate()
                try:
                    child.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait(timeout=2)


def stage(root, name):
    path = root / name
    path.mkdir(mode=0o700)
    files.sync(root)
    return path


def verify_guard(guard, host, digest):
    if {k: guard[k] for k in host} != host or set(host) != {'boot', 'device'}:
        raise ValueError('admission mismatch')
    fingerprint = hashlib.sha256(b''.join(bytes.fromhex(guard[k]) for k in BLOCKS)).hexdigest()
    if fingerprint != digest:
        raise ValueError(f'protected blocks expected {digest}, observed {fingerprint}')


def activate(root, host, digest, service_check):
    """Volatile activation. Independent cleanup must already be armed."""
    check_stage(root)
    invocation = os.environ.get('INVOCATION_ID')
    if not invocation or not callable(service_check) or stat.S_IMODE(root.stat().st_mode) != 0o700:
        raise ValueError('supervised worker and service checks required')
    put(root, 'admission.json', dict(unit=invocation, host=host, digest=digest))
    for phase, first, end in (('mixed', 0, 1), ('binary', 1, 7)):
        if identity() != host or rb.state() != 'active':
            raise ValueError('admission drift')
        directory = stage(root, phase)
        with exclusive(directory, host, time.monotonic() + 150) as port:
            guard, vectors = port.snapshot()
            verify_guard(guard, host, digest)
            if first == 0:
                put(root, 'baseline.json', guard)
            elif guard != get(root, 'baseline.json'):
                raise ValueError('baseline drift')
            for step in range(first, end):
                name, packet = rates.transition(vectors, step, step + 1, resolved=first == 1)
                port.intent(step, step + 1, name, packet)
                rates.inspect_capture(port.exchange(packet))
                current, vectors = port.snapshot()
                if current != guard or vectors != rates.profile(step + 1):
                    raise ValueError(f'{name} readback drift')
        restart(directory, host)
        if service_check(phase) is not True or identity() != host:
            raise ValueError('service verification failed')
        observe(directory, first == 0)
        if rb.state() != 'active' or identity() != host or service_check(phase) is not True:
            raise ValueError('post-observation drift')
        put(directory, 'passed.json', host)


def cleanup(root, host, digest):
    """Fresh process after worker exit. Never rely on the worker's in-memory state."""
    if identity() != host:
        raise ValueError('recovery admission drift')
    directory = stage(root, 'cleanup')
    phases = [root / name for name in ('mixed', 'binary') if (root / name / 'stop.intent').exists()]
    if not phases:
        return
    original = phases[0]
    deadline = time.monotonic() + 30
    while rb.state() in ('activating', 'deactivating'):
        time.sleep(min(1, remaining(deadline)))
    steps = []
    for index in range(7):
        phase = root / ('mixed' if index == 0 else 'binary')
        key = f'step-{index}.json'
        if (phase / key).exists():
            row = get(phase, key)
            name, packet = rates.transition(rates.profile(index), index, index+1, resolved=True)
            if (len(steps) != index or row['before'] != index or row['intended'] != index+1
                    or row['name'] != name or row['packet'] != packet.hex()):
                raise ValueError('inconsistent protected intent')
            steps.append(index)
    if not steps:
        # No rate command was authorized. A stop or UART change still
        # requires the same independent health check as a full reversal.
        if rb.state() == 'active':
            if (original / 'serial-before.json').exists():
                raise ValueError('unexpected active service during recovery')
            return
        if rb.state() not in ('inactive', 'failed') or identity() != host:
            raise ValueError('unsafe pre-write recovery state')
        acq.idle()
        if (original / 'serial-before.json').exists():
            acq.restore(files, {'stage': str(original), 'boot_id': host['boot']})
        recovery_restart(directory, host)
        return
    guard = get(root, 'baseline.json')
    verify_guard(guard, host, digest)
    try:
        with exclusive(directory, host, time.monotonic() + 210) as port:
            rates.recover(port, guard, steps[-1], len(steps))
    finally:
        if rb.state() in ('inactive', 'failed') and identity() == host:
            acq.idle()
            acq.restore(files, {'stage': str(original), 'boot_id': host['boot']})
    if rb.state() not in ('inactive', 'failed') or identity() != host:
        raise ValueError('unsafe recovery state')
    recovery_restart(directory, host)


def recovery_restart(directory, host):
    if identity() != host or rb.state() not in ('inactive', 'failed'):
        raise ValueError('restart admission drift')
    put(directory, 'receiver-restored.json', host)
    put(directory, 'start.intent', host)
    restart = time.monotonic()
    acq.run([rb.SYSTEMCTL, 'start', rb.SERVICE], timeout=35)
    if rb.state() != 'active' or identity() != host:
        raise ValueError('service recovery failed')
    service = acq.run([rb.SYSTEMCTL, 'show', rb.SERVICE, '-p', 'InvocationID', '--value']).strip()
    if not service:
        raise ValueError('unknown service invocation')
    put(directory, 'restart.json', dict(start=restart, deadline=restart + 1920, service=service))
    put(directory, 'service-started.json', host)


def recovery_properties(root, runtime=4500):
    """For a reviewed transient unit. No submission from this module."""
    return ['Type=exec', 'Restart=no', 'KillMode=control-group', 'UMask=0077',
            f'RuntimeMaxSec={runtime}', 'TimeoutStopSec=360', 'LimitFSIZE=8388608',
            f'WorkingDirectory={root}', f'StandardOutput=append:{root}/worker.log',
            'StandardError=inherit',
            f'ExecStopPost=/usr/bin/python3 -I -B {root}/receiver-trial.py recover']


def check_stage(root):
    files.ancestors(root)
    if (os.geteuid() or socket.gethostname() != 'j2-svntp1' or root != HERE
            or root.parent != Path('/var/lib/ntp-fleet') or not root.name.startswith('receiver-trial-')
            or stat.S_IMODE(root.stat().st_mode) != 0o700):
        raise ValueError('protected .51 trial directory required')


def recover_unit(root):
    check_stage(root)
    record = get(root, 'admission.json')
    if not record['unit'] or record['unit'] != os.environ.get('INVOCATION_ID'):
        raise ValueError('wrong transient unit invocation')
    cleanup(root, record['host'], record['digest'])


def retain_exit(root):
    """Record the verifier main process result inside its own ExecStopPost."""
    check_stage(root)
    directory = root / 'cleanup'
    host = get(root, 'host.json')
    if host['boot'] != rb.BOOT.read_text().strip():
        raise ValueError('verifier boot drift')
    put(directory, 'verifier-exit.json',
        dict(host=host, window=get(directory, 'restart.json'), ended=time.monotonic(),
             verifier=os.environ['INVOCATION_ID'], result=os.environ['SERVICE_RESULT'],
             code=os.getenv('EXIT_CODE'), status=os.getenv('EXIT_STATUS')))


def launch_verification():
    # Never delay or replace reversal. The sampler outlives the stop hook.
    if (HERE / 'cleanup/service-started.json').exists():
        try:
            digest = get(HERE, 'sampler.json')['stage']
            acq.run(['/usr/bin/systemd-run', '--quiet', '--unit=ntp-receiver-verification.service',
                     '--property=Type=exec', '--property=Restart=no', '--property=UMask=0077',
                     '--property=RuntimeMaxSec=1920', '--property=LimitFSIZE=8388608',
                     f'--property=WorkingDirectory={HERE}',
                     f'--property=ExecStopPost=/usr/bin/python3 -I -B {HERE}/receiver-trial.py retain-exit',
                     f'--property=StandardOutput=append:{HERE}/verification.log',
                     '--property=StandardError=inherit', '/usr/bin/python3', '-I', '-B',
                     str(HERE / 'receiver-operation.py'), 'verify-recovery', digest])
        except Exception as error:
            # A lost launch response may race the verifier. Preserve first failure.
            try:
                put(HERE / 'cleanup', 'verification-failed.json',
                    dict(reason=type(error).__name__, observed=time.monotonic()))
            except FileExistsError:
                pass
            raise


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['retain-exit']:
        retain_exit(Path.cwd())
        raise SystemExit(0)
    if sys.argv[1:] != ['recover']:
        raise SystemExit('only the independent cleanup entry is defined')
    recover_unit(Path.cwd())
    launch_verification()
