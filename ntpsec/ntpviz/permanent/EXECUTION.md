# Coordinated permanent ntpviz operation

Operator-executed native runbook. Execute only its sealed revision under approval
covering the four named hosts, ordinary scheduled contact transitions and recovery.
No consumed trial is an input implementation or reusable invocation. The
[permanent contract](../PERMANENT.md) supplies the approved limits and ownership.
The execution bundle supplies exact publication rows, contact set, host keys and
DNS owner transaction. A private current-operation record is an output.

## Boundaries and records

Bind the selected node to its profile and management address (`j2-svntp`
at 10.1.0.50 or `j2-svntp1` at 10.1.0.51). Record the other node as the
continuity peer. Admit J1-SVMF at 10.1.3.83 and the DNS nodes covered by
the reviewed DNS transaction. Use the sealed Ed25519
keys, aliases, literal addresses, BatchMode, strict host checking, no agent/X11/
proxy forwarding or connection reuse. Use the existing administration identity
and `sudo -n`; no credential discovery or authentication workaround.

Record command, stdout, stderr, start/end, return status and admitted boot before
assertions. Claim the operation once with an exclusive local execution receipt
binding its seal. No receipt deletion or uncertain-command replay. Remote staging
and backups are `/var/lib/ntpviz-deployment-20261127-v1`, root:root 0700 on node
and master; require absence, create once, and retain its manifest/records until
verified export and acceptance. Record every created directory/account/link.
Root staging contains only the checked bundle, not private SSH keys. Read-only
admission precedes creation of even that staging directory.

Allow four hours for commissioning/rehearsal, then 24 hours of scheduled
acceptance and two hours for closeout or recovery. Do not begin unless DNS
operation validity covers that entire period. Stop progression on a missed
boundary; inspect/withdraw only within approved recovery. Jobs retain their
native bounds independently of controller availability. Recurring timers are
intended permanent service, not a hidden finite trial; interruption after their
activation requires explicit reconciliation, not another installation.

No package install/upgrade, reboot, NTP configuration change, source permission
change, Caddy/Keepalived configuration, listener/firewall change, forced failover,
synthetic notification or credential expiry/renewal is included. Preserve J2
acceptance and the master's separate memory-boot backup.

### Controller preflight for a profiled dashboard bundle

Before SSH or creating staging, verify the approved manifest digest and member
hashes. From the bundle root run the **bundled** owner CLI:

```sh
python3 -I -B inputs/homelab-ntp/ntpsec/ntpviz/acceptance.py check-bundle --profile j2-svntp --input .
```

Use the node named by the reviewed render profile. For a serving-peer assembly
use `j2-svntp1`. Retain the exit status before starting admission. The same
executable and explicit profile select the `timer-definition`, `scheduled-cycles`
and `closeout` predicates throughout the operation. Capture each node's journal
on that node and use its admitted boot ID. Pass only the selected instance's
summary directory. Keep the peer continuity observation separate. Existing peer
operations using the original CLI arguments retain the peer schedule.

### Frozen command sources

Use each named code block or the bound owning helper unchanged. Select blocks by
their named start/end markers, never by code-fence position. Keep the selected
block hash, arguments and complete output in the operation record. Do not assemble
replacement publication loops, infer extra service-unit requirements or turn a
newly discovered measurement into an execution-time gate. Missing command inputs
are a preparation gap; record and reconcile them before dependent work. Existing
scope and stop/recovery boundaries remain authoritative.

## Admission before mutation

1. Verify archive and member hashes locally. Require no existing execution
   receipt. Verify the declared NTPsec source archive against SHA-256
   `6fb191cddaf607e7754b1f6915a1a61dc4018b3e4eef3d2ffacec961c9682949`.
   Its location is an operator-supplied artifact cache, not a historical run.
   Record the actual path/digest; no alternative version is permitted.
2. Authenticate both application hosts and capture hostname/current boot, OS,
   architecture, Python, `dpkg --audit`, service/unit state, listeners and free
   memory/bytes/inodes. J2 must use `timeservice.service`; verify its protected
   NTP/supervisor config hashes against the bound accepted mirrors. Master must
   retain Apache, Munin-node, cron and admitted notification service/container
   health. Capture enabled/active state and container identities; health must be
   unchanged at publication/recovery boundaries. Record errors before judging
   attribution; no service repair is authorized.
