#!/usr/bin/python3
"""Render clockmaker's existing input schemas from policy and native observations.

No installation, service start, receiver access or historical evidence dependency.
"""
import argparse
import grp
import importlib.util
import json
import os
from pathlib import Path
import pwd
import re
import subprocess
import sys
import sysconfig


spec = importlib.util.spec_from_file_location('clockmaker', Path(__file__).with_name('clockmaker.py'))
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
pps_spec = importlib.util.spec_from_file_location('pps_startup', Path(__file__).with_name('pps-startup.py'))
pps = importlib.util.module_from_spec(pps_spec)
pps_spec.loader.exec_module(pps)


def policy(path, checksum):
    value = c.bound_json(path, checksum)
    if set(value) != {'schema', 'hostname', 'recipe', 'ntp_template', 'unit', 'interface',
                      'ipv4', 'ipv6', 'client', 'ntp_user', 'ntp_group', 'upstreams'} or value['schema'] != 1:
        raise ValueError('closed fleet input policy required')
    if not re.fullmatch(r'[a-zA-Z0-9_.-]{1,15}', value['interface']):
        raise ValueError('explicit interface required')
    c.target_identity(value['hostname'])
    return value


def bound_file(base, value):
    raw = c.regular_bytes(base / value['path'])
    if c.digest(raw) != value['sha256']:
        raise ValueError('policy file digest mismatch')
    return raw


