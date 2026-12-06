#!/usr/bin/python3
"""Fresh-host configuration and activation for clockmaker; no historical inputs."""
import fcntl
import base64
from contextlib import contextmanager
import importlib.util
import ipaddress
import json
import math
import secrets
import os
from pathlib import Path
import pwd
import re
import grp
import signal
import shlex
import socket
import stat
import subprocess
import sys
import time
import uuid


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem.replace('-', '_'), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def startup_helper_path():
    path = Path(__file__).with_name('pps-startup.py')
    return path if path.exists() else Path('/usr/local/libexec/pps-startup.py')


c = load(Path(__file__).with_name('clockmaker.py'))
UNIT = 'timeservice.service'
BOOTSTRAP = 'systemd-timesyncd.service'
CONVERGENCE_SECONDS = 30 * 60
RECOVERY_SECONDS = {'apply-configuration': 30 * 60, 'activate': 45 * 60, 'prove-recovery': 45 * 60}
ACCEPTANCE_MARGIN_SECONDS = 5 * 60
DESTINATIONS = {'ntp.conf': '/etc/ntp.conf',
                'ntpsec-timeservice.json': '/etc/ntpsec-timeservice.json',
                'timeservice.service': '/etc/systemd/system/timeservice.service',
                'leap-seconds.list': '/var/lib/ntpsec/leap-seconds.list'}
DIRECTORIES = ('/var/lib/ntpsec', '/var/lib/ntpsec/drift', '/var/log/ntpstats')
CONFLICTS = ('ntp.service', 'ntpsec.service', 'ntpd.service', 'gpsd.service',
             'gpsd.socket', 'chrony.service', 'chronyd.service')
ENV = {'PATH': '/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin', 'LC_ALL': 'C'}


def protected(path, missing=False):
    for parent in (path, *path.absolute().parents):
        if missing and not os.path.lexists(parent):
            continue
        info = parent.lstat()
        if stat.S_ISLNK(info.st_mode) or info.st_uid != 0 or info.st_mode & 0o022:
            raise ValueError('unprotected path: ' + str(parent))
        if parent != path and not stat.S_ISDIR(info.st_mode):
            raise ValueError('non-directory parent')


