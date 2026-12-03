#!/usr/bin/python3
"""Read-only commissioning predicates; callers retain observations before checking.

These checks neither execute commands nor grant authority. Native evidence and
current-operation identity are inputs, never historical installation prerequisites.
"""
import argparse
import configparser
import hashlib
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


class HTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.document = False

    def handle_decl(self, decl):
        self.document |= decl.lower() == 'doctype html'

    def handle_starttag(self, tag, attrs):
        self.document |= tag == 'html'


def http(body, status, kind, expected_sha256=None):
    require(status == 200, f'HTTP status {status}, expected 200')
    if kind == 'png':
        require(body.startswith(b'\x89PNG\r\n\x1a\n'), 'missing PNG signature')
    elif kind == 'html':
        parsed = HTML()
        parsed.feed(body.decode('utf-8'))
        require(parsed.document, 'missing HTML document declaration/root')
    else:
        raise ValueError('unsupported response kind')
    if expected_sha256 is not None:
        import hashlib
        require(hashlib.sha256(body).hexdigest() == expected_sha256,
                'restored response differs from retained generation')


def authentication_denied(result, destination):
    # Method lists vary with sshd policy. A network/host-key failure is not denial.
    require(result['returncode'] == 255 and not result['stdout'], 'not SSH denial')
    pattern = re.escape(destination) + r': Permission denied \([a-zA-Z0-9,-]+\)\.'
    require(re.fullmatch(pattern, result['stderr'].strip()) is not None,
            'authentication denial not established')


def units_absent(result):
    require(result['returncode'] in (0, 1) and not result['stdout'].strip()
            and not result['stderr'].strip(), 'owned units remain or listing failed')


def munin_selection(command, response, host, expected):
    require(command == 'list ' + host, 'explicit native Munin host required')
    require(set(response.split()) == set(expected), 'Munin selection differs')


def supervision(observed, config):
    """GPSD/NTP belong to the accepted timeservice supervisor, not vendor units."""
    for service in ('timeservice.service', 'munin-node.service', 'cron.service'):
        require(observed['services'].get(service) == 'active',
                'required service inactive or unmeasured: ' + service)
    for component in ('gpsd', 'ntpd'):
        processes = [p for p in observed['processes'] if p['comm'] == component]
        require(len(processes) == 1, 'missing or duplicate supervised ' + component)
        process = processes[0]
        require(process['exe'] == config[component][0] and
                process['cgroup'].strip() == '0::/system.slice/timeservice.service',
                'unexpected executable or supervisor for ' + component)


def native_success(rows, boot, unit, invocation):
    require(re.fullmatch(r'[0-9a-f]{32}', invocation) is not None,
            'invalid invocation identity')
    scoped = [r for r in rows if r.get('UNIT') == unit and
              r.get('INVOCATION_ID') == invocation]
    require(bool(scoped), 'missing native invocation journal')
    require(all(r.get('_BOOT_ID') == boot.replace('-', '') for r in scoped),
            'native invocation boot mismatch')
    completed = [r for r in scoped if 'JOB_RESULT' in r]
    require(len(completed) == 1 and completed[0]['JOB_RESULT'] == 'done',
            'missing, duplicate or failed native completion')
    # Inactive oneshots may be garbage-collected. Do not require a retained
    # ExecMainCode/InvocationID from systemctl show after their completion.


def fresh_spool(observed, admitted_boot, reader_gid, now):
    require(observed['boot_id'] == admitted_boot, 'spool boot changed')
    for key in ('mtime_epoch', 'observed_epoch'):
        require(type(observed[key]) in (int, float) and math.isfinite(observed[key]),
                'invalid spool timestamp')
    require(observed['uid'] == 0 and observed['gid'] == reader_gid
            and observed['mode'] == 0o640 and observed['regular'] is True
            and observed['nlink'] == 1 and 0 < observed['bytes'] <= 140 * 1024**2,
            'unexpected spool metadata')
    # Commissioning margin, not a replacement/extension of serve()'s 600s cutoff.
    require(0 <= now - observed['observed_epoch'] <= 60
            and -30 <= now - observed['mtime_epoch'] <= 120,
            'spool prime or observation too old for timer activation')


# Approved UTC schedules. The default preserves the serving peer's existing CLI.
SCHEDULES = {
    'j2-svntp1': ('ntpviz-render', 0, 3),
    'j2-svntp': ('ntpviz-render-j2-svntp', 30, 33),
}