def write(path, value):
    raw = (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()
    with path.open('xb') as stream:
        stream.write(raw)
    path.chmod(0o600)
    return c.digest(raw)


def host_inputs(path, checksum, output):
    value = policy(path, checksum)
    recipe_raw = bound_file(path.parent, value['recipe'])
    return observed_build_host(value['hostname'], recipe_raw, output)


def observed_build_host(hostname, recipe_raw, output):
    recipe = json.loads(recipe_raw)
    required = sorted(set(recipe['build_roots']) | {'python3', 'libc6', 'binutils', 'gcc', 'g++', 'make'})
    if any(not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*', name) for name in required):
        raise ValueError('invalid prerequisite package name')
    raw = subprocess.check_output(['/usr/bin/dpkg-query', '-W',
        '-f=${binary:Package}\t${Version}\t${db:Status-Abbrev}\n', *required],
        env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C'}, timeout=20).decode()
    packages = {}
    for line in raw.splitlines():
        name, version, state = line.split('\t')
        if not state.startswith('ii') or name in packages or not version:
            raise ValueError('missing or ambiguous installed package')
        packages[name] = version
    for name in required:
        if sum(key.split(':')[0] == name for key in packages) != 1:
            raise ValueError('missing or ambiguous prerequisite: ' + name)
    directory = sysconfig.get_path('purelib')
    if not directory.startswith('/usr/local/lib/'):
        raise ValueError('native Python local module directory required')
    result = {'schema': 1, 'hostname': hostname,
              'recipe': {'path': 'recipe.json', 'sha256': c.digest(recipe_raw)},
              'packages': packages, 'python': {'executable': '/usr/bin/python3',
                  'version': list(sys.version_info[:2]), 'module_directory': directory}}
    output.mkdir(mode=0o700)
    (output / 'recipe.json').write_bytes(recipe_raw)
    (output / 'recipe.json').chmod(0o600)
    checksum = write(output / 'host.json', result)
    return {'path': str(output / 'host.json'), 'sha256': checksum, 'installed': False}


def service_inputs(path, checksum, release_path, release_sha, pair_path, pair_sha,
                   leap_path, leap_sha, output):
    value = policy(path, checksum)
    release = c.read_release(release_path, release_sha)
    paired = c.bound_json(pair_path, pair_sha)
    boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    if (release['hostname'] != value['hostname'] or paired.get('release_sha256') != release_sha
            or paired.get('boot') != boot or paired.get('observed') is not True
            or paired.get('cleanup_complete') is not True or paired.get('error') is not None):
        raise ValueError('complete same-boot pairing for this release required')
    evidence = paired['pairing']
    if evidence.get('observed') is not True:
        raise ValueError('correlated pairing required')
    units = {}
    for name, device in (('TOFF', '/dev/serial0'), ('PPS', '/dev/pps0')):
        row = evidence['sources'][name]
        if (row['device'] != device or row['matching_samples'] < 60
                or not re.fullmatch(r'NTP[0-9]+', row['unit'])):
            raise ValueError('independent device/SHM correlation required')
        units[name] = row['unit']
    if len(set(units.values())) != 2:
        raise ValueError('distinct SHM sources required')
    ntp = bound_file(path.parent, value['ntp_template']).decode()
    for token, replacement in (('@INTERFACE@', value['interface']),
                               ('@TOFF_UNIT@', units['TOFF'][3:]), ('@PPS_UNIT@', units['PPS'][3:])):
        if ntp.count(token) != 1:
            raise ValueError('one explicit template token required: ' + token)
        ntp = ntp.replace(token, replacement)
    configured_upstreams = re.findall(r'^server (\S+) nts iburst$', ntp, re.MULTILINE)
    if configured_upstreams != value['upstreams'] or len(set(configured_upstreams)) != 3:
        raise ValueError('three policy-bound NTS upstreams required')
    unit = bound_file(path.parent, value['unit'])
    leap = c.regular_bytes(leap_path)
    if c.digest(leap) != leap_sha:
        raise ValueError('leapfile digest mismatch')
    uid = pwd.getpwnam(value['ntp_user']).pw_uid
    gid = grp.getgrnam(value['ntp_group']).gr_gid
    if not uid or not gid:
        raise ValueError('non-root NTP account required')
    files = {'ntp.conf': ntp.encode(), 'timeservice.service': unit, 'leap-seconds.list': leap}
    configuration = {'schema': 1, 'hostname': value['hostname'],
        'ntp_config': {'path': 'ntp.conf', 'sha256': c.digest(files['ntp.conf'])},
        'unit': {'path': 'timeservice.service', 'sha256': c.digest(unit)},
        'leapfile': {'path': 'leap-seconds.list', 'sha256': leap_sha},
        'timeservice': {'uart_device': '/dev/serial0',
            'gpsd': ['/usr/local/sbin/gpsd', '-b', '-N', '-n', '-s', '115200', '/dev/serial0', '/dev/pps0'],
            'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m', '-c', '/etc/ntp.conf',
                     '-u', value['ntp_user'] + ':' + value['ntp_group']],
            'pps_startup': dict(pps.FLEET_POLICY),
            'pps_upstreams': configured_upstreams,
            'startup_gate': {'acquisition_policy': 'wait', 'timeout_seconds': 30,
                            'matching_samples_per_source': 5, 'units': units}}}
    service = {'schema': 1, 'hostname': value['hostname'],
        'release': {'path': str(release_path.resolve()), 'sha256': release_sha},
        'configuration': {'path': 'configuration.json', 'sha256': ''},
        'health': {'timeout_seconds': 1800, 'interval_seconds': 30, 'consecutive_samples': 3,
                   'offset_ms': 5, 'jitter_ms': 1,
                   'peers': ['SHM(' + units[k][3:] + ')' for k in ('TOFF', 'PPS')] + configured_upstreams,
                   'ipv4': value['ipv4'], 'ipv6': value['ipv6'],
                   'credentials': {'gpsd': paired['credentials'], 'ntpd': {'uid': [uid]*4, 'gid': [gid]*4}}},
        'client': value['client']}
    return publish_service_inputs(configuration, service, release, release_path, release_sha,
        files, output, {'policy_sha256': checksum, 'pairing_sha256': pair_sha,
                        'boot': boot, 'production_accepted': False})


def publish_service_inputs(config, service, release, release_path, release_sha, content,
                           output, provenance):
    """Validate both generation paths through live admission's contract before writing."""
    service['release'] = {'path': os.path.relpath(release_path.resolve(), output.resolve()),
                          'sha256': release_sha}
    service['configuration'] = {'path': 'configuration.json', 'sha256': ''}
    content['ntpsec-timeservice.json'] = (json.dumps(config['timeservice'], indent=2) + '\n').encode()
    c.service_module().validate_service_profile(service, release, config, content)
    output.mkdir(mode=0o700)
    for key, name in (('ntp_config', 'ntp.conf'), ('unit', 'timeservice.service'),
                      ('leapfile', 'leap-seconds.list')):
        (output / name).write_bytes(content[name])
        (output / name).chmod(0o600)
        config[key]['path'] = name
    config_sha = write(output / 'configuration.json', config)
    service['configuration']['sha256'] = config_sha
    service_sha = write(output / 'service.json', service)
    write(output / 'provenance.json', provenance)
    return {'configuration_sha256': config_sha, 'service_sha256': service_sha,
            'output': str(output), 'installed': False}


def refresh_service_inputs(service_path, service_sha, config_path, config_sha,
                           release_path, release_sha, output, previous_release_path):
    """Refresh startup policy from bound installed inputs, without new pairing."""
    service = c.bound_json(service_path, service_sha)
    config, content = c.configuration_inputs(config_path, config_sha)
    release = c.read_release(release_path, release_sha)
    previous = c.read_release(previous_release_path, service['release']['sha256'])
    startup_update = release.get('update_kind') == 'cli-and-startup'
    selected = {'usr/local/bin/clockmaker.py', 'usr/local/bin/clockmaker-service.py'}
    if startup_update:
        selected.update('usr/local/libexec/' + name for name in c.STARTUP_UPDATE_HELPERS)
        selected.update(c.SHM_PAYLOADS)
    allowed = c.startup_additions(previous) if startup_update else set()
    selected.update(allowed)
    for name in allowed - c.SHM_PAYLOADS:
        record = release['files'].get(name, {})
        source = Path(__file__).with_name(Path(name).name)
        if record != {'type': 'file', 'mode': 0o755, 'sha256': c.digest(c.regular_bytes(source))}:
            raise ValueError('unbound legacy startup addition')
    if (set(previous['files']) - set(release['files']) or
            set(release['files']) - set(previous['files']) - allowed or
            any(previous['files'].get(name) != record for name, record in release['files'].items()
                if name not in selected)):
        raise ValueError('changed receiver/runtime payload requires fresh qualification')
    if (set(service) != {'schema', 'hostname', 'release', 'configuration', 'health', 'client'}
            or service['schema'] != 1
            or service['configuration']['sha256'] != config_sha
            or release.get('previous_release_sha256') != service['release']['sha256']
            or release.get('update_kind') not in ('cli-only', 'cli-and-startup')
            or not (previous['hostname'] == release['hostname'] == config['hostname'] == service['hostname'])):
        raise ValueError('bound installed service/configuration and helper update required')
    upstreams = re.findall(r'^server (\S+) nts iburst$', content['ntp.conf'].decode(), re.MULTILINE)
    runtime = config['timeservice']
    if startup_update:
        runtime['pps_startup'] = dict(pps.FLEET_POLICY)
        runtime['pps_upstreams'] = upstreams
    return publish_service_inputs(config, service, release, release_path, release_sha,
        content, output, {'previous_service_sha256': service_sha,
        'previous_configuration_sha256': config_sha, 'release_sha256': release_sha,
        'mapping_preserved': True, 'native_admission_required': True, 'production_accepted': False})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['host', 'service', 'refresh-service'])
    parser.add_argument('--policy', type=Path)
    parser.add_argument('--sha256')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--previous-release', type=Path)
    for name in ('release', 'pairing', 'leapfile', 'previous-service', 'configuration'):
        parser.add_argument('--' + name, type=Path)
        parser.add_argument('--' + name + '-sha256')
    args = parser.parse_args()
    refresh = [args.previous_service, args.previous_service_sha256,
               args.configuration, args.configuration_sha256, args.release, args.release_sha256]
    if args.kind == 'refresh-service':
        if (args.previous_release is None or any(item is None for item in refresh) or any(item is not None for item in
                (args.policy, args.sha256, args.pairing, args.pairing_sha256,
                 args.leapfile, args.leapfile_sha256))):
            parser.error('refresh-service requires only previous-service, configuration, release and their hashes')
        print(json.dumps(refresh_service_inputs(*refresh, args.output, args.previous_release), sort_keys=True))
        return
    if args.previous_release is not None or args.policy is None or args.sha256 is None or any(item is not None for item in refresh[:4]):
        parser.error('host/service require policy and hash; previous-service/configuration apply only to refresh-service')
    additional = [args.release, args.release_sha256, args.pairing, args.pairing_sha256,
                  args.leapfile, args.leapfile_sha256]
    if args.kind == 'host':
        if any(item is not None for item in additional):
            parser.error('release/pairing/leapfile apply only to service inputs')
        result = host_inputs(args.policy, args.sha256, args.output)
    else:
        if any(item is None for item in additional):
            parser.error('service inputs require release, pairing, leapfile and their hashes')
        result = service_inputs(args.policy, args.sha256, *additional, args.output)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