def atomic(path, data, mode=0o600, uid=0, gid=0):
    import tempfile
    protected(path.parent)
    fd, name = tempfile.mkstemp(prefix='.clockmaker-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data); stream.flush()
            os.fchown(stream.fileno(), uid, gid); os.fchmod(stream.fileno(), mode)
            os.fsync(stream.fileno())
        os.replace(name, path)
        descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try: os.fsync(descriptor)
        finally: os.close(descriptor)
    finally:
        Path(name).unlink(missing_ok=True)


def save(path, value):
    atomic(path, (json.dumps(value, sort_keys=True, indent=2) + '\n').encode())


def command(argv, journal=None, timeout=20, allowed=(0,)):
    result = None; failure = None
    try:
        result = subprocess.run(argv, capture_output=True, timeout=timeout, env=ENV)
        if result.returncode not in allowed:
            raise ValueError('native command failed: ' + repr(argv) + ': ' + json.dumps({
                'returncode': result.returncode,
                'stdout': result.stdout.decode(errors='replace')[:1000],
                'stderr': result.stderr.decode(errors='replace')[:1000]}))
        return result.stdout.decode()
    except BaseException as error:
        failure = error
        raise
    finally:
        if journal is not None:
            row = {'argv': argv, 'returncode': None if result is None else result.returncode,
                   'stdout': ((getattr(failure, 'output', None) or b'') if result is None else result.stdout).decode(errors='replace'),
                   'stderr': ((getattr(failure, 'stderr', None) or b'') if result is None else result.stderr).decode(errors='replace'),
                   'error': None if failure is None else str(failure)}
            with (journal / 'commands.jsonl').open('a') as stream:
                os.chmod(stream.name, 0o600)
                stream.write(json.dumps(row) + '\n'); stream.flush(); os.fsync(stream.fileno())


def unit(name, journal=None):
    text = command(['/usr/bin/systemctl', 'show', name, '--no-pager',
                    '--property=LoadState,ActiveState,SubState,UnitFileState,MainPID,ControlPID,NRestarts,InvocationID,ExecMainStartTimestampMonotonic,FragmentPath,DropInPaths'],
                   journal, allowed=(0, 4))
    rows = dict(line.split('=', 1) for line in text.splitlines() if '=' in line)
    required = {'LoadState', 'ActiveState', 'UnitFileState'}
    # MainPID is a service property, not a common unit property. Preserve native
    # observations even during preflight, where no transaction journal exists.
    if journal is None:
        print(json.dumps({'observation': 'systemd-unit', 'unit': name,
                          'epoch': time.time(), 'properties': rows}), file=sys.stderr, flush=True)
    if name.endswith('.service'): required.add('MainPID')
    if not required.issubset(rows):
        raise ValueError('incomplete service state: ' + name + '; missing=' +
                         ','.join(sorted(required - rows.keys())))
    return rows


def installed(release):
    c.target_identity(release['hostname'])
    for name, record in release['files'].items():
        path = c.safe_destination(name)
        protected(path.parent)
        current = c.snapshot(path)
        if current is None or current['uid'] != 0 or current['gid'] != 0 or any(current.get(k) != v for k, v in record.items()):
            raise ValueError('installed release drift: ' + name)
    required = {'usr/local/sbin/ntpd', 'usr/local/sbin/gpsd', 'usr/local/bin/gpspipe',
                'usr/local/bin/ntpshmmon', 'usr/local/libexec/timeservice.py',
                'usr/local/libexec/gpsd-pairing.py', 'usr/local/libexec/measure-time-service.py',
                'usr/local/libexec/check-time-client.py'}
    if not required.issubset(release['files']):
        raise ValueError('release lacks activation helpers/tools; rebuild with fleet prepare')


def validate_service_profile(spec, release, profile, content):
    """Common offline contract for fresh generation, refresh and live admission."""
    if set(spec) != {'schema', 'hostname', 'release', 'configuration', 'health', 'client'} or spec['schema'] != 1:
        raise ValueError('closed service deployment profile required')
    if release['hostname'] != spec['hostname'] or profile['hostname'] != spec['hostname']:
        raise ValueError('service target binding mismatch')
    if set(content) != set(DESTINATIONS):
        raise ValueError('configuration needs a supplied leapfile; no implicit download')
    directives = {}
    for line in content['ntp.conf'].decode().splitlines():
        fields = shlex.split(line, comments=True)
        if not fields: continue
        if fields[0] == 'includefile': raise ValueError('unbound NTP include is unsupported')
        if fields[0] in ('driftfile', 'statsdir', 'leapfile'):
            if fields[0] in directives or len(fields) != 2: raise ValueError('ambiguous NTP storage directive')
            directives[fields[0]] = fields[1].rstrip('/')
    if directives != {'driftfile': '/var/lib/ntpsec/drift/ntp.drift',
                       'statsdir': '/var/log/ntpstats', 'leapfile': '/var/lib/ntpsec/leap-seconds.list'}:
        raise ValueError('explicit canonical NTP runtime paths required')
    expiry_rows = [line.split() for line in content['leap-seconds.list'].decode().splitlines()
                   if line.startswith('#@')]
    expiry = [row[1] for row in expiry_rows if len(row) == 2]
    if len(expiry_rows) != 1: raise ValueError('one leapfile expiry required')
    if len(expiry) != 1 or not expiry[0].isdigit() or int(expiry[0]) - 2208988800 <= time.time():
        raise ValueError('unexpired supplied leapfile required')
    config = profile['timeservice']
    # Reuse the supervisor's actual argument/gate validation without starting it.
    supervisor_path = Path(__file__).with_name('timeservice.py')
    if not supervisor_path.exists():
        supervisor_path = Path('/usr/local/libexec/timeservice.py')
    supervisor = load(supervisor_path)
    supervisor.validate(config); supervisor.validate_startup_gate(config)
    helper_path = startup_helper_path()
    helper = load(helper_path)
    if release['files'].get('usr/local/libexec/pps-startup.py', {}).get('sha256') != c.digest(c.regular_bytes(helper_path)):
        raise ValueError('installed release must bind the qualified startup helper')
    for name in ('timeservice.py', 'shm-access.py', 'shm-access.c'):
        source = supervisor_path.with_name(name)
        if release['files'].get('usr/local/libexec/' + name, {}).get('sha256') != c.digest(c.regular_bytes(source)):
            raise ValueError('release must bind the common SHM/startup helper: ' + name)
    native = release['files'].get('usr/local/libexec/shm-access-native', {})
    if native.get('type') != 'file' or native.get('mode') != 0o755 or not re.fullmatch('[0-9a-f]{64}', native.get('sha256', '')):
        raise ValueError('release must bind the compiled SHM helper')
    if 'pps_startup' in config:
        if config['pps_startup'] != helper.FLEET_POLICY:
            raise ValueError('fleet service requires the current explicit startup policy')
        pps_unit, _, _, commands = helper.fleet_sources(config)
        helper.bootstrap(content['ntp.conf'], Path('/run/ntpsec-startup/control.key'),
                         f'refclock shm unit {pps_unit} prefer refid PPS flag4 1', commands)
    if config['uart_device'] != '/dev/serial0' or '/dev/pps0' not in config['gpsd']:
        raise ValueError('current pairing implementation requires serial0 and pps0')
    h = spec['health']
    if set(h) != {'timeout_seconds', 'interval_seconds', 'consecutive_samples', 'offset_ms', 'jitter_ms', 'peers', 'ipv4', 'ipv6', 'credentials'}:
        raise ValueError('closed health criteria required')
    for name, low, high in (('timeout_seconds', 90, CONVERGENCE_SECONDS), ('interval_seconds', 30, 60), ('consecutive_samples', 3, 10)):
        if type(h[name]) is not int or not low <= h[name] <= high:
            raise ValueError('invalid health bound: ' + name)
    for name in ('offset_ms', 'jitter_ms'):
        if type(h[name]) not in (int, float) or not math.isfinite(h[name]) or not 0 < h[name] <= (5 if name == 'offset_ms' else 1):
            raise ValueError('finite positive timing limit required')
    if (not isinstance(h['peers'], list) or len(h['peers']) != 5
            or not all(isinstance(v, str) and v for v in h['peers']) or len(set(h['peers'])) != len(h['peers'])):
        raise ValueError('explicit unique expected peers required')
    if 'pps_startup' in config and h['peers'] != [
            'SHM(' + config['startup_gate']['units'][key][3:] + ')' for key in ('TOFF', 'PPS')
            ] + config['pps_upstreams']:
        raise ValueError('startup associations must match the acceptance profile')
    for name, version in (('ipv4', 4), ('ipv6', 6)):
        address = ipaddress.ip_address(h[name])
        if address.version != version or address.is_unspecified or address.is_multicast or address.is_loopback:
            raise ValueError('fixed non-loopback target address required')
    refs = {'SHM(' + value[3:] + ')' for value in config['startup_gate']['units'].values()}
    if not refs <= set(h['peers']) or any(p.startswith('SHM(') for p in set(h['peers']) - refs):
        raise ValueError('two observed refclocks and three NTS peers required')
    credentials = h['credentials']
    if set(credentials) != {'ntpd', 'gpsd'}:
        raise ValueError('explicit daemon credentials required')
    for ids in credentials.values():
        if set(ids) != {'uid', 'gid'} or any(not isinstance(v, list) or len(v) != 4 or
                any(type(i) is not int or i < 0 for i in v) for v in ids.values()):
            raise ValueError('four real/effective/saved/filesystem IDs required')
    if any(i <= 0 for values in credentials['ntpd'].values() for i in values):
        raise ValueError('pre-provisioned non-root NTP account required')
    client = spec['client']
    if set(client) != {'hostname', 'ipv4', 'ipv6'} or not client['hostname'] or client['hostname'] == spec['hostname']:
        raise ValueError('explicit independent client required')
    for key, version in (('ipv4', 4), ('ipv6', 6)):
        address = ipaddress.ip_address(client[key])
        if address.version != version or address.is_unspecified or address.is_multicast or address.is_loopback or client[key] == h[key]:
            raise ValueError('independent client source address required')


def inputs(path, checksum):
    spec = c.bound_json(path, checksum)
    if set(spec) != {'schema', 'hostname', 'release', 'configuration', 'health', 'client'} or spec['schema'] != 1:
        raise ValueError('closed service deployment profile required')
    release = c.read_release(path.parent / spec['release']['path'], spec['release']['sha256'])
    profile, content = c.configuration_inputs(path.parent / spec['configuration']['path'], spec['configuration']['sha256'])
    validate_service_profile(spec, release, profile, content)
    config = profile['timeservice']
    user, group = config['ntpd'][config['ntpd'].index('-u') + 1].split(':')
    uid = pwd.getpwuid(int(user)).pw_uid if user.isdigit() else pwd.getpwnam(user).pw_uid
    gid = grp.getgrgid(int(group)).gr_gid if group.isdigit() else grp.getgrnam(group).gr_gid
    if uid == 0 or gid == 0:
        raise ValueError('pre-provisioned non-root NTP account required')
    credentials = spec['health']['credentials']
    if credentials['ntpd'] != {'uid': [uid]*4, 'gid': [gid]*4}:
        raise ValueError('NTP credentials must match non-root account')
    spec['health']['pps_peer'] = 'SHM(' + config['startup_gate']['units']['PPS'][3:] + ')'
    return spec, release, content, (uid, gid)

def directory_metadata(name, account):
    return (0, 0, 0o755) if name == DIRECTORIES[0] else (*account, 0o750)


def hardware(config):
    result = {}
    for name in (config['uart_device'], '/dev/pps0'):
        path = Path(name).resolve(strict=True)
        st = path.stat()
        if not stat.S_ISCHR(st.st_mode) or st.st_uid != 0:
            raise ValueError('root-owned UART/PPS character device required')
        result[name] = {'path': str(path), 'rdev': st.st_rdev, 'uid': st.st_uid, 'gid': st.st_gid}
    return result


class PermanentHealthError(ValueError):
    """A retained failure that another convergence sample cannot clear."""


def journal_errors(boot, since, journal=None, *, ntpd_pid=None, startup_us=None):
    """Assess both units from the observation boundary; anchor allowances to ntpd startup/promotion."""
    boot_hex = uuid.UUID(boot).hex
    raw = command(['/usr/bin/journalctl', '--quiet', '--no-pager', '--output=json',
                   '--boot=' + boot_hex, '--priority=err',
                   '--unit=' + UNIT, '--unit=avahi-daemon.service', '--lines=1001'], journal)
    # Read after journalctl: promotion publishes its timestamp before submitting
    # the upstream commands whose NTS messages can appear in this snapshot.
    promotion = {}
    if ntpd_pid is not None:
        path = Path('/run/ntpsec-startup/promotion.json')
        try:
            protected(path)
            promotion = json.loads(c.regular_bytes(path))
        except FileNotFoundError:
            pass  # Ordinary startup does not require a promotion record.
    return assess_journal(raw, boot, since, ntpd_pid, startup_us, promotion, journal)


def assess_journal(raw, boot, since, ntpd_pid, startup_us, promotion, journal=None):
    boot_hex = uuid.UUID(boot).hex
    promotion_us = None
    if (startup_us and promotion.get('boot_id') == boot and promotion.get('ntpd_pid') == ntpd_pid
            and promotion.get('running') is True and 'promoted_monotonic' in promotion):
        stamp = int(promotion['promoted_monotonic'] * 1_000_000)
        if startup_us <= int(promotion['started_monotonic'] * 1_000_000) <= stamp:
            promotion_us = stamp
    rows = raw.splitlines()
    result = {'policy': 'bounded-ntpd-startup-and-promotion',
              'boot_id': boot, 'since_us': since, 'startup_us': startup_us,
              'ntpd_pid': ntpd_pid, 'before_interval': [], 'allowed': [], 'unexpected': [],
              'promotion_us': promotion_us,
              'counts': {'minsane': 0, 'read': 0, 'cookies': 0, 'key_read': 0, 'key_added': 0},
              'truncated': len(rows) >= 1001}
    seen = set()
    try:
        for line in rows:
            if not line.strip(): continue
            row = json.loads(line)
            stamp = int(row['__MONOTONIC_TIMESTAMP'])
            if stamp < since:
                result['before_interval'].append(row)
                continue
            expected = {'_BOOT_ID': boot_hex, 'PRIORITY': '3', '_SYSTEMD_UNIT': UNIT,
                        '_EXE': '/usr/local/sbin/ntpd', '_COMM': 'ntpd',
                        '_TRANSPORT': 'syslog', 'SYSLOG_IDENTIFIER': 'ntpd',
                        '_PID': str(ntpd_pid)}
            message = row.get('MESSAGE'); kind = None
            if isinstance(message, str):
                if message == 'SYNC: Found 5 servers, suggest minsane at least 3': kind = 'minsane'
                read = re.fullmatch(r'NTSc: read ([1-9][0-9]{0,3}) bytes', message)
                cookies = re.fullmatch(r'NTSc: Got ([1-8]) cookies, length ([1-9][0-9]{0,2}), aead=(15|16|17)\.', message)
                if read and int(read[1]) <= 2048: kind = 'read'
                if cookies and int(cookies[2]) <= 192: kind = 'cookies'
                if ' -c /run/ntpsec-startup/bootstrap.conf ' in (' ' + row.get('_CMDLINE', '') + ' '):
                    if message == 'AUTH: authreadkeys: reading /run/ntpsec-startup/control.key':
                        kind = 'key_read'
                    elif message == 'AUTH: authreadkeys: added 1 keys' and result['counts']['key_read'] == 1:
                        kind = 'key_added'
            nts = kind in ('read', 'cookies')
            anchor = promotion_us if nts and promotion_us is not None else startup_us
            identity = json.dumps(row, sort_keys=True)
            if (kind and ntpd_pid is not None and startup_us is not None and startup_us > 0
                    and anchor <= stamp <= anchor + 120_000_000
                    and all(row.get(k) == v for k, v in expected.items())
                    and identity not in seen and result['counts'][kind] < (3 if nts else 1)):
                result['counts'][kind] += 1
                result['allowed'].append(row)
            else:
                result['unexpected'].append(row)
            seen.add(identity)
        result['healthy'] = (not result['truncated'] and not result['unexpected']
                             and result['counts']['read'] == result['counts']['cookies']
                             and result['counts']['key_read'] == result['counts']['key_added'])
    except (ValueError, KeyError, TypeError) as error:
        result['healthy'] = False
        result['error'] = str(error)
        raise PermanentHealthError('malformed service journal: ' + str(error)) from error
    finally:
        if journal is not None: save(journal / 'journal-health.json', result)
    if not result['healthy']:
        # A sample can bisect a valid pair of log messages. Only that
        # incomplete observation can improve inside its original time bound.
        counts = result['counts']
        pending_anchor = startup_us if counts['key_read'] != counts['key_added'] else (promotion_us or startup_us)
        retryable = (not result['unexpected'] and not result['truncated'] and pending_anchor
                     and time.monotonic() * 1_000_000 <= pending_anchor + 120_000_000)
        error = ValueError if retryable else PermanentHealthError
        detail = {'counts': counts, 'truncated': result['truncated'],
                  'unexpected_count': len(result['unexpected']),
                  'first_unexpected': result['unexpected'][:1]}
        raise error('service/Avahi error journal requires assessment: ' + json.dumps(detail))
    return result


def preflight(path, checksum, phase):
    if phase not in ('apply-configuration', 'activate', 'prove-recovery'):
        raise ValueError('unsupported service preflight')
    spec, release, content, account = inputs(path, checksum)
    if os.geteuid() != 0: raise ValueError('service preflight requires root observations')
    installed(release); c.require_no_package_applications(); c.require_stopped_daemons()
    for tool in ('systemctl', 'systemd-run', 'systemd-analyze', 'journalctl', 'busctl', 'ps', 'python3'):
        if not os.access('/usr/bin/' + tool, os.X_OK): raise ValueError('missing native command: ' + tool)
    journal_errors(Path('/proc/sys/kernel/random/boot_id').read_text().strip(), int(time.monotonic()*1000000))
    devices = hardware(json.loads(content['ntpsec-timeservice.json']))
    service = unit(UNIT); bootstrap = unit(BOOTSTRAP)
    if (service['ActiveState'] != 'inactive' or service['UnitFileState'] not in ('', 'disabled')
            or service.get('DropInPaths') or service['LoadState'] not in ('loaded', 'not-found')):
        raise ValueError('fresh inactive/disabled service without overrides required')
    if (bootstrap['LoadState'] != 'loaded' or bootstrap['ActiveState'] not in ('active', 'inactive')
            or bootstrap['UnitFileState'] not in ('enabled', 'disabled') or bootstrap.get('DropInPaths')):
        raise ValueError('supported bootstrap service baseline required')
    for name in CONFLICTS:
        row = unit(name)
        if row['ActiveState'] != 'inactive' or row['UnitFileState'] not in ('', 'disabled', 'masked', 'static'):
            raise ValueError('conflicting service/socket: ' + name)
    before = {}
    for name, destination in DESTINATIONS.items():
        target = Path(destination); protected(target, missing=True)
        record = c.snapshot(target)
        if record is not None and record['type'] != 'file':
            raise ValueError('regular configuration destination required')
        before[name] = record
        if phase in ('activate', 'prove-recovery') and record != desired(name, content[name]):
            raise ValueError('configuration must be applied before activation')
    directories = {}
    for name in DIRECTORIES:
        target = Path(name); protected(target.parent, missing=True)
        if target.exists():
            st = target.lstat()
            if not stat.S_ISDIR(st.st_mode) or (st.st_uid, st.st_gid, stat.S_IMODE(st.st_mode)) != directory_metadata(name, account):
                raise ValueError('runtime directory ownership/mode mismatch: ' + name)
            directories[name] = True
        else:
            if phase in ('activate', 'prove-recovery'): raise ValueError('runtime directory missing: ' + name)
            directories[name] = False
    # Verify the unit with its real parser, using a private local copy; no reload/start.
    import tempfile
    with tempfile.TemporaryDirectory(prefix='clockmaker-unit-') as directory:
        candidate = Path(directory) / UNIT
        candidate.write_bytes(content['timeservice.service'])
        command(['/usr/bin/systemd-analyze', 'verify', str(candidate)])
    frequency = load(startup_helper_path()).frequency_state(
        Path(DIRECTORIES[1]) / 'ntp.drift', account[0])
    return {'profile_sha256': checksum, 'hostname': spec['hostname'], 'phase': phase,
            'boot_id': Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
            'files': before, 'directories': directories, 'devices': devices,
            'service': service, 'bootstrap': bootstrap, 'frequency': frequency}


def desired(name, data):
    return {'type': 'file', 'sha256': c.digest(data), 'uid': 0, 'gid': 0,
            'mode': 0o644 if name in ('timeservice.service', 'leap-seconds.list') else 0o640}


def runtime_evidence(journal, label, spec):
    """Retain bounded observations before stopping ntpd; never gate restoration."""
    result = {'epoch': time.time(), 'monotonic': time.monotonic(), 'errors': {}}
    try:
        helper = load(startup_helper_path())
        result['frequency'] = helper.frequency_state(
            Path(DIRECTORIES[1]) / 'ntp.drift', spec['health']['credentials']['ntpd']['uid'][0])
    except (OSError, ValueError, KeyError) as error:
        result['errors']['frequency'] = str(error)[:500]
    try:
        directory = Path(DIRECTORIES[2])
        rows = []
        for path in directory.iterdir():
            if len(rows) >= 512:
                raise ValueError('statistics inventory exceeds 512 entries')
            info = path.lstat()
            rows.append({'name': path.name, 'mode': info.st_mode, 'uid': info.st_uid,
                         'gid': info.st_gid, 'bytes': info.st_size, 'inode': info.st_ino,
                         'device': info.st_dev, 'links': info.st_nlink, 'mtime_ns': info.st_mtime_ns})
        result['statistics'] = sorted(rows, key=lambda row: row['name'])
        candidates = sorted((r for r in rows if re.fullmatch(r'protostats(?:\.\d{8})?', r['name'])
                             and stat.S_ISREG(r['mode'])), key=lambda r: r['mtime_ns'])
        if candidates:
            row = candidates[-1]
            fd = os.open(directory / row['name'], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
            with os.fdopen(fd, 'rb') as stream:
                info = os.fstat(stream.fileno())
                if not stat.S_ISREG(info.st_mode) or (info.st_dev, info.st_ino) != (row['device'], row['inode']):
                    raise ValueError('protocol statistics identity changed')
                offset = max(0, info.st_size - 65536)
                stream.seek(offset)
                raw = stream.read(min(info.st_size, 65536))
            result['protocol_tail'] = {'name': row['name'], 'offset': offset,
                                       'base64': base64.b64encode(raw).decode(),
                                       'sha256': c.digest(raw), 'atomic_snapshot': False}
    except (OSError, ValueError) as error:
        result['errors']['statistics'] = str(error)[:500]
    # The runtime directory disappears at service stop; retain its decision first.
    try:
        path = Path('/run/ntpsec-startup/promotion.json')
        protected(path, missing=True)
        if path.exists():
            if path.stat().st_size > 512 * 1024:
                raise ValueError('startup evidence exceeds bound')
            result['startup'] = json.loads(c.regular_bytes(path))
    except (OSError, ValueError) as error:
        result['errors']['startup'] = str(error)[:500]
    save(journal / ('runtime-' + label + '.json'), result)
    return result


def timing_ok(measurement, health):
    peers = measurement['peers']; system = measurement['system']
    if sorted(p['variables']['srchost'] for p in peers) != sorted(health['peers']): return False
    selected = [p['variables'] for p in peers if (p['status'] >> 8) & 7 == 6]
    if len(selected) != 1 or str(selected[0].get('refid', '')).strip('.') != 'PPS' or selected[0].get('srchost') != health['pps_peer']: return False
    peer = selected[0]
    if any(int(p['variables'].get('reach', 0)) <= 0 for p in peers): return False
    upstreams = [p for p in peers if not p['variables']['srchost'].startswith('SHM(')]
    if len(upstreams) != 3 or any((p['status'] >> 8) & 0x60 != 0x60 or int(p['variables'].get('ntscookies', 0)) <= 0 for p in upstreams): return False
    values = [float(system['offset']), float(peer['offset']), float(peer['jitter'])]
    return (int(system['leap']) == 0 and int(system['stratum']) == 1
            and int(peer['reach']) > 0 and all(math.isfinite(v) for v in values)
            and abs(values[0]) <= health['offset_ms'] and abs(values[1]) <= health['offset_ms']
            and 0 <= values[2] <= health['jitter_ms'])


def health_sample(spec, journal, *, committed_boot=None):
    service = unit(UNIT, journal)
    if service.get('NRestarts', '0') != '0':
        raise PermanentHealthError('service restarted during qualification')
    if (service['ActiveState'] != 'active' or service.get('NRestarts') is None
            or int(service['MainPID']) <= 0 or not service.get('InvocationID')
            or service.get('FragmentPath') != DESTINATIONS['timeservice.service']
            or service.get('DropInPaths') or unit(BOOTSTRAP, journal)['ActiveState'] != 'inactive'):
        raise ValueError('service not ready or restarted')
    children = command(['/usr/bin/ps', '--ppid', service['MainPID'], '-o', 'pid='], journal).split()
    observed = {}; ntpd_pid = None
    for pid in children:
        if not pid.isdigit(): raise ValueError('invalid child PID')
        root = Path('/proc') / pid
        executable = os.readlink(root / 'exe')
        name = Path(executable).name
        if executable not in ('/usr/local/sbin/gpsd', '/usr/local/sbin/ntpd') or name in observed:
            raise ValueError('supervised GPSD/NTP pair missing or unexpected child')
        if name == 'ntpd': ntpd_pid = int(pid)
        rows = dict(line.split(':', 1) for line in (root / 'status').read_text().splitlines())
        observed[name] = {'uid': [int(v) for v in rows['Uid'].split()], 'gid': [int(v) for v in rows['Gid'].split()]}
    if observed != spec['health']['credentials']:
        raise ValueError('daemon credentials/pair mismatch')
    startup_us = int(service['ExecMainStartTimestampMonotonic'])
    if startup_us <= 0: raise ValueError('missing native service startup time')
    if committed_boot is None:
        plan = json.loads(c.regular_bytes(journal / 'recovery.json'))
        boot, since = plan['before']['boot_id'], plan['started_monotonic_us']
    else:
        boot, since = committed_boot, startup_us
    journal_errors(boot, since, journal, ntpd_pid=ntpd_pid, startup_us=startup_us)
    measured = json.loads(command(['/usr/bin/python3', '-I', '-B', '/usr/local/libexec/measure-time-service.py'], journal))
    if not timing_ok(measured, spec['health']): raise ValueError('timing not ready')
    checker = load(Path('/usr/local/libexec/check-time-client.py'))
    import secrets
    for endpoint in (spec['health']['ipv4'], spec['health']['ipv6']):
        family = socket.AF_INET6 if ':' in endpoint else socket.AF_INET
        with socket.socket(family, socket.SOCK_DGRAM) as sock:
            sock.settimeout(3); sock.connect((endpoint, 123))
            nonce = secrets.token_bytes(8); packet = bytearray(48); packet[0] = 0x23; packet[40:48] = nonce
            sock.send(packet); checker.ntp_response(sock.recv(512), nonce)
    return {'service': service, 'measurement': measured, 'credentials': observed, 'epoch': time.time()}


def sample_service(path, checksum, output):
    """Observe a committed service on its current boot; no acceptance or mutation."""
    if os.geteuid() != 0:
        raise ValueError('root required for private daemon metadata')
    protected(output.parent)
    output.mkdir(mode=0o700)
    result = {'accepted': False, 'measurement_complete': False,
              'service_profile_sha256': checksum, 'started_epoch': time.time()}
    save(output / 'result.json', result)
    try:
        spec, release, content, account = inputs(path, checksum)
        c.target_identity(spec['hostname'])
        boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
        result['boot_id'] = boot
        save(output / 'result.json', result)
        installed(release)
        expected = {name: desired(name, raw) for name, raw in content.items()}
        before = {name: c.snapshot(Path(dest)) for name, dest in DESTINATIONS.items()}
        result['configuration'] = before
        save(output / 'result.json', result)
        if before != expected:
            raise ValueError('installed configuration mismatch')
        hardware({'uart_device': '/dev/serial0'})
        sample = health_sample(spec, output, committed_boot=boot)
        result['sample'] = sample
        save(output / 'result.json', result)
        if sample['service']['UnitFileState'] != 'enabled':
            raise ValueError('committed service must be enabled')
        after = {name: c.snapshot(Path(dest)) for name, dest in DESTINATIONS.items()}
        if before != after or Path('/proc/sys/kernel/random/boot_id').read_text().strip() != boot:
            raise ValueError('boot/configuration changed during sample')
        installed(release)
        challenge = {'schema': 1, 'hostname': spec['hostname'],
                     'endpoints': [spec['health']['ipv4'], spec['health']['ipv6']],
                     'client': spec['client'], 'nonce': secrets.token_hex(32),
                     'boot_id': boot, 'invocation': sample['service']['InvocationID'],
                     'checker_sha256': release['files']['usr/local/libexec/check-time-client.py']['sha256']}
        save(output / 'client-challenge.json', challenge)
        result['measurement_complete'] = True
        return result
    except BaseException as error:
        result['error'] = str(error)
        raise
    finally:
        result['finished_epoch'] = time.time()
        save(output / 'result.json', result)


def installed_rtc_worker(release):
    modules = []
    for name in ('rtc-commissioning.py', 'run-production-inspection.py'):
        key = 'usr/local/libexec/' + name
        path = Path('/') / key
        if key not in release['files'] or c.digest(c.regular_bytes(path)) != release['files'][key]['sha256']:
            raise ValueError('required installed RTC helper missing or changed: ' + key)
        modules.append(load(path))
    rtc, helper = modules
    rtc.helper = helper
    return rtc


def commissioning_rtc(path, checksum, output, receipt, receipt_sha):
    """Explicit one-shot commissioning write, or read-only verification after reboot."""
    # Use the normal committed-service checks before accessing the RTC.
    sample = sample_service(path, checksum, output)
    spec, release, _, _ = inputs(path, checksum)
    boot = sample['boot_id']
    result = {'hostname': spec['hostname'], 'boot_id': boot, 'service_profile_sha256': checksum,
              'action': 'set-readback' if receipt is None else 'postboot',
              'accepted': False, 'mutation_started': False, 'commands': []}
    destination = output / 'rtc.json'
    def persist():
        save(destination, result)
    persist()
    try:
        rtc = installed_rtc_worker(release)
        log = result['commands']
        packages = rtc.inventory(log)
        rtc.verify_utility(packages, log)
        def fake_clock_unit(name):
            raw = command(['/usr/bin/systemctl', 'show', name, '--no-pager',
                           '--property=LoadState,ActiveState'], output, allowed=(0, 4))
            return dict(line.split('=', 1) for line in raw.splitlines() if '=' in line)
        rtc.require_fake_clock_absent(packages, fake_clock_unit)
        rtc.rtc_identity(expected_dev=None)
        if receipt is None:
            rtc.synchronized_write(result, log, persist)
        else:
            protected(receipt)
            prior = c.bound_json(receipt, receipt_sha)
            if (prior.get('accepted') is not True or prior.get('action') != 'set-readback'
                    or prior.get('mutation_started') is not True or prior.get('hostname') != spec['hostname']
                    or prior.get('service_profile_sha256') != checksum or prior['boot_id'] == boot):
                raise ValueError('accepted same-host commissioning write from a previous boot required')
            uuid.UUID(prior['boot_id'])
            rtc.check_readback(prior['rtc_after'])
            result['commissioning_receipt_sha256'] = receipt_sha
            clock = rtc.command(['/usr/bin/timedatectl', 'show'], log)
            if 'LocalRTC=no\n' not in clock or 'NTPSynchronized=yes\n' not in clock:
                raise ValueError('UTC synchronized system required')
            result['rtc_after'] = rtc.read_rtc(log)
            rtc.check_readback(result['rtc_after'])
            raw = command(['/usr/bin/journalctl', '--quiet', '--no-pager', '--output=json',
                           '--boot=' + boot.replace('-', ''), '_TRANSPORT=kernel',
                           '--grep=rtc-rv3028', '--lines=30'], output)
            rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
            result['boot_clock_epoch'] = rtc.initialization_epoch(
                rows, boot, prior['rtc_after']['before_epoch'], result['rtc_after']['after_epoch'])
        if (Path('/proc/sys/kernel/random/boot_id').read_text().strip() != boot
                or unit(UNIT, output)['InvocationID'] != sample['sample']['service']['InvocationID']):
            raise ValueError('boot or time service changed during RTC check')
        result['accepted'] = True
        return result
    except BaseException as error:
        result['error'] = str(error)
        raise
    finally:
        persist()


def observe_stability(path, checksum, output):
    """Thirty-minute current-service observation; external acceptance is separate."""
    if os.geteuid() != 0:
        raise ValueError('root required for private daemon metadata')
    protected(output.parent)
    output.mkdir(mode=0o700)
    result = {'accepted': False, 'measurement_complete': False,
              'service_profile_sha256': checksum, 'started_epoch': time.time(),
              'samples': [], 'duration_seconds': 1800, 'interval_seconds': 30}
    save(output / 'result.json', result)
    start = time.monotonic()
    identity = None
    previous = None
    try:
        for slot in range(61):
            due = start + slot * 30
            time.sleep(max(0, due - time.monotonic()))
            began = time.monotonic()
            result['pending_slot'] = slot
            save(output / 'result.json', result)
            if began - due > 30 or (previous is not None and began - previous > 60):
                raise ValueError('stability sample deadline missed')
            if slot == 0:
                start = began  # Schedule from the first measured start, including its wake-up delay.
            sample = sample_service(path, checksum, output / f'sample-{slot:03d}')
            ended = time.monotonic()
            row = {'slot': slot, 'start_seconds': began - start,
                   'finish_seconds': ended - start, 'boot_id': sample['boot_id'],
                   'invocation': sample['sample']['service']['InvocationID']}
            result['samples'].append(row)
            save(output / 'result.json', result)
            current = (row['boot_id'], row['invocation'], sample['configuration'])
            if not sample['measurement_complete'] or ended - due > 60:
                raise ValueError('stability sample incomplete or late')
            if identity is not None and current != identity:
                raise ValueError('stability boot/service/configuration changed')
            identity = current
            previous = began
        if previous - start < result['duration_seconds']:
            raise ValueError('stability sample span too short')
        result.pop('pending_slot')
        result['measurement_complete'] = True
        return result
    except BaseException as error:
        result['error'] = str(error)
        raise
    finally:
        result['finished_epoch'] = time.time()
        save(output / 'result.json', result)


def guard_name(journal):
    return 'clockmaker-recovery-' + c.digest(str(journal.resolve()).encode())[:24]


def monotonic_property(path, interface, field, journal=None):
    raw = command(['/usr/bin/busctl', 'get-property', 'org.freedesktop.systemd1',
                   path, 'org.freedesktop.systemd1.' + interface, field], journal).split()
    if len(raw) != 2 or raw[0] != 't' or not raw[1].isdigit():
        raise ValueError('invalid native monotonic property: ' + field)
    return int(raw[1])


def recovery_timer_option(deadline, journal=None):
    if not math.isfinite(deadline) or deadline <= time.monotonic():
        raise ValueError('recovery deadline elapsed before arming')
    origin = monotonic_property('/org/freedesktop/systemd1', 'Manager',
                                'UserspaceTimestampMonotonic', journal)
    delay = math.ceil(deadline * 1_000_000) - origin
    if delay <= 0: raise ValueError('manager startup exceeds recovery deadline')
    # Whole seconds avoid transient-property serialization rounding early.
    return f'--on-startup={math.ceil(delay / 1_000_000)}s'


def recovery_timer_deadline(name, deadline, journal=None):
    # Names are generated by guard_name; escape the D-Bus unit path component.
    path = '/org/freedesktop/systemd1/unit/' + name.replace('-', '_2d') + '_2etimer'
    observed = monotonic_property(path, 'Timer', 'NextElapseUSecMonotonic', journal)
    result = {'expected_monotonic_us': math.ceil(deadline * 1_000_000),
              'observed_monotonic_us': observed}
    if journal is not None: save(journal / 'guard-deadline.json', result)
    if not 0 <= observed - result['expected_monotonic_us'] <= 1_000_000:
        raise ValueError('native recovery deadline mismatch: ' + json.dumps(result))
    return result


def arm_guard(journal, plan_hash):
    runner = journal / 'runner'
    runner.mkdir(mode=0o700)
    for name, source in (('clockmaker.py', Path(c.__file__)), ('clockmaker-service.py', Path(__file__))):
        atomic(runner / name, c.regular_bytes(source), 0o600)
    name = guard_name(journal)
    plan = c.bound_json(journal / 'recovery.json', plan_hash)
    deadline = plan['deadline_monotonic']
    option = recovery_timer_option(deadline, journal)
    # OnStartupSec stays anchored across reload; bind its native manager origin
    # rather than assuming boot/user-manager/container clock origins coincide.
    command(['/usr/bin/systemd-run', '--quiet', '--unit=' + name, option,
             '--timer-property=AccuracySec=1s', '--property=Type=oneshot',
             '--property=TimeoutStartSec=300s', '--property=UMask=0077',
             '/usr/bin/python3', '-I', '-B', str(runner / 'clockmaker.py'), 'expire-service',
             '--input', str(journal / 'recovery.json'), '--sha256', plan_hash], journal)
    if unit(name + '.timer', journal)['ActiveState'] != 'active':
        raise ValueError('independent recovery timer not active')
    recovery_timer_deadline(name, deadline, journal)


def disarm_guard(journal):
    # Never stop an already firing recovery service: it serializes against acceptance.
    name = guard_name(journal) + '.timer'
    if unit(name, journal).get('LoadState') != 'not-found':
        command(['/usr/bin/systemctl', 'stop', name], journal)


def read_plan(path, checksum):
    if os.geteuid() != 0: raise ValueError('service transaction requires root')
    protected(path); protected(path.parent / 'status.json')
    plan = c.bound_json(path, checksum)
    if plan['schema'] != 1 or plan['phase'] not in ('apply-configuration', 'activate', 'prove-recovery'):
        raise ValueError('invalid recovery plan')
    c.target_identity(plan['before']['hostname'])
    if Path('/proc/sys/kernel/random/boot_id').read_text().strip() != plan['before']['boot_id']:
        raise ValueError('recovery after reboot needs fresh assessment')
    return plan, json.loads(c.regular_bytes(path.parent / 'status.json'))


def restore_shm(journal, status):
    # Recovery operates on installed runtime state, even from controller sources.
    # Only release preparation compiles the native helper; never expect it beside
    # an imported Python source or the two-file independent recovery runner.
    access = load(startup_helper_path().with_name('shm-access.py')).FleetAccess(
        binary=Path('/usr/local/libexec/shm-access-native'))
    try:
        access.restore()
        if access.path.exists(): status['shm_restoration'] = access.read()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        status['shm_restoration_error'] = str(error)[:2000]
        save(journal/'status.json', status)
        raise
    finally:
        access.close()


def restore(journal, plan, status):
    if Path('/proc/sys/kernel/random/boot_id').read_text().strip() != plan['before']['boot_id']:
        raise ValueError('boot changed; manual recovery assessment required')
    protected(journal)
    service = unit(UNIT, journal)
    if service.get('DropInPaths') or unit(BOOTSTRAP, journal).get('DropInPaths'):
        raise ValueError('service override prevents recovery')
    if plan['phase'] == 'apply-configuration' and (service['ActiveState'] != 'inactive' or service['UnitFileState'] not in ('', 'disabled')):
        raise ValueError('restore activation before configuration')
    # Apply rollback restores only old/new bytes, never overwrites unrelated drift.
    for name, before in plan['before']['files'].items():
        current = c.snapshot(Path(DESTINATIONS[name]))
        if current != before and current != plan['after'][name]:
            raise ValueError('configuration drift prevents recovery: ' + name)
    backups = {}
    for name, before in plan['before']['files'].items():
        if before is not None:
            backups[name] = c.regular_bytes(journal / 'before' / name)
            if c.digest(backups[name]) != before['sha256']:
                raise ValueError('backup hash mismatch')
    if plan['phase'] in ('activate', 'prove-recovery'):
        try:
            runtime_evidence(journal, 'before-restoration', plan['spec'])
        except (OSError, ValueError) as error:
            status['runtime_export_error'] = str(error)[:500]
        command(['/usr/bin/systemctl', 'stop', UNIT], journal)
        c.require_stopped_daemons()
        command(['/usr/bin/systemctl', 'disable', UNIT], journal)
    for name, before in plan['before']['files'].items():
        target = Path(DESTINATIONS[name])
        if c.snapshot(target) == before: continue
        if before is None: target.unlink()
        else:
            atomic(target, backups[name], before['mode'], before['uid'], before['gid'])
    command(['/usr/bin/systemctl', 'daemon-reload'], journal)
    if plan['phase'] in ('activate', 'prove-recovery'):
        command(['/usr/bin/systemctl', 'enable' if plan['before']['bootstrap']['UnitFileState'] == 'enabled' else 'disable', BOOTSTRAP], journal)
        command(['/usr/bin/systemctl', 'start' if plan['before']['bootstrap']['ActiveState'] == 'active' else 'stop', BOOTSTRAP], journal)
        # The supervisor normally restores this after stopping its children.
        # Recover an interrupted supervisor too, without delaying bootstrap time.
        restore_shm(journal, status)
    if any(c.snapshot(Path(DESTINATIONS[n])) != v for n, v in plan['before']['files'].items()):
        raise ValueError('configuration restoration mismatch')
    service = unit(UNIT, journal); bootstrap = unit(BOOTSTRAP, journal)
    # Restore time first. An inactive unit needs no reset and may already have
    # been garbage-collected by systemd. Never ignore a genuine reset failure.
    if plan['phase'] in ('activate', 'prove-recovery') and service['ActiveState'] == 'failed':
        if service.get('MainPID') != '0' or service.get('ControlPID', '0') != '0':
            raise ValueError('failed service still has processes during recovery')
        command(['/usr/bin/systemctl', 'reset-failed', UNIT], journal)
        service = unit(UNIT, journal)
    if (service['ActiveState'] != 'inactive' or service['UnitFileState'] not in ('', 'disabled')
            or any(bootstrap[k] != plan['before']['bootstrap'][k] for k in ('ActiveState', 'UnitFileState'))):
        raise ValueError('service restoration mismatch')
    status['state'] = 'restored'
    # Preserve runtime data, including drift/statistics produced during a trial.
    status['retained_runtime_directories'] = [n for n, existed in plan['before']['directories'].items() if not existed and Path(n).exists()]
    save(journal / 'status.json', status)
    disarm_guard(journal)
    return status


def _execute(path, checksum, phase, state_path, state_hash, journal):
    if os.geteuid() != 0: raise ValueError('configuration/activation requires root')
    spec, release, content, account = inputs(path, checksum)
    before = c.bound_json(state_path, state_hash)
    if preflight(path, checksum, phase) != before: raise ValueError('service pre-state changed')
    protected(journal.parent)
    journal.mkdir(mode=0o700)
    (journal / 'before').mkdir(mode=0o700)
    for name, record in before['files'].items():
        if record:
            data = c.regular_bytes(Path(DESTINATIONS[name]))
            if c.digest(data) != record['sha256']: raise ValueError('backup changed')
            atomic(journal / 'before' / name, data)
    plan = {'schema': 1, 'phase': phase, 'before': before,
            'started_monotonic_us': int(time.monotonic()*1000000),
            'deadline_monotonic': time.monotonic() + RECOVERY_SECONDS[phase],
            'spec': spec, 'release': release,
            'nonce': secrets.token_hex(32),
            'after': {n: desired(n, data) for n, data in content.items()}}
    save(journal / 'recovery.json', plan)
    status = {'state': 'started', 'samples': []}
    save(journal / 'status.json', status)
    plan_hash = c.digest(c.regular_bytes(journal / 'recovery.json'))
    previous = {}
    def interrupted(signum, frame): raise InterruptedError('service operation interrupted')
    for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP): previous[sig] = signal.signal(sig, interrupted)
    try:
        if preflight(path, checksum, phase) != before: raise ValueError('pre-state changed during backup')
        arm_guard(journal, plan_hash)
        if phase == 'apply-configuration':
            for name, existed in before['directories'].items():
                if not existed:
                    target = Path(name)
                    uid, gid, mode = directory_metadata(name, account)
                    target.mkdir(mode=mode); os.chown(target, uid, gid); target.chmod(mode)
            for name, data in content.items():
                atomic(Path(DESTINATIONS[name]), data, plan['after'][name]['mode'])
            command(['/usr/bin/systemctl', 'daemon-reload'], journal)
            if any(c.snapshot(Path(DESTINATIONS[n])) != v for n, v in plan['after'].items()):
                raise ValueError('configuration readback mismatch')
            current_service = unit(UNIT, journal)
            if (current_service['ActiveState'] != 'inactive' or current_service['UnitFileState'] != 'disabled'
                    or any(unit(BOOTSTRAP, journal)[k] != before['bootstrap'][k]
                           for k in ('ActiveState', 'UnitFileState'))):
                raise ValueError('configuration application changed service state')
            status['state'] = 'configured_inactive'
        else:
            runtime_evidence(journal, 'before-start', spec)
            deadline = time.monotonic() + spec['health']['timeout_seconds']
            command(['/usr/bin/systemctl', 'stop', BOOTSTRAP], journal)
            if unit(BOOTSTRAP, journal)['ActiveState'] != 'inactive':
                raise ValueError('bootstrap did not stop')
            command(['/usr/bin/systemctl', 'start', UNIT], journal)
            if phase == 'prove-recovery':
                current = unit(UNIT, journal)
                if (current['ActiveState'] != 'active' or current['MainPID'] == '0'
                        or current['UnitFileState'] != 'disabled'):
                    raise ValueError('recovery proof requires a running, disabled trial service')
                installed(release)
                status.update(state='awaiting_recovery', service=current,
                              deadline_monotonic=plan['deadline_monotonic'],
                              precision_accepted=False)
                save(journal / 'status.json', status)
                return status  # Leave the same native guard armed; no client/commit challenge.
            consecutive = 0; invocation = None
            while time.monotonic() < deadline:
                try:
                    sample = health_sample(spec, journal)
                    current = sample['service']['InvocationID']
                    consecutive = consecutive + 1 if current == invocation else 1
                    invocation = current
                except (PermanentHealthError, InterruptedError):
                    raise  # The outer handler records the cause and restores immediately.
                except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
                    sample = {'error': str(error), 'epoch': time.time()}; consecutive = 0
                status['samples'].append(sample); save(journal / 'status.json', status)
                if consecutive >= spec['health']['consecutive_samples'] and time.monotonic() < deadline: break
                time.sleep(min(spec['health']['interval_seconds'], max(0, deadline - time.monotonic())))
            else: raise ValueError('activation health deadline exceeded')
            installed(release)
            runtime_evidence(journal, 'converged', spec)
            status.update(state='awaiting_acceptance', final=status['samples'][-1])
            challenge = {'schema': 1, 'hostname': spec['hostname'],
                         'endpoints': [spec['health']['ipv4'], spec['health']['ipv6']],
                         'client': spec['client'], 'nonce': plan['nonce'],
                         'boot_id': before['boot_id'], 'invocation': invocation,
                         'checker_sha256': release['files']['usr/local/libexec/check-time-client.py']['sha256']}
            save(journal / 'client-challenge.json', challenge)
        if phase == 'apply-configuration':
            save(journal / 'completion.json', status)
        save(journal / 'status.json', status)
        if phase == 'apply-configuration':
            try: disarm_guard(journal)
            except (OSError, ValueError, subprocess.SubprocessError) as error:
                status['timer_cleanup_error'] = str(error); save(journal / 'status.json', status)
        return status
    except BaseException as error:
        status['error'] = str(error); status['state'] = 'recovery_required'
        save(journal / 'status.json', status)
        try: restore(journal, plan, status)
        except BaseException as recovery_error:
            status.update(state='manual_recovery_required', recovery_error=str(recovery_error))
            save(journal / 'status.json', status)
        raise
    finally:
        for sig, handler in previous.items(): signal.signal(sig, handler)


def _recover(path, checksum, completed=False, automatic=False):
    plan, status = read_plan(path, checksum); journal = path.parent
    if automatic and status['state'] in ('active_enabled', 'configured_inactive', 'restored'):
        disarm_guard(journal)
        return status
    if automatic and time.monotonic() < plan['deadline_monotonic']:
        raise ValueError('automatic recovery deadline not reached')
    if completed:
        if status['state'] not in ('active_enabled', 'configured_inactive'):
            raise ValueError('completed restoration requires completed transaction')
        request = journal / 'restoration.json'
        if request.exists(): raise ValueError('restoration already requested; inspect recovery state')
        save(request, {'plan_sha256': checksum, 'completion': status})
    elif status['state'] not in ('started', 'awaiting_acceptance', 'awaiting_recovery', 'recovery_required', 'manual_recovery_required'):
        raise ValueError('completed operation needs explicit restore-service')
    status['state'] = 'recovery_required'; save(journal / 'status.json', status)
    try: return restore(journal, plan, status)
    except BaseException as error:
        status.update(state='manual_recovery_required', recovery_error=str(error))
        save(journal / 'status.json', status)
        raise


def check_client(path, checksum):
    challenge = c.bound_json(path, checksum)
    if challenge['schema'] != 1: raise ValueError('client challenge schema')
    identity = os.uname()
    if identity.sysname != 'Linux' or identity.nodename != challenge['client']['hostname']:
        raise ValueError('wrong independent client identity/platform')
    checker_path = Path(__file__).with_name('check-time-client.py')
    if not checker_path.exists(): checker_path = Path('/usr/local/libexec/check-time-client.py')
    if c.digest(c.regular_bytes(checker_path)) != challenge['checker_sha256']:
        raise ValueError('client checker hash mismatch')
    result = load(checker_path).check(challenge, checksum)
    for key in ('ipv4', 'ipv6'):
        if result['observations'][key]['local_address'] != challenge['client'][key]:
            raise ValueError('unexpected client source address')
    result.update(client=challenge['client'], nonce=challenge['nonce'],
                  boot_id=challenge['boot_id'], invocation=challenge['invocation'])
    return result


def accept(path, checksum, result_path, result_hash):
    with lifecycle_lock():
        plan, status = read_plan(path, checksum); journal = path.parent
        if plan['phase'] != 'activate' or status['state'] != 'awaiting_acceptance':
            raise ValueError('acceptance requires a pending trial')
        if time.monotonic() > plan['deadline_monotonic'] - ACCEPTANCE_MARGIN_SECONDS:
            raise ValueError('insufficient acceptance/recovery margin; recover before proceeding')
        result = c.bound_json(result_path, result_hash)
        if (result.get('target') != plan['spec']['hostname'] or result.get('client') != plan['spec']['client']
                or result.get('nonce') != plan['nonce'] or result.get('boot_id') != plan['before']['boot_id']
                or result.get('invocation') != status['final']['service']['InvocationID']
                or result.get('spec_sha256') != c.digest(c.regular_bytes(journal / 'client-challenge.json'))
                or result.get('checks') != {'ipv4': True, 'ipv6': True, 'queries_denied': True, 'mdns': True}
                or not -5 <= time.time() - result.get('epoch', 0) <= 120):
            raise ValueError('fresh bound external acceptance required')
        for key in ('ipv4', 'ipv6'):
            if result['observations'][key]['local_address'] != plan['spec']['client'][key]:
                raise ValueError('external source mismatch')
        if unit(guard_name(journal) + '.timer', journal)['ActiveState'] != 'active':
            raise ValueError('independent recovery protection missing')
        installed(plan['release'])
        if any(c.snapshot(Path(DESTINATIONS[n])) != v for n, v in plan['after'].items()):
            raise ValueError('configuration drift before acceptance')
        try:
            sample = health_sample(plan['spec'], journal)
            if sample['service']['InvocationID'] != status['final']['service']['InvocationID']:
                raise ValueError('service invocation changed')
            save(journal / 'client-result.json', result)
            command(['/usr/bin/systemctl', 'disable', BOOTSTRAP], journal)
            command(['/usr/bin/systemctl', 'enable', UNIT], journal)
            final = health_sample(plan['spec'], journal)
            if (final['service']['UnitFileState'] != 'enabled' or final['service']['InvocationID'] != sample['service']['InvocationID']
                    or time.monotonic() >= plan['deadline_monotonic']):
                raise ValueError('activation persistence mismatch')
            status.update(state='active_enabled', final=final, client_result_sha256=result_hash)
            save(journal / 'completion.json', status)
            save(journal / 'status.json', status)
        except BaseException as error:
            status.update(state='recovery_required', error=str(error)); save(journal / 'status.json', status)
            try: restore(journal, plan, status)
            except BaseException as recovery_error:
                status.update(state='manual_recovery_required', recovery_error=str(recovery_error)); save(journal / 'status.json', status)
            raise
        # Committed state precedes cancellation. A racing timer sees the commit and exits.
        try: disarm_guard(journal)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            status['timer_cleanup_error'] = str(error); save(journal / 'status.json', status)
        return status


@contextmanager
def lifecycle_lock(wait=False):
    path = Path('/run/clockmaker-service.lock')
    protected(path, missing=True)
    fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_uid != 0 or info.st_mode & 0o077:
            raise ValueError('private regular lifecycle lock required')
        deadline = time.monotonic() + 90
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if not wait or time.monotonic() >= deadline: raise
                time.sleep(1)
        yield
    finally:
        os.close(fd)


def execute(path, checksum, phase, state_path, state_hash, journal):
    if phase not in ('apply-configuration', 'activate', 'prove-recovery'):
        raise ValueError('unsupported service operation')
    with lifecycle_lock():
        return _execute(path, checksum, phase, state_path, state_hash, journal)


def recover(path, checksum, completed=False, automatic=False):
    with lifecycle_lock(wait=automatic):
        return _recover(path, checksum, completed, automatic)