3. Run `apache2ctl -t`, `apache2ctl -S`, and trusted dual-stack Munin HTML/PNG
   checks. Record existing site/link/config hashes and TCP listeners. Confirm
   the existing wildcard certificate chain, SAN and validity for the new name;
   never export its key. Confirm workstation access fits the candidate ACL.
4. Require the new accounts/groups, implementation/data/status roots, unit names,
   new site and Munin selection to be absent. Inspect all publication destinations
   and parent ownership/types. Require the exact accepted contact config/helper/
   gate/enable-marker hashes from `contacts`, including modes and lock metadata.
   No adoption of foreign paths or silent contact-baseline regeneration.
   Bind `before-enabled.json` to captured installed bytes and their observed
   SHA-256; never reconstruct that baseline from an archive identity. Preserve
   the marker's `worker_sha256` as the original operation's worker-specification
   digest. Record archive and worker-specification provenance separately. The
   candidate marker binds the current publisher as specified by this operation;
   it does not change the meaning of the captured baseline marker.
5. Verify master Debian 12/Python 3.11/arm64 and node Debian 13/Python 3.13/arm64,
   the already installed plotting dependencies, actual cgroup memory availability,
   master 2 GiB available memory/12 GiB available storage/5% available inodes,
   node 10 GiB plus 140 MiB available storage/5% inodes. Record build/runtime
   filesystem allocation separately. Missing capabilities reject before work.
6. Inspect both DNS nodes through the preliminary paired read below. It admits current boots, verifies exact
   includes/binaries and existing zone, service/VIP/public-resolution/proxy health
   and absent ntpviz/retired Webmin answers. All four linked VIPs must be on .53
   for this .54-first transaction. Stop before any mutation otherwise. The later
   pre-write gate must be fresh; initial inspection is not a stale write permit.

### Node supervision admission

Run this exact read-only block on J2 via the approved SSH stdin mechanism. It
uses only installed native commands and the standard library; no remote staging
is needed. Verify the protected configuration hashes first. Retain its JSON
output, then run the frozen controller-side `acceptance.py supervision --input
OBSERVATION.json`. That predicate accepts the two named fields emitted below. GPSD and NTP are supervised processes;
`gpsd.service` and `ntpsec.service` are not requirements of this build.

<!-- supervision-admission:start -->
```python
import json
from pathlib import Path
import subprocess

config = json.loads(Path('/etc/ntpsec-timeservice.json').read_text())
observed = {'services': {}, 'processes': [], 'commands': []}
for service in ('timeservice.service', 'munin-node.service', 'cron.service'):
    argv = ['systemctl', 'is-active', service]
    result = subprocess.run(argv, capture_output=True, text=True, timeout=20)
    observed['commands'].append(dict(argv=argv, returncode=result.returncode,
                                     stdout=result.stdout, stderr=result.stderr))
    observed['services'][service] = result.stdout.strip() if result.returncode == 0 else 'unavailable'
for path in Path('/proc').glob('[0-9]*/comm'):
    try:
        name = path.read_text().strip()
        if name in ('gpsd', 'ntpd'):
            observed['processes'].append(dict(pid=path.parent.name, comm=name,
                exe=str((path.parent/'exe').resolve()), cgroup=(path.parent/'cgroup').read_text()))
    except FileNotFoundError:
        continue
print(json.dumps({'observed': observed, 'config': config}), flush=True)
```
<!-- supervision-admission:end -->

### Preliminary paired read and pre-write continuity

From the checked `dns-operation` directory, run this once before any host changes.
The existing owner verifier supplies all actual commands; this only retains its
preliminary result without consuming the later one-use `before` mutation gate.

<!-- dns-preliminary:start -->
```python
import importlib.util, json, os
from pathlib import Path
root = Path.cwd()
spec = importlib.util.spec_from_file_location('dns_verify', root/'bundle/verify.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
digest = __import__('hashlib').sha256((root/'bundle/SHA256SUMS').read_bytes()).hexdigest()
os.umask(0o077)
with (root/'preliminary.json').open('x') as stream:
    stream.write('{"accepted": false}'); stream.flush(); os.fsync(stream.fileno())
operation, worker = module.load_inputs(root/'bundle', digest)
result = module.paired_gate(root/'bundle', operation, worker,
                           {'secondary': 'before', 'primary': 'before'})
worker.install(root/'preliminary.json', (json.dumps(result)+'\n').encode(),
               os.getuid(), os.getgid(), 0o600)
assert result['accepted']
```
<!-- dns-preliminary:end -->

Immediately after the later native runner's successful `before` phase, record
and check this comparison before dispatching `apply-secondary`:

