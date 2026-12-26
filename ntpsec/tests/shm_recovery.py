#!/usr/bin/python3
"""W-008 disposable systemd recovery check. Never start GPSD or NTPsec."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import signal
import socket
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
BASE = ROOT / 'zero'
TRIAL = ROOT / 'corrected'
FILES = ('ntp.conf', 'pps-startup.py')
CASES = {'expiry': 'timeout', 'unsafe': 'exit-code', 'lost': 'signal', 'stalled': 'watchdog', 'client': 'watchdog'}
OFFSET = ' time1 0.050238'
COMMAND = ['/usr/bin/python3', '-IB', str(Path(__file__).resolve())]


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def render(conf, source, profile):
    require(profile['pps_startup']['version'] == 3, 'policy')
    line = b'refclock shm unit 0 refid NMEA'
    prefix = b"commands = (f'refclock shm unit {nmea} refid NMEA"
    require(conf.splitlines().count(line) == conf.count(line) == 1 and
            source.count(prefix + b"'") == source.count(prefix) == 1, 'source drift')
    return (conf.replace(line, line + OFFSET.encode()),
            source.replace(prefix, prefix + OFFSET.encode()))


def verify(directory, corrected):
    helper = runpy.run_path(str(directory / FILES[1]))
    profile = json.loads((ROOT / 'profile.json').read_bytes())
    pps, serial, _, commands = helper['fleet_sources'](profile)
    require((pps, serial) == (2, 0), 'units')
    require(commands[0] == 'refclock shm unit 0 refid NMEA' + (OFFSET if corrected else ''), 'promotion')
    raw = (directory / FILES[0]).read_bytes()
    bootstrap = helper['bootstrap'](raw, ROOT / 'unused.key', helper['PPS'], commands)
    return [digest(raw), digest((directory / FILES[1]).read_bytes()), digest(bootstrap)]


def notify(message):
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as channel:
        channel.connect(os.environ['NOTIFY_SOCKET'].replace('@', '\0', 1))
        channel.send(message)


def observe(case):
    expected = json.loads((ROOT / 'views').read_bytes())
    require(verify(BASE, True) == expected[1], 'private view')
    (ROOT / (case + '.ready')).write_text(os.environ['INVOCATION_ID'])
    notify(b'READY=1\nWATCHDOG=1')
    time.sleep(0.5)
    if case == 'client' and (ROOT / 'jetson.boot').exists():
        query = runpy.run_path(str(ROOT / 'shm-client.py'))['observe']
        for count in (1, 2):
            if count == 2:
                time.sleep(6)
            observed = query(ROOT, notify)
            (ROOT / 'client.consumed').write_text(str(observed))
            if (ROOT / 'report-policy').exists():
                publish = runpy.run_path(str(ROOT / 'shm-deadline.py'))['publish']
                publish(ROOT, observed)
            (ROOT / 'reports').write_text(str(count))
        # Deliberate observer loss only in this disposable rehearsal.
        while True:
            signal.pause()
    if case == 'client':
        # This rehearsal admits one successful external observation only.
        # The client never writes again. No local loop may extend its lifetime.
        report = ROOT / 'client.receipt'
        last = 0
        while True:
            if report.exists():
                invocation, sequence = report.read_text().split()
                require(invocation == os.environ['INVOCATION_ID'], 'wrong observation')
                if int(sequence) > last:
                    require(int(sequence) == last + 1, 'observation gap')
                    last += 1
                    notify(b'WATCHDOG=1')
                    (ROOT / 'client.consumed').write_text(str(time.monotonic()))
            time.sleep(0.2)
    if case == 'unsafe':
        sys.exit(42)
    if case == 'lost':
        os.kill(os.getpid(), signal.SIGKILL)
    while True:
        if case != 'stalled':
            notify(b'WATCHDOG=1')
        time.sleep(0.5)


def restore(case):
    # A new unit must see the original files outside the private mount namespace.
    result = os.environ['SERVICE_RESULT']
    require((ROOT / (case + '.ready')).read_text() == os.environ['INVOCATION_ID'], 'invocation')
    subprocess.run(['systemd-run', '--quiet', '--collect', '--wait', '--unit=' + ROOT.name + '-' +
                    case + '-zero', '-p', 'RuntimeMaxSec=10s', *COMMAND, 'check', case], check=True, timeout=14)
    (ROOT / (case + '.result')).write_text(result)


def check(case):
    require(verify(BASE, False) == json.loads((ROOT / 'views').read_bytes())[0], 'zero view')
    (ROOT / (case + '.zero')).write_text(os.environ['INVOCATION_ID'])


def run(client=False):
    require(socket.gethostname() == 'j2-svntp1' and os.geteuid() == 0 and
            ROOT.parent == Path('/run') and ROOT.name.startswith('shm51-proof-') and
            ROOT.stat().st_uid == 0 and ROOT.stat().st_mode & 0o077 == 0, 'private rehearsal only')
    boot = Path('/proc/sys/kernel/random/boot_id')
    start = boot.read_bytes()
    BASE.mkdir()
    TRIAL.mkdir()
    for name in FILES:
        (BASE / name).write_bytes((ROOT / name).read_bytes())
    for name, data in zip(FILES, render(*[(BASE / name).read_bytes() for name in FILES],
                                      json.loads((ROOT / 'profile.json').read_bytes()))):
        (TRIAL / name).write_bytes(data)
    views = [verify(BASE, False), verify(TRIAL, True)]
    require(views[0][-1] == views[1][-1], 'bootstrap differs')
    (ROOT / 'views').write_text(json.dumps(views))
    for case, expected in CASES.items():
        if (case == 'client') != client:
            continue
        require(boot.read_bytes() == start, 'boot drift')
        unit = ROOT.name + '-' + case
        args = ['systemd-run', '--wait', '--collect', '--service-type=notify', '--unit=' + unit,
                '-p', 'WatchdogSec=4s', '-p', 'WatchdogSignal=SIGKILL', '-p', 'RuntimeMaxSec=7s',
                '-p', 'TimeoutStartSec=10s', '-p', 'TimeoutStopSec=20s', '-p', 'UMask=0077',
                '-p', 'ExecStopPost=' + ' '.join([*COMMAND, 'restore', case])]
        for name in FILES:
            args.extend(['-p', f'BindReadOnlyPaths={TRIAL/name}:{BASE/name}'])
        if client:
            args[args.index('WatchdogSec=4s')] = 'WatchdogSec=20s'
            args[args.index('RuntimeMaxSec=7s')] = 'RuntimeMaxSec=50s'
        rc = subprocess.run([*args, *COMMAND, 'observe', case], timeout=90).returncode
        if client:
            if (ROOT / 'jetson.boot').exists():
                require((ROOT / 'reports').read_text() == '2', 'missing dual-stack observation')
            age = time.monotonic() - float((ROOT / 'client.consumed').read_text())
            print('age at verification', age, flush=True)
            require(19 <= age < 40, 'unexpected receipt age')
        result = ROOT / (case + '.result')
        actual = result.read_text() if result.exists() else 'missing'
        print(case, expected, actual, rc, flush=True)
        require(actual == expected and rc != 0 and boot.read_bytes() == start and
                (ROOT / (case + '.zero')).read_text() != (ROOT / (case + '.ready')).read_text()
                and verify(BASE, False) == views[0], 'recovery failed')


if __name__ == '__main__':
    os.umask(0o077)
    if sys.argv[1:] in (['run'], ['client']):
        run(sys.argv[1] == 'client')
    else:
        action, scenario = sys.argv[1:]
        require(scenario in CASES, 'scenario')
        {'observe': observe, 'restore': restore, 'check': check}[action](scenario)