def check_bundle(bundle, profile):
    """Before contact, check the bound helper, deployed profile and timer inputs."""
    members = json.loads((bundle / 'assembly-integrity.json').read_bytes())['members']

    def bound(name):
        path = bundle / name
        raw = path.read_bytes()
        require(hashlib.sha256(raw).hexdigest() == members[name], 'bundle digest mismatch: ' + name)
        return raw

    helper = 'inputs/homelab-ntp/ntpsec/ntpviz/acceptance.py'
    require((bundle / helper).resolve() == Path(__file__).resolve(), 'use the bundled acceptance CLI')
    bound(helper)
    root = 'inputs/homelab-ntp/ntpsec/ntpviz/'
    permanent = root + 'permanent/'
    instance_dir = permanent if profile == 'j2-svntp1' else permanent + profile + '/'
    bound(permanent + 'instance.py')
    bound(root + 'publication.py')
    rows = json.loads(bound('publication-manifest.json'))
    render, spool_min, render_min = SCHEDULES[profile]
    for role, unit, minute in [('node', 'ntpviz-spool', spool_min), ('master', render, render_min)]:
        target = '/etc/systemd/system/' + unit + '.timer'
        row, = [r for r in rows if r['host'] == role and r['target'] == target]
        raw = bound(row['source'])
        require(hashlib.sha256(raw).hexdigest() == row['sha256'], 'timer publication digest mismatch')
        require(raw == bound(instance_dir + unit + '.timer'), 'timer differs from installer input')
        service_target = '/etc/systemd/system/' + unit + '.service'
        service, = [r for r in rows if r['host'] == role and r['target'] == service_target]
        service_dir = permanent if role == 'node' else instance_dir
        service_bytes = bound(service['source'])
        require(service_bytes == bound(service_dir + unit + '.service') and
                hashlib.sha256(service_bytes).hexdigest() == service['sha256'],
                'service differs from installer input')
        parser = configparser.ConfigParser(interpolation=None)
        parser.read_string(raw.decode())
        timer = parser['Timer']
        require(timer['OnCalendar'] == f'*-*-* *:{minute:02}:00 UTC'
                and timer['Unit'] == unit + '.service' and timer['Persistent'] == 'false',
                'timer input disagrees with selected profile')
    config_target = '/etc/ntpviz.json' if profile == 'j2-svntp1' else '/etc/ntpviz-j2-svntp.json'
    row, = [r for r in rows if r['host'] == 'master' and r['target'] == config_target]
    raw = bound(row['source'])
    config_name = 'svmf.json' if profile == 'j2-svntp1' else 'master-profile.json'
    require(raw == bound(instance_dir + config_name) and
            hashlib.sha256(raw).hexdigest() == row['sha256'] and json.loads(raw)['node'] == profile,
            'wrong render configuration')


def scheduled_cycles(cycles, start_epoch, end_epoch, master_boot, node_boot, profile="j2-svntp1"):
    """Assess already-correlated native calendar records, not timer enablement.

    Each row retains the native invocation, its UTC calendar epoch and summary.
    The caller must preserve the journal/timer evidence establishing that origin.
    This is one acceptance gate, not DNS/browser/monitoring acceptance.
    """
    render, _, render_min = SCHEDULES[profile]
    render_unit = render + '.service'
    require(end_epoch - start_epoch >= 86400, 'less than 24 hours observed')
    require(len(cycles) == 24, '24 calendar cycles required')
    seen = set()
    slots = []
    for cycle in cycles:
        invocation = cycle['invocation']
        require(re.fullmatch(r'[0-9a-f]{32}', invocation) is not None
                and invocation not in seen, 'duplicate or invalid invocation')
        seen.add(invocation)
        slot = cycle['calendar_epoch']
        require(type(slot) is int and slot % 3600 == render_min * 60
                and start_epoch <= slot < end_epoch, 'invalid calendar boundary')
        slots.append(slot)
        native_success(cycle['journal'], master_boot, render_unit, invocation)
        summary = cycle['summary']
        require(summary['input'].get('hostname') == profile, 'wrong source hostname')
        native = [r for r in cycle['journal'] if r.get('UNIT') == render_unit
                  and r.get('INVOCATION_ID') == invocation]
        native_start = min(int(r['__REALTIME_TIMESTAMP']) for r in native) / 1000000
        native_end = next(int(r['__REALTIME_TIMESTAMP']) for r in native
                          if r.get('JOB_RESULT') == 'done') / 1000000
        require(native_start <= summary['started_epoch']
                <= summary['finished_epoch'] <= native_end,
                'summary does not belong to native invocation interval')
        require(summary['success'] is True and summary['cleanup_ok'] is True,
                'failed cycle or cleanup')
        require(summary['boot_id'] == master_boot and summary['source_boot_id'] == node_boot,
                'cycle boot continuity failed')
        require(slot <= summary['started_epoch'] < slot + 3600
                and summary['started_epoch'] <= summary['finished_epoch'] <= end_epoch,
                'summary outside calendar slot or observation')
        require(0 <= summary['elapsed_seconds'] <= 300
                and 0 <= summary['memory_peak_bytes'] <= 512 * 1024**2,
                'publication time or memory gate failed')
        require(summary['accounting']['complete'] is True,
                'complete final storage measurement missing')
        require(summary['resource_admission']['accepted'] is True,
                'native resource admission missing')
        require(-30 <= summary['started_epoch'] - summary['input']['captured_epoch'] <= 600,
                'source capture outside freshness bound')
    require(sorted(slots) == list(range(min(slots), min(slots) + 86400, 3600)),
            'duplicate or missing hourly slot')


