#!/usr/bin/python3
"""Compare published source releases with this host's installed applications."""
import argparse
import base64
from contextlib import closing
from http.client import HTTPSConnection, HTTPException
import ssl
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys
import tempfile
import time
from urllib.parse import urlparse
from urllib.request import Request, urlopen

PUBLISHERS = {
    'ntpsec': ('https://ftp.ntpsec.org/pub/releases/', '/usr/local/sbin/ntpd', '--version'),
    'gpsd': ('https://download.savannah.gnu.org/releases/gpsd/', '/usr/local/sbin/gpsd', '-V'),
}
REPO = 'Racerx323/homelab-ntp'
SOURCE = 'ntpsec/scripts/shm-access.c'
MANIFEST = Path('/var/lib/ntp-fleet/accepted.json')
NATIVE = Path('/usr/local/libexec/shm-access-native')
STATE = Path('/var/lib/ntp-release-check/notifications.json')
SENDER = {'j2-svntp': 'ntp-release-50', 'j2-svntp1': 'ntp-release-51'}
VERSION = r'[0-9]+(?:\.[0-9]+){1,3}'


def fetch(url):
    with urlopen(Request(url, headers={'User-Agent': 'ntp-fleet-release-check'}), timeout=20) as response:
        if urlparse(response.geturl()).scheme != 'https':
            raise ValueError('publisher redirected outside HTTPS')
        data = response.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError('publisher response exceeded size limit')
    return data