```python
import json
from pathlib import Path
before = json.loads(Path('preliminary.json').read_bytes())
fresh = json.loads(Path('gate-before.json').read_bytes())
print(json.dumps({'preliminary': before['boot_ids'], 'fresh': fresh['boot_ids']}))
assert before['accepted'] and fresh['accepted']
assert before['boot_ids'] == fresh['boot_ids']
```

## Accounts, paths and file publication

After admission, use the bundled `permanent/instance.py` for both roles. Bind
PROFILE once to the source node name in the approved master profile. Bind ROLE
to `node` on that source and `master` on J1-SVMF. OPERATION is the admitted,
exclusively created root-owned 0700 staging directory. Run one native step at
a time, retaining stdout, stderr and status. For example, from the staged root:

```sh
python3 -I -B inputs/homelab-ntp/ntpsec/ntpviz/permanent/instance.py "$PROFILE" "$ROLE" bootstrap --operation "$OPERATION"
```

Use the same arguments and executable for all steps below. Bootstrap claims
the role, records the created identities and rejects existing accounts or paths.
If it exits partway, retain its intent and reconcile before recovery. For
replacement onboarding leave the peer and shared renderer installation intact.

Record new UID/GID and group memberships; the remote reader must not join ntp or
sudo. Copy the verified bundle into root-private staging. Execute the following
block unchanged as root with arguments `publish / STAGING node` or
`publish / STAGING master`, where STAGING is the bound staging directory.
For local qualification only, ROOT is a disposable directory owned by the test
user. `check` performs the same complete preflight without claiming or writing;
`restore` uses the existing receipts in reverse order. Never reconstruct the row
loop, record path or service list during execution. The block is part of the seal.

The account/directory commands above precede `check`; stage and destination
parents must already exist. Only this block creates the private `publication`
record parent, once and exclusively. A pre-existing parent is an interruption
requiring reconciliation, not permission to adopt or replay. The manifest includes
the node host-key file; contact files remain under their separate locked helper.
Keep complete stdout/stderr and command status from launch. A partial failure
leaves receipts for recovery; no automatic retry or deletion of failed claims.

<!-- publication-sequence:start -->
```python
import importlib.util
import json
import os
from pathlib import Path
import sys

action, root_arg, stage_arg, host = sys.argv[1:]
assert action in ('check', 'publish', 'restore') and host in ('node', 'master')
root, stage = Path(root_arg).absolute(), Path(stage_arg).absolute()
if root == Path('/') and os.geteuid() != 0:
    raise PermissionError('production publication requires root')
spec = importlib.util.spec_from_file_location(
    'publication', stage/'inputs/homelab-ntp/ntpsec/ntpviz/publication.py')
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)
publication.parents(root, stage)
records = stage/'publication'
manifest = json.loads((stage/'publication-manifest.json').read_text())
replacement = any(row['target'] == '/etc/ntpviz-j2-svntp.json' for row in manifest)
if replacement and action != 'restore':
    import subprocess
    helper = stage/'inputs/homelab-ntp/ntpsec/ntpviz/acceptance.py'
    members = json.loads((stage/'assembly-integrity.json').read_bytes())['members']
    actual = publication.snapshot(helper)[1]
    if actual is None or actual['sha256'] != members[str(helper.relative_to(stage))]:
        raise ValueError('replacement acceptance CLI missing or changed')
    subprocess.run([sys.executable, '-I', '-B', str(helper), 'check-bundle',
                    '--profile', 'j2-svntp', '--input', str(stage)], check=True)
rows = [(i, row) for i, row in enumerate(manifest) if row['host'] == host]
assert rows and len({row['target'] for _, row in rows}) == len(rows)
targets = {row['target'] for _, row in rows}
if host == 'master' and any('j2-svntp' in name or 'j2_svntp' in name for name in targets):
    if publication.REPLACEMENT_INCLUDE not in targets or '/etc/munin/munin.conf' in targets:
        raise ValueError('replacement deployment requires the additive Munin include')
    if action != 'restore':
        expected = json.loads(publication.snapshot(stage/'munin-include-baseline.json')[0])
        observed = publication.replacement_includes(root)
        if (expected != observed or
                Path(publication.REPLACEMENT_INCLUDE).name in observed['members']):
            raise ValueError('effective Munin include baseline changed')
if action == 'restore':
    publication.parents(root, records)
    for i, row in reversed(rows):
        record = records/str(i)
        if not os.path.lexists(record):
            continue
        publication.parents(root, record)
        receipt = json.loads(publication.snapshot(record/'record.json')[0])
        assert receipt['target'] == row['target']
        print(json.dumps({'phase': 'restore', 'row': i, 'target': row['target']}), flush=True)
        result = publication.restore(root, record)
        print(json.dumps({'phase': 'restored', 'row': i, 'result': result}), flush=True)
else:
    if os.path.lexists(records):
        raise FileExistsError('publication claim exists; reconcile, do not replay')
    prepared = []
    for i, row in rows:
        print(json.dumps({'phase': 'preflight', 'row': i, 'target': row['target']}), flush=True)
        source = stage/row['source']
        publication.parents(stage, source.parent)
        raw, metadata = publication.snapshot(source)
        actual = None if metadata is None else metadata['sha256']
        target = publication.destination(root, row['target'])
        _, before = publication.snapshot(target)
        observed = 'absent' if before is None else before['sha256']
        mode = int(row['mode'], 8)
        print(json.dumps({'phase': 'observed', 'row': i,
                          'expected_source': row['sha256'], 'source': actual,
                          'expected_before': row['expected'], 'before': observed,
                          'mode': mode}), flush=True)
        if actual != row['sha256'] or observed != row['expected'] or mode not in (0o644, 0o755):
            raise ValueError('publication source, baseline or mode mismatch')
        prepared.append((i, row, raw, mode))
    if action == 'publish':
        records.mkdir(mode=0o700)
        publication.sync(stage)
        print(json.dumps({'phase': 'claimed', 'path': str(records)}), flush=True)
        for i, row, raw, mode in prepared:
            print(json.dumps({'phase': 'publish', 'row': i, 'target': row['target']}), flush=True)
            result = publication.publish(root, row['target'], raw, row['expected'], records/str(i), mode)
            print(json.dumps({'phase': 'published', 'row': i, 'result': result}), flush=True)
```
<!-- publication-sequence:end -->

