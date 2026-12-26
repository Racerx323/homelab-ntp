"""W-008 source-bound client and .51 watchdog input. No receiver access."""
import os
from pathlib import Path
import re
import runpy
import secrets
import socket
import subprocess
import time

ROOT = Path(__file__).resolve().parent
BOOT = Path('/proc/sys/kernel/random/boot_id')


def report():
    token = os.environ['SSH_ORIGINAL_COMMAND']
    if socket.gethostname() != 'j2-svnjn2gbdev' or not re.fullmatch('[a-f0-9]{32}', token):
        raise ValueError('unbound observation')
    probe = runpy.run_path(str(ROOT / 'check-time-client.py'))['client_ntp']
    start = BOOT.read_text().strip()
    for suffix in ('50', '51'):
        for prefix, source in (('10.1.0.', '10.1.3.204'),
                               ('fd36:5aa8:6971:1::', 'fd36:5aa8:6971:1:fc11:7e35:cc7a:6458')):
            probe(prefix + suffix, administrative=False, source=source)
    if BOOT.read_text().strip() != start:
        raise ValueError('client reboot')
    print(token, start, '4/4')


def observe(directory, notify):
    if socket.gethostname() != 'j2-svntp1':
        raise ValueError('wrong controller')
    invocation = os.environ['INVOCATION_ID']
    boot = BOOT.read_text()
    peer = (directory / 'jetson.boot').read_text().strip()
    token = secrets.token_hex(16)
    started = time.monotonic()
    reply = subprocess.run(
        ['/usr/bin/ssh', '-F', '/dev/null', '-T', '-oBatchMode=yes', '-oIdentitiesOnly=yes',
         '-oConnectTimeout=4', '-oStrictHostKeyChecking=yes', '-oHostKeyAlgorithms=ssh-ed25519',
         '-oClearAllForwardings=yes', '-oForwardAgent=no', '-oGlobalKnownHostsFile=/dev/null',
         '-oUserKnownHostsFile=' + str(directory / 'known_hosts'), '-i', str(directory / 'client'),
         '-b', '10.1.0.51', 'w008probe@10.1.3.204', token],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, timeout=16, check=True)
    if (reply.stdout != f'{token} {peer} 4/4\n'.encode() or BOOT.read_text() != boot or
            time.monotonic() - started >= 16 or invocation != os.environ['INVOCATION_ID']):
        raise ValueError('stale or incorrect response')
    notify(b'WATCHDOG=1')
    return time.monotonic()


if __name__ == '__main__':
    report()
