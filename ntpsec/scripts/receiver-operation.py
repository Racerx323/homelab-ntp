#!/usr/bin/python3
"""One supervised volatile trial. Only a sealed .51 stage can launch or advance it."""
import fcntl
import ipaddress
import importlib.util
import json
import os
from pathlib import Path
import re
import stat
import sys
import time

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('trial', HERE / 'receiver-trial.py')
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
health = t.acq.load(HERE / 'clockmaker-service.py')
UNIT = 'ntp-receiver-trial.service'
INPUTS = ('/etc/ntp.conf', '/etc/ntpsec-timeservice.json',
          '/usr/local/libexec/timeservice.py', '/var/lib/ntp-fleet/accepted.json')
ENDPOINTS = ('10.1.0.50', 'fd36:5aa8:6971:1::50', '10.1.0.51', 'fd36:5aa8:6971:1::51')
PHASES = ('admit', 'mixed-before', 'mixed-after', 'binary-before', 'binary-after', 'restored')


def emit(label, **values):
    print(json.dumps(dict(utc=time.time(), event=label, **values)), flush=True)


def ready(output):
    lines = output.splitlines()
    local = [line.split() for line in lines if re.match(r'^.SHM\([02]\)', line)]
    nts = [line.split() for line in lines if re.match(r'^\s*\d+\s+\d+\s+[0-9a-fA-F]{4}\s+', line)
           and line.split()[5:6] == ['ok']]
    return (len(local) == 2 and {p[0].lstrip('+-x#o') for p in local} == {'SHM(0)', '*SHM(2)'}
            and all(len(p) == 10 and p[6] == '377' for p in local)
            and {p[1] for p in local} == {'.NMEA.', '.PPS.'}
            and len(nts) == 3 and all(p[3:5] == ['yes', 'yes'] for p in nts)
            and any(p[6:7] == ['candidate'] for p in nts)
            and re.search(r'\bleap=0+, stratum=1, refid=PPS\b', output) is not None)


def inputs(policy, backup=False):
    if (HERE.parent / 'active').exists():
        raise ValueError('competing fleet operation')
    info = {}
    for path in (*INPUTS, '/etc/systemd/system/timeservice.service'):
        source = Path(path)
        raw = t.files.read(source)
        s = source.stat()
        info[path] = [t.acq.sha(raw), s.st_uid, s.st_gid, stat.S_IMODE(s.st_mode)]
        if backup:
            t.put(HERE, source.name + '.backup', raw)
            if t.files.read(HERE / (source.name + '.backup')) != raw:
                raise ValueError('backup verification failed')
    emit('installed', observed=info, expected=policy['files'])
    if {k: info[k][0] for k in INPUTS} != policy['files']:
        raise ValueError('configuration or release drift')
    if backup:
        t.put(HERE, 'metadata.json', info)
    elif info != t.get(HERE, 'metadata.json'):
        raise ValueError('service unit or file metadata drift')
    release = json.loads(t.files.read(Path(INPUTS[-1])))
    if release['hostname'] != 'j2-svntp1' or any(
            release['sources'][key]['version'] != version for key, version in
            [('gpsd', '3.28'), ('ntpsec', '1.2.6')]):
        raise ValueError('unexpected installed release')
    for name in ('sbin/gpsd', 'sbin/ntpd', 'bin/ntpq', 'bin/ntpshmmon'):
        path = 'usr/local/' + name
        expected = release['files'][path]['sha256']
        actual = t.acq.sha(t.files.read(Path('/' + path), unique=False))
        emit('binary', path=path, expected=expected, observed=actual)
        if actual != expected:
            raise ValueError('installed executable drift')