Validate the installed units with `systemd-analyze verify`, then
`systemctl daemon-reload`. Do not enable timers or contacts yet. Capture native
spool identity/supplementary groups/capabilities/read-only mounts, verified
mixed-owner dated/active aliases and source metadata. Never change source ACLs.

## Native build and restricted credential

When adding an instance to a master with an accepted shared renderer, verify its installed manifest, native version and access as the selected render account. Continue at the master `keygen` step. The following build and release-publication commands apply when provisioning a new shared renderer.

Stage the verified source as `/var/lib/ntpviz/source.tar.gz`, ntpviz:ntpviz 0600.
Require a fresh output and absent `ntpviz-build.service`. Run the bound launcher
once; its submission receipt is not build acceptance:

```sh
python3 -I -B /opt/ntpviz/build-launch.py --records /opt/ntpviz/build-launch
```

After submission, record current boot ID, unit InvocationID, ExecMainStartTimestampMonotonic
and the launch receipt. Observe the existing unit at bounded checkpoints, using
its 45-minute start deadline (and 15-second stop grace), within the approved window. No later phase starts until completion is accepted:

```sh
systemctl show ntpviz-build.service -p LoadState -p ActiveState -p SubState \
    -p Result -p ExecMainCode -p ExecMainStatus -p InvocationID \
    -p ExecMainStartTimestampMonotonic -p ExecMainExitTimestampMonotonic
journalctl -u ntpviz-build.service --no-pager
```

Preserve observations before assertions. `activating` means pending, not failure
or success. Success requires the admitted boot and recorded InvocationID,
`ActiveState=active`, `SubState=exited`, `Result=success`, `ExecMainCode=1` and
`ExecMainStatus=0`, the successful pre-workload resource-admission journal
record, plus complete upstream configure/build/install logs, version
check and release-manifest verification. Missing/unloaded unit, changed invocation,
failed/timeout result, or absent release evidence cannot pass. RemainAfterExit
retains successful native status until explicit cleanup. Never infer success
from inactive/not-found with default zero fields.

After accepted build, export logs/properties, stop the owned build unit and verify
no process remains under its cgroup or the new account. Inspect the release tree:
only directories/regular files, no mount crossing or links, no FAILED marker;
verify every manifest digest, declared source and native architecture/version.
Copy that verified tree once to absent `/opt/ntpviz/release`. Publish directories
as root:root **0755** and regular files as root:root **0644**, including Python
sources, data and the native extension. The launcher and `bin/ntpviz` are invoked
through Python, not executed directly. Do not preserve the build root's private
0700 mode: changing its owner to root would block the service account.

