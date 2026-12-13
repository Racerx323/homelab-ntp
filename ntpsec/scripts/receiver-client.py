#!/usr/bin/python3
"""Workstation observations for an attended, sealed .51 trial. No service control."""
import json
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


def observe(index, policy):
    name = ('j2-svntp', 'j2-svntp1')[index]
    command = """set -e
hostname
cat /proc/sys/kernel/random/boot_id
systemctl is-active timeservice
sudo -n sha256sum /etc/ntp.conf /etc/ntpsec-timeservice.json /usr/local/libexec/timeservice.py /var/lib/ntp-fleet/accepted.json
/usr/local/bin/ntpq -pn -c associations -c 'rv 0 leap,stratum,refid,offset,sys_jitter'
cat /proc/sys/kernel/random/boot_id"""
    args = ssh(index, command)
    result = subprocess.run(args, text=True, stdout=subprocess.PIPE, timeout=20)
    print(name, result.returncode, result.stdout, file=sys.stderr, flush=True)
    result.check_returncode()
    rows = result.stdout.splitlines()
    expected = policy['files' if index else 'peer_files']
    if (rows[0] != name or rows[1] != rows[-1] or rows[2] != 'active'
            or {p: h for h,p in (line.split() for line in rows[3:7])} != expected
            or not OP['ready'](result.stdout)):
        raise ValueError(name + ' health or hash mismatch')
    return str(uuid.UUID(rows[1]))


def observe_all(phase, policy):
    receipt = dict(phase=phase, operation=policy['operation'], utc=time.time())
    receipt['peer'] = observe(0, policy)
    receipt['target'] = observe(1, policy)
    receipt['clients'] = {ip: CHECK(ip, administrative=False) for ip in OP['ENDPOINTS']}
    OP['verify_receipt'](receipt, phase, receipt['target'], policy)
    return receipt


def main(phase):
    policy = json.loads((BASE/'operation.json').read_bytes())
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
    command = ("sudo -n sh -c 'cd /var/lib/ntp-fleet/" + policy['operation'] +
               " && /usr/bin/python3 -I -B ./receiver-operation.py monitor " + digest + "'")
    for _ in range(830):
        if time.time() >= stop - 60:
            return
        tick = time.monotonic()
        receipt = observe_all(phase, policy)
        payload = json.dumps(receipt, sort_keys=True)
        print(payload, flush=True)
        subprocess.run(ssh(1, command), input=payload, text=True, check=True, timeout=25)
        time.sleep(max(0, min(stop - 60 - time.time(), tick + 240 - time.monotonic())))
    raise TimeoutError('monitor bound')


if __name__ == '__main__':
    main(*sys.argv[1:])