def sample(host, phase, wait, restart=None):
    limit = time.monotonic() + (1920 if wait else 45)
    if restart:
        limit = min(limit, restart['deadline'])
    invocation = None
    while True:
        if t.identity() != host:
            raise ValueError('boot or device changed')
        service = health.unit(t.rb.SERVICE)
        emit('service', phase=phase, observed=service)
        if (service['ActiveState'] != 'active' or service.get('NRestarts') != '0'
                or service.get('DropInPaths') or not service.get('InvocationID')
                or service.get('FragmentPath') != '/etc/systemd/system/timeservice.service'
                or invocation not in (None, service['InvocationID'])):
            raise ValueError('unexpected time service state')
        invocation = service['InvocationID']
        started = int(service['ExecMainStartTimestampMonotonic'])
        if restart and (invocation != restart['service']
                        or not restart['start'] <= started / 1e6 <= time.monotonic()):
            raise ValueError('service predates recovery or clock drift')
        if wait:
            limit = min(limit, started / 1e6 + 1920)
        try:
            gate = json.loads(Path('/run/ntpsec-startup/gate.json').read_bytes())
        except FileNotFoundError:
            gate = {}
        if gate.get('boot_id') == host['boot'] and gate.get('state') == 'passed' and str(
                gate.get('supervisor_pid')) == service['MainPID']:
            sources = gate['pairing']['sources']
            for kind, unit, device in [('TOFF','NTP0','/dev/serial0'), ('PPS','NTP2','/dev/pps0')]:
                row = sources[kind]
                if row['unit'] != unit or row['device'] != device or row['matching_samples'] < 5:
                    raise ValueError('SHM pairing drift')
            if gate['pairing']['observed'] is not True:
                raise ValueError('pairing not observed')
            peers = health.command(['/usr/local/bin/ntpq', '-pn', '-c', 'associations',
                                    '-c', 'rv 0 leap,stratum,refid,offset,sys_jitter'])
            emit('ntpq', phase=phase, observed=peers)
            if ready(peers):
                children = health.command(['/usr/bin/ps', '-ww', '--ppid', service['MainPID'],
                                           '-o', 'pid=,args=']).splitlines()
                by_command = {tuple(line.split()[1:]): int(line.split()[0]) for line in children}
                config = t.get(HERE, 'ntpsec-timeservice.json.backup')
                pid = by_command[tuple(config['ntpd'])]
                if len(children) != 2 or by_command[tuple(config['gpsd'])] != gate['gpsd_pid']:
                    raise ValueError('daemon or startup gate mismatch')
                health.journal_errors(host['boot'], started, ntpd_pid=pid, startup_us=started)
                t.remaining(limit)
                return invocation
        if not wait:
            raise ValueError('PPS, NTS or pairing unavailable')
        time.sleep(min(20, t.remaining(limit)))


def monitor_source(policy, family):
    source = policy[f'monitor_ipv{family}']
    if not isinstance(source, str):
        raise ValueError('invalid monitor source')
    expected = ipaddress.ip_address(source)
    if (expected.version != family or expected.is_unspecified or expected.is_loopback
            or expected.is_multicast or str(expected) in ENDPOINTS):
        raise ValueError('invalid independent monitor source')
    return expected


def verify_receipt(receipt, phase, boot, policy):
    if (receipt['phase'] != phase or receipt['operation'] != policy['operation']
            or receipt['target'] != boot or not 0 <= time.time() - receipt['utc'] <= 45
            or set(receipt['clients']) != set(ENDPOINTS)):
        raise ValueError('stale or mismatched workstation receipt')
    for addr, result in receipt['clients'].items():
        if (result['stratum'], result['leap'], result['refid']) != (1, 0, 'PPS'):
            raise ValueError('independent client failure')
        if phase == 'monitor':
            family = ipaddress.ip_address(addr).version
            expected = monitor_source(policy, family)
            if ipaddress.ip_address(result['local_address']) != expected:
                raise ValueError('unexpected monitor source')
        elif ':' not in addr and result['local_address'] != policy['client_ipv4']:
            raise ValueError('unexpected independent client')


def receive_monitor(policy, host, initial, stream):
    data = stream.read(4097)
    if not 0 < len(data) <= 4096:
        raise ValueError('invalid monitor receipt size')
    row = json.loads(data)
    if (set(row) != {'phase', 'operation', 'utc', 'peer', 'target', 'clients'}
            or type(row['utc']) not in (int, float)):
        raise ValueError('unexpected monitor fields')
    with (HERE / 'launch.json').open('rb') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        verify_receipt(row, 'monitor', host['boot'], policy)
        started = t.get(HERE / 'baseline', 'started.json')
        previous = 'monitor.json' if (HERE / 'monitor.json').exists() else 'binary-after.ok'
        last = t.get(HERE, previous)['utc']
        if (row['peer'] != initial['peer'] or row['utc'] < started['utc']
                or time.time() >= policy['stop_utc'] or (HERE / 'cleanup').exists()
                or row['utc'] <= last or not 0 <= time.time() - last <= 420):
            raise ValueError('monitor outside admitted operation')
        t.put(HERE / 'baseline', f"client-{int(row['utc'])}.json", row)
        t.files.replace(HERE / 'monitor.json', t.acq.encoded(row), 0o600)