After the tree/type/manifest checks above, run this exact publication sequence
as root. It touches only the new release, never the private state/key directories:

<!-- release-permissions:start -->
```sh
set -eu
test ! -e /opt/ntpviz/release
test ! -L /opt/ntpviz/release
cp -R -- /var/lib/ntpviz/build-release /opt/ntpviz/release
chown -R root:root -- /opt/ntpviz/release
find -P /opt/ntpviz/release -xdev -type d -exec chmod 0755 -- {} +
find -P /opt/ntpviz/release -xdev -type f -exec chmod 0644 -- {} +
```
<!-- release-permissions:end -->

Read back every directory/file's owner and exact mode and compare destination
file digests with the verified source manifest. As ntpviz, verify traversal and
read access to every release file, denied file/directory writes, and native
`launcher.py --version` success before any key generation or render. A local
permission test cannot establish ARM extension compatibility; this native check
remains mandatory. Failure preserves the release and command evidence for the
approved withdrawal procedure; never repeat the build to repair publication.
Export/remove only recorded build staging and
source files after readback; preserve build receipts. Native releases/build
staging must fit the separate 1 GiB budget, not the runtime allocation.

Run the master `keygen` step. Verify its public fingerprint differs from the
peer's. Copy only that verified public file to root-owned `reader.pub` in the
node operation directory and recheck its fingerprint. Run node `authorize`;
it publishes the fixed-command, source-restricted key with the owner's guarded
publisher and retains the withdrawal receipt. Verify `sshd -T -C` matching
user/source policy. Prove raw-source read and spool-write denial as ntpviz-read.
From master use the exact source/key/host-key options in `recurring.py` to prove
`id` denial and remote forwarding denial. No arbitrary alternate command.

## Initial run, site and recovery rehearsal

Start the installed node spool once, then the master render once. Capture each
native invocation/result, complete output and actual resource admission before
checking acceptance. Require fresh bounded capture, accepted report/resource/
300-second publication gates and unchanged protected J2 inputs/co-resident
health. No restart of a failed job to manufacture a pass.

Enable only the new Apache site with `a2ensite`, verify the resulting exact
symlink, `apache2ctl -t` and `-S`, then `systemctl reload apache2`. Parse failure
requires removing only that new link without reload. Require private trusted
IPv4/IPv6 HTML and all required 1/7/30-day PNGs; raw/key paths must be denied or
absent. Existing Munin paths/listeners must still match their baseline.

Install the new Munin selection as the absent symlink
`/etc/munin/plugins/ntpviz_health` to its bound source. Record its target; restart
only `munin-node.service` to load the addition and verify native config/fetch
and existing plugins. Keep ntpviz contact scope unselected during rehearsal.
Existing NTP contacts remain enabled and unchanged.

Before initial timer activation, use the fresh-source transition below. Enable
only the selected spool and render timers via the role-specific `enable` steps. Preserve
all invocations, including any activation-triggered invocation; count only a
later genuine calendar pair toward scheduled qualification. Stop both timers
and wait for both services to terminate before rehearsal. With no active render,
acquire the existing job lock as the selected render account and test publication rejection using one newly
created empty numeric release directory. Invoke `pipeline.py publish` on that
incomplete directory, require rejection and unchanged current link/page hashes,
then remove the empty test directory. Do not render fake statistics or publish
an incomplete page. This bounded rejection test is not a scheduled job failure.

Use `recurring.py --config /etc/ntpviz.json --restore-generation PREVIOUS` as
ntpviz, where PREVIOUS is the recorded retained previous generation, once.
Check its exact HTML/PNG hashes and both-family access; status remains failed
until fresh scheduled success. Restore forward through the same previous-only
API once and verify the second page. Use the same fresh-source transition before
resumption, then wait for a genuine calendar pair and normal Munin poll/limits
showing health. An immediate activation-triggered render is recorded separately
from scheduled acceptance and must use the verified fresh source.
No contact activation or synthetic message during this rehearsal.

### Fresh-source transition: initial activation and post-rehearsal resume

