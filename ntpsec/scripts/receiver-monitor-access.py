"""Forced SSH entry for the Jetson monitor. Run as a locked, unprivileged user."""
import os
from pathlib import Path
import re
import socket
import subprocess
import sys


def dispatch(role, host, *binding):
    if os.geteuid() == 0 or socket.gethostname() != host:
        raise ValueError('wrong monitor principal or host')
    if os.environ.get('SSH_ORIGINAL_COMMAND') != role:
        raise ValueError('wrong forced command')
    if role == 'status' and not binding and host in ('j2-svntp', 'j2-svntp1'):
        for cmd in (
            ['/bin/hostname'],
            ['/bin/cat', '/proc/sys/kernel/random/boot_id'],
            ['/bin/systemctl', 'is-active', 'timeservice'],
            ['/usr/bin/sudo', '-n', '/usr/bin/sha256sum', '/etc/ntp.conf',
             '/etc/ntpsec-timeservice.json', '/usr/local/libexec/timeservice.py',
             '/var/lib/ntp-fleet/accepted.json'],
            ['/usr/local/bin/ntpq', '-pn', '-c', 'associations', '-c',
             'rv 0 leap,stratum,refid,offset,sys_jitter'],
            ['/bin/cat', '/proc/sys/kernel/random/boot_id'],
        ):
            subprocess.run(cmd, stdin=subprocess.DEVNULL, check=True, timeout=5)
        return
    if role != 'monitor' or host != 'j2-svntp1' or len(binding) != 2:
        raise ValueError('unsupported role')
    operation, digest = binding
    if (not re.fullmatch('receiver-trial-51-baseline-[0-9]{8}-v1', operation)
            or not re.fullmatch('[a-f0-9]{64}', digest)):
        raise ValueError('invalid stage binding')
    stage = Path('/var/lib/ntp-fleet') / operation
    subprocess.run(['/usr/bin/sudo', '-n', '/usr/bin/python3', '-I', '-B',
                    str(stage / 'receiver-operation.py'), 'monitor', digest],
                   check=True, timeout=20)


if __name__ == '__main__':
    dispatch(*sys.argv[1:])