def recovery_window(host):
    directory = HERE / 'cleanup'
    for key in ('receiver-restored.json', 'service-started.json'):
        if t.get(directory, key) != host:
            raise ValueError('restoration receipt mismatch')
    window = t.get(directory, 'restart.json')
    if not (0 < window['start'] <= time.monotonic()
            and window['deadline'] == window['start'] + 1920):
        raise ValueError('invalid recovery window')
    t.remaining(window['deadline'])
    return window


def verify_recovery(policy, host):
    directory = HERE / 'cleanup'
    verifier = os.environ['INVOCATION_ID']
    if not re.fullmatch('[0-9a-f]{32}', verifier):
        raise ValueError('missing verifier invocation')
    t.put(directory, 'verification.intent', dict(host=host, verifier=verifier))
    try:
        window = recovery_window(host)
        inputs(policy)
        service = sample(host, 'local-recovery', True, window)
        if service != window['service']:
            raise ValueError('recovery invocation mismatch')
        t.remaining(window['deadline'])
        t.put(directory, 'local-health.json', dict(host=host, service=service,
                                                 window=window, verifier=verifier, checked=time.monotonic()))
    except Exception as error:
        t.put(directory, 'verification-failed.json',
              dict(reason=type(error).__name__, observed=time.monotonic()))
        raise


def checkpoint(phase, policy, host, peer, verified=None):
    if phase == 'restored' and not verified:
        raise ValueError('local verification required')
    inputs(policy)
    invocation = sample(host, phase, phase.endswith('-before'))
    if verified and invocation != verified['service']:
        raise ValueError('service changed after local recovery')
    if phase.endswith('-after') and invocation != t.get(HERE, phase[:-5] + 'before.ready')['service']:
        raise ValueError('service changed during observation')
    t.put(HERE, phase + '.ready', dict(service=invocation, utc=time.time()))
    end = time.monotonic() + 90
    if verified:
        end = min(end, verified['window']['deadline'])
        t.remaining(end)
    while not (HERE / (phase + '.client')).exists():
        time.sleep(min(1, t.remaining(end)))
    receipt = t.get(HERE, phase + '.client')
    verify_receipt(receipt, phase, host['boot'], policy)
    if receipt['utc'] < t.get(HERE, phase + '.ready')['utc'] or receipt['peer'] != peer:
        raise ValueError('production peer rebooted')
    if sample(host, phase, False) != invocation:
        raise ValueError('service changed during checkpoint')
    if verified:
        t.remaining(verified['window']['deadline'])
    t.put(HERE, phase + '.ok', receipt)
    return True


def armed(properties, root, invocation, baseline=False):
    limits = ('2d 8h', '56h', '201600s') if baseline else ('1h 15min', '75min', '4500s')
    expected = f'/usr/bin/python3 -I -B {root}/receiver-trial.py recover'
    if (not invocation or properties.get('InvocationID') != invocation
            or properties.get('MainPID') != str(os.getpid())
            or properties.get('KillMode') != 'control-group' or properties.get('Restart') != 'no'
            or properties.get('WorkingDirectory') != str(root)
            or properties.get('RuntimeMaxUSec') not in limits
            or properties.get('TimeoutStopUSec') not in ('6min', '360s')
            or properties.get('ExecStopPost', '').count('argv[]=') != 1
            or 'argv[]=' + expected + ' ;' not in properties.get('ExecStopPost','')):
        raise ValueError('transient recovery contract mismatch')


def verify_stage(digest):
    t.check_stage(HERE)
    stage = t.files.read(HERE / 'stage.sha256')
    if t.acq.sha(stage) != digest:
        raise ValueError('wrong stage manifest')
    names = {'stage.sha256'}
    for line in stage.decode().splitlines():
        expected, name = line.split('  ')
        if Path(name).name != name or name in names or t.acq.sha(t.files.read(HERE / name)) != expected:
            raise ValueError('stage input mismatch: ' + name)
        names.add(name)
    policy = t.get(HERE, 'operation.json')
    if policy['operation'] != HERE.name:
        raise ValueError('wrong operation')
    return policy, names


def check_binding(row, operation, boot, invocation, digest, now):
    ids = row['identities']
    if (row['operation'] != operation or row['stage'] != digest
            or not row['incident'] or row['phase'] != 'preparing'
            or ids['worker_boot'] != boot or ids['worker'] != invocation
            or not all(isinstance(ids[key], str) and re.fullmatch('[0-9a-f]{32}', ids[key])
                       for key in ('worker', 'monitor'))
            or not re.fullmatch('[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}', ids['monitor_boot'])
            or any(type(row[key]) is not int or not 0 <= now - row[key] <= 30
                   for key in ('tick', 'observed'))
            or row['tick'] > row['observed']):
        raise ValueError('missing or mismatched independent supervision')


