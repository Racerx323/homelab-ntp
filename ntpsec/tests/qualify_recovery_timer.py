#!/usr/bin/python3
"""Opt-in local system-manager timing check; never contacts deployment hosts.

Run explicitly with --native-system-manager. Creates only uniquely named transient
system units and reloads the system manager. Compares the old relative timer with the
owner's startup-relative contract; does not qualify target recovery workloads.
"""
import json
import importlib.util
from pathlib import Path
import math
import os
import subprocess
import sys
import time
import uuid


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, timeout=10, check=True).stdout.strip()


def property_value(name, interface, field):
    # GetUnit supplies the exact escaped object path, not an inferred encoding.
    path = run('busctl', 'call', 'org.freedesktop.systemd1',
               '/org/freedesktop/systemd1', 'org.freedesktop.systemd1.Manager',
               'GetUnit', 's', name).split(' ', 1)[1].strip('"')
    raw = run('busctl', 'get-property', 'org.freedesktop.systemd1',
              path, 'org.freedesktop.systemd1.' + interface, field)
    kind, value = raw.split()
    if kind != 't': raise ValueError('expected native uint64 property')
    return int(value)


def main():
    if sys.argv[1:] != ['--native-system-manager']:
        raise SystemExit('explicit --native-system-manager required')
    if os.geteuid() != 0: raise SystemExit('local root required')
    source = Path(__file__).resolve().parents[1] / 'scripts/clockmaker-service.py'
    spec = importlib.util.spec_from_file_location('service', source)
    service = importlib.util.module_from_spec(spec); spec.loader.exec_module(service)
    names = {kind: 'clockmaker-timing-' + uuid.uuid4().hex for kind in ('active', 'startup')}
    result = {'local_only': True, 'systemd': run('systemd-run', '--version'),
              'units': names, 'options': {}, 'passed': False, 'cleanup_complete': False}
    try:
        deadline = math.ceil(time.monotonic() + 15)
        for kind, name in names.items():
            flag = '--on-active=15s' if kind == 'active' else service.recovery_timer_option(deadline)
            result['options'][kind] = flag
            run('systemd-run', '--quiet', '--unit=' + name, flag,
                '--timer-property=AccuracySec=1s', '--property=Type=oneshot',
                '--property=RemainAfterExit=yes', '/usr/bin/true')
        result['before'] = {kind: property_value(name + '.timer', 'Timer', 'NextElapseUSecMonotonic')
                            for kind, name in names.items()}
        result['admission'] = service.recovery_timer_deadline(names['startup'], deadline)
        print(json.dumps(result), flush=True)
        time.sleep(4)
        run('systemctl', 'daemon-reload')
        result['after'] = {kind: property_value(name + '.timer', 'Timer', 'NextElapseUSecMonotonic')
                           for kind, name in names.items()}
        print(json.dumps(result), flush=True)
        result['post_reload_admission'] = service.recovery_timer_deadline(names['startup'], deadline)
        if result['after']['startup'] != result['before']['startup']:
            raise ValueError('startup-relative deadline moved')
        # Bound the wait for both one-shot workloads; no repeated launches.
        time.sleep(max(0, max(result['after'].values()) / 1_000_000 + 2 - time.monotonic()))
        result['fired'] = {kind: property_value(name + '.service', 'Service', 'ExecMainStartTimestampMonotonic')
                           for kind, name in names.items()}
        if not deadline * 1_000_000 <= result['fired']['startup'] <= (deadline + 3) * 1_000_000:
            raise ValueError('startup-relative firing outside bounded deadline')
        result['passed'] = True
    finally:
        result['cleanup'] = []
        for name in names.values():
            stopped = subprocess.run(['systemctl', 'stop', name + '.timer', name + '.service'],
                                     capture_output=True, text=True, timeout=10)
            state = run('systemctl', 'show', name + '.timer', name + '.service',
                        '--property=Id,LoadState,ActiveState,MainPID,ControlPID')
            result['cleanup'].append({'unit': name, 'stop_status': stopped.returncode,
                                      'stderr': stopped.stderr, 'state': state})
        result['cleanup_complete'] = all(
            row['state'].count('ActiveState=inactive') == 2
            and 'MainPID=0' in row['state'] and 'ControlPID=0' in row['state']
            for row in result['cleanup'])
        print(json.dumps(result, sort_keys=True), flush=True)
        if not result['cleanup_complete']: raise ValueError('owned units not inactive')



if __name__ == '__main__':
    main()