Do not assume timer activation waits for its next calendar slot. Before the first
activation and once after restoration, with both timers stopped and both jobs
terminal, start `ntpviz-spool.service` exactly once on J2. This is an explicitly
reviewed commissioning prime, never a retry or an hourly acceptance sample.
Record command streams/status, current boot, native invocation journal and the
published archive's stat metadata before asserting success. Use
`acceptance.py native-success` for the matching UNIT/INVOCATION_ID/boot completion;
do not require properties erased when systemd garbage-collects an inactive unit.
Use `acceptance.py fresh-spool` with the admitted boot, recorded reader GID and
current observation time. The archive must be root:reader 0640, regular,
single-link and within the existing size bound. Its mtime must be at most 120
seconds old and the metadata observation at most 60 seconds old at activation.
These are commissioning margins; the forced reader's 600-second cutoff remains
unchanged. Failure stops progression without another prime.

Run node `enable`, then master `enable` within that freshness margin. The instance entrypoint checks the installed service and timer bytes, fragment paths and empty drop-in lists before selecting the profile timer. Capture
`systemctl --version` and `systemctl show` for both timers, including FragmentPath,
DropInPaths, TimersCalendar, TimersMonotonic, Persistent, LastTriggerUSec and
NextElapseUSecRealtime. Require the bound unit files, no unreviewed drop-ins or
monotonic trigger, the declared UTC calendars and Persistent=false. Record actual
invocations even if activation fires immediately. The next ordinary node :00 /
master :03 pair must pass independently; an extra activation-triggered render
cannot replace it. Use current-operation journal timestamps and job summaries,
not an inferred count from timer enablement.

After interruption, inspect boot continuity, both timer/service states, spool age
and retained invocation records before deciding which approved step remains.
An uncertain prime/start is not repeatable authority. An expired freshness margin
stops progression for disposition; do not silently refresh, loosen the cutoff,
reset timer history or substitute a manual render. Existing all-or-withdraw
recovery remains the proposed execution policy. No new hold policy is implied.

### Exact timer definition and restoration commands

For `ntpviz-spool` on node and `ntpviz-render` on master, capture the following
before each start (substitute only the named unit and its systemd-escaped object
path). Preserve both return statuses/streams. `systemctl` may omit the empty
TimersMonotonic property even with `--all`; omission alone is not failure.
Use `acceptance.py timer-definition --input TIMER.json` with named arguments
`properties`, `monotonic`, `unit` and `calendar`, plus the separate existing
boot/unit-hash/terminal-job checks. No new timer or relaxed freshness is implied.

```sh
systemctl show --all ntpviz-render.timer -p FragmentPath -p DropInPaths -p TimersCalendar -p TimersMonotonic -p Persistent -p ActiveState -p LastTriggerUSec -p NextElapseUSecRealtime
busctl get-property org.freedesktop.systemd1 /org/freedesktop/systemd1/unit/ntpviz_2drender_2etimer org.freedesktop.systemd1.Timer TimersMonotonic
```

The preceding native property example is the serving-peer example. For the replacement select `ntpviz-render-j2-svntp.timer` and its D-Bus unit path, and pass the explicit profile to every timer/cycle predicate. For the node use `ntpviz-spool.timer` and
`/org/freedesktop/systemd1/unit/ntpviz_2dspool_2etimer`. Serving-peer calendar arguments are
`*-*-* *:00:00` and `*-*-* *:03:00` respectively.

After both timers are stopped and both services terminal, execute the following
named block as ntpviz through Python stdin with arguments
`/opt/ntpviz /etc/ntpviz.json reject`, then `previous`, then `previous` again.
Each call is separately recorded and used once. Verify exact dual-stack HTML/PNG
hashes after each previous-generation action. The supplied code directory and
configuration must match the sealed publication. For the replacement run the same restoration block as `ntpviz-j2-svntp` with `/etc/ntpviz-j2-svntp.json`. Local qualification uses the
same block with disposable paths; that does not authorize alternative live paths.

