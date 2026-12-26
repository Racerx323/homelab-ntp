"""One W-008 end-to-end observer-loss rehearsal. Never change timeservice."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import sys
import time

ROOT = Path(__file__).resolve().parent
OP = ROOT.name
link = runpy.run_path(str(ROOT/'shm_link.py'))
remote = link['remote']
check = link['check']
timer = '10.1.3.75'
ntp, jet = link['NTP'], link['JET']
link['HOST'][timer] = 'j2-svpi3bmf'
boots = link['boots']
prefix = """op=${d##*/}; account=operation-supervision
a=/etc/operation-supervision/$op
db=/var/lib/operation-supervision/$op
timers=("operation-deadline@$op.timer" "operation-dispatch@$op.timer")
as_service(){ runuser -u "$account" -- /usr/bin/python3 -IB "$d/shm-deadline.py" "$1"; }
"""


def provision(extra=(), approved=None):
    live = approved is not None
    check(live == bool(re.fullmatch('W008-[a-zA-Z0-9]{8}', OP)))
    check(remote(timer, prefix + """
test ! -e "$a" && test ! -e "$db" && test -z "$(systemctl list-units --all --no-legend 'operation-*@*')" && echo ready
""") == 'ready')
    pin = remote(ntp, """test ! -e "$d-report"
if getent passwd w008read >/dev/null;then exit 1;fi
cut -d' ' -f1,2 /etc/ssh/ssh_host_ed25519_key.pub""")
    check(re.fullmatch(r'ssh-ed25519 [A-Za-z0-9+/=]+', pin))
    (ROOT/'timer_hosts').write_text(ntp + ' ' + pin + '\n')
    link['setup'](('shm-deadline.py',) + extra)
    now = int(time.time())
    identities = dict(worker=OP+'-client', monitor=OP+'-probe',
                      worker_boot=boots[ntp], monitor_boot=boots[jet])
    policy = dict(operation=OP, stage=hashlib.sha256((ROOT/'manifest').read_bytes()).hexdigest(),
                  identities=identities)
    data = shlex.quote(json.dumps(policy))
    policy.update(incident='LOSS-TEST', end=now+1200, expires=now+600, timer_boot=boots[timer],
                  evidence='W-008 isolated corrected view expires under systemd without live edits')

    target = dict(role='primary', actor='Aaron', route='apprise-api',
                  host='apprise.local.theama.co', port=443, key='apprise')
    grant = dict(kind='incident-v1', operation=OP, incident=policy['incident'], start=now-1,
                 expires=policy['expires'], events=['observer-loss'], targets={'primary': target})
    lifetime, feed = 530, 100
    if live:
        grant = json.loads(approved)
        end = int((ROOT/'end').read_text())
        check(grant['operation'] == OP and grant['incident'] == 'OFFSET' and
              grant['targets'] == {'primary': target} and grant['start'] <= now and
              grant['expires'] == end + 2400 and end % 86400 == 0 and
              173700 < end - now < 259200)
        policy.update(incident='OFFSET', end=end+60, expires=grant['expires'],
                      evidence='W-008 zero restart, isolated observer loss and volatile override tests')
        lifetime = feed = grant['expires'] - now - 60
    (ROOT/'policy.json').write_text(json.dumps(policy))
    encoded = json.dumps(grant, sort_keys=True, separators=(',', ':'))
    check(not live or encoded.encode() == approved)
    (ROOT/'grant').write_text(encoded)
    key = remote(timer, prefix + """
(cd /usr/libexec/operation-supervision; sha256sum -c --quiet "$d/installed")
mv timer_hosts known_hosts
ssh-keygen -q -t ed25519 -N '' -f observer
chown "$account" observer
chgrp "$account" . known_hosts shm-deadline.py policy.json grant
chmod 640 known_hosts shm-deadline.py policy.json grant
chmod 750 .
cut -d' ' -f1,2 observer.pub""", ('shm-deadline.py','timer_hosts','policy.json','grant','installed'))
    check(re.fullmatch(r'ssh-ed25519 [A-Za-z0-9+/=]+', key))
    auth = shlex.quote(f'restrict,from="{timer}",command="/usr/bin/python3 -IB {link["DIR"]}-report/shm-deadline.py status" {key}')
    remote(ntp, f"""cd "$d"
echo {data} >report-policy
r="$d-report"
mkdir -m755 "$r"
mkdir -m755 "$r/.ssh"
install -m644 shm-deadline.py "$r/"
echo {auth} >"$r/.ssh/authorized_keys"
chmod 644 "$r/.ssh/authorized_keys"
useradd --system --no-create-home --no-user-group --gid nogroup --home-dir "$r" --shell /bin/sh w008read
id -u w008read >readuid
if test -f "$d/shm-trial.py";then
install -d -m700 -o w008read "$r/feedback"
fi""")
    remote(timer, prefix + f"lifetime={lifetime};span={feed};" + """
mkdir -m700 "$a" "$db"
chown "$account" "$db"
install -m400 "$d/grant" "$a/incident.approved"
systemd-run --quiet --unit="$op-limit" --on-active="${lifetime}s" --timer-property=AccuracySec=1s /usr/bin/systemctl stop "${timers[@]}" "$op-feed.service"
systemctl is-active --quiet "$op-limit.timer"
as_service init
systemctl start "${timers[@]}"
sleep 4
for t in "${timers[@]}";do systemctl is-active --quiet "$t";done
as_service inspect
systemd-run --quiet --unit="$op-feed" -p User="$account" -p RuntimeMaxSec="${span}s" /usr/bin/python3 -IB "$d/shm-deadline.py" feed
""")
    print('armed', flush=True)
    return policy


def prepare():
    provision()
    print(remote(ntp, """cd "$d"
python3 -IB shm_recovery.py client
test "$(cat reports)" = 2
systemctl is-active timeservice
ntpq -pn | grep '^[*]SHM.*PPS.*377'""", timeout=100), flush=True)
    deadline = time.monotonic()+300
    while time.monotonic() < deadline:
        state = json.loads(remote(timer, prefix+'as_service inspect'))
        print(state, flush=True)
        check(1 <= state['reports'] <= 2 and state['phase'] == 'preparing')
        if state['alarms']:
            check(len(state['alarms']) == 1 and state['alarms'][0][0] == 'primary/observer-loss')
            _, attempt, ack = state['alarms'][0]
            check(attempt != 'failed')
            if attempt == 'accepted' and ack:
                return
        time.sleep(6)
    raise TimeoutError('test attendance unverified')


def retire():
    try:
        remote(timer, prefix + """
if test -d "$d";then
test -f "$d/installed"
test "$(stat -c %u "$d")" = 0
if test -f "$a/incident.approved";then
cmp "$a/incident.approved" "$d/grant"
for t in "${timers[@]}" "$op-feed.service" "$op-limit.timer";do
if systemctl is-active --quiet "$t";then systemctl stop "$t";fi
done
sleep 3
for t in "${timers[@]}";do
if systemctl is-active --quiet "${t%.timer}.service";then exit 1;fi
done
rm "$a/incident.approved"
rmdir "$a"
fi
test -z "$(find "$d" -type l -print -quit)"
rm -r -- "$d"
fi
test ! -e "$a";test ! -e "$d" """)
    finally:
        try:
            remote(ntp, """r="$d-report"
if test -d "$r";then
test -f "$d/report-policy"
test "$(stat -c %u "$r")" = 0
if getent passwd w008read >/dev/null;then
test "$(getent passwd w008read|cut -d: -f6)" = "$r"
test "$(id -u w008read)" = "$(cat "$d/readuid")"
userdel w008read
fi
test -z "$(find "$r" -type l -print -quit)"
rm -r -- "$r"
fi
test ! -e "$r" """)
        finally:
            link['close']()


if __name__ == '__main__':
    os.umask(0o077)
    check(re.fullmatch('shm51-proof-W008TEST-[a-zA-Z0-9]{8}', OP) and sys.argv[1:] == ['run'])
    (ROOT/'started').open('x').close()
    try:
        prepare()
    finally:
        if (ROOT/'boots').exists():
            retire()
