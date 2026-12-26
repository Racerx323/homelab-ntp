"""Host-local W-008 guard. The workstation is never a heartbeat source."""
import datetime as dt
import json
import os
from pathlib import Path
import runpy
import stat
import subprocess
import sys
import time

D = Path(__file__).resolve().parent
OP = D.name
REPORT = D.with_name(OP+'-report')


def module(name):
    return runpy.run_path(str(D/(name+'.py')))


runtime = module('shm-runtime')
require = runtime['require']
deadline = module('shm-deadline')
settled = module('shm-settled')
service = settled['service']
cmd = service['cmd']


def supervised():
    try:
        fd = os.open(REPORT/'feedback/seen', os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, 'rb') as stream:
            return stat.S_ISREG(os.fstat(fd).st_mode) and 0 <= time.time()-int(stream.read(13)) < 60
    except (FileNotFoundError, ValueError):
        return False


def publish(row):
    deadline['write'](REPORT/'status.json', row, 0o644)


def measure():
    return json.loads(cmd('/usr/bin/python3', '-IB', '/usr/local/libexec/measure-time-service.py',
                          timeout=15))


def announce(policy, **fields):
    publish(dict(policy, boot=policy['identities']['worker_boot'], utc=int(time.time()),
                 monitor=True, **fields))


def check_utc(rows, start, end):
    times = []
    for row in rows:
        if row.startswith('$') and row[3:7] == 'RMC,':
            parts = row.split(',')
            require(parts[2] == 'A', 'invalid RMC')
            stamp = dt.datetime.strptime(parts[9]+parts[1][:6], '%d%m%y%H%M%S')
            times.append(int(stamp.replace(tzinfo=dt.timezone.utc).timestamp()))
    require(len(times) >= 5 and start-1 <= times[0] <= start+2 and end-2 <= times[-1] <= end+1
            and all(b == a+1 for a, b in zip(times, times[1:])), 'inconsistent receiver UTC')


def admission(rt, policy, end):
    pair = module('shm_recovery')
    require(172800 + 900 < end - time.time() < 259200 and end % 86400 == 0, 'UTC window')
    service['verify']()
    start = int(time.time())
    rows = cmd('/usr/local/bin/gpspipe', '-B', '-r', '-x', '10', '127.0.0.1:2947', timeout=15)
    check_utc(rows.splitlines(), start, int(time.time()))
    current = measure()
    settled['check_health'](current)
    require(all(abs(p['variables']['offset']) < 1000 for p in current['peers']
                if p['variables'].get('ntscookies', 0) > 0), 'UTC second disagreement')
    before = (D/'invocation').read_text().strip()
    profile = json.loads((D/'profile.json').read_bytes())
    files = [(D/name).read_bytes() for name in pair['FILES']]
    corrected = pair['render'](*files, profile)
    for name, data in [('zero', files), ('corrected', corrected)]:
        folder = D/name
        folder.mkdir()
        for dest, raw, mode in zip(pair['FILES'], data, (0o640, 0o755)):
            (folder/dest).write_bytes(raw)
            (folder/dest).chmod(mode)
    require(pair['verify'](D/'zero', False)[2] == pair['verify'](D/'corrected', True)[2],
            'PPS bootstrap difference')
    require(rt.verify(False) == before and not rt.directory.exists(), 'baseline')
    settled['client']['observe'](D, lambda _: None)
    announce(policy, phase='preparing', worker=True)
    for _ in range(22):
        if supervised():
            return before
        time.sleep(1)
    raise RuntimeError('no timer host admission')


def guard(rt, policy, end):
    notify = module('shm_recovery')['notify']
    before = admission(rt, policy, end)
    require((D/'proceed').read_text().strip() == policy['stage'], 'unreviewed activation')
    require(service['prop']('ActiveState', OP+'-expire.timer') == 'active', 'expiry')
    notify(b'READY=1\nWATCHDOG=1')
    limit = time.monotonic() + 900
    trial = rt.activate(before)
    selected = False
    count = 0
    while time.monotonic() < limit:
        require(supervised() and rt.verify(True) == trial, 'lost supervision or service')
        try:
            data = measure()
        except (ValueError, OSError, subprocess.SubprocessError):
            if selected:
                raise
            data = None
        if data and data['system']['refid'] == 'PPS':
            selected = True
            require(data['system']['leap'] == 0 and data['system']['stratum'] == 1,
                    'unsynchronized PPS')
            settled['client']['observe'](D, lambda _: None)
            if settled['healthy'](data):
                count += 1
                if count == 3:
                    require(time.monotonic() < limit, 'late acquisition')
                    break
            else:
                count = 0
        else:
            require(not selected, 'PPS lost')
        announce(policy, phase='preparing', worker=True)
        notify(b'WATCHDOG=1')
        time.sleep(30 if count else 10)
    else:
        raise RuntimeError('acquisition expired')
    notify(b'WATCHDOG=1')
    (D/'settled').write_text(trial)
    def covered():
        return supervised() and rt.verify(True) == trial
    settled['capture'](policy, trial, end, covered, publish, notify)
    (D/'complete').touch(exist_ok=False)


def restore(rt):
    # Restore before reading the observation policy or contacting another host.
    started = int(time.time())
    if not (D/'pending').exists() and not rt.override.exists():
        service['verify']()
        return
    invocation = rt.restore()
    service['verify']()
    (D/'restored').write_text(json.dumps([started, invocation]))
    cmd('systemd-run', '--unit='+OP+'-verify', '--collect', '-p', 'RuntimeMaxSec=1920s',
        '/usr/bin/python3', '-IB', str(D/'shm-trial.py'), 'verify')


def verify(rt, policy):
    started, invocation = json.loads((D/'restored').read_bytes())
    end = int((D/'end').read_text())
    # The calendar stop can win the race with the final sleep.
    expired = (D/'ending').exists() and (D/'ending').read_text() == str(end) and started >= end
    record = dict(restart=started, service=invocation, cleanup=True,
                  measurement='complete' if (D/'complete').exists() or expired else 'failed')
    count = 0
    while time.time() < started + 1920:
        try:
            require(rt.verify(False) == invocation, 'zero service drift')
            settled['check_health'](measure())
            settled['client']['observe'](D, lambda _: None)
            count += 1
        except (RuntimeError, ValueError, OSError, KeyError, subprocess.SubprocessError):
            count = 0
        status = 'verified' if count >= 3 else 'failed' if time.time() >= started+900 else 'pending'
        if status == 'verified' and (D/'attended').is_file() and (
                D/'attended').read_text().strip() == invocation:
            announce(policy, phase='final', attended=True, fresh_client=True,
                     local_health=status, **record)
            return
        announce(policy, phase='recovery', local_health=status, **record)
        time.sleep(30 if count else 12)
    raise TimeoutError('attended verification missing')


if __name__ == '__main__':
    os.umask(0o077)
    instance = runtime['Runtime'](D)
    if sys.argv[1:] == ['restore']:
        restore(instance)
    else:
        binding = deadline['read'](D/'report-policy')
        require(binding['operation'] == OP and binding['identities']['worker_boot'] ==
                service['BOOT'].read_text().strip(), 'operation drift')
        if sys.argv[1:] == ['verify']:
            verify(instance, binding)
        elif sys.argv[1:] == ['guard']:
            guard(instance, binding, int((D/'end').read_text()))
        else:
            raise ValueError('action')