<!-- restoration-step:start -->
```python
import fcntl
import hashlib
import json
from pathlib import Path
import sys
import time

code, config_path, action = sys.argv[1:]
sys.path.insert(0, code)
import recurring
config = recurring.load_config(Path(config_path))
web, state = Path(config['web']), Path(config['state'])
assert action in ('reject', 'previous')
def pages(generation):
    recurring.usage(generation)
    return {str(p.relative_to(generation)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in generation.rglob('*') if p.suffix in ('.html', '.png')}
keep = recurring.accepted(web)
assert len(keep) == 2
before = dict(generation=keep[0].name, pages=pages(keep[0]))
print(json.dumps({'phase': 'before', 'action': action, 'observed': before}), flush=True)
if action == 'reject':
    with (state/'job.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        bad = web/'releases'/str(time.time_ns())
        bad.mkdir(mode=0o700)
        try:
            try:
                recurring.pipeline.publish(web/'releases', bad, web/'current')
            except (ValueError, FileNotFoundError) as error:
                print(json.dumps({'phase': 'expected-rejection', 'error': str(error)}), flush=True)
            else:
                raise AssertionError('incomplete generation was published')
            assert (web/'current').resolve() == keep[0] and pages(keep[0]) == before['pages']
        finally:
            bad.rmdir()
else:
    expected = pages(keep[1])
    recurring.restore(config, keep[1].name)
    assert (web/'current').resolve() == keep[1] and pages(keep[1]) == expected
print(json.dumps({'phase': 'after', 'action': action,
                  'generation': (web/'current').resolve().name,
                  'pages': pages((web/'current').resolve())}), flush=True)
```
<!-- restoration-step:end -->

### Shared measurement predicates

Bind `acceptance.py` in the successor alongside the command definitions. Retain
raw results and JSON named arguments before invoking its read-only CLI checks.
Use `list J1-SVMF` for Munin selection and compare the exact admitted selection
plus ntpviz_health. HTTP checks accept a valid HTML doctype or root element,
require status 200 and PNG signatures, and compare exact hashes for restoration.
Authentication withdrawal requires SSH 255 and explicit permission denial for
the bound destination; advertised methods may vary. A network failure is not
proof of denial. Empty `list-unit-files --no-legend` with rc 0 or 1 and empty
stderr establishes absence; other errors do not. Do not invent narrower
execution-time predicates. Native and local qualification remain distinct.

## DNS, contact activation and acceptance

Run the one-use paired DNS `before` phase immediately before its first write. Use the DNS
owner's runner and exact nested archive digest, with the bound operation-validity
window. The preliminary read creates no `gate-before` receipt. Compare the new
gate's exact boot-ID map with the preliminary map before applying; any change
stops progression. Never remove/replace a gate receipt or rerun a consumed phase. Apply .54, accept the pair, apply
.53, accept both. Each node atomically publishes and validates the effective
candidate, restarts Unbound then Pi-hole and checks linked DNS/Proxy continuity.
Never advance on a failed gate. Recovery uses the owner rollback phases.

### DNS owner phase binding

Bind `DNS_DIR` and `DNS_SHA256` to the new successor's nested owner archive, not
V5's consumed parent. The runner path is `DNS_DIR/runner.py`. Record each exact
argv/result independently; invoke `check` first, then `step` with these phases:
`before`, `apply-secondary`, `after-secondary`, `apply-primary`, `after-all`.
The successful `before` result must pass the preliminary/fresh boot comparison
above before the first apply. A failed phase stops this sequence.

```sh
python3 -I -B "$DNS_DIR/runner.py" check --directory "$DNS_DIR" --sha256 "$DNS_SHA256"
python3 -I -B "$DNS_DIR/runner.py" step --directory "$DNS_DIR" --sha256 "$DNS_SHA256" --phase before
```

Later invocations use that exact step argv with only the approved phase changed.
For partial rollback use the owner's actual admitted/changed-node state: when
primary changed, `rollback-primary` then `after-rollback-primary`; when secondary
changed, `rollback-secondary` then `after-rollback-all`. Do not dispatch rollback
for an untouched node or invent alternate paired-gate names. Retain failed and
uncertain receipts; no phase replay or deletion of a gate is authorized.

Both nodes and normal resolver must answer the exact new A/AAAA; the retired
Kuma Webmin alias stays NXDOMAIN. Allow at most five minutes for observed cache
convergence; record a longer negative-cache TTL as an unresolved acceptance
condition, not permission to flush caches or wait indefinitely. Require ordinary
name trusted dual-stack HTML/PNG and Aaron's browser/plot-label confirmation.

Only after successful normal polling and healthy dashboard publication, run
`publish_ntpviz_contacts.py publish` with the bound contact directory and unique
records, under its existing exclusive gate lock. It parses natively, publishes
config/helper/marker and checks integrity without sending. Approval of this
operation explicitly permits future ordinary ntpviz state-transition messages
through the existing deduplicated Mailrise contact. No test send or forced limits
run is included. Existing contacts and the gate source stay unchanged.

The exact contact command on master is:

```sh
/usr/bin/python3 -I -B /var/lib/ntpviz-deployment-20261127-v1/contacts/publish_ntpviz_contacts.py publish --bundle /var/lib/ntpviz-deployment-20261127-v1/contacts --records /var/lib/ntpviz-deployment-20261127-v1/contact-publication
```