class Releases(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.versions = set()

    def handle_starttag(self, tag, attrs):
        if tag != 'a':
            return
        filename = urlparse(dict(attrs).get('href') or '').path.rsplit('/', 1)[-1]
        match = re.fullmatch(self.name + '-(' + VERSION + r')\.tar\.(?:gz|xz|bz2)', filename)
        if match:
            self.versions.add(match[1])


def order(version):
    parts = tuple(map(int, version.split('.')))
    return parts + (0,) * (4 - len(parts))


def application(name):
    url, binary, flag = PUBLISHERS[name]
    if name == 'gpsd':
        # GPSD sends VERSION on connect. Its daemon executable can be root-only.
        with socket.create_connection(('127.0.0.1', 2947), timeout=5) as conn:
            with conn.makefile('rb') as stream:
                greeting = json.loads(stream.readline(4096))
        current = greeting.get('release', '')
        if greeting.get('class') != 'VERSION' or not re.fullmatch(VERSION, current):
            raise ValueError('unrecognized running GPSD version')
    else:
        output = subprocess.check_output([binary, flag], stderr=subprocess.STDOUT, timeout=10, text=True)
        match = re.search(r'\bntpsec[- ](' + VERSION + r')(?=[\s+(-]|$)', output, re.I)
        if not match:
            raise ValueError('unrecognized installed version')
        current = match[1]
    index = Releases(name)
    index.feed(fetch(url).decode())
    if not index.versions:
        raise ValueError('no stable source releases in publisher listing')
    latest = max(sorted(index.versions), key=order)
    notes = {'gpsd': 'https://gpsd.gitlab.io/gpsd/NEWS.html',
             'ntpsec': 'https://gitlab.com/NTPsec/ntpsec/-/blob/NTPsec_' + latest.replace('.', '_') + '/NEWS'}
    return current, latest, notes[name], order(latest) > order(current)


def verify_checker_inputs(path, expected, host):
    raw = path.read_bytes()
    manifest = json.loads(raw)
    if hashlib.sha256(raw).hexdigest() != expected or manifest['hostname'] != host:
        raise ValueError('wrong checker manifest digest or hostname')
    files = manifest['files']
    paths = [Path(binary) for _, binary, _ in PUBLISHERS.values()]
    source = NATIVE.with_name('shm-access.c')
    if 'shm-access.c' in manifest['helpers']:
        if files[str(source).lstrip('/')]['sha256'] != manifest['helpers']['shm-access.c']:
            raise ValueError('inconsistent SHM source binding')
        paths.extend([source, NATIVE])
    elif any(p.exists() or p.is_symlink() or str(p).lstrip('/') in files for p in [source, NATIVE]):
        raise ValueError('unexpected SHM layout')
    for p in paths:
        entry = files[str(p).lstrip('/')]
        st = p.lstat()
        if (not stat.S_ISREG(st.st_mode) or st.st_uid or st.st_gid or
                stat.S_IMODE(st.st_mode) != entry['mode'] or entry['type'] != 'file' or
                hashlib.sha256(p.read_bytes()).hexdigest() != entry['sha256']):
            raise ValueError('checker input mismatch: ' + str(p))
    print(f'{host}: verified {len(paths)} checker inputs')


def helper(host):
    manifest = json.loads(MANIFEST.read_bytes())
    if manifest['hostname'] != host:
        raise ValueError('accepted release belongs to another host')
    old = manifest['helpers'].get('shm-access.c')
    artifact = manifest['files'].get(str(NATIVE).lstrip('/'))
    if not old and artifact is None and not NATIVE.exists():
        return 'legacy layout without SHM build', '', '', False
    if not artifact or not old or hashlib.sha256(NATIVE.read_bytes()).hexdigest() != artifact['sha256']:
        raise ValueError('SHM binary integrity or build baseline mismatch')
    revision = json.loads(fetch(f'https://api.github.com/repos/{REPO}/commits/main'))['sha']
    if not re.fullmatch('[a-f0-9]{40}', revision):
        raise ValueError('invalid approved branch revision')
    url = f'https://raw.githubusercontent.com/{REPO}/{revision}/{SOURCE}'
    latest = hashlib.sha256(fetch(url)).hexdigest()
    return old, latest, f'https://github.com/{REPO}/blob/{revision}/{SOURCE}', old != latest


def authorization():
    host = socket.gethostname()
    directory = Path(os.environ.get('CREDENTIALS_DIRECTORY', ''))
    if host not in SENDER or not directory.is_absolute():
        raise ValueError('missing NTP sender identity')
    path = directory / 'apprise-password'
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as source:
        info = os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.geteuid() or info.st_mode & 0o077:
            raise ValueError('unsafe sender credential')
        password = source.read(74).removesuffix(b'\n')
    if not re.fullmatch(rb'[!-~]{24,72}', password):
        raise ValueError('invalid sender credential')
    pair = SENDER[host].encode() + b':' + password
    return 'Basic ' + base64.b64encode(pair).decode('ascii')


def send(title, body, kind):
    message = json.dumps(dict(type=kind, format='text', title=title, body=body)).encode()
    headers = {'Content-Type': 'application/json', 'Authorization': authorization()}
    with closing(HTTPSConnection('apprise.local.theama.co', timeout=20,
                                 context=ssl.create_default_context())) as conn:
        conn.connect()
        # Once POST starts, a missing response cannot rule out delivery.
        marker = STATE.with_suffix('.pending')
        with marker.open('x') as stream:
            stream.write(str(int(time.time())))
        conn.request('POST', '/notify/apprise', message, headers)
        with closing(conn.getresponse()) as response:
            if response.status != 200:
                raise ValueError('fleet notification rejected, reconcile pending delivery')
    return marker


def record(path, state):
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        json.dump(state, stream)
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def check(host, dry=False, delivery_test=False, state_path=STATE):
    now = int(time.time())
    state = {} if dry or delivery_test or not state_path.exists() else json.loads(state_path.read_bytes())
    pending = {}
    errors = []
    lines = []
    links = []
    for name in (*PUBLISHERS, 'shm-access-native'):
        try:
            old, new, link, changed = application(name) if name in PUBLISHERS else helper(host)
            print(f'{name}: {old} -> {new}' if new else f'{name}: {old}', flush=True)
            if not changed:
                state.pop(name, None)
                continue
            key = [old, new]
            prior = state.get(name, {})
            if prior.get('key') == key and 0 <= now - prior['sent'] < 6 * 86400:
                continue
            pending[name] = {'key': key, 'sent': now}
            lines.append(f'{name}: {old} -> {new}')
            links.append(link)
        except (OSError, ValueError, RuntimeError, KeyError, subprocess.SubprocessError) as exc:
            errors.append(f'{name}: {exc}')
    if delivery_test:
        marker = send(f'[NTP fleet] Release checker delivery test — {host}', 'Confirm receipt at the fleet destinations.', 'info')
        marker.unlink()
    elif lines:
        body = ('Summary\n' + '\n'.join(lines) + '\n\nNext step\nntp-fleet-upgrade '
                + host + ' --preview\n\nRelease notes and sources\n' + '\n'.join(links))
        if dry:
            print(body)
        else:
            marker = send(f'[NTP fleet] Update available — {host}', body, 'info')
            state.update(pending)
    if not dry and not delivery_test:
        record(state_path, state)
        if lines:
            marker.unlink()
    if errors:
        raise ValueError('\n'.join(errors))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--verify-sender', action='store_true')
    modes.add_argument('--dry-run', action='store_true')
    modes.add_argument('--delivery-test', action='store_true')
    modes.add_argument('--verify-inputs', nargs=2, metavar=('MANIFEST', 'SHA256'))
    args = parser.parse_args()
    try:
        if args.verify_sender:
            authorization()
        elif args.verify_inputs:
            path, digest = args.verify_inputs
            verify_checker_inputs(Path(path), digest, socket.gethostname())
        else:
            check(socket.gethostname(), args.dry_run, args.delivery_test)
    except (ValueError, OSError, KeyError, HTTPException) as error:
        sys.exit(str(error))
