#!/usr/bin/python3
"""Attended checkpoints and restricted baseline monitoring. No service control."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import time
import uuid

BASE = Path(__file__).resolve().parents[2]
OP = runpy.run_path(str(BASE / 'ntpsec/scripts/receiver-operation.py'))
CHECK = runpy.run_path(str(BASE / 'ntpsec/scripts/check-time-client.py'))['client_ntp']


def ssh(index, command):
    alias = ('10.1.3.21', '10.1.0.137')[index]
    return ['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
            '-o','UpdateHostKeys=no','-o','ConnectTimeout=8','-o','HostKeyAlgorithms=ssh-ed25519',
            '-o','HostKeyAlias='+alias,'-o','UserKnownHostsFile='+str(BASE/'known_hosts'),
            '-o','GlobalKnownHostsFile=/dev/null','-i',str(Path.home()/'.ssh/ed25519'),
            'ama@'+OP['ENDPOINTS'][index*2], command]


def restricted(index, submit=False):
    if submit and index != 1:
        raise ValueError('receipt destination must be .51')
    alias = 'ntp-submit' if submit else ('ntp-peer', 'ntp-target')[index]
    return ['/usr/bin/ssh', '-T', '-F', str(BASE / 'monitor-ssh.conf'),
            '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
            '-o', 'IdentitiesOnly=yes', '-o', 'IdentityAgent=none',
            '-o', 'ClearAllForwardings=yes', '-o', 'ForwardAgent=no',
            '-o', 'ControlMaster=no', '-o', 'ControlPath=none',
            '-o', 'UpdateHostKeys=no', '-o', 'ConnectTimeout=8',
            alias, 'monitor' if submit else 'status']


def observe(index, policy, evidence, *, monitor=False):
    name = ('j2-svntp', 'j2-svntp1')[index]
    command = """set -e
hostname
cat /proc/sys/kernel/random/boot_id
systemctl is-active timeservice
sudo -n sha256sum /etc/ntp.conf /etc/ntpsec-timeservice.json /usr/local/libexec/timeservice.py /var/lib/ntp-fleet/accepted.json
/usr/local/bin/ntpq -pn -c associations -c 'rv 0 leap,stratum,refid,offset,sys_jitter'
cat /proc/sys/kernel/random/boot_id"""
    args = restricted(index) if monitor else ssh(index, command)
    result = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if result.stderr:
        evidence['stderr'] = result.stderr[:1024]
    evidence.update(status=result.returncode, native=result.stdout[:8192], truncated=len(result.stdout)>8192)
    rows = result.stdout.splitlines()
    if len(rows) >= 3:
        evidence['service'] = rows[2][:64]
    result.check_returncode()
    expected = policy['files' if index else 'peer_files']
    if (len(rows) < 8 or rows[0] != name or rows[1] != rows[-1] or rows[2] != 'active'
            or {p: h for h,p in (line.split() for line in rows[3:7])} != expected):
        raise ValueError(name + ' identity, service or hash mismatch')
    evidence['ready'] = OP['ready'](result.stdout)
    if not evidence['ready']:
        raise ValueError(name + ' readiness failed')
    return str(uuid.UUID(rows[1]))


def measured(label, function, *args, **kwargs):
    evidence = dict(start=time.time())
    try:
        value = function(*args, evidence=evidence, **kwargs)
    except Exception as exc:
        evidence['error'] = type(exc).__name__
        if isinstance(exc, ValueError):
            evidence['reason'] = str(exc)[:200]
        if isinstance(exc, subprocess.TimeoutExpired) and exc.stdout:
            evidence['partial'] = exc.stdout[:8192].decode(errors='replace')
        return None, evidence, exc
    else:
        return value, evidence, None
    finally:
        evidence.update(end=time.time(), label=label)


def probe(ip, policy, evidence):
    source = policy['monitor_ipv6' if ':' in ip else 'monitor_ipv4']
    if not isinstance(source, str) or not source:
        raise ValueError('missing monitor source')
    return CHECK(ip, administrative=False, source=source, evidence=evidence)


def observe_all(phase, policy):
    # Each authorized read finishes independently. Only a complete round
    # can produce a receipt. Never put diagnostic data on the receipt stream.
    restricted_read = phase in ('monitor', 'recovery-watch')
    receipt = dict(phase=phase, operation=policy['operation'], utc=time.time())
    with ThreadPoolExecutor(max_workers=6) as pool:
        reads = [pool.submit(measured, label, observe, index, policy, monitor=restricted_read)
                 for index, label in enumerate(('peer', 'target'))]
        if restricted_read:
            reads.extend(pool.submit(measured, ip, probe, ip, policy) for ip in OP['ENDPOINTS'])
        else:
            reads.extend(pool.submit(measured, ip, CHECK, ip, administrative=False)
                         for ip in OP['ENDPOINTS'])
        results = [future.result() for future in reads]
    print(json.dumps(dict(receipt, observations=[row[1] for row in results],
                          finished=time.time())), file=sys.stderr, flush=True)
    for _, _, error in results:
        if error is not None:
            raise error
    if phase == 'recovery-watch':
        # A diagnostic observation can never extend the capture lease.
        return None
    receipt['peer'], receipt['target'] = results[0][0], results[1][0]
    receipt['clients'] = {row[1]['label']:row[0] for row in results[2:]}
    OP['verify_receipt'](receipt, phase, receipt['target'], policy)
    return receipt


def await_capture(operation, digest, start):
    # Start the workstation unit before activation, without probing the hosts.
    invocation = uuid.UUID(os.environ['INVOCATION_ID']).hex
    boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    ready = dict(operation=operation, stage=digest, boot=boot, invocation=invocation)
    with (BASE / 'monitor-ready.json').open('x') as stream:
        json.dump(ready, stream)
    release = BASE / 'capture-start.json'
    while time.time() < start - 14400:
        if release.exists():
            if json.loads(release.read_bytes()) != ready:
                raise ValueError('wrong monitor release')
            return
        time.sleep(1)
    raise TimeoutError('capture did not start before convergence deadline')


def main(phase):
    policy = json.loads((BASE/'operation.json').read_bytes())
    if phase == 'recovery-watch':
        observe_all(phase, policy)
        return
    if phase in OP['PHASES']:
        print(json.dumps(observe_all(phase, policy), sort_keys=True))
        return
    if phase != 'monitor':
        raise ValueError('unknown checkpoint')
    baseline = OP['t'].acq.load(Path(__file__).with_name('receiver-baseline.py'))
    start, stop = baseline.schedule(policy)
    if not start - 21600 <= time.time() < stop - 60:
        raise ValueError('outside monitoring window')
    digest = OP['t'].acq.sha((BASE/'stage.sha256').read_bytes())
    await_capture(policy['operation'], digest, start)
    command = restricted(1, submit=True)
    for _ in range(830):
        if time.time() >= stop - 60:
            return
        tick = time.monotonic()
        receipt = observe_all(phase, policy)
        payload = json.dumps(receipt, sort_keys=True)
        print(payload, flush=True)
        subprocess.run(command, input=payload, text=True, check=True, timeout=25)
        time.sleep(max(0, min(stop - 60 - time.time(), tick + 240 - time.monotonic())))
    raise TimeoutError('monitor bound')


if __name__ == '__main__':
    main(*sys.argv[1:])
