"""W-008 attended controller. Only run from an independently reviewed sealed directory."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
OP = ROOT.name
EXTRA = ('shm-runtime.py', 'shm-zero-recovery.py', 'shm-settled.py', 'shm-trial.py',
         'shm-deadline.py', 'baseline', 'end')


def start_guard(end, stage):
    if not re.fullmatch('[0-9a-f]{64}', stage) or type(end) is not int or end % 86400:
        raise ValueError('unreviewed stage or deadline')
    return f"""cd "$d"
op=${{d##*/}}
mv baseline installed
sha256sum -c --quiet installed
systemd-analyze verify /etc/systemd/system/timeservice.service
test "$(cat end)" = {end}
left=$(({end}-$(date +%s)))
test "$left" -gt 173700
test "$left" -lt 259200
test ! -e /run/systemd/system/timeservice.service.d
test ! -e proceed
echo {stage} >proceed
systemd-run --collect --quiet --unit="$op-expire" --on-calendar="@{end}" --timer-property=AccuracySec=1s /usr/bin/systemctl stop "$op-guard.service"
systemctl is-active --quiet "$op-expire.timer"
systemd-run --collect --quiet --unit="$op-guard" --service-type=notify \\
 -p TimeoutStartSec=85s -p TimeoutStopSec=130s -p WatchdogSec=65s -p WatchdogSignal=SIGKILL \\
 -p RuntimeMaxSec="${{left}}s" -p UMask=0077 \\
 -p "ExecStopPost=/usr/bin/python3 -IB $d/shm-trial.py restore" \\
 /usr/bin/python3 -IB "$d/shm-trial.py" guard
systemctl is-active "$op-guard.service"
"""


def main(action, digest):
    if not re.fullmatch('W008-[a-zA-Z0-9]{8}', OP) or not re.fullmatch('[a-f0-9]{64}', digest):
        raise ValueError('sealed operation only')
    os.chdir(ROOT)
    if hashlib.sha256(Path('manifest').read_bytes()).hexdigest() != digest:
        raise ValueError('approval mismatch')
    subprocess.run(['sha256sum', '--check', '--quiet', 'manifest'], check=True)
    adapter = runpy.run_path(str(ROOT/'shm_combined.py'))
    remote, host = adapter['remote'], adapter['ntp']
    if action == 'activate':
        Path('started').open('x').close()
        grant = Path('approved').read_bytes()
        end = int(Path('end').read_text())
        if not 173760 < end-time.time() < 259200:
            raise ValueError('outside reviewed window')
        policy = adapter['provision'](EXTRA, grant)
        print(remote(host, start_guard(end, policy['stage']), timeout=105))
        return
    adapter['boots'].update(json.loads(Path('boots').read_bytes()))
    if action == 'observe':
        print(remote(host, """cd "$d"; op=${d##*/}
systemctl show "$op-guard.service" "$op-verify.service" -p ActiveState -p Result
systemctl show timeservice -p InvocationID -p DropInPaths -p ActiveState
for f in settled complete restored attended;do if test -f "$f";then echo "$f";fi;done
ntpq -pn"""))
        print(remote(adapter['timer'], adapter['prefix']+'as_service inspect'))
    elif action == 'restore':
        print(remote(host, 'systemctl stop "${d##*/}-guard.service"', timeout=150))
    elif action == 'attend':
        remote(host, """cd "$d"
test -f restored
test ! -e attended
sha256sum -c --quiet installed
test -z "$(systemctl show timeservice -p DropInPaths --value)"
systemctl is-active --quiet "${d##*/}-verify.service"
systemctl show timeservice -p InvocationID --value >attended""")
    elif action == 'retire':
        state = json.loads(remote(adapter['timer'], adapter['prefix']+'as_service inspect'))
        if state['final'] != 'recovery-verified' or state['held']:
            raise RuntimeError('review unresolved incident before retirement')
        remote(host, """cd "$d"
sha256sum -c --quiet installed
test -f attended
test "$(cat attended)" = "$(systemctl show timeservice -p InvocationID --value)"
test -z "$(systemctl show timeservice -p DropInPaths --value)"
for s in guard verify; do
test "$(systemctl show "${d##*/}-$s.service" -p ActiveState --value)" = inactive
done
if systemctl is-active --quiet "${d##*/}-expire.timer"; then systemctl stop "${d##*/}-expire.timer"; fi""")
        adapter['retire']()
    else:
        raise ValueError('action')


if __name__ == '__main__':
    os.umask(0o077)
    main(*sys.argv[1:])
