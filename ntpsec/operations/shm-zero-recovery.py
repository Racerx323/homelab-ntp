#!/usr/bin/python3
"""Attended W-008 zero-only recovery probe. No settings are changed."""
import json
import os
from pathlib import Path
import socket
import stat
import subprocess

ROOT = Path(__file__).resolve().parent
BOOT = Path('/proc/sys/kernel/random/boot_id')
UNIT = 'timeservice.service'
START = ['/usr/bin/systemctl', 'start', UNIT]


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def cmd(*args, timeout=10):
    return subprocess.check_output(args, text=True, timeout=timeout).strip()


def prop(name, unit=UNIT):
    return cmd('systemctl', 'show', unit, '-p', name, '--value')


def ready():
    data = json.loads(cmd('/usr/bin/python3', '-IB', '/usr/local/libexec/measure-time-service.py', timeout=25))
    return healthy(data)


def healthy(data):
    system = data['system']
    peers = [row['variables'] for row in data['peers']]
    pps = [v for v in peers if v.get('refid') == 'PPS']
    return (system['refid'] == 'PPS' and system['leap'] == 0 and system['stratum'] == 1 and
            abs(system['offset']) <= 5 and len(pps) == 1 and pps[0]['jitter'] <= 1 and
            len(peers) == 5 and all(p['reach'] == 255 for p in peers) and
            sum(p.get('ntscookies', 0) > 0 for p in peers) == 3)


def verify():
    cmd('sha256sum', '--check', '--quiet', str(ROOT/'installed'))
    for name in ('/etc/ntp.conf', '/etc/ntpsec-timeservice.json'):
        s = Path(name).lstat()
        require((s.st_uid, s.st_gid, s.st_mode) == (0, 0, stat.S_IFREG | 0o640), 'configuration drift')
    require(not prop('DropInPaths') and prop('ActiveState') == 'active' and
            prop('UnitFileState') == 'enabled' and prop('NeedDaemonReload') == 'no', 'unit drift')


def run():
    require(os.geteuid() == 0 and socket.gethostname() == 'j2-svntp1' and
            ROOT == Path('/run/shm51-zero-20261225') and ROOT.stat().st_uid == 0 and
            not ROOT.stat().st_mode & 0o077, 'target')
    boot = BOOT.read_text()
    before = prop('InvocationID')
    require(before and ready(), 'baseline')
    verify()
    with (ROOT/'admission').open('x') as record:
        record.write(boot + before)
    guard = ROOT.name + '-start'
    cmd('systemd-run', '--unit=' + guard, '--on-active=90s', '--timer-property=AccuracySec=1s',
        '--collect', *START)
    require(prop('ActiveState', guard + '.timer') == 'active', 'timer')
    verify()
    require(boot == BOOT.read_text() and before == prop('InvocationID'), 'continuity')
    print('guard armed', flush=True)
    cmd('systemd-run', '--wait', '--collect', '--unit=' + ROOT.name, '--service-type=exec',
        '-p', 'RuntimeMaxSec=30s', '-p', 'TimeoutStopSec=35s',
        '-p', 'ExecStopPost=' + ' '.join(START), '/usr/bin/systemctl', 'stop', UNIT, timeout=70)
    after = prop('InvocationID')
    require(boot == BOOT.read_text() and after and after != before, 'no independent restart')
    verify()
    require(prop('ActiveState', guard + '.timer') == 'active', 'fallback used')
    (ROOT/'restarted').write_text(after)
    cmd('systemctl', 'stop', guard + '.timer')
    print('automatic restart observed, fallback disarmed', flush=True)


if __name__ == '__main__':
    run()
