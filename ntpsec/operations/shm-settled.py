"""W-008 settled rounds only. The caller owns acquisition and automatic restoration."""
import json
import os
from pathlib import Path
import runpy
import time

ROOT = Path(__file__).resolve().parent
service = runpy.run_path(str(ROOT / 'shm-zero-recovery.py'))
client = runpy.run_path(str(ROOT / 'shm-client.py'))
require = service['require']


def healthy(data):
    system = data['system']
    peers = data['peers']
    pps = [p for p in peers if p['variables']['refid'] == 'PPS']
    nmea = [p for p in peers if p['variables']['refid'] == 'NMEA']
    remote = [p for p in peers if p['variables'].get('ntscookies', 0) > 0
              and p['variables']['refid'] not in ('PPS', 'NMEA')]
    if not (len(peers) == 5 and len(pps) == len(nmea) == 1 and len(remote) == 3
            and len({p['associd'] for p in peers}) == 5):
        return False
    partial = [format(p['variables']['reach'], '03o') for p in remote
               if p['variables']['reach'] != 0o377]
    if partial:
        print('NTS partial reach', *partial, flush=True)
    # AC-004 requires full history on the timing source. Network peers
    # need authentication enabled, authenticated replies and current reach.
    return (system['refid'] == 'PPS' and system['leap'] == 0 and system['stratum'] == 1
            and abs(system['offset']) <= 5 and pps[0]['variables']['jitter'] <= 1
            and ((pps[0]['status'] >> 8) & 7) in (6, 7)
            and pps[0]['variables']['reach'] == 0o377
            and 0 < nmea[0]['variables']['reach'] <= 0o377
            and all(p['status'] & 0x7000 == 0x7000 and 0 < p['variables']['reach'] <= 0o377
                    for p in remote)
            and any(((p['status'] >> 8) & 7) in (4, 5) for p in remote))


def check_health(data):
    require(healthy(data), 'lost settled service')


def capture(policy, invocation, end, supervised, publish, notify):
    """An exit for any reason must return control to the independent zero recovery hook."""
    require(policy['operation'] == ROOT.name and type(end) is int and end % 86400 == 0
            and 172800 <= end - time.time() < 259200, 'two future UTC days required')
    boot = policy['identities']['worker_boot']
    require(os.environ['INVOCATION_ID'] and invocation and
            (ROOT/'jetson.boot').read_text().strip() == policy['identities']['monitor_boot'],
            'unbound worker')
    limit = time.monotonic() + end - time.time()
    sequence = 0
    while time.time() < end:
        if end - time.time() < 20:
            require(supervised() and service['prop']('InvocationID') == invocation,
                    'coverage lost before expiry')
            (ROOT/'ending').write_text(str(end))
            time.sleep(max(0, min(end - time.time(), limit - time.monotonic())))
            break
        start = time.monotonic()
        require(start < limit + 1 and service['BOOT'].read_text().strip() == boot and
                service['prop']('InvocationID') == invocation and supervised(), 'coverage lost')
        data = json.loads(service['cmd']('/usr/bin/python3', '-IB',
                                       '/usr/local/libexec/measure-time-service.py', timeout=25))
        check_health(data)
        # Delay renewal until the observation is also bound to the same service.
        client['observe'](ROOT, lambda _: None)
        at = int(time.time())
        require(service['prop']('InvocationID') == invocation and supervised()
                and time.monotonic() - start < 45, 'stale round')
        if at >= end:
            break
        publish(dict(policy, phase='capture', boot=boot, utc=at, receipt=at,
                     worker=True, monitor=True, committed=at, segment=sequence))
        notify(b'WATCHDOG=1')
        sequence += 1
        time.sleep(max(0, min(end - time.time(), start + 20 - time.monotonic())))
    require(sequence and time.time() >= end and abs(time.monotonic() - limit) < 2, 'incomplete measurement window')