def timer_definition(properties, monotonic, unit, calendar, profile="j2-svntp1"):
    """systemctl omits an empty monotonic array; use the explicit D-Bus value."""
    render, spool_min, render_min = SCHEDULES[profile]
    calendars = {'ntpviz-spool': f'*-*-* *:{spool_min:02}:00', render: f'*-*-* *:{render_min:02}:00'}
    require(unit in calendars and calendar == calendars[unit], 'unexpected timer/calendar')
    values = dict(line.split('=', 1) for line in properties.splitlines() if '=' in line)
    require(values['FragmentPath'] == '/etc/systemd/system/' + unit + '.timer'
            and values['DropInPaths'] == '' and values['Persistent'] == 'no',
            'timer definition differs')
    require('OnCalendar=' + calendar + ' UTC' in values['TimersCalendar']
            and monotonic.strip() == 'a(stt) 0', 'unexpected calendar/monotonic trigger')


def closeout(master_journal, node_journal, summaries, start_epoch, end_epoch,
             master_boot, node_boot, profile="j2-svntp1"):
    """Correlate all native starts and summaries; never discard failed/extra runs.

    Timer definition/trigger captures and operator browser acceptance remain
    separate gates. These records alone do not prove who requested a start.
    """
    require(end_epoch - start_epoch == 86400, 'exact 24-hour interval required')

    # systemd's documented "unit starting" identifier, as retained on both hosts.
    def native_starts(rows, unit):
        return [r for r in rows if r.get('UNIT') == unit and
                r.get('MESSAGE_ID') == '7d4958e842da4a758f6c1cdc7b36dcc5' and
                start_epoch <= int(r['__REALTIME_TIMESTAMP']) / 1000000 < end_epoch]

    render, spool_min, render_min = SCHEDULES[profile]
    render_unit = render + '.service'
    master = native_starts(master_journal, render_unit)
    node = native_starts(node_journal, 'ntpviz-spool.service')
    require(len(master) == len(node) == 24, 'missing or extra native start')
    selected = [s for s in summaries if start_epoch <= s['started_epoch'] < end_epoch]
    require(len(selected) == 24, 'missing or extra run summary')
    cycles, used = [], set()
    for entry in master:
        invocation = entry['INVOCATION_ID']
        begin = int(entry['__REALTIME_TIMESTAMP']) / 1000000
        slot = int(begin // 3600) * 3600 + render_min * 60
        native_success(master_journal, master_boot, render_unit, invocation)
        finish = next(int(r['__REALTIME_TIMESTAMP']) / 1000000 for r in master_journal
                      if r.get('UNIT') == render_unit and
                      r.get('INVOCATION_ID') == invocation and r.get('JOB_RESULT') == 'done')
        matches = [(i, s) for i, s in enumerate(selected)
                   if begin <= s['started_epoch'] <= s['finished_epoch'] <= finish]
        require(len(matches) == 1 and matches[0][0] not in used,
                'missing, duplicate or reused summary correlation')
        index, summary = matches[0]
        used.add(index)
        sources = [r for r in node if slot - (render_min - spool_min) * 60 <= int(r['__REALTIME_TIMESTAMP']) / 1000000 < slot]
        require(len(sources) == 1, 'missing or extra paired spool')
        source = sources[0]
        native_success(node_journal, node_boot, 'ntpviz-spool.service', source['INVOCATION_ID'])
        source_finish = next(int(r['__REALTIME_TIMESTAMP']) / 1000000 for r in node_journal
                             if r.get('UNIT') == 'ntpviz-spool.service' and
                             r.get('INVOCATION_ID') == source['INVOCATION_ID'] and r.get('JOB_RESULT') == 'done')
        require(int(source['__REALTIME_TIMESTAMP']) / 1000000 <= summary['input']['captured_epoch'] <= source_finish <= begin,
                'capture not from the paired completed spool')
        cycles.append(dict(invocation=invocation, calendar_epoch=slot,
                           journal=master_journal, summary=summary))
    scheduled_cycles(cycles, start_epoch, end_epoch, master_boot, node_boot, profile)
    return dict(cycles=24, first_slot=min(c['calendar_epoch'] for c in cycles),
                last_slot=max(c['calendar_epoch'] for c in cycles))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('check', choices=['supervision', 'authentication-denied', 'units-absent', 'check-bundle',
                                        'munin-selection', 'native-success', 'fresh-spool', 'scheduled-cycles', 'closeout', 'timer-definition'])
    parser.add_argument('--profile', choices=SCHEDULES)
    parser.add_argument('--input', type=Path, required=True)
    args = parser.parse_args()
    # JSON contains named arguments to the selected pure predicate. Keep it with
    # the command record, including timestamps/boot and raw command status.
    if args.check == 'check-bundle':
        if not args.profile:
            parser.error('check-bundle requires --profile')
        check_bundle(args.input, args.profile)
        print(json.dumps({'accepted': True, 'profile': args.profile}))
        return
    values = json.loads(args.input.read_text())
    if args.profile:
        require('profile' not in values, 'profile supplied twice')
        values['profile'] = args.profile
    result = globals()[args.check.replace('-', '_')](**values)
    print(json.dumps({'check': args.check, 'accepted': True, **({'result': result} if result is not None else {})}))


if __name__ == '__main__':
    main()
