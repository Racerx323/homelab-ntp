#!/usr/bin/python3
"""Local-only qualification using a pseudo-terminal and socket pairs."""
from contextlib import ExitStack, redirect_stderr, redirect_stdout
import io
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import select
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/receiver-trial.py'


def load():
    spec = importlib.util.spec_from_file_location('trial', SCRIPT)
    trial = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(trial)
    return trial


def nmea(body):
    check = 0
    for char in body:
        check ^= ord(char)
    return f'${body}*{check:02X}\r\n'.encode()


def traffic():
    sentences = [nmea('GN' + name + ',') for name in ('GLL', 'VTG', 'GSV', 'GSA', 'GGA')]
    return b''.join(sentences + [nmea(f'GNRMC,00000{i}.00,A,,,,,,,131226,,,A') for i in (1, 2)])


class Trial(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.root = Path(self.stack.enter_context(tempfile.TemporaryDirectory()))
        self.worker = load()
        self.host = {'boot': self.worker.rb.BOOT.read_text().strip(), 'device': {}}
        self.state = 'active'
        self.bind(self.worker)

    def bind(self, w):
        # Only relax fixture ancestry above the private test directory.
        def ancestors(path):
            self.assertTrue(path.is_relative_to(self.root))
            self.assertEqual(path.stat().st_mode & 0o077, 0)
        w.files.ancestors = ancestors
        w.files.OWNER = os.getuid()
        w.check_stage = lambda root: ancestors(root)
        w.acq.serial_identity = lambda: self.host['device']
        w.acq.idle = lambda: None
        w.rb.state = lambda: self.state

        def local(argv, timeout=20):
            if argv[0] == w.rb.SYSTEMCTL:
                self.assertEqual(argv[2], w.rb.SERVICE)
                if argv[1:] == ['show', w.rb.SERVICE, '-p', 'InvocationID', '--value']:
                    return 'service'
                self.state = {'stop': 'inactive', 'start': 'active'}[argv[1]]
                return ''
            self.assertEqual(argv[:3], w.rb.STTY)
            return subprocess.check_output(['stty', '-F', self.slave, *argv[3:]],
                                           timeout=timeout, text=True)
        w.acq.run = local

    def test_gpsd_window(self):
        w = self.worker
        def sockets():
            return [self.stack.enter_context(s) for s in socket.socketpair()]
        (raw, sender), (timing, clock), (shm, samples) = sockets(), sockets(), sockets()
        base = 1797120000
        stamp = [base * 10**9]
        source = {'class': 'WATCH', 'enable': True}
        sender.sendall(w.acq.encoded(dict(source, raw=2, json=False, device='/dev/serial0')))
        clock.sendall(w.acq.encoded(dict(source, json=True, pps=True)))
        original = select.select
        index = iter(range(64))

        def ready(inputs, *args):
            i = next(index)
            second = base + i
            stamp[0] = second * 10**9 + 90000000
            utc = datetime.fromtimestamp(second, timezone.utc)
            body = bytearray(92)
            # Reproduce the signed fractions and relative iTOW steps from segment 0007.
            nano = {19: -499852, 20: -500050, 21: -500248, 22: 499552}.get(i, 0)
            tow = (18+i)*1000 - int(i in (20, 21))
            struct.pack_into('<IH6BIiBB', body, 0, tow, 2026, 12, 13, 0,
                             utc.minute, utc.second, 7, 24, nano, 3, 1)
            packet = w.rates.frame(b'\x01\x07', body)
            sender.sendall((traffic() if i == 0 else b'') + packet)
            for kind, device, unit in [('TOFF', '/dev/serial0', 'NTP0'), ('PPS', '/dev/pps0', 'NTP2')]:
                real, frac = divmod(second*10**9 + (nano if kind == 'TOFF' else 0), 10**9)
                row = dict(device=device, shm=unit, clock_sec=second, clock_nsec=0,
                           real_sec=real, real_nsec=frac)
                row['class'] = kind
                clock.sendall(w.acq.encoded(row))
                samples.sendall(f'sample {unit} 0 {second} {real}.{frac:09d} 0 -20\n'.encode())
            return original(inputs, *args)

        with patch.object(w.select, 'select', ready), patch.object(w.time, 'time_ns', lambda: stamp[0]):
            w.gps_window(self.root, raw, timing, shm.fileno(), time.monotonic()+5, True)
        self.assertEqual(len(w.get(self.root, 'epochs.json')), 60)
        with self.assertRaises(TimeoutError):
            w.remaining(time.monotonic()-1)
        buf = bytearray(b'\xb5\x62\x01')
        self.assertEqual(list(w.packets(buf)), [])
        buf.extend(w.rates.frame(b'\x01\x07', bytes(92))[3:])
        self.assertEqual(len(next(w.packets(buf))), 100)

    def test_protected_records_and_bounds(self):
        w = self.worker
        w.put(self.root, 'one', {'n': 1})
        with self.assertRaises(FileExistsError):
            w.put(self.root, 'one', {'n': 2})
        self.assertEqual(w.get(self.root, 'one'), {'n': 1})
        self.assertEqual((self.root/'one').stat().st_mode & 0o777, 0o600)
        (self.root/'two').symlink_to(self.root/'one')
        with self.assertRaises(OSError):
            w.get(self.root, 'two')
        with self.assertRaises(ValueError):
            list(w.packets(bytearray(b'\xb5\x62\x01\x07\xff\xff')))
        with self.assertRaisesRegex(ValueError, 'drift'):
            w.cleanup(self.root, {'boot': 'changed'}, 'unused')
        with self.assertRaisesRegex(ValueError, 'protected'):
            load().check_stage(self.root)

    def test_interrupted_uart_and_service_recovery(self):
        self.exercise(interrupted=True)

    def test_before_first_rate_intent(self):
        w = self.worker
        for mode in ('active', 'stopped', 'uart'):
            with self.subTest(mode=mode):
                root = w.stage(self.root, mode)
                mixed = w.stage(root, 'mixed')
                w.put(mixed, 'stop.intent', self.host)
                w.put(root, 'sampler.json', dict(stage='reviewed'))
                self.state = 'active' if mode == 'active' else 'inactive'
                if mode == 'uart':
                    w.put(mixed, 'serial-before.json', self.host)
                with patch.object(w.acq, 'restore') as restore, patch.object(w.rates, 'recover') as rates:
                    w.cleanup(root, self.host, 'unused')
                    self.assertEqual(restore.call_count, int(mode == 'uart'))
                    rates.assert_not_called()
                self.assertEqual(self.state, 'active')
                w.HERE = root
                with patch.object(w.acq, 'run') as launch:
                    w.launch_verification()
                    self.assertEqual(launch.call_count, int(mode != 'active'))
                if mode != 'active':
                    window = w.get(root/'cleanup', 'restart.json')
                    self.assertEqual(window['deadline'], window['start'] + 1920)
                    self.assertEqual(window['service'], 'service')
                    self.assertEqual(w.get(root/'cleanup', 'service-started.json'), self.host)

    def test_full_reversal_from_fresh_process(self):
        self.exercise(interrupted=False)

    def test_operation_checks_and_independent_receipts(self):
        op = self.worker.acq.load(SCRIPT.with_name('receiver-operation.py'))
        peers = """-SHM(0) .NMEA. 0 l 5 64 377 0 -43 1
*SHM(2) .PPS. 0 l 7 64 377 0 0 0
 3 101 f414 yes yes ok candidate reachable 1
 4 102 f414 yes yes ok candidate reachable 1
 5 103 f314 yes yes ok outlier reachable 1
leap=00, stratum=1, refid=PPS"""
        self.assertTrue(op.ready(peers))
        for bad in ('377', '*SHM', 'candidate', 'ok', 'leap=00'):
            self.assertFalse(op.ready(peers.replace(bad, 'bad')))
        op.HERE, op.t = self.root, self.worker
        policy = dict(operation='fixture', client_ipv4='192.0.2.1')
        props = dict(InvocationID='fixture', MainPID=str(os.getpid()), KillMode='control-group',
                     Restart='no', WorkingDirectory=str(self.root), RuntimeMaxUSec='1h 15min',
                     TimeoutStopUSec='6min', ExecStopPost='{ argv[]=' +
                     op.t.recovery_properties(self.root)[-1].split('=', 1)[1] + ' ; }')
        op.armed(props, self.root, 'fixture')
        with self.assertRaises(ValueError):
            op.armed(props, self.root, 'fixture', True)
        op.armed(dict(props, RuntimeMaxUSec='2d 8h'), self.root, 'fixture', True)
        for field in ('ExecStopPost','InvocationID','RuntimeMaxUSec','KillMode'):
            with self.assertRaises(ValueError):
                op.armed(props | {field:'wrong'}, self.root, 'fixture')
        receipt = dict(operation='fixture', peer='peer', target=self.host['boot'],
                       clients={addr: dict(stratum=1, leap=0, refid='PPS', local_address='192.0.2.1')
                                for addr in op.ENDPOINTS})
        for phase in op.PHASES[1:]:
            def deliver(_):
                self.assertTrue((self.root / (phase + '.ready')).exists())
                op.t.put(self.root, phase + '.client', dict(receipt, phase=phase, utc=time.time()))
            with patch.object(op, 'inputs'), patch.object(op, 'sample', return_value='service'), \
                    patch.object(op.time, 'sleep', deliver):
                verified = None
                if phase == 'restored':
                    verified = dict(service='service', window=dict(deadline=time.monotonic()+90))
                self.assertTrue(op.checkpoint(phase, policy, self.host, 'peer', verified))
        for delta in (dict(utc=time.time()-46), dict(phase='mixed-before'),
                      dict(target='rebooted'), dict(clients={})):
            with self.assertRaises(ValueError):
                op.verify_receipt(dict(receipt, phase='admit', utc=time.time()) | delta,
                                  'admit', self.host['boot'], policy)

    def test_failed_readiness_keeps_independent_replies(self):
        client = self.worker.acq.load(SCRIPT.with_name('receiver-client.py'))
        policy = dict(operation='offline', monitor_ipv4='192.0.2.1', monitor_ipv6='2001:db8::1')
        endpoints = client.OP['ENDPOINTS']
        boot = self.host['boot']
        def native(index, policy, evidence, *, monitor):
            self.assertTrue(monitor)
            evidence['ready'] = not index
            if index:
                raise ValueError('reacquiring')
            return boot

        def reply(ip, administrative, evidence, source):
            self.assertEqual(source, policy['monitor_ipv6' if ':' in ip else 'monitor_ipv4'])
            self.assertFalse(administrative)
            if ip == endpoints[0]:
                raise TimeoutError()
            evidence.update(leap=0, stratum=1, received=time.time())
            return dict(leap=0, stratum=1, refid='PPS', local_address='192.0.2.1')

        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(client, 'observe', native), patch.object(client, 'CHECK', reply), \
                redirect_stdout(stdout), redirect_stderr(stderr):
            with self.assertRaisesRegex(ValueError, 'reacquiring'):
                client.observe_all('monitor', policy)
        self.assertEqual(stdout.getvalue(), '')
        observed = {row['label']:row for row in json.loads(stderr.getvalue())['observations']}
        self.assertFalse(observed['target']['ready'])
        self.assertEqual(observed[endpoints[0]]['error'], 'TimeoutError')
        for ip in endpoints[2:]:
            self.assertEqual(observed[ip]['stratum'], 1)
            self.assertLessEqual(observed[ip]['received'], observed[ip]['end'])
        with patch.object(client, 'observe', return_value=boot), \
                patch.object(client, 'CHECK', side_effect=lambda ip, **kw: dict(
                    leap=0, stratum=1, refid='PPS',
                    local_address='2001:db8::1' if ':' in ip else '192.0.2.1')), redirect_stderr(stderr):
            receipt = client.observe_all('monitor', policy)
            self.assertIsNone(client.observe_all('recovery-watch', policy))
        self.assertEqual(set(receipt['clients']), set(endpoints))
        self.assertNotIn('observations', receipt)

    def test_monitor_boundary(self):
        access = self.worker.acq.load(SCRIPT.with_name('receiver-monitor-access.py'))
        client = self.worker.acq.load(SCRIPT.with_name('receiver-client.py'))
        for index in (0, 1):
            self.assertEqual(client.restricted(index)[-1], 'status')
            self.assertNotIn('ama@', ' '.join(client.restricted(index)))
        with self.assertRaises(ValueError):
            client.restricted(0, submit=True)
        target = 'j2-svntp1'
        binding = ('receiver-trial-51-baseline-20261225-v1', 'f' * 64)
        with patch.object(access.socket, 'gethostname', return_value=target), \
                patch.object(access.os, 'geteuid', return_value=999), \
                patch.dict(os.environ, SSH_ORIGINAL_COMMAND='monitor'), \
                patch.object(access.subprocess, 'run') as execute:
            for args in [('status', target), ('monitor', 'j2-svntp', *binding),
                         ('monitor', target, '../stage', binding[1])]:
                with self.assertRaises(ValueError):
                    access.dispatch(*args)
            execute.assert_not_called()
            access.dispatch('monitor', target, *binding)
            self.assertEqual(execute.call_args.args[0][-2:], ['monitor', binding[1]])

        op = self.worker.acq.load(SCRIPT.with_name('receiver-operation.py'))
        op.HERE, op.t = self.root, self.worker
        now = time.time()
        policy = dict(operation='offline', monitor_ipv4='192.0.2.1', monitor_ipv6='2001:db8::1',
                      stop_utc=now+90)
        row = dict(operation='offline', phase='monitor', peer='other', target=self.host['boot'],
                   utc=now-2, clients={ip: dict(leap=0, stratum=1, refid='PPS',
                   local_address='2001:db8:0::1' if ':' in ip else '192.0.2.1') for ip in op.ENDPOINTS})
        op.t.put(self.root, 'launch.json', dict(peer='other'))
        op.t.put(self.root, 'binary-after.ok', dict(utc=now-30))
        op.t.put(op.t.stage(self.root, 'baseline'), 'started.json', dict(utc=now-20))
        def send(data):
            op.receive_monitor(policy, self.host, dict(peer='other'), io.BytesIO(data))
        send(json.dumps(row).encode())
        with self.assertRaises(ValueError):
            send(json.dumps(dict(row, utc=now-3)).encode())
        with self.assertRaises(ValueError):
            send(b'x' * 4097)
        with patch.object(op.time, 'time', return_value=now+419):
            policy['stop_utc'] = now+1000
            with self.assertRaises(ValueError):
                send(json.dumps(dict(row, utc=now+418)).encode())
        policy['monitor_ipv6'] = '2001:db8::2'
        with self.assertRaisesRegex(ValueError, 'monitor source'):
            send(json.dumps(dict(row, utc=now-1)).encode())
        self.assertEqual(op.t.get(self.root, 'monitor.json'), row)

    def test_independent_recovery(self):
        op = self.worker.acq.load(SCRIPT.with_name('receiver-operation.py'))
        op.t = self.worker
        self.stack.enter_context(patch.dict(os.environ, INVOCATION_ID='a'*32))
        for mode in ('healthy', 'expired', 'drift', 'missing'):
            with self.subTest(mode=mode):
                op.HERE = self.root / mode
                op.HERE.mkdir(mode=0o700)
                directory = op.t.stage(op.HERE, 'cleanup')
                for key in ('receiver-restored.json', 'service-started.json'):
                    if mode != 'missing':
                        op.t.put(directory, key, self.host)
                window = dict(start=10, deadline=1930, service='service')
                op.t.put(directory, 'restart.json', window)
                with patch.object(op, 'inputs'), patch.object(op.time, 'monotonic', return_value=20) as clock, \
                        patch.object(op, 'sample') as sample:
                    def result(*args):
                        if mode == 'expired':
                            clock.return_value = 1930
                        if mode == 'drift':
                            raise ValueError('invocation drift')
                        return 'service'
                    sample.side_effect = result
                    if mode == 'healthy':
                        op.verify_recovery({}, self.host)
                        sample.assert_called_once_with(self.host, 'local-recovery', True, window)
                        proof = op.t.get(directory, 'local-health.json')
                        with self.assertRaises(FileNotFoundError):
                            op.require_exit(directory, self.host, window, proof)
                        op.t.put(op.HERE, 'host.json', self.host)
                        with patch.dict(os.environ, SERVICE_RESULT='success', EXIT_CODE='exited', EXIT_STATUS='0'):
                            op.t.retain_exit(op.HERE)
                        op.require_exit(directory, self.host, window, proof)
                        with self.assertRaises(ValueError):
                            op.require_exit(directory, self.host, window, proof | dict(verifier='b'*32))
                    else:
                        with self.assertRaises((TimeoutError, ValueError, FileNotFoundError)):
                            op.verify_recovery({}, self.host)
                        self.assertFalse((directory/'local-health.json').exists())
                        self.assertTrue((directory/'verification-failed.json').exists())
                    self.assertFalse((op.HERE/'restored.ok').exists())

    def test_supervision_binding(self):
        op = self.worker.acq.load(SCRIPT.with_name('receiver-operation.py'))
        ids = dict(worker_boot='target', worker='a'*32, monitor='b'*32,
                   monitor_boot='12345678-1234-1234-1234-123456789abc')
        row = dict(operation='pilot', incident='one', stage='reviewed', identities=ids,
                   phase='preparing', tick=10, observed=15)
        args = ('pilot', 'target', ids['worker'], 'reviewed', 20)
        op.check_binding(row, *args)
        for delta in (dict(tick=-20), dict(observed=21), dict(stage='other'),
                      dict(identities=ids | dict(worker='c'*32)),
                      dict(identities=ids | dict(monitor=''))):
            with self.assertRaises(ValueError):
                op.check_binding(row | delta, *args)

    def test_decision_receiver(self):
        op = self.worker.acq.load(SCRIPT.with_name('receiver-operation.py'))
        op.HERE, op.t = self.root, self.worker
        ids = dict(worker_boot=self.host['boot'], worker='a'*32, monitor='b'*32,
                   monitor_boot='12345678-1234-1234-1234-123456789abc')
        row = dict(operation='pilot', incident='one', stage='reviewed', identities=ids,
                   phase='preparing', tick=10, observed=15, receipt_utc=5, expires=40)
        op.t.put(self.root, 'worker-ready.json', dict(operation='pilot', boot=ids['worker_boot'],
                                                     invocation=ids['worker'], stage='reviewed'))
        op.t.put(self.root, 'monitor-admission.json', dict(incident='one', monitor=ids['monitor'],
                                                          monitor_boot=ids['monitor_boot']))
        policy = dict(operation='pilot', stop_utc=500, client_ipv4='192.0.2.1')
        initial = dict(operation='pilot', phase='admit', utc=5, target=self.host['boot'],
                       clients={addr: dict(stratum=1, leap=0, refid='PPS', local_address='192.0.2.1')
                                for addr in op.ENDPOINTS})
        def send(data):
            payload = json.dumps(data, sort_keys=True, separators=(',', ':')).encode()
            return op.receive_decision(policy, self.host, 'reviewed', initial, io.BytesIO(payload))
        props = f"InvocationID={ids['worker']}\nActiveState=active\nWorkingDirectory={self.root}"
        with patch.object(op.health, 'command', return_value=props), patch.object(op.time, 'time', return_value=20):
            with patch.dict(os.environ, SSH_ORIGINAL_COMMAND='other'), self.assertRaises(ValueError):
                send(row)
            with patch.dict(os.environ, SSH_ORIGINAL_COMMAND='publish-supervision'):
                for delta in (dict(incident='other'), dict(expires=20), dict(expires=41),
                              dict(identities=ids | dict(monitor='c'*32)), dict(receipt_utc=6)):
                    with self.assertRaises(ValueError):
                        send(row | delta)
                self.assertEqual(send(row)['incident'], 'one')
                self.assertEqual(op.t.get(self.root, 'supervision.json'), row)
                with self.assertRaises(FileExistsError):
                    send(row)

    def test_baseline_limits(self):
        b = self.worker.acq.load(SCRIPT.with_name('receiver-baseline.py'))
        start = 1797206400
        policy = dict(operation='receiver-trial-51-baseline-20261214-v1',
                      start_utc=start, stop_utc=start+172800)
        free = 4*1024**3
        b.admission(policy, start-21600, free)
        for seconds, space in ((21601, free), (17100, free), (18000, free-1)):
            with self.assertRaises(ValueError):
                b.admission(policy, start-seconds, space)
        for field in (dict(operation='short'), dict(stop_utc=start+86400)):
            with self.assertRaises(ValueError):
                b.schedule(policy | field)
        with self.assertRaises(ValueError):
            b.Join(self.worker, start-14399, start)
        with self.assertRaises(TimeoutError):
            b.elapsed(start, 0, start+31, 30, start+172800)
        op = self.worker.acq.load(SCRIPT.with_name('receiver-operation.py'))
        op.HERE, op.t = self.root, self.worker
        self.worker.put(self.root, 'binary-after.ok', dict(utc=start))
        self.assertEqual(b.lease(op, start+420), start)
        with self.assertRaises(TimeoutError):
            b.lease(op, start+421)
        join = b.Join(self.worker, start-14400, start)
        with self.assertRaises(ValueError):
            join.finish([])

    def test_exact_utc_days(self):
        b = self.worker.acq.load(SCRIPT.with_name('receiver-baseline.py'))
        start = 1797206400
        join = b.Join(self.worker, start-14400, start)
        # Test only accounting with one missing epoch on each side of midnight.
        def joined(sec, rows, previous):
            if sec in (start+86399, start+86400):
                raise ValueError('incomplete epoch')
            return dict(itow=sec)
        with patch.object(self.worker.rates, 'join_epoch', joined):
            while join.second < start+172800:
                rows = []
                join.finish(rows)
                offset = rows[0]['second'] - start
                phase = 'convergence' if offset < 0 else ('day1' if offset < 86400 else 'day2')
                self.assertEqual(rows[0]['phase'], phase)
        self.assertEqual(join.good, [3600]*23 + [3599]*2 + [3600]*23)
        with self.assertRaises(ValueError):
            join.finish([])

    def exercise(self, interrupted):
        w = self.worker
        master, slave = os.openpty()
        self.stack.callback(os.close, master)
        self.stack.callback(os.close, slave)
        self.slave = os.ttyname(slave)
        info = os.fstat(slave)
        self.host['device'] = dict(target=self.slave, rdev=info.st_rdev, ino=info.st_ino)
        initial = w.acq.run(w.rb.STTY + ['-g'])
        bodies = {
            'MON-VER': b'ROM CORE 3.01 (107888)'.ljust(30, b'\0') + b'00080000\0\0'
                       + b'FWVER=SPG 3.01'.ljust(30, b'\0') + b'PROTVER=18.00'.ljust(30, b'\0'),
            'CFG-PRT': b'\1' + bytes(7) + (115200).to_bytes(4, 'little') + bytes(8),
            'CFG-RATE': bytes(6), 'CFG-TP5': bytes(32), 'CFG-GNSS': bytes(4), 'CFG-NMEA': bytes(20)}
        blocks = {k: w.rates.frame(w.rb.POLLS[k][2:4], v) for k,v in bodies.items()}
        digest = hashlib.sha256(b''.join(blocks.values())).hexdigest()
        vectors = w.rates.profile(0)
        sent, errors = [], []
        done = threading.Event()

        def receiver():
            buf = bytearray()
            try:
                while not done.is_set():
                    if not select.select([master], [], [], .02)[0]:
                        continue
                    buf.extend(os.read(master, 4096))
                    for packet in w.packets(buf):
                        if packet in w.rb.POLLS.values():
                            name = next(k for k,v in w.rb.POLLS.items() if v == packet)
                            reply = blocks[name] if name in blocks else w.rates.frame(
                                w.rates.CFG_MSG, vectors[name])
                            os.write(master, reply)
                            if (name == 'VTG' and (self.root / 'cleanup').exists()
                                    and vectors['GGA'][3] == 1):
                                time.sleep(.1)
                                os.write(master, traffic())
                        else:
                            name = next(k for k,v in vectors.items() if v[:2] == packet[6:8])
                            sent.append(name)
                            body = vectors[name]
                            vectors[name] = body[:3] + packet[8:9] + body[4:]
                            os.write(master, bytes.fromhex('b5620501020006010f38'))
            except Exception as exc:
                errors.append(exc)

        thread = threading.Thread(target=receiver)
        thread.start()
        try:
            def observe(directory, mixed):
                self.assertEqual(self.state, 'active')
                self.assertEqual(vectors, w.rates.profile(1 if mixed else 7))
                if interrupted:
                    raise TimeoutError('observation interrupted')
            with patch.dict(os.environ, INVOCATION_ID='fixture'), patch.object(w, 'observe', observe):
                if interrupted:
                    with self.assertRaisesRegex(TimeoutError, 'interrupted'):
                        w.activate(self.root, self.host, digest, lambda _: True)
                else:
                    w.activate(self.root, self.host, digest, lambda _: True)
            self.assertEqual(vectors, w.rates.profile(1 if interrupted else 7))
            subprocess.run([sys.executable, '-IB', __file__, 'fixture-cleanup', str(self.root)],
                           check=True, timeout=20)
            fresh = load()
            self.bind(fresh)
            self.assertEqual(vectors, w.rates.profile(0))
            changes = list(w.rates.MESSAGES[:1] if interrupted else w.rates.MESSAGES)
            self.assertEqual(sent, changes + changes[::-1])
            self.assertEqual(w.get(self.root/'cleanup', 'service-started.json'), self.host)
            self.assertEqual(initial, w.acq.run(w.rb.STTY + ['-g']))
            fresh.HERE = self.root
            fresh.put(self.root, 'sampler.json', dict(stage='reviewed'))
            with patch.object(fresh.acq, 'run') as launch:
                fresh.launch_verification()
                launch.assert_called_once()
                self.assertEqual(launch.call_args.args[0][-2:], ['verify-recovery', 'reviewed'])
            with self.assertRaises(FileExistsError):
                fresh.cleanup(self.root, self.host, digest)
        finally:
            done.set()
            thread.join(2)
            self.assertFalse(thread.is_alive())
            self.assertFalse(errors, errors)


if __name__ == '__main__' and sys.argv[1:2] == ['fixture-cleanup']:
    case = Trial()
    case.root = Path(sys.argv[2])
    case.state = 'active'
    worker = load()
    case.bind(worker)
    record = worker.get(case.root, 'admission.json')
    case.host = record['host']
    case.slave = case.host['device']['target']
    if not case.slave.startswith('/dev/pts/') or not case.slave[9:].isdigit():
        raise ValueError('fixture requires a pseudo-terminal')
    with patch.dict(os.environ, INVOCATION_ID='fixture'):
        worker.recover_unit(case.root)
elif __name__ == '__main__':
    unittest.main()