def validate_decision(row, policy, ready, initial, now):
    # The monitor invocation exists only after the reviewed bundle is sealed.
    expected = t.get(HERE, 'monitor-admission.json')
    if (set(row) != {'operation', 'phase', 'identities', 'incident', 'stage',
                     'tick', 'observed', 'receipt_utc', 'expires'}
            or set(row['identities']) != {'worker', 'worker_boot', 'monitor', 'monitor_boot'}
            or row['incident'] != expected['incident']
            or row['identities']['monitor'] != expected['monitor']
            or row['identities']['monitor_boot'] != expected['monitor_boot']
            or row['receipt_utc'] != initial['utc']
            or type(row['expires']) not in (int, float)
            or not initial['utc'] <= row['observed'] <= now < row['expires']
            or row['expires'] > min(initial['utc'] + 45, row['tick'] + 30, policy['stop_utc'])):
        raise ValueError('unapproved decision or expired transfer')
    check_binding(row, policy['operation'], ready['boot'], ready['invocation'], ready['stage'], now)


def receive_decision(policy, host, digest, initial, stream):
    # Only the operation-specific forced SSH command may call this entry.
    if os.environ.get('SSH_ORIGINAL_COMMAND') != 'publish-supervision':
        raise ValueError('wrong publication entry')
    data = stream.read(4097)
    if not data or len(data) > 4096:
        raise ValueError('invalid publication size')
    row = json.loads(data)
    if data != json.dumps(row, sort_keys=True, separators=(',', ':'), allow_nan=False).encode():
        raise ValueError('noncanonical decision')
    ready = t.get(HERE, 'worker-ready.json')
    if (ready['operation'] != policy['operation'] or ready['stage'] != digest
            or ready['boot'] != host['boot'] or (HERE / 'cleanup').exists()
            or (HERE / 'admission.json').exists()):
        raise ValueError('wrong or consumed worker')
    status = health.command([t.rb.SYSTEMCTL, 'show', 'ntp-receiver-baseline.service',
                             '-p', 'InvocationID,ActiveState,WorkingDirectory'], timeout=3)
    props = dict(line.split('=', 1) for line in status.splitlines())
    if props != dict(InvocationID=ready['invocation'], ActiveState='active', WorkingDirectory=str(HERE)):
        raise ValueError('worker no longer waiting')
    verify_receipt(initial, 'admit', host['boot'], policy)
    validate_decision(row, policy, ready, initial, time.time())
    t.put(HERE, 'supervision.json', row)
    if t.get(HERE, 'supervision.json') != row:
        raise ValueError('decision readback mismatch')
    return dict(operation=policy['operation'], incident=row['incident'], decision=t.acq.sha(data))


def require_exit(directory, host, window, proof):
    intent = t.get(directory, 'verification.intent')
    result = t.get(directory, 'verifier-exit.json')
    if (not re.fullmatch('[0-9a-f]{32}', proof['verifier'])
            or intent != dict(host=host, verifier=proof['verifier'])
            or result['host'] != host or result['window'] != window
            or result['verifier'] != proof['verifier']
            or (result['result'], result['code'], result['status']) != ('success', 'exited', '0')
            or not window['start'] <= proof['checked'] <= result['ended'] <= time.monotonic()
            or result['ended'] >= window['deadline']):
        raise ValueError('verifier exit not established')


def await_binding(policy, host, digest, initial):
    invocation = os.environ['INVOCATION_ID']
    t.put(HERE, 'worker-ready.json', dict(operation=policy['operation'], stage=digest,
                                         boot=host['boot'], invocation=invocation,
                                         ready_mono=time.monotonic()))
    # A separately trusted admission owner deposits this protected decision.
    limit = time.monotonic() + 45
    while not (HERE / 'supervision.json').exists():
        verify_receipt(initial, 'admit', host['boot'], policy)
        time.sleep(min(0.25, t.remaining(limit)))
    t.remaining(limit)
    validate_decision(t.get(HERE, 'supervision.json'), policy,
                      dict(boot=host['boot'], invocation=invocation, stage=digest), initial, time.time())
    verify_receipt(initial, 'admit', host['boot'], policy)


