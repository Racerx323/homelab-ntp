# NTP service operations and maintenance

Use this document for an installed service. [Fleet qualification](FLEET-QUALIFICATION.md)
owns commissioning through `clockmaker.py`; the [README](../README.md) is its command
entrypoint. The [architecture plan](ntp-architecture-deployment-plan-v1.0.md) defines
requirements. [Readiness](PRODUCTION-READINESS.md) owns current state and open work.

The [historical operations record](OPERATIONS-HISTORY.md) preserves the pilot
acquisition, cutover, diagnostic and maintenance attempts. Its commands and pending
states are not prerequisites for a fresh installation. No procedure here authorizes
target contact, mutation, reboot, failure injection or notification.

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
[the original record](OPERATIONS-HISTORY.md#leapfile-monitoring-and-routine-maintenance).

## Statistics, monitoring and dashboard

The [statistics policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz)
owns paths, four-stream retention and budget requirements. Verify actual writers,
rotation/active aliases, available bytes/inodes and freshness; configured paths do
not prove data exists. Preserve OBS-02/D1–D5: planning budgets do not establish
unmeasured burst capacity or reserved free space.

The [Munin NTP profile](../../../homelab-monitoring-observability/Munin/node/profiles/ntp/README.md)
owns readers, limits and producer-record validation. Check both node output and
master registration, scheduled collection and fresh graphs. A node plugin response
alone does not establish dashboard onboarding. The
[coverage matrix](PRODUCTION-OBSERVATION-CONTRACT.md#coverage-and-persistence-reconciliation)
records the dated acceptance scope, not a current inventory of every client/VLAN.

The retention producer must publish success only when its actual cleanup rule
completes, including a genuine no-op. A global logrotate run that skips the rule is
not success. Needrestart's [producer contract](../../../homelab-server-configs/Needrestart/README.md#job-success-record)
owns its independent record; neither success record proves downstream notification
delivery. Never synthesize or backdate records to clear monitoring.

Use [permanent ntpviz operations](../ntpviz/PERMANENT.md) for schedules, bounded
storage, stale/failure monitoring, last-good restoration and credential retirement.
Do not use the trial or proposal as a recurring installer. Observe actual input
coverage; complete-line prefixes are not an atomic multi-file snapshot. Master
reboot persistence remains the separately tracked AB-W-022 obligation.

## Foundation services and management

The [foundation commissioning owner](../../../homelab-server-configs/foundation/docs/NTP-COMMISSIONING.md)
owns packages, mail, Webmin, needrestart and watchdog handoffs; Munin keeps its
own installer. Use their current profile and shared preflight/execution tasks.
NTP-specific monitoring starts only when the NTP service exists and its checks
are meaningful. Watchdog installation does not prove hardware reset recovery.

The replacement's approved Webmin exception is trusted-LAN HTTP through
`ntp.local.theama.co:10000`. Confirm a fresh canonical-hostname login, full dashboard
and normal refresh; independently verify fixed-family DNS/HTTP transport. IP-login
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

EEPROM inhibition and protected boot backups are independent obligations. An OS
package update does not authorize firmware flashing or removal of inherited
controls. Do not replay the historical 22-package update or a consumed maintenance
review. Restore only controls whose ownership and original state are established.

## Source build

Use the [README command reference](../README.md#fresh-source-lifecycle) and
[fleet build procedure](FLEET-QUALIFICATION.md#bounded-build-and-protected-handoff).
For a planned source update, review pins and source/security changes, build as an
unprivileged user, compare manifests and retain the currently installed state.
Keep host configuration and learned drift separate from the release. Source
updates do not automatically change PPS settings, regenerate ntp.conf or reboot.

## Live installation and rollback

[Fleet qualification](FLEET-QUALIFICATION.md#recovery-and-interruptions) owns
installation and recovery. Bind current backups, installed manifest, service state
and the approved conditional recovery path before mutation. Do not reconstruct an
installer from historical cutover commands or import code from old receipts.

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
[Historical RTC work](OPERATIONS-HISTORY.md#rtc-commissioning-and-fake-clock-handling)
explains prior decisions but does not authorize device probing or clock writes.

## Kuma maintenance during primary recovery

Before shutting down the primary, verify the host and NTP monitor IDs, endpoints and current states. Record which monitors were active, pause those two and read back both states. Keep peer monitoring active. Aaron reviews the replacement’s maintenance at production acceptance; the [readiness ledger](PRODUCTION-READINESS.md#phase-4-work-ledger) identifies the monitors and checkpoint. On release or cancellation, restore only the states changed by the operation and verify fresh host and NTP heartbeats. See the [Kuma owner procedure](../../../homelab-monitoring-observability/uptime-kuma/docs/OPERATIONS.md).

## Recovery, records and validation

Record boot/network recovery, NTP availability, convergence, stability and reset
attribution separately under the [recovery stages](ntp-architecture-deployment-plan-v1.0.md#recovery-acceptance-stages).
Early controller restoration is not independent recovery-timer expiry. Inspect
uncertain state after interruption; never adopt a new boot identity silently or
replay an operation to obtain a cleaner record.

Old-card recovery restores its original OS/hostname/configuration, not physical
wiring or network policy. Confirm the actual antenna-power source before an outage.
Deadline-only rollback is superseded for the current replacement by Aaron's safe
fail-forward decision; safety containment and native recovery remain binding.

Keep current status in readiness, concise milestones in HISTORY and exact attempts
in retained outcomes. Preserve unique evidence and protected recovery copies until
their consumers and retirement conditions are satisfied. Documentation cleanup
never grants evidence deletion or a new live operation.

For repository changes, run focused checks first and the required release checks
when applicable: `ntpsec/tests/run.sh`, `pre-commit run --all-files`,
`git diff --check` and the repository secret scan. Local fixtures, lint and source
provenance checks do not establish new native or production acceptance.
