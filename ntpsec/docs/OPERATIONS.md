# NTP service operations and maintenance

Use this document for an installed service. [Fleet qualification](FLEET-QUALIFICATION.md)
owns commissioning through `clockmaker.py`; the [README](../README.md) is its command
entrypoint. The [architecture plan](ntp-architecture-deployment-plan-v1.0.md) defines
requirements. [Readiness](PRODUCTION-READINESS.md) owns current state and open work.

The [historical operations record](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md) preserves the pilot
acquisition, cutover, diagnostic and maintenance attempts. Its commands and pending
states are not prerequisites for a fresh installation. No procedure here authorizes
target contact, mutation, reboot, failure injection or notification.

For a new cutover inspection, NTS transport inspection or service observation,
build a fresh bundle from the maintained scripts and obtain approval for its
exact identity. The inspection workers receive verified code and inputs over
stdin. Observation captures use the source bytes verified against the approved
manifest. Keep the protected files in place for subsequent checks. On drift,
hold the operation, preserve evidence and follow the operation’s recovery
requirements. Never patch a sealed bundle or replay a consumed attempt.
These diagnostic bundles add no installation prerequisite.

## After maintenance

1. On an affected time server, check `systemctl is-active timeservice.service` and the installed `ntpq -pn` and `ntpq -c rv`. Confirm selected PPS, rising or full reach, leap 0 and stratum 1. Compare offset and jitter after convergence with the host’s accepted range. Verify an independent client receives a matching reply over each configured address family.
2. After master maintenance, check its management addresses, routes and resolvers. Verify both render timers are enabled and waiting. At the next normal cycle for each host, match the node spool completion to a successful master render and fresh 1-, 7- and 30-day reports.
3. Record the boot, time and results. Inspect the relevant unit journals for any failed check.

## Routine health and diagnosis

Within the approved observation scope, check the declared combined
`timeservice.service`, its NTPsec/GPSD processes and current invocation. Verify
observed receiver/SHM mapping, selected PPS, reach, leap state, stratum, offset,
jitter and authenticated upstream associations. Use the installed release's tools
and the selected host profile; do not assume standalone gpsd.service is required.

Separate these results:

- Native service/process health and expected IPv4/IPv6 listeners.
- Independent fixed-family client responses, with actual source and destination.
- Precision and sustained stability under the approved timing contract.
- Relevant journal errors, measured within the current invocation and boot.
- Drift-file state, leap validity, statistics freshness, storage and job completion.
- Ordinary-load power, temperature/fan evidence and monitoring freshness.

Record expected and observed values before asserting a gate. A missing measurement
is not a healthy default. Use the repository's bounded journal classifier; do not
silence an NTS refusal or broadly ignore warnings. An administrative query or an
HTTP login page alone is not client or browser acceptance.

