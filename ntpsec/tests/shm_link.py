"""Disposable W-008 native link qualification. Launch only from reviewed inputs."""
from pathlib import Path
import json
import subprocess
import sys
import re
import shlex
import hashlib

ROOT = Path(__file__).resolve().parent
JET = '10.1.3.204'
NTP = '10.1.0.51'
HOST = {JET: 'j2-svnjn2gbdev', NTP: 'j2-svntp1'}
DIR = '/run/' + ROOT.name
BASE = ('shm-client.py', 'check-time-client.py')
TEST = ('shm_recovery.py', 'ntp.conf', 'profile.json', 'pps-startup.py')


def check(ok):
    if not ok:
        raise RuntimeError('admission drift')


def remote(addr, shell, files=(), timeout=20):
    command = ['ssh', '-T', '-oStrictHostKeyChecking=yes', '-oBatchMode=yes', '-oConnectTimeout=6',
               '-oForwardAgent=no', '-i', str(Path.home()/'.ssh/ed25519'), 'ama@' + addr]
    pre = f'set -euo pipefail;umask 077;test "$(hostname)" = {HOST[addr]};d={DIR};'
    if addr in boots:
        pre += f'test "$(cat /proc/sys/kernel/random/boot_id)" = {boots[addr]};'
    data = b''
    if files:
        data = subprocess.check_output(['tar', 'cf', '-', *files], cwd=ROOT)
        pre += 'mkdir -m700 "$d";cd "$d";tar xf - --no-same-owner;'
        for name in files:
            h = hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
            pre += f'echo "{h}  {name}"|sha256sum -c --quiet -;'
    return subprocess.check_output(command + ['sudo -n bash -c ' + shlex.quote(pre + shell)],
                                   input=data, timeout=timeout, text=False).decode().strip()


boots = {}


def setup(extra=()):
    for addr in HOST:
        boot = remote(addr, 'test ! -e "$d";cat /proc/sys/kernel/random/boot_id')
        check(re.fullmatch('[a-f0-9-]{36}', boot))
        boots[addr] = boot
    (ROOT/'boots').write_text(json.dumps(boots))
    pin = remote(JET, """if getent passwd w008probe >/dev/null;then exit 1;fi
cut -d' ' -f1,2 /etc/ssh/ssh_host_ed25519_key.pub""")
    check(re.fullmatch(r'ssh-ed25519 [A-Za-z0-9+/=]+', pin))
    (ROOT/'known_hosts').write_text(JET + ' ' + pin + '\n')
    (ROOT/'jetson.boot').write_text(boots[JET])
    key = remote(NTP, """cmp ntp.conf /etc/ntp.conf
cmp profile.json /etc/ntpsec-timeservice.json
cmp pps-startup.py /usr/local/libexec/pps-startup.py
systemctl is-active --quiet timeservice
systemctl show timeservice -p InvocationID --value >invocation
ssh-keygen -q -t ed25519 -N '' -f client
cut -d' ' -f1,2 client.pub""", TEST + extra + ('shm-client.py', 'known_hosts', 'jetson.boot'))
    check(re.fullmatch(r'ssh-ed25519 [A-Za-z0-9+/=]+', key))
    (ROOT/'authorized_keys').write_text(
        f'restrict,from="{NTP}",command="/usr/bin/python3 -IB {DIR}/shm-client.py" {key}\n')
    remote(JET, """if getent passwd w008probe >/dev/null;then exit 1;fi
mkdir -m755 .ssh
mv authorized_keys .ssh/
chmod 644 *.py .ssh/authorized_keys
chmod 755 "$d"
useradd --system --no-create-home --no-user-group --gid nogroup --home-dir "$d" --shell /bin/sh w008probe
id -u w008probe > uid
""", BASE + ('authorized_keys',))
    print('link prepared', flush=True)


def run():
    setup()
    print(remote(NTP, """cd "$d"
python3 -IB shm_recovery.py client
test "$(cat reports)" = 2
test "$(cat invocation)" = "$(systemctl show timeservice -p InvocationID --value)"
systemctl is-active timeservice
ntpq -pn | grep '^[*]SHM.*PPS.*377'
""", timeout=100), flush=True)


def close():
    boots.update(json.loads((ROOT/'boots').read_bytes()))
    for addr in (JET, NTP):
        checks = """if getent passwd w008probe >/dev/null;then
test "$(getent passwd w008probe|cut -d: -f6)" = "$d"
test "$(id -u w008probe)" = "$(cat uid)"
userdel w008probe
fi
if getent passwd w008probe >/dev/null;then exit 1;fi""" if addr == JET else """
test -z "$(systemctl list-units --all --no-legend --plain "${d##*/}-*")"
record=invocation; if test -f attended;then record=attended;fi
test "$(cat "$record")" = "$(systemctl show timeservice -p InvocationID --value)"
systemctl is-active --quiet timeservice
cmp ntp.conf /etc/ntp.conf
cmp pps-startup.py /usr/local/libexec/pps-startup.py"""
        print(remote(addr, """if test -d "$d";then
test "$(stat -c %u "$d")" = 0
cd "$d"
test -z "$(find . -type l -print -quit)"
""" + checks + """
cd /run
rm -r -- "$d"
fi
test ! -e "$d"
echo retired"""), flush=True)


if __name__ == '__main__':
    check(re.fullmatch('shm51-proof-[a-zA-Z0-9]{8}', ROOT.name))
    if sys.argv[1:] == ['run']:
        (ROOT/'started').open('x').close()
        try:
            run()
        finally:
            if (ROOT/'boots').exists():
                close()
    else:
        raise ValueError('run only')
