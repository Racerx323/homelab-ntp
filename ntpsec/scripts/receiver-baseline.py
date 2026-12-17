"""UTC-bound zero-correction capture for the reviewed two-day .51 baseline."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from decimal import Decimal
import json
import os
from pathlib import Path
import select
import signal
import socket
import subprocess
import time

DAY = 86400
NS = 10**9
RUNTIME = 56 * 3600
UNIT = 'ntp-receiver-baseline.service'
LABELS = ('raw', 'timing', 'shm')
WATCH = ({'enable': True, 'raw': 2, 'device': '/dev/serial0', 'json': False},
         {'enable': True, 'json': True, 'pps': True})


def schedule(policy):
    start = policy['start_utc']
    if (type(start) is not int or start % DAY or policy['stop_utc'] != start + 2*DAY
            or policy['operation'] != datetime.fromtimestamp(start, timezone.utc).strftime(
                'receiver-trial-51-baseline-%Y%m%d-v1')):
        raise ValueError('expected two bound UTC days')
    return start, start + 2*DAY


def admission(policy, now, free):
    start, _ = schedule(policy)
    if not start - 6*3600 <= now < start - 17100 or free < 4*1024**3:
        raise ValueError(f'outside launch window or insufficient storage: {now}, {free}')


def arm_activation(start):
    seconds = int(start - 14400 - time.time())
    if seconds <= 0:
        raise TimeoutError('convergence deadline')
    signal.alarm(seconds)


def elapsed(now, base, stamp, tick, stop):
    if abs((stamp-now)-(tick-base)) > .5 or stamp > stop+30:
        raise TimeoutError(f'clock discontinuity or collection overrun: {stamp}, {tick-base}')


def period(start, second):
    if second < start:
        return 'convergence'
    if second >= start + 2*DAY:
        raise ValueError('outside observation')
    return ('day1', 'day2')[(second-start)//DAY]


class Join:
    """Preserve packet tails across files. Finalize one second after a delivery grace."""
    def __init__(self, trial, first, start):
        if first > start - 14400:
            raise ValueError('late convergence')
        self.first = first
        self.t, self.second, self.start = trial, first, start
        self.buffers = [bytearray() for _ in LABELS]
        self.seen = set()
        self.rows = defaultdict(list)
        self.shm = defaultdict(list)
        self.previous = None
        self.misses = 0
        self.good = [0] * 48

    def feed(self, channel, chunk, stamp):
        buf = self.buffers[channel]
        buf.extend(chunk)
        if channel == 2:
            while b'\n' in buf:
                end = buf.index(10) + 1
                fields = buf[:end].decode().split()
                del buf[:end]
                if fields[:1] != ['sample']:
                    continue
                if len(fields) != 7 or fields[1] not in ('NTP0','NTP2'):
                    raise ValueError('unexpected SHM sample')
                clock, real = [int(Decimal(value)*NS) for value in fields[3:5]]
                sec = (real + NS//2)//NS
                if sec > stamp//NS+1 or self.first <= sec < self.second or fields[5] != '0':
                    raise ValueError('invalid SHM epoch')
                if sec >= self.second:
                    self.shm[sec].append((fields[1], clock, real))
            if len(buf) > 8192:
                raise ValueError('SHM line bound')
            return
        for packet in self.t.packets(buf):
            if packet.startswith(b'{'):
                row = json.loads(packet)
                kind = row['class']
                if kind == 'WATCH':
                    if any(row.get(k) != v for k,v in WATCH[channel].items()):
                        raise ValueError('watch drift')
                    self.seen.add(channel)
                if kind == 'ERROR':
                    raise ValueError('GPSD error')
                if kind not in ('TOFF', 'PPS'):
                    continue
                if channel != 1:
                    raise ValueError('unexpected report stream')
                sec = row['real_sec'] + (row['real_nsec'] >= NS//2)
            elif channel == 0 and packet.startswith(b'\xb5\x62\x01\x07') and len(packet) == 100:
                sec = int(datetime(int.from_bytes(packet[10:12], 'little'), *packet[12:17],
                                   tzinfo=timezone.utc).timestamp())
                row = dict(device='/dev/serial0', frame=packet)
                row['class'] = 'NAV-PVT'
            else:
                raise ValueError('unexpected receiver schedule')
            if self.first <= sec < self.second:
                raise ValueError('late report')
            if channel in self.seen and sec >= self.second:
                if sec > stamp//NS + 1:
                    raise ValueError('future epoch')
                self.rows[sec].append(dict(row, arrival_ns=stamp))

    def finish(self, evidence):
        sec = self.second
        label = period(self.start, sec)
        rows = self.rows.pop(sec, [])
        samples = self.shm.pop(sec, [])
        record = dict(second=sec, phase=label)
        evidence.append(record)
        try:
            joined = self.t.rates.join_epoch(sec, rows, self.previous)
            required = [(r['shm'], r['clock_sec']*NS+r['clock_nsec'],
                         r['real_sec']*NS+r['real_nsec']) for r in rows if r['class'] != 'NAV-PVT']
            if any(item not in required for item in samples) or len(set(samples)) != len(samples):
                raise ValueError('conflicting SHM')
            if sorted(required) != sorted(samples):
                raise ValueError('missing SHM')
        except ValueError as error:
            record['excluded'] = str(error)
            self.previous = None
            self.misses += 1
            if label == 'convergence' or self.misses >= 5 or str(error) not in (
                    'incomplete epoch', 'missing SHM'):
                raise
        else:
            record.update(joined)
            self.previous = joined
            self.misses = 0
            if label != 'convergence':
                self.good[(sec-self.start)//3600] += 1
        self.second += 1
        if self.second > self.start and (self.second-self.start) % 3600 == 0:
            hours = (self.second-self.start)//3600
            day = self.good[((hours-1)//24)*24:hours]
            if not day[-1] or len(day)*3600 - sum(day) > 3600:
                raise ValueError('day no longer qualifies')


def lease(op, now):
    last = op.t.get(op.HERE, 'binary-after.ok')
    if (op.HERE / 'monitor.json').exists():
        last = op.t.get(op.HERE, 'monitor.json')
    if not 0 <= now - last['utc'] <= 420:
        raise TimeoutError(f"workstation receipt expired: {now}, {last['utc']}")
    return last['utc']


def health(op, host, service):
    if op.t.identity() != host:
        raise ValueError('boot or UART drift')
    props = op.health.command(['/usr/bin/systemctl', 'show', 'timeservice.service',
                               '-p', 'ActiveState,NRestarts,InvocationID'], timeout=5)
    state = dict(line.split('=', 1) for line in props.splitlines())
    peers = op.health.command(['/usr/local/bin/ntpq', '-pn', '-c', 'associations',
                               '-c', 'rv 0 leap,stratum,refid,offset,sys_jitter'], timeout=8)
    return dict(utc=time.time(), monitor=lease(op, time.time()), service=state, peers=peers, load=os.getloadavg(),
                milli_c=int(Path('/sys/class/thermal/thermal_zone0/temp').read_text()),
                passed=op.ready(peers) and state == dict(ActiveState='active', NRestarts='0',
                                                        InvocationID=service))


def persist(t, path, seq, chunks, arrivals, epochs, checks):
    directory = t.stage(path, f'{seq:04}')
    for name, raw in zip(LABELS, chunks):
        t.put(directory, name + '.capture', bytes(raw))
    t.put(directory, 'arrivals.json', arrivals)
    t.put(directory, 'epochs.json', epochs)
    t.put(directory, 'checks.json', checks)


def collect(op, path, policy, host, streams, monitor, service, pool):
    start, stop = schedule(policy)
    now = time.time()
    base = time.monotonic()
    join = Join(op.t, int(now)+3, start)
    signal.alarm(60)
    next_check = last_check = base
    future = None
    sequence = 0
    while join.second < stop:
        chunks = [bytearray() for _ in streams]
        arrivals, epochs, checks = [], [], []
        until = min(stop, (join.second//300+1)*300)
        try:
            while join.second < until:
                stamp = time.time()
                tick = time.monotonic()
                elapsed(now, base, stamp, tick, stop)
                signal.alarm(60)
                if monitor.poll() is not None:
                    raise ValueError('SHM monitor exited')
                if tick - last_check > 50:
                    raise TimeoutError('health gap')
                if future is not None and future.done():
                    check = future.result()
                    checks.append(check)
                    if not check['passed']:
                        raise ValueError('source, service or fallback drift')
                    last_check = tick
                    future = None
                if future is None and tick >= next_check:
                    future = pool.submit(health, op, host, service)
                    next_check = tick + 30
                for fd in select.select(streams, [], [], .25)[0]:
                    n = streams.index(fd)
                    raw = os.read(fd, 8192)
                    ns = time.time_ns()
                    if not raw:
                        raise OSError('capture EOF')
                    chunks[n].extend(raw)
                    arrivals.append((LABELS[n], len(chunks[n]), ns))
                    if sum(map(len, chunks)) > 2**21 or len(arrivals) > 12000:
                        raise ValueError('segment bound')
                    join.feed(n, raw, ns)
                while join.second < until and join.second + 3 <= time.time():
                    join.finish(epochs)
        finally:
            persist(op.t, path, sequence, chunks, arrivals, epochs, checks)
        # persist() also runs on interruption. Only normal completion advances progress.
        op.t.files.replace(path / 'progress.json', op.t.acq.encoded(
            dict(segment=sequence, committed=int(time.time()))), 0o600)
        sequence += 1
        disk = os.statvfs(path)
        if disk.f_bavail * disk.f_frsize < 1024**3 or sequence > 662:
            raise ValueError('capture storage guard')
    if future is not None:
        check = future.result(timeout=15)
        op.t.put(path, 'last.json', check)
        if not check['passed']:
            raise ValueError('last health check failed')
    lease(op, time.time())
    return join.good


def capture(op, policy, host):
    start, stop = schedule(policy)
    service = op.t.get(op.HERE, 'binary-after.ready')['service']
    directory = op.t.stage(op.HERE, 'baseline')
    op.t.put(directory, 'started.json', dict(utc=time.time(), service=service, host=host))
    with socket.create_connection(('127.0.0.1',2947),3) as raw, \
            socket.create_connection(('127.0.0.1',2947),3) as timing:
        for stream, request in zip((raw, timing), WATCH):
            stream.sendall(b'?WATCH=' + json.dumps(request).encode() + b';\n')
        with subprocess.Popen(['/usr/local/bin/ntpshmmon','-t',str(RUNTIME)],
                              env=op.t.acq.ENV, stdout=subprocess.PIPE) as child:
            try:
                with ThreadPoolExecutor(max_workers=1) as pool:
                    counts = collect(op, directory, policy, host,
                                     [raw.fileno(), timing.fileno(), child.stdout.fileno()],
                                     child, service, pool)
            finally:
                child.terminate()
                try:
                    child.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait(timeout=2)
    if op.sample(host, 'close', False) != service:
        raise ValueError('service changed during observation')
    op.inputs(policy)
    op.t.put(directory, 'completed.json', dict(start=start, stop=stop, hourly=counts, utc=time.time()))