For acquisition failures, preserve learned drift and collect bounded drift metadata,
protocol/loop/peer statistics, selected-source and frequency history before another
trial. First start without learned frequency differs from a production restart.
See [first-start commissioning](FLEET-QUALIFICATION.md#first-start-commissioning-status).
Do not seed drift from another host, delete learned state, change source selection
or increase the acceptance window merely to obtain a pass.

## Receiver readback on j2-svntp1

The [readback worker](../scripts/receiver-readback.py) is specific to the
[reviewed .51 poll set](../../changes/2026-12-13-serial-shm-trial/PLAN.md#completed-single-pass-poll-set).
It interrupts timeservice and sends receiver requests. Use it only under
the operation's approved maintenance window after checking the serving
peer, redirect, client reachability, configuration and recovery access.
Reassess after any receiver, UART, service or firmware change.

Stage the verified worker, run-gpsd-acquisition.py, foundation-install.py
and inspect-receiver-runtime.py together in a fresh root-owned 0700 directory
under /var/lib/ntp-fleet named receiver-readback- followed by the operation
ID. Verify the approved manifest there. From that directory the sole entry
is `/usr/bin/python3 -I -B ./receiver-readback.py launch`. The transient
unit runs capture and invokes recovery through ExecStopPost. Never run
the internal actions separately or resubmit an uncertain launch.

Inspect `systemctl show ntp-receiver-readback.service` for Result,
ExecMainStatus and ExecStopPost, then read the private worker.log, intents,
captures, .ubx packets and receipts. Launch success means submission only.
The [worker](../scripts/receiver-readback.py) retains interleaved bytes in
each capture and saves only the validated data frame as .ubx. A matching
positive acknowledgement may accompany the reply. An unfinished frame
requires more bytes within the same poll budget. Recheck framing if the
receiver firmware or message schedule changes.
Require all 13 validated responses and polls-complete.json for readback,
restoration.json when UART settings were touched, and service-started.json
after a restart. Preserve failure evidence even if service recovers.
Follow the [recovery procedure](../../changes/2026-12-13-serial-shm-trial/PLAN.md#service-interruption-and-recovery)
and [post-maintenance checks](#after-maintenance) before acceptance.

### Receiver settings after a restart

On .51 treat battery-backed RAM as temporary. Keep the documented
[115200-baud UART and read-only GPSD policy](../../changes/2026-12-13-serial-shm-trial/PLAN.md#identity-and-authority).
If timing fails after power loss, check the startup record and actual
SHM pairing. Preserve the shared antenna supply. Do not assume a baud
change, issue SAVE or run the trial worker as a startup repair.

The [W-011 startup proposal](../../changes/2026-12-13-serial-shm-trial/PLAN.md#w-011-startup-proposal)
would verify and apply volatile rates before GPSD, then validate receiver
UTC and PPS pairing before ntpd. It is pending review. Revisit this guidance
if the supervisor or receiver changes. Assess .50 independently.

## Leapfile maintenance

Use the installed command, selected service/timer templates and native readback.
The accepted policy uses `OnBootSec=15min`, `OnUnitActiveSec=4w` and
`RandomizedDelaySec=30min`: an initial postboot run followed by four-week recurrence
within that boot, not a persisted four-week calendar across reboots. Do not replace
it with `OnActiveSec`; retained target evidence showed reload rearming.

Verify the actual scheduled invocation, exit result, leapfile validity and next
trigger. A successful no-change maintenance run is eligible; a manual run or merely
elapsed time does not prove recurrence. Record changes to the next trigger after a
reboot or schedule change. [Readiness OBS-05](PRODUCTION-READINESS.md#monitoring-and-deferred-observation-register)
owns any current operator follow-up.

The accepted fetch command uses explicit time units (`-e "60 days"`) and no restart
command. Preserve the reviewed retry/total-time bounds; determine reload behavior
from the installed NTPsec release rather than adding an NTP restart. A valid file
can cause a no-download success, which does not establish the HTTPS replacement
path. A changed command, forced download or timer correction needs its own scoped
review. Historical inspection/activation commands remain in
[the original record](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#leapfile-monitoring-and-routine-maintenance).

## Install scheduled maintenance on a fresh host

Use the [file publisher](../ntpviz/publication.py) on the admitted node. Stage
the following sources from the reviewed checkout. Record each source SHA-256
and the current destination digest or confirmed absence before publication.

| Source relative to `ntpsec/` | Destination |
| --- | --- |
| `scripts/maintenance-success.py` | `/usr/local/libexec/ntp-maintenance-success.py` |
| `templates/ntpleapfetch-j2.service` | `/etc/systemd/system/ntpleapfetch.service` |
| `templates/ntpleapfetch.timer` | `/etc/systemd/system/ntpleapfetch.timer` |
| `templates/ntpstats-retention-with-receipt.logrotate` | `/etc/logrotate.d/ntpstats-retention` |

Before enabling either job, bind the installed services and schedules, back up
the current leapfile, and identify and back up any statistics eligible for the
first cleanup. Admit root-owned destination parents and a private root-owned
receipt directory. Provision `/var/lib/ntpstats-retention` and
`/var/lib/needrestart-reporting` as root:root 0700, and the empty retention
`trigger` as root:root 0600 in the retention directory. Create missing objects
only after confirming absence. Preserve existing triggers and records.

For each table row, use its approved digest, destination baseline and a unique
new receipt path under the private directory. All four files use mode 0644.

```sh
/usr/bin/python3 -I -B "$CHECKOUT/ntpsec/ntpviz/publication.py" publish \
    --scope maintenance --source "$SOURCE" --source-sha256 "$SOURCE_SHA" \
    --target "$DEST" --expected "$BEFORE" --mode 0644 --record "$RECORD"
```

Set `BEFORE=absent` only for a confirmed absent destination. Verify unit
definitions, the installed leap fetch executable and logrotate configuration
before enabling the timer. Reload systemd, enable and start
`ntpleapfetch.timer`, and verify the next trigger. Enable reporting through
the foundation owner's guarded needrestart schedule after its helper is in place.
Check each job's own scheduled result. For withdrawal, contain the affected
schedule, use the same publisher's `restore --scope maintenance --record "$RECORD"`
for each published file in reverse order, then restore the admitted schedule
state. File restoration does not recover rotated data or an updated leapfile;
use the current change’s backups when those need restoration.

## Statistics, monitoring and dashboard

The [statistics policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz)
owns paths, four-stream retention and budget requirements. Verify actual writers,
rotation/active aliases, available bytes/inodes and freshness; configured paths do
not prove data exists. Preserve OBS-02/D1–D5: planning budgets do not establish
unmeasured burst capacity or reserved free space.

The [Munin NTP profile](../../../homelab-monitoring-observability/Munin/node/profiles/ntp/README.md)
owns readers, limits and producer-record validation. Check both node output and
master registration, scheduled collection and fresh graphs. A node plugin response
alone does not establish dashboard onboarding. Record the node, source, address family and client network actually checked.
Verify scheduled data and limits on the master. After a reboot or network
change, check the affected host’s addresses, route and resolvers. Record
untested paths and any accepted coverage limits in readiness.

The retention producer must publish success only when its actual cleanup rule
completes, including a genuine no-op. A global logrotate run that skips the rule is
not success. Needrestart's [producer contract](../../../homelab-server-configs/Needrestart/README.md#job-success-record)
owns its independent record; neither success record proves downstream notification
delivery. Never synthesize or backdate records to clear monitoring.

Use [permanent ntpviz operations](../ntpviz/PERMANENT.md) for schedules, bounded
storage, stale/failure monitoring, last-good restoration and credential retirement.
Do not use the trial or proposal as a recurring installer. Observe actual input
coverage; complete-line prefixes are not an atomic multi-file snapshot. Use the [post-maintenance checks](#after-maintenance) after a change.

## Foundation services and management

The [foundation commissioning owner](../../../homelab-server-configs/foundation/docs/NTP-COMMISSIONING.md)
owns packages, mail, Webmin, needrestart and watchdog handoffs; Munin keeps its
own installer. Use their current profile and shared preflight/execution tasks.
NTP-specific monitoring starts only when the NTP service exists and its checks
are meaningful. Watchdog installation does not prove hardware reset recovery.

Use direct LAN HTTPS for [j2-svntp](https://ntp.local.theama.co:10000/)
and [j2-svntp1](https://ntp1.local.theama.co:10000/). Follow the
[Webmin procedure](../../../homelab-server-configs/Webmin/docs/OPERATIONS.md#fleet-certificate-replacement).
Confirm a fresh canonical-hostname login, full dashboard and normal
refresh. Independently verify DNS and HTTPS over IPv4 and IPv6. IP-login
redirects do not prove separate authenticated sessions over each family. The owner
selects memory caps only for hosts with at most 1 GiB; larger hosts retain accounting
without a Webmin memory/swap cap. Generated handler settings and safe setup caches
are handled by the owner, not bespoke full-file assumptions in a review.

Assess RAM/filesystem capacity before large Webmin uploads or backups; idle tmpfs
inspection does not qualify those workloads. Preserve the approved access scope;
do not infer controller/external filtering from local listeners or successful login.

## Base OS maintenance

Use [the foundation maintenance boundary](../../../homelab-server-configs/foundation/README.md#base-os-maintenance-and-retained-controls)
and the NTP-specific [maintenance entrypoint](BASE-OS-MAINTENANCE.md).
Preserve a serving peer and the actual antenna-power arrangement. Bind package
sources/selection, archive cache, native results, co-resident services, retained
controls and conditional reboot/recovery in one reviewed operation.

Both production Pis use the packaged Raspberry Pi bootloader updater on the vendor default release channel. Allow APT updates and the enabled boot service to stage and apply firmware through normal reboots. A deployment-era boot copy has no routine restore role once its rollback is retired. For new boot changes, capture current host-specific recovery inputs.

## Source build

Use the [README command reference](../README.md#fresh-source-lifecycle) and
[fleet build procedure](FLEET-QUALIFICATION.md#bounded-build-and-protected-handoff).
For a planned source update, review pins and source/security changes, build as an
unprivileged user, compare manifests and retain the currently installed state.
Keep host configuration and learned drift separate from the release. Source
updates do not automatically change PPS settings, regenerate ntp.conf or reboot.

## Weekly source release checks

Each Pi reads the running GPSD version from its local VERSION greeting and the
NTPsec version from the installed executable, then compares them with the stable
publisher releases. Hosts with the fleet SHM helper also compare its accepted
source digest to the source on the NTP repository's main branch and verify the
installed binary. A legacy host with no helper reports that baseline in its
journal. A changed binary or unavailable publisher makes the check fail.
Other successfully checked applications can still produce an update alert.

For new installations or upgrades, complete [W-018 pairing](../../changes/2026-12-09-source-upgrades/RESULT.md#w-018-offline-qualification)
first. The candidate is pending live qualification. Use ntp-release-50 on
j2-svntp and ntp-release-51 on j2-svntp1. Stage each unique password through
the protected sender handoff in /etc/ntp-release-check/apprise-password
(root 0600, root directory 0700). Keep only the matching verifier on each
proxy. Require trusted TLS to apprise.local.theama.co and a matching
source rule before replacing either unit. Preserve timer state and history.

During commissioning, verify `git --version` on the target. The NTP foundation
phase supplies Git. Place a clean, reviewed, root-owned checkout at
`/opt/homelab-ntp`. Verify its commit against the workstation. Run the
[installer](../operations/source-upgrade/install-checker.sh) as root with the
host's accepted Clockmaker release manifest and its independently recorded
SHA-256. It verifies both installed application binaries and any SHM source and native
helper before registering the pinned manifest. Upgrade admission separately
verifies every installed release file. Use the manifest delivered by the installation or last accepted
upgrade. A mismatch needs reconciliation before enabling the checker.

The timer runs Mondays at 09:00 Chicago time with up to one hour of jitter.
Use `systemctl list-timers ntp-release-check.timer` and
`journalctl -u ntp-release-check.service` to verify the next firing and the
first scheduled result. The checker requires HTTPS access to the two publishers,
GitHub API and raw source, and access to the fleet Apprise API used by Kuma.
Run `/usr/bin/python3 -IB /usr/local/libexec/ntp-release-check.py --dry-run`
for current and available versions. With explicit delivery-test approval,
run the checker with `--delivery-test` under the same systemd credential
and state settings while the timer is held. Confirm each destination.
After an uncertain POST, preserve notifications.pending in the state
directory. Check the relay, receipts and notifications.json before deciding
whether the send completed. Do not clear the marker or replay on timeout.
Restore the reviewed prior unit and checker together only under approved
recovery, preserving pending evidence. Never fall back automatically.

## Upgrade a production time server

Put the repository's [workstation launcher](../operations/source-upgrade/ntp-fleet-upgrade)
on PATH with a symlink. It uses the host's trusted SSH alias, a non-root native
builder and sudo access to the reviewed worker. Keep both protocols available
from the workstation. Set HOST to one production hostname.

1. Run `ntp-fleet-upgrade HOST --preview`. Read the upstream release notes.
   Review and pin the selected sources, signatures and signers in the
   installation asset manifest and build recipe. Refresh each affected fleet
   policy's recipe digest. Review the SHM source on main if it changed.
   Install the same reviewed checkout revision on the selected node.
2. Run `ntp-fleet-upgrade HOST --prepare`. The host verifies the source
   signatures, checks native build inputs, runs upstream tests and builds into
   a new private directory. The command hands the exact manifest and payload
   to the protected candidate directory. It preserves the installed service's
   helper selection and compiles the reviewed SHM source when applicable.
   Retain the printed build log until the result is accepted. Resolve an
   existing candidate or active transaction before staging another.
3. Run the preview again. Compare both application versions, helper hashes,
   revision, candidate and predecessor digests. Confirm console access,
   recovery time and the current IPv4 redirect target in UniFi. If the target
   is the host to be upgraded, complete the network owner's handover first.
4. Run `ntp-fleet-upgrade HOST`. The default is cancel. The approval names the
   host, NTPsec and GPSD versions and serving peer. Review the full preview,
   including helper-only changes even when versions match. Verify the redirect
   before typing the displayed phrase once. Never reuse a saved response.
   The launcher sends the full preview digest automatically. The worker
   recomputes it before applying changes. On drift, stop and review a fresh
   preview. The command verifies the peer over
   both address families, arms a host-local 45-minute recovery timer, stops
   timeservice and uses Clockmaker to preflight, back up, install and inspect.
   It refreshes the library cache and restarts the existing service. Allow
   up to 32 minutes for a GPSD fix, PPS and independent synchronized IPv4/IPv6
   replies. The operator command rechecks the peer before recording acceptance.
5. Review the protected outcome under `/var/lib/ntp-fleet/accepted-*` or
   `restored-*`. The accepted manifest changes only on successful commit.
   Retain the operation journal and backups until maintenance acceptance.
   Review the other host separately when ready.

If the workstation disconnects during apply, inspect
`/var/lib/ntp-fleet/active/operation.json` and the host's
`ntp-source-recovery-*.timer`. The guard restores the predecessor from
Clockmaker's journal and restarts the service after expiry. A failed recovery
or unexpected reboot requires console inspection. Verify the restored host's
GPSD/PPS and both client replies before closing the incident. Configuration,
network policy, drift and leap maintenance remain under their existing owners.

## Live installation and rollback

[Fleet qualification](FLEET-QUALIFICATION.md#recovery-and-interruptions) owns
installation and recovery. Bind current backups, installed manifest, service state
and the approved conditional recovery path before mutation. Do not reconstruct an
installer from historical cutover commands or import code from old receipts.

## Installed helper corrections without a source rebuild

In the commands below, replace `CLOCK` with the reviewed path to `ntpsec/scripts/clockmaker.py`. Use the release, state and journal paths for this update.

For an existing installed service, use `prepare-fleet-inputs.py refresh-service`
with the previous service profile, configuration and helper-update release,
each bound by its digest, plus `--previous-release` bound by that service profile.
For `cli-only`, only the two CLI payloads may change; all startup/native payloads
and the complete configuration remain unchanged. For `cli-and-startup`, the
selected CLI, supervisor/PPS and SHM payloads may change and the current startup
policy is applied. Both reject other runtime/receiver changes. Both preserve
mapping, credentials, NTP/unit/leap bytes and health/client criteria. They do not
manufacture new pairing or boot evidence. Fresh native admission checks installed
state and hardware; fresh installations use `service` with same-boot pairing.
Publish through configuration preflight/apply before activation; recover
service/configuration before reversing the helper update.

Both generation paths use one publisher and the same service-profile validator
as live admission. This checks release/configuration identity, daemon/startup
configuration, storage/leap inputs, peer mapping, health bounds, credentials and
independent client addresses before writing generated files. Live admission also
resolves actual account IDs and performs native state checks. Offline validation
is not target acceptance; fresh pairing and retained installed inputs are different
evidence sources for the same final contract.

For an update that changes startup helpers, use `refresh-cli --include-startup` to stage both
CLI helpers, `timeservice.py`, `pps-startup.py` and the SHM sources from the
repository against the complete retained release. It also compiles the native
SHM helper on that build host. A CLI-only refresh rejects missing or older startup
dependencies; use the full startup refresh when that diagnostic requires it.
Inspect the actual delta; all other payloads and source-build provenance remain
unchanged. Publish through the existing install/update and reverse-order recovery
path. Staging is local preparation, not permission to install it.

For a clockmaker CLI correction on an inactive service, use the corrected owner
entrypoint to prepare a candidate from the protected original release and stage:

```sh
python3 -I -B CLOCK refresh-cli --input OLD_RELEASE --sha256 OLD_SHA --output CANDIDATE
python3 -I -B CLOCK preflight --for install --input NEW_RELEASE --sha256 NEW_SHA --previous OLD_RELEASE --previous-sha256 OLD_SHA
python3 -I -B CLOCK install --input NEW_RELEASE --sha256 NEW_SHA --previous OLD_RELEASE --previous-sha256 OLD_SHA --state STATE --state-sha256 STATE_SHA --journal UPDATE_JOURNAL
```

These are argument forms, not execution authorization. Bind exact paths/digests
and save the native preflight stdout as STATE before installation. The candidate
verifies every original staged payload, replaces only clockmaker.py and
clockmaker-service.py, and preserves build provenance with a previous-release
digest. The existing installer skips matching files, retains backups and records
only actual replacements. GPSD/NTPsec binaries are not rebuilt or rewritten.

Bind subsequent service inputs to the new full release manifest and verify the
installed payload against it. Preserve the original release and service profile;
write a new profile with the same configuration/health/client settings and the
new release reference. Check both installed CLI bytes against the candidate and
require the subsequent service preflight to verify the full candidate before continuing. Do not declare the
installed CLI corrected merely because a separate controller copy works.

For interrupted publication, inspect the update receipt and use its ordinary
rollback command under the approved recovery scope. Reverse service/configuration
first when applicable. Undo the CLI update before using the original source
installation receipt; never apply that old receipt directly over changed CLI
files. A healthy completed CLI update may remain in a fail-forward hold.

Use the most recently installed release as OLD_RELEASE after a successful update.
Derive expected replacements from its actual delta; a later service-helper-only
correction does not require rewriting the unchanged CLI. Keep every receipt needed
to reverse updates before applying an older source-install rollback.

Preflight emits native unit observations on stderr before checking required
properties. Retain both streams; stdout alone is the state JSON. MainPID belongs
to service units, while socket and timer admission uses common state properties.

## Package foundation and installation controls

Follow the [foundation-first sequence](ntp-architecture-deployment-plan-v1.0.md#foundation-first-commissioning-order)
and the [owner procedure](../../../homelab-server-configs/foundation/docs/NTP-COMMISSIONING.md).
This section preserves the existing link destination; installation details have
one owner. No NTP-local foundation installer is introduced.

## RTC commissioning and fake-clock handling

The [fleet hardware prerequisite](FLEET-QUALIFICATION.md#scope-and-prerequisites)
and governing plan own RTC bring-up. Preserve observed I2C/device identity and
approved synchronized write/reboot checks. Warm-boot initialization does not prove
battery-backed power-loss retention; OBS-10/Phase 8 retains that obligation.
[Historical RTC work](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#rtc-commissioning-and-fake-clock-handling)
explains prior decisions but does not authorize device probing or clock writes.

## Kuma maintenance during primary recovery

Before shutting down the primary, verify the host and NTP monitor IDs, endpoints and current states. Record which monitors were active, pause those two and read back both states. Keep peer monitoring active. The [readiness ledger](PRODUCTION-READINESS.md#phase-4-work-ledger) records the replacement’s monitor identities and December 8 resumption. On release or cancellation, restore only the states changed by the operation and verify fresh host and NTP heartbeats. See the [Kuma owner procedure](../../../homelab-monitoring-observability/uptime-kuma/docs/OPERATIONS.md).

## Recovery, records and validation

Record boot/network recovery, NTP availability, convergence, stability and reset
attribution separately under the [recovery stages](ntp-architecture-deployment-plan-v1.0.md#recovery-acceptance-stages).
Early controller restoration is not independent recovery-timer expiry. Inspect
uncertain state after interruption; never adopt a new boot identity silently or
replay an operation to obtain a cleaner record.

Both hosts’ Debian 11 recovery cards are retired. For recovery on either production
host, identify and verify the available recovery material for that host before an
outage. Confirm the antenna-power source and the active redirect target separately.
The [readiness ledger](PRODUCTION-READINESS.md#current-service) records their current roles.

Boot-file copies from a completed installation are retirement candidates once the old rollback is closed. Keep the current host configuration and files still used by a recovery command, including inode-linked Munin publisher proofs. The master memory-change backup has a separate owner and an off-host original. Verify the replacement copy before retiring a duplicate. Keep exact attempts in retained outcomes. Documentation cleanup
never grants evidence deletion or a new live operation.

For repository changes, run focused checks first and the required release checks
when applicable: `ntpsec/tests/run.sh`, `pre-commit run --all-files`,
`git diff --check` and the repository secret scan. Local fixtures, lint and source
provenance checks do not establish new native or production acceptance.

## Receiver trial recovery

For a future .51 serial trial only, keep .50 serving and verify that
clients remain protected if .51 cannot recover. Confirm the redirect and
account separately for direct and IPv6 clients. Correlate native source
selection, reach, leap, stratum and offsets with independently timed client
replies. A verifier error blocks acceptance but cannot establish bad time.
Preserve healthy service and correct the measurement when appropriate.
Defer if client protection is unproven. Honor the approved containment
trigger if service is unsafe or uncertainty persists to its limit. Require
evidence of a remaining gap before adding isolation. No automatic traffic
change is authorized.

For a new reviewed candidate, authorize both host reads and all four
client probes together. Each [client round](../scripts/receiver-client.py)
starts those reads concurrently, even if one fails. Keep stderr private
and separate from stdout. The diagnostic JSON includes local UTC epoch
intervals for each read and packet times where available. Match rounds
to the service invocation and restart records. Mark the phase unknown
if clock uncertainty or a transition prevents attribution. A matched
reply shows what that client saw. Transmit time minus local arrival
includes path delay and client clock error. It cannot verify accuracy.

A failed round emits no acceptance receipt. Preserve rejected replies,
timeouts and any missing reads separately. The monitor still stops on
failure. Independent supervision must continue through recovery and the
attended final check. Never replay a checkpoint to fill a missing sample.

The [stop hook](../scripts/receiver-trial.py) retains its 360-second
reversal limit. After restart it launches a separate transient
`ntp-receiver-verification.service` for the sealed operation. Inspect
the protected verification log and cleanup records. The
[host sampler](../scripts/receiver-operation.py) checks the admitted
identity, installed inputs, original restart invocation, pairing, PPS,
NTS alternatives, daemon processes and journal. The 32-minute clock
starts just before the service start command. Verifier startup, sampling
and attended checks share that deadline.

Require a matching `cleanup/local-health.json` and successful verifier
exit. Missing or conflicting evidence, expiry or failure means hold.
Keep .50 serving, protect the existing redirect, preserve the failed
operation and escalate. Never retry an uncertain recovery automatically.
Local health alone cannot release the hold. Complete the attended final
exchange with fresh dual-stack client evidence inside the same deadline.
Reassess on supervisor, unit, service or routing changes. This trial
procedure does not change normal fresh-host provisioning.

### Baseline supervision

For a new .51 baseline only, follow the [native reporting boundary](../../../homelab-monitoring-observability/supervision/README.md#native-reporting-boundary).
Start the Jetson monitor under its own unprivileged system service before the worker.
Use a private bundle and matching stage. The monitor writes
`monitor-ready.json` once and waits without contacting the hosts.
The worker validates its recovery unit and publishes `worker-ready.json`.
Have the independent admission owner bind both current boot and unit
identities and deposit the protected timer decision before activation.
A missing, expired or mismatched decision blocks receiver changes.
Use the [timer owner's publication contract](../../../homelab-monitoring-observability/supervision/README.md#admission-publication-and-evidence).
Count the original 45 seconds from the start of the workstation round.
Preserve the worker and verifier unit results before transient metadata
disappears. A successful command submission cannot establish either exit.
If the handoff cannot fit, defer the operation. Never alter a consumed
stage, restart the unit or extend the receipt to obtain a pass.

Only after a matching `baseline/started.json` and verified worker
admission may the authorized owner atomically publish
`capture-start.json` in the admitted Jetson bundle. Its contents must
match the admitted monitor readiness record. The monitor must begin
before the existing convergence cutoff. The 420-second client lease
still starts from the accepted binary checkpoint. Keep independent
supervision through cleanup and attended acceptance.

The protected `baseline/progress.json` advances only after a completed
segment is persisted. Preserve partial segments as evidence. Verify
the service restart, monotonic deadline, local health and final
exchange separately. Do not treat an observer report as authority to
restore, release the hold or accept service. These trial changes do
not change replacement-host provisioning or accepted defaults.

### Jetson access and independent recovery checks

Keep attended workstation checkpoints separate. For a fresh baseline,
bind `monitor_ipv4` and `monitor_ipv6` to the Jetson's observed IPv4 and
non-temporary local IPv6 addresses in both reviewed policies. Verify
both routes and address renewal. Stop on source drift. Keep
`client_ipv4` for workstation checkpoints. Do not copy workstation keys.
Install the [access entry](../scripts/receiver-monitor-access.py) outside
the stage under root ownership. Use three fresh Jetson keys, pinned host
keys and locked, separate accounts restricted to the Jetson IPv4 source,
with no forwarding, PTY or shell access beyond the forced entry.

| Alias in protected monitor-ssh.conf | Destination | Fixed entry arguments | Exact sudo permission |
| --- | --- | --- | --- |
| ntp-peer | .50 | status j2-svntp | Hash the four paths in the entry |
| ntp-target | .51 | status j2-svntp1 | Same four paths |
| ntp-submit | .51 | monitor j2-svntp1 OP DIGEST | Only the bound Python monitor command |

Use absolute paths with `/usr/bin/python3 -IB` for each forced entry.
Replace OP and DIGEST at review. Never pass client text to a shell.
Allow only the literal status or monitor request for that key. Bind
each alias to one host, user, identity and private known-hosts file.
Verify the reviewed effective configuration, file ownership, peer
identity, expiry and rejected cross-role access before use. The
[client](../scripts/receiver-client.py) reads that configuration at the
bundle root. Protect the configuration and code against monitor writes.
Keep keys readable only by their designated role. Restrict the private
bundle to its service identity. No key can launch a worker or publish
admission. Reject stale, concurrent or nonadvancing updates. A new
receipt cannot revive the 420-second lease.

Run `recovery-watch` separately from the monitor, using only the two
status keys and the same client source addresses. One invocation
observes both servers and four endpoints concurrently. Retain private
stderr, exit status and observation times even on failure. The command
cannot renew a lease or issue an acceptance receipt. Arrange independent
execution through the restart window before exposure. Keep it outside
the monitor's service lifecycle. Correlate with native service
invocation, boot and clock evidence as above. Distinguish missing
responses, replies marked unsynchronized and replies advertising usable
time. A failed PPS criterion alone cannot distinguish safe fallback
from bad time. Preserve the original deadline and the attended final
check. Remove only verified operation access on retirement. These are
trial prerequisites and do not alter normal NTP server installation.

### Decision receiver and verifier exit

For a future sealed baseline, the admission owner must first stage the
independently checked incident and workstation identity in protected
`monitor-admission.json` after launch and before publication. Bind
`incident`, `monitor` and `monitor_boot` to the active operation.
Never derive those values from the incoming decision.

Restrict a dedicated issuer key to a fixed forced command invoking the
reviewed `receiver-operation.py receive-supervision` entry with the
independently approved stage digest. Use absolute paths, isolated Python,
a bounded timeout, pinned host identity and no shell, PTY, forwarding
or user-controlled arguments. The only accepted original command is
`publish-supervision`. The server's key restriction authenticates the
issuer. The command string alone provides no authentication. Keep the
read-only collector key separate. Do not enable this path without review
of the actual account, privileged boundary and immutable command binding.

The [issuer](../../../homelab-monitoring-observability/supervision/README.md#admission-publication-and-evidence)
supplies at most 4,096 canonical JSON bytes on stdin, then EOF. The
receiver checks the current worker, host, operation, monitor, stage,
incident and deadlines before one exclusive write. Match the private
acknowledgement against the expected operation, incident and payload
digest. On ambiguity inspect retained state under authority. Never
reissue. Receipt confirms publication only.

If the launch command fails after restart, inspect
`cleanup/verification-failed.json` and the manager journal. A lost
response may leave a running verifier. Preserve the first failure,
do not relaunch and withhold acceptance even if health later appears.
Check actual service and client state before considering intervention.

The verifier's own stop hook writes `cleanup/verifier-exit.json` before
unit unload. It records the main process result, execution code, status,
boot and device, unit invocation, restart window and monotonic end.
Require the same verifier invocation in the intent and local health
record, a successful normal zero exit and completion before expiry.
Missing or conflicting evidence blocks final acceptance. Keep the unit
journal for the stop hook's own outcome. The receiver reversal hook,
attended final check and original deadline remain in force. Include
both revised receiver scripts in any future reviewed stage. Normal
fresh-host provisioning is unchanged.