def main(mode, digest):
    policy, names = verify_stage(digest)
    baseline = None
    if 'baseline' in HERE.name or {'start_utc', 'stop_utc'} & policy.keys():
        baseline = t.acq.load(HERE / 'receiver-baseline.py')
        baseline.schedule(policy)
        if mode in ('launch', 'worker'):
            for family in (4, 6):
                monitor_source(policy, family)
        if 'receiver-baseline.py' not in names:
            raise ValueError('unbound baseline')
        if mode in ('launch', 'worker'):
            disk = os.statvfs(HERE)
            baseline.admission(policy, time.time(), disk.f_bavail * disk.f_frsize)
    unit_name = baseline.UNIT if baseline else UNIT
    host = t.identity()
    if mode == 'launch':
        receipt = json.load(sys.stdin)
        verify_receipt(receipt, 'admit', host['boot'], policy)
        if {p.name for p in HERE.iterdir()} != names:
            raise ValueError('consumed stage')
        if os.statvfs(HERE).f_bavail * os.statvfs(HERE).f_frsize < 128 * 1024 * 1024:
            raise ValueError('insufficient space for bounded private evidence')
        for unit in (UNIT, 'ntp-receiver-verification.service', 'ntp-receiver-baseline.service', 'ntp-receiver-readback.service'):
            observed = health.command([t.rb.SYSTEMCTL, 'show', unit, '-p', 'LoadState', '--value'],
                                      allowed=(0, 4)).strip()
            if observed != 'not-found':
                raise ValueError(f'{unit} still loaded: {observed}')
        t.put(HERE, 'launch.json', receipt)
        t.put(HERE, 'host.json', host)
        inputs(policy, backup=True)
        sample(host, 'admit', False)
        verify_receipt(receipt, 'admit', host['boot'], policy)
        t.put(HERE, 'worker.log', b'')
        argv = ['/usr/bin/systemd-run', '--quiet', '--unit=' + unit_name,
                *['--property=' + p for p in t.recovery_properties(HERE, baseline.RUNTIME if baseline else 4500)],
                '/usr/bin/python3', '-I', '-B', str(Path(__file__).resolve()), 'worker', digest]
        health.command(argv, HERE)
        return
    initial = t.get(HERE, 'launch.json')
    if initial['target'] != host['boot'] or t.get(HERE, 'host.json') != host:
        raise ValueError('reboot after admission')
    if mode == 'receive-supervision' and baseline:
        print(json.dumps(receive_decision(policy, host, digest, initial, sys.stdin.buffer)))
        return
    if mode == 'worker':
        fields = 'InvocationID,MainPID,KillMode,Restart,WorkingDirectory,RuntimeMaxUSec,TimeoutStopUSec,ExecStopPost'
        text = health.command([t.rb.SYSTEMCTL, 'show', unit_name, '--property=' + fields], HERE)
        armed(dict(line.split('=',1) for line in text.splitlines()), HERE, os.getenv('INVOCATION_ID'), bool(baseline))
        inputs(policy)
        sample(host, 'worker', False)
        verify_receipt(initial, 'admit', host['boot'], policy)
        stages = iter(PHASES[1:5])

        def check(phase):
            label = next(stages)
            if not label.startswith(phase + '-'):
                raise ValueError('wrong checkpoint')
            return checkpoint(label, policy, host, initial['peer'])

        if baseline:
            await_binding(policy, host, digest, initial)
            baseline.arm_activation(policy['start_utc'])
        t.put(HERE, 'sampler.json', dict(stage=digest))
        t.activate(HERE, host, policy['blocks'], check)
        if baseline:
            baseline.capture(sys.modules[__name__], policy, host)
    elif mode == 'monitor' and baseline:
        receive_monitor(policy, host, initial, sys.stdin.buffer)
    elif mode == 'client':
        row = json.load(sys.stdin)
        label = row['phase']
        if label not in PHASES[1:] or not (HERE / (label + '.ready')).exists():
            raise ValueError('checkpoint not ready')
        verify_receipt(row, label, host['boot'], policy)
        t.put(HERE, label + '.client', row)
    elif mode == 'verify-recovery':
        verify_recovery(policy, host)
    elif mode == 'final':
        window = recovery_window(host)
        verified = t.get(HERE / 'cleanup', 'local-health.json')
        require_exit(HERE / 'cleanup', host, window, verified)
        if (verified['host'] != host or verified['window'] != window
                or verified['service'] != window['service']
                or not window['start'] <= verified['checked'] <= time.monotonic()
                or (HERE / 'cleanup/verification-failed.json').exists()):
            raise ValueError('unverified local recovery')
        checkpoint('restored', policy, host, initial['peer'], verified)
    else:
        raise ValueError('unsupported action')


if __name__ == '__main__':
    main(*sys.argv[1:])