Verify that the private staging parent already exists and the records child is
absent; the owner publisher creates that child exclusively. Recovery changes
only `publish` to `restore` using the same bound bundle/records, and only if
publication was attempted. It must precede DNS/site/key withdrawal. Native
parser rejection is not sending authority and must not be bypassed.

Start the 24-hour acceptance interval after this admission/rehearsal completes.
Require 24 actual hourly scheduled successes, native resource/freshness/budget
results, both prune boundaries, normal Munin polling/limits and continued
co-resident health. Preserve every failure or missing cycle; no replay/implicit
waiver. Collect boundary and existing per-run records; do not create a second
sampler framework. Use `acceptance.py scheduled-cycles` with exactly 24 distinct
calendar slots, complete journal rows and each private summary. Retain timer
trigger records establishing calendar origin separately. The predicate checks
unique invocations/hourly slots, summary/native invocation time containment,
boots, freshness, actual resource admission and publication limits. It cannot
establish calendar origin from a successful manual command. Include every failed
or extra invocation in the assessment; never filter failures to manufacture a
24-row pass. This is only the cycle gate: DNS, monitoring, pruning, existing-service
continuity and browser confirmation remain separate evidence.
For closeout, retain native JSON journals for each owned service over the exact
interval using `journalctl -b -u UNIT --since @START --until @END --no-pager -o json`;
verify admitted boot separately. Retain all run-summary files and timer definition/
trigger captures; do not extract only successful rows. Assemble named JSON inputs
`master_journal`, `node_journal`, `summaries`, `start_epoch`, `end_epoch`,
`master_boot`, `node_boot` (arrays contain parsed raw records). Run the bound
`acceptance.py closeout --input CLOSEOUT.json`. It correlates every native start,
completion, summary and paired node capture, rejects extras/missing/failed records,
and requires complete final accounting. Its machine result does not prove timer
origin, pruning, browser access or notification receipt: retain and assess those
separate gates. Fix the interval after resumed success and monitoring admission,
so all 24 node :00/master :03 pairs lie inside it; end exactly 86,400 seconds later.

Configuration enablement is not reboot-persistence proof.
That criterion remains open for separately authorized maintenance or Aaron's
explicit bounded deferral; this operation permits no reboot or silent waiver.

## Interruption, restoration and withdrawal

On failure stop/disable only the two owned timers, stop their jobs and verify
terminal cgroups before file changes. Preserve/export results first. Reconnect
only to reconcile the admitted operation, retrieve or recover; never repeat
consumed starts. A new boot or unknown file/UID/link drift requires disposition.
Do not destroy drifted files or broaden recovery to unrelated applications.

Withdraw the added contact scope first using the locked contact helper's
`restore` action, verifying existing enable integrity. If it fails, preserve
records and report contact availability explicitly; no sender workaround.
Restore DNS through its existing one-node-at-a-time rollback/gates to the actual
captured baseline, which excludes the retired Webmin alias. Remove only the new
Apache enabled link, validate and gracefully reload; verify original sites and
Munin paths. Remove only the exact new Munin plugin link; restore its file rows
and restart Munin-node to restore its original plugin selection.

Run `stop` on both roles before withdrawal. Run node `revoke` against its publication record and
capture the genuine revoked-key SSH result (returncode, stdout and stderr) into the master operation directory as `revoked-key-result.json`. Run master `withdraw-key` to verify denial for the selected address before deleting that key pair. Never export
or restore a suspect key. Restore file rows in reverse order using their CAS
records; verify receipts before removing generated trees/accounts. Run `withdraw-account` on each role after restoring file rows and retiring owned contents. It checks UID/GID and directory identities and requires empty owned directories. Export and retire owned generated regular
files/directories after verified export, refusing symlinks/mounts outside the
recorded publication links. Do not delete DNS backups, master boot backup,
packages, source logs or historical evidence. Reload systemd after owned unit
withdrawal and verify no owned unit remains enabled/running.

On success leave the intended permanent service/key, bounded data and ordinary
monitoring in place. Export hashes/results without private keys. Remove the
verified staging source copies after export; retain compact protected file/contact
restoration records and DNS backups for this deployment. Record exact retained
backup paths, owner and retirement at a later accepted replacement/withdrawal.
Report capacity, scheduling, ordinary-name access, monitoring and persistence
separately. Obtain final dashboard acceptance; enabling it is not acceptance.
