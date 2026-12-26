"""W-008 adapter to the installed independent deadline and dispatch services."""
import json
import os
from pathlib import Path
import pwd
import secrets
import socket
import subprocess
import sys
import time

D = Path(__file__).resolve().parent
OP = D.name
DB = Path('/var/lib/operation-supervision') / OP / 'incident.db'
BOOT = Path('/proc/sys/kernel/random/boot_id')
SYS = Path('/usr/libexec/operation-supervision')
TIMERS = ['operation-' + n + '@' + OP + '.timer' for n in ('deadline', 'dispatch')]


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def call(*args):
    return subprocess.check_output(args, text=True, timeout=18).strip()


def write(path, data, mode=0o600):
    tmp = path.with_suffix('.incoming')
    with tmp.open('x') as stream:
        os.fchmod(stream.fileno(), mode)
        json.dump(data, stream)
    tmp.replace(path)


def read(path):
    return json.loads(path.read_bytes())


def publish(root, observed):
    policy = read(root / 'report-policy')
    check(root == D and policy['operation'] == OP and
          BOOT.read_text().strip() == policy['identities']['worker_boot'] and
          0 <= time.monotonic() - observed < 2, 'observation binding')
    write(root.with_name(OP + '-report') / 'status.json',
          dict(policy, boot=policy['identities']['worker_boot'], phase='preparing',
               utc=int(time.time()), worker=True, monitor=True), 0o644)


def status():
    # A forced command can return only a root-written, bounded report.
    check(socket.gethostname() == 'j2-svntp1', 'host')
    nonce, *ack = os.environ['SSH_ORIGINAL_COMMAND'].split()
    if ack:
        check(len(ack) == 1 and ack[0].isdecimal() and len(ack[0]) <= 12, 'invalid receipt')
    check(len(nonce) == 32 and nonce.isalnum(), 'request')
    for _ in range(65):
        if (D/'status.json').exists():
            break
        time.sleep(0.1)
    if not (D/'status.json').exists() and (D/'feedback').is_dir():
        print(json.dumps([nonce, None]))
        return
    row = read(D/'status.json')
    check(row['boot'] == BOOT.read_text().strip(), 'reboot')
    if ack:
        check(0 <= int(ack[0]) <= row['utc'], 'future receipt')
        write(D/'feedback'/'seen', int(ack[0]), 0o600)
    print(json.dumps([nonce, row]))


def fetch(accepted=0):
    nonce = secrets.token_hex(16)
    raw = call('ssh', '-T', '-F', '/dev/null', '-i', str(D/'observer'),
               '-oBatchMode=yes', '-oIdentitiesOnly=yes', '-oClearAllForwardings=yes',
               '-oConnectTimeout=5', '-oStrictHostKeyChecking=yes', '-oHostKeyAlgorithms=ssh-ed25519',
               '-oGlobalKnownHostsFile=/dev/null', '-oUserKnownHostsFile=' + str(D/'known_hosts'),
               '-b', '10.1.3.75', 'w008read@10.1.0.51', nonce + (' ' + str(accepted) if accepted else ''))
    token, row = json.loads(raw)
    check(token == nonce and (row is None or row['operation'] == OP), 'mismatched reply')
    return row


def settings(info, grant):
    import observer
    return dict(operation=OP, incident=info['incident'], stage=info['stage'],
                identities=info['identities'], end=info['end'], heartbeat=75,
                stall=180, receipt_age=65, lead=300, window=1920, recovery_page=1200,
                warning_lead=30, ack=300, fallback=30, backup=60, loss_limit=180, exit_limit=180,
                staffing='solo', automatic_safe_state_verified=True, requires_human_recovery=False,
                recovery_evidence=info['evidence'],
                solo_login=dict(uid=pwd.getpwnam('ama').pw_uid, actor='Aaron', expires=info['expires']),
                alert_grant=observer.grant_id(grant))


def check_timers():
    for timer in TIMERS:
        unit = timer[:-5] + 'service'
        check(call('systemctl', 'show', unit, '--value', '-p', 'Result') == 'success',
              'deadline or dispatch failed')
        started = int(call('systemctl', 'show', unit, '--value',
                           '-p', 'ExecMainStartTimestampMonotonic'))
        check(0 <= time.monotonic() - started / 1000000 <= 30, 'stalled timer')


def feed(info):
    import observer
    last = 0
    while time.time() < info['expires']:
        check(BOOT.read_text().strip() == info['timer_boot'], 'timer reboot')
        check(all(call('systemctl', 'is-active', t) == 'active' for t in TIMERS), 'timer')
        if last and OP.startswith('W008-'):
            check_timers()
        row = fetch(last if OP.startswith('W008-') else 0)
        if row is None:
            check(not last and OP.startswith('W008-'), 'missing report')
            continue
        now = int(time.time())
        check(row['boot'] == info['identities']['worker_boot'] and
              row['identities'] == info['identities'] and row['stage'] == info['stage'], 'binding')
        check(0 <= now - row['utc'], 'future report')
        if now - row['utc'] >= 65:
            if not OP.startswith('W008-'):
                return
            time.sleep(3)
            last = max(last, row['utc'])
            continue
        if row['utc'] > last:
            row.pop('boot')
            state = observer.store(DB, now, operation=OP, report=row)
            last = row['utc']
            if state['phase'] != 'recovery' and (state.get('hold') or state['incident']):
                return
            if state['phase'] == 'preparing':
                observer.admission(state, now)
            if state['final']:
                return
        time.sleep(3)


def manage(action):
    import delivery
    import observer
    info = read(D/'policy.json')
    check(BOOT.read_text().strip() == info['timer_boot'], 'timer reboot')
    if action == 'init':
        grant = (D/'grant').read_bytes()
        approved = delivery.incident_policy(grant, time.time())
        policy = settings(info, grant)
        check(approved['operation'] == OP and approved['incident'] == policy['incident']
              and approved['expires'] == info['expires'], 'grant')
        observer.store(DB, int(time.time()), policy=policy)
    elif action == 'feed':
        feed(info)
    elif action == 'inspect':
        import sqlite3
        with sqlite3.connect(DB.as_uri() + '?mode=ro', uri=True) as db:
            state = json.loads(db.execute('SELECT data FROM state').fetchone()[0])
        print(json.dumps(dict(phase=state['phase'], final=state['final'], held=state.get('hold', False),
                              tick=state.get('last_tick'), reports=db.execute("SELECT count(*) FROM history WHERE kind='report'").fetchone()[0], seen=state['heartbeat'],
                              alarms=[(k, a.get('attempt'), 'ack' in a) for k,a in state['alerts'].items()
                                      if a['severity']=='critical'])))
    else:
        raise ValueError('action')


if __name__ == '__main__':
    os.umask(0o077)
    if sys.argv[1:] == ['status']:
        status()
    else:
        check(socket.gethostname() == 'j2-svpi3bmf' and
              os.geteuid() == pwd.getpwnam('operation-supervision').pw_uid, 'timer owner')
        sys.path.insert(0, str(SYS))
        manage(sys.argv[1])
