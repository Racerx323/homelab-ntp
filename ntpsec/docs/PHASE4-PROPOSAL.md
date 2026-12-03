# Phase 4 — J1 readiness and rebuild proposal

Originally prepared November 30, 2026. The replacement now runs as j2-svntp;
V9 completed foundation technical acceptance December 1. The current Window 2
candidate and execution state are in [readiness](PRODUCTION-READINESS.md).
This proposal itself grants no target authority. Preserve Aaron's later scope
amendment: safe fail-forward holds on deadline expiry, with native activation
recovery unchanged and Kuma review at production acceptance.

The [architecture plan](ntp-architecture-deployment-plan-v1.0.md#phase-4-rebuild-and-accept-j1-svntp)
owns requirements; [OPERATIONS](OPERATIONS.md) and
[FLEET-QUALIFICATION](FLEET-QUALIFICATION.md) own reusable procedures.
[Readiness](PRODUCTION-READINESS.md#phase-4-work-ledger) owns tasks and decisions;
HISTORY owns milestones. This proposal defines the next operational scope,
not a second task ledger.

## Intended result and accepted baseline

Clean-install the primary role currently named `j1-svntp` with replacement
hostname `j2-svntp`, planned production IPv4 `10.1.0.50` and ULA
`fd36:5aa8:6971:1::50`, using the reusable `clockmaker.py` lifecycle. Preserve
its working Debian 11 card intact as the exclusive replacement recovery medium.
Aaron selected DHCP for first boot and will supply its address. Production static
addresses remain a later network-owner step; verify all identities at admission.
This is not an in-place distribution upgrade or a copy of J2's private receipts.

J2 Phase 3 is accepted, current tuning is retained, reusable-input reconciliation
AB-W-003 is complete, and the permanent ntpviz dashboard is accepted November 30.
Preserve OBS-02/D1–D5, D6/D7 and all dashboard limitations, including late closeout
boundaries and Aaron's separately deferred master reboot-persistence check.
Those accepted outcomes release preparation for Phase 4; they do not prove J1
hardware, current client continuity or authorize primary shutdown.

## Readiness facts and gaps

| Area | Retained fact | Required before the affected action |
| --- | --- | --- |
| Surviving service | J2 accepted with GPS/PPS and dual-stack client evidence | Current health and independent IPv4/IPv6 client responses, then evidence under the selected antenna maintenance arrangement |
| Shared antenna | November 30 V3 transfer completed: J2 on DC PASS, J1 on DC BLOCK, unused port capped | Preserve this mapping; revalidate J2 reference/client health before J1 outage |
| Recovery/media | New SanDisk High Endurance microSDXC 128 GB, retained Debian 11 card and operator KVM confirmed | Bind exact image/write verification and card identities; preserve exclusive old-card replacement |
| Primary platform | Plan requires fresh supported Debian/Raspberry Pi OS commissioning | Current board/HAT/receiver/boot media, architecture, kernel, UART/PPS and interface identity; no copying J2 mappings or boot IDs |
| Network | Plan specifies primary .50/::50 and independent servers | Current addresses/routes/DNS, intended clients, complete UniFi rule/source-list baseline and single-rule handover |
| Base OS | Fleet-owned prerequisite | Approved image, authenticated artifacts, all applicable updates and required reboot, explicit exceptions, clean package state |
| Core lifecycle | Repository implementation and local qualification exist | Fresh J1 profiles, actual native preflight, source/build dependencies and newly approved timing implemented/qualified |
| Maintenance/integration | Core clockmaker does not install every fleet component | Owner-specific watchdog, Webmin, needrestart, Munin, leap/retention/reporting procedures and J1 dashboard addition; prevent missing or duplicated jobs |

### Original operator arrangement — before November 30 transfer

Completed preparation; retained in the [Phase 4 preparation history](PHASE4-PREPARATION-HISTORY.md#original-operator-arrangement--before-november-30-transfer).
Current state and pending work remain in [readiness](PRODUCTION-READINESS.md).

### Historical transfer procedure — completed under V3

Completed preparation; retained in the [Phase 4 preparation history](PHASE4-PREPARATION-HISTORY.md#historical-transfer-procedure--completed-under-v3).
Current state and pending work remain in [readiness](PRODUCTION-READINESS.md).

### Current network handover baseline — November 30

The J1-first correction and subsequent [V3 J2 handover](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-handover-20261130-v3/outcome.md)
are complete. Existing UDP/123 DNAT targets .51 and the restricted same-LAN SNAT
companion matches .51, translating source to 10.1.0.1. The nine-member redirect
group is unchanged; Local Servers: NTP contains .50/.51 only. J2 now powers the
antenna through DC PASS; J1 uses DC BLOCK and the unused port remains capped.
Fresh reference/client continuity, paired publication and bounded ordinary
traffic checks passed. J1 remains running; no shutdown or Kuma pause occurred.

The earlier preparation sections retain their original assumptions and sequence;
they do not describe the current cable or rule state. Do not restore the old .3.1
exemption or TCP/UDP redirect. Two saves are not atomic; live rollback was not
exercised. No secondary redirect or automatic failover exists. Return both targets
to .50 only after J1 acceptance under separate authority. IPv6 redirection remains
required before project closeout under P4-W-007.

### Kuma maintenance before J1 shutdown

Before shutdown or upgrade, identify the Kuma host monitor for 10.1.0.50 and the
NTP service monitor targeting J1 by actual ID/type/endpoint. Follow the owning
[Kuma procedure](../../../homelab-monitoring-observability/uptime-kuma/docs/OPERATIONS.md):
record prior state, pause those individual monitors and verify both pauses before
shutdown. Keep J2/NTP1 and unrelated monitors active. Transfer/handover leaves J1
running, so do not pause them merely for preparation or to hide a failed check.

The shutdown review must bind the maintenance end or next attended checkpoint,
with Aaron responsible for restoration. On cancellation or recovery, restore only
the active state changed by this operation and verify fresh successful host/NTP
heartbeats; preserve pre-existing pauses. An overdue pause or failed heartbeat
remains open. No broad alert suppression or notification test is included.

### Historical preparation and consumed observations — November 30

Completed preparation; retained in the [Phase 4 preparation history](PHASE4-PREPARATION-HISTORY.md#historical-preparation-and-consumed-observations--november-30).
Current state and pending work remain in [readiness](PRODUCTION-READINESS.md).

### Measured return-path defect — November 30

Completed preparation; retained in the [Phase 4 preparation history](PHASE4-PREPARATION-HISTORY.md#measured-return-path-defect--november-30).
Current state and pending work remain in [readiness](PRODUCTION-READINESS.md).

## Approved timing contract and implementation gap

Aaron approved on November 30:

- Allow up to **30 minutes for fresh activation to converge**, retaining the
  precision checks: selected PPS absolute offset at most 5 ms, jitter at most
  1 ms, three consecutive samples 90 seconds apart.
- Use a separate **45-minute independent recovery deadline** for the unfinished
  activation transaction. Do not reset that deadline on reconnect or retry.
- Retain fresh external-client evidence and at least five minutes remaining for
  acceptance/commit. With convergence consuming 30 minutes, budget the following
  ten minutes for client checks/commit and reserve the last five for recovery.

The implementation now admits 90–1800 seconds of convergence and records a
2700-second activation recovery deadline. Configuration-only recovery retains
1800 seconds. Timer creation derives its remaining delay from that recorded
deadline; reconnecting does not restart it. Local boundary and abandoned-trial
recovery tests pass. The independent client requires Linux and the declared
hostname, not the server's Debian 13/aarch64 platform. Native capabilities and
J1 recovery remain unproved until the separately approved trial.

Precision convergence is distinct from boot/network and usable-NTP availability.
Retain the accepted recovery-stage distinctions; do not describe 30 minutes as
permission for ordinary service outage. Aaron approved 30 minutes of post-convergence
stability observation on November 30 without restarting the daemon. That stability period is
outside the unfinished activation timer and cannot be shortened by a quick boot.
For final J1 production observation, Aaron approved the established 48-hour ordinary-
service criteria with J1-specific sources and entry checks on November 30.
Historical J2 exceptions do not automatically apply to J1. J2 evidence is not
J1 acceptance.

## Smallest current-state inspection to prepare

Completed preparation; retained in the [Phase 4 preparation history](PHASE4-PREPARATION-HISTORY.md#smallest-current-state-inspection-to-prepare).
Current state and pending work remain in [readiness](PRODUCTION-READINESS.md).

## Proposed rebuild sequence and approval boundaries

1. Complete current readiness and qualify the timing correction locally. Bind
   host, configuration and service profiles to declared authenticated artifacts,
   a reviewed checkout and configurable cache/work/current-run journals.
2. Prepare and separately authorize the antenna continuity procedure. Verify J2
   GPS/PPS and both client families with that arrangement before J1 shutdown.
3. Under the network owner's separately approved operation, retarget the repaired
   DNAT and SNAT pair from J1 `.50` to J2 `.51` after J2 continuity passes.
   Verify both rule readbacks and real redirected traffic. There is no secondary rule. On failure restore the exact
   baseline and keep J1 running; final Phase 6 policy remains separate.
4. Verify the scoped Kuma maintenance gate before shutdown. Preserve the primary
   card and current configuration. Commission the new OS
   on separate media under the fleet owner's scope, finish updates/reboot and
   verify native prerequisites before NTP installation. Do not boot both media
   as concurrent hosts sharing .50/::50.
5. Execute the reviewed clockmaker prepare/build/configure/install/apply/activate/
   client/accept sequence. Use `timeservice.service`, not stock GPSD/NTP units.
   Start disabled at boot until native and external acceptance pass. Keep
   current-run backups and receipts outside the target's sole failure domain.
6. Qualify the bounded recovery branch and one explicitly approved ordinary
   reboot, with current identities, automatic startup and post-boot health.
   Controller-loss recovery, deliberate failure injection and notifications must
   be explicitly included where needed; this prose grants none of them.
7. Complete J1 maintenance/monitoring and dashboard owner integrations, hardware,
   mail/watchdog and sustained-observation gates before production acceptance.
   Reuse working owner procedures; do not build a new framework per component.
8. After J1 acceptance, return the existing IPv4 DNAT/SNAT targets to J1 and verify
   actual client traffic. Record final antenna power mapping and retained
   recovery ownership. Later DNS/SRV and Phase 6–8 work stay separately scoped.

Use one coherent node deployment/recovery review where practical, plus required
owner-controlled network/power actions. Include bounded diagnostics and recovery
inside their approval instead of asking at each command. Do not seal while exact
hardware, execution inputs or affected client behavior remain unspecified.

## Replacement monitoring and maintenance after reboot

Use the December 3 reboot as the core-service baseline. Foundation V9 verified 29 generic Munin plugins from J1-SVMF over both families and left master configuration untouched. The remaining P4-AC-05 evidence belongs to `j2-svntp` (.50 / ::50). [Foundation outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v9/outcome.md) · [Reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md)

Start with one bounded read-only inventory of the replacement and J1-SVMF. Record effective unit, timer and cron definitions, last/next triggers, producer records, node plugins and access rights. On the master, resolve effective includes, canonical node names, update targets, RRD directories, rendered sites and contact bindings for the legacy host, replacement and serving peer. Use these observations to identify which owner changes are actually needed.

| Owner and integration | Evidence needed for the replacement |
| --- | --- |
| NTP leap maintenance | Read the installed leapfile, expiry, owner, effective fetch service and timer, and latest native result. Bind the replacement paths and service account before enabling any missing schedule. Distinguish initial invocation from genuine four-week recurrence. If recurrence falls beyond acceptance, record its due date, owner and disposition. [Fleet timer](../templates/ntpleapfetch.timer) |
| Statistics retention and fleet reporting | Check actual stats output, rotation, free bytes/inodes and retention configuration. Trace the retention and needrestart reporting schedules to their own successful completions and root-private records. Confirm that Munin reads both records and reports their ages. A guarded needrestart scan alone cannot establish scheduled reporting or mail delivery. [Statistics retention](../scripts/statistics-retention.py) · [Producer record contract](../../../homelab-monitoring-observability/Munin/node/profiles/ntp/README.md#producer-success-record-contract) · [Needrestart owner](../../../homelab-server-configs/Needrestart/README.md) |
| Munin node and master (P4-W-025) | Bind NTP health, statistics, storage and job readers to replacement paths and actual receiver associations. Verify config/fetch from the master over both families. Register one canonical updater after resolving legacy names and RRD ownership. Verify successive scheduled updates, fresh graphs, limits and private HTML/PNG for the replacement while the peer continues updating. Reconcile alert routing and delivery with the notification owner. [Node profile](../../../homelab-monitoring-observability/Munin/node/profiles/ntp/README.md) · [Master lifecycle](../../../homelab-monitoring-observability/Munin/master/configuration-lifecycle.md) |
| ntpviz | The permanent master profile names .51 and uses shared output and status paths. Bind a distinct replacement source, restricted read access, publication paths and freshness monitoring before onboarding .50. The [replacement onboarding proposal](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-onboarding-preparation-20261203-v1/review.md) binds the source, candidate paths, schedule and remaining owner changes. Verify genuine refresh, correctly labelled 1-, 7- and 30-day reports, available input span and last-good recovery for each affected site. [Master profile](../ntpviz/permanent/svmf.json) · [Publication owner](../ntpviz/PERMANENT.md) |
| Hardware, watchdog and notifications | Capture replacement cooling, thermal and undervoltage state under ordinary load. Reconcile effective watchdog/reset controls and actual mail receipt against fleet requirements. Record any missing native proof or operator disposition. The peer’s watchdog exception applies only to .51. [Watchdog owner](../../../homelab-server-configs/watchdog/readme.md) · [Observation criteria](FINAL-OBSERVATION-CONTRACT.md#acceptance-criteria) |

After integration evidence and any explicit deferrals are recorded, prepare the separate 48-hour review with replacement-specific streams, graph identities, fresh independent client boundaries and job schedules. Keep Kuma monitors 14 and 3 paused until Aaron’s production-acceptance review (P4-W-010). The serving peer retains redirected traffic and antenna power.

## Recovery and acceptance criteria

| ID | Required result |
| --- | --- |
| P4-AC-01 | J2 serves real IPv4/IPv6 clients with verified antenna-power continuity during the planned J1 outage |
| P4-AC-02 | Fresh updated OS and explicit J1 inputs; no historical pilot/evidence directory required to install |
| P4-AC-03 | Native source build, configuration, timeservice, GPS/PPS/NTS, client restrictions/discovery and approved timing pass |
| P4-AC-04 | Independent unfinished-activation recovery, restoration and planned reboot outcomes captured; failures not replayed or hidden |
| P4-AC-05 | Fleet maintenance, monitoring, reporting and J1 plots work under their owners; selected production observation passes or Aaron dispositions exceptions |
| P4-AC-06 | Primary DNAT restored only after acceptance, real traffic verified, recovery records exported and owned staging retired |

On failed installation, retain partial records and use the reviewed current-run
restore path. If necessary, power off J1 and reinstall its preserved old card as
an exclusive replacement. Keep J2 DNAT active while verifying the old primary's
service; only then consider restoring primary traffic. Preserve the established
antenna power arrangement through fallback. Never take both nodes down together.
A failed measurement is not permission to repeat a mutation or weaken a limit.

## J1 installation validation and input binding — November 30

Aaron's explicit objective is to validate the repeatable `clockmaker.py` install
through J1's rebuild, yielding a correct, working NTPsec server with the accepted
tuning. Do not bypass a lifecycle defect with a pilot wrapper or a hand-edited
passing receipt. Correct reusable code, qualify the affected transition, then
resume only within the operation's approved authority. Retain defects and partial
results; successful eventual installation does not erase failed attempts.

Use the accepted J2 tuning as the starting policy, with J1-specific identity and
measured device/account inputs. Optional experiments remain in
[FUTURE-OPTIMIZATIONS](FUTURE-OPTIMIZATIONS.md). Optimization acceptance means the
approved timing, resource, resilience and maintenance criteria pass on J1; it does
not claim an unmeasured optimum or guarantee that no future error can occur.

### Imaging and initial access record

Aaron reported December 1 that Raspberry Pi OS Lite 64-bit, release dated
**2026-12-01**, was written to the replacement SD card and successfully verified.
This supersedes his earlier same-day report that imaging had not started. Record
this as operator-reported write verification. Subsequent read-only inspection of
Windows G: confirmed the boot-partition release and provisioning files; it does
not independently verify the entire image or establish first-boot success. The selected medium is the new SanDisk High Endurance
128 GB card; preserve the working Debian 11 card intact.

The exact image filename/source digest and Imager version were not supplied.
Trixie remains the selected platform; confirm the installed OS and provisioning
at first-boot admission rather than treating the release date as proof of them.
Aaron selected `j2-svntp`, `ama`, DHCP for first boot and the existing operator
SSH public key. The card actually contains lowercase `j2-svntp`, `ama` and password
SSH, without a public key. Aaron approved lowercase identity and installing the
reviewed public key through KVM before the first remote login. He supplies the
DHCP address after boot. Never place a private key,
password or Wi-Fi secret in repository inputs or the review.

Set locale/timezone to the intended operating values (America/Chicago), with
Ethernet management; do not invent Wi-Fi credentials. First boot requires KVM
verification of the actual hostname (including any Imager normalization), OS/architecture, medium and new SSH host-key fingerprint.
Keep the old trusted key for old-card recovery. Use the new verified key only for
the new OS; no automatic trust replacement or disabled host-key checks. The new
card is an exclusive replacement, never another running .50 host.

### Declared values versus native-derived values

| Output/input | Bound policy and source | Native completion rule |
| --- | --- | --- |
| Host/platform | Replacement j2-svntp (legacy recovery j1-svntp); Raspberry Pi OS Lite Trixie arm64; rev6.4 HAT; new 128 GB card | Record board, OS/kernel, boot/root device, firmware and image identity after first boot; admit new boot ID |
| Network | .50/22, gateway 10.1.0.1, planned ULA fd36:5aa8:6971:1::50/64; DNS VIP .55/::55; Ethernet | First boot uses DHCP at the operator-reported address. Network owner binds actual interface/MAC, connection owner, IPv6 route/RA and resolver configuration before later static publication; preserve current .51 NAT |
| host.json | Closed clockmaker schema, verified replacement hostname, hash-bound source-build-recipe.json | Populate exact installed package map and actual Python version/module directory after base commissioning; no guessed package versions |
| Source artifacts | Existing recipe: GPSD 3.27.5, NTPsec 1.2.5, two build jobs and pinned publisher hashes | Verify signatures/provenance and cache bytes; select any source update through explicit review, not an implicit latest-version download |
| configuration.json | Canonical drift/leap/statistics paths; maintained timeservice unit; approved three NTS servers and LAN ACL policy | Bind J1 NTP text, unexpired leapfile and supervisor bytes; validate each digest through configure preflight |
| UART/refclocks | 115200 baud, supported /dev/serial0 and /dev/pps0 interfaces; wait acquisition policy | Confirm devices, pin/overlay and actual distinct TOFF/PPS SHM mapping on new OS. Legacy SHM0/1 and J2 SHM0/2 do not determine new J1 mapping |
| NTP privilege | Explicit non-root ntp:ntp account; source-built foreground daemons | Fleet owner provisions account; record actual UID/GID and expected native credential arrays, then verify runtime credentials |
| service.json | J1 target .50/::50; 1800-second convergence, 30-second samples, three consecutive passes, offset <=5 ms/jitter <=1 ms | Bind newly generated release/configuration manifests, mapped peers and credentials; use real preflight, not synthetic outputs |
| Independent client | J1-SVMF; fixed sources 10.1.3.83 and fd36:5aa8:6971:1::83 | Verify native client capabilities, routes and mDNS before trial; Windows boundary discovery uses Windows networking, not WSL |
| Kuma maintenance | Host: j1-svntp ID 14; NTP ID 3; Aaron reports both UP | Bind actual endpoint/type, interval, current active state and timestamp; verify both paused before shutdown and restored afterward |
| Acceptance | 30-minute post-convergence stability; separate 48-hour observation approved | Verify fresh J1 entry gates and independent streams; no inherited J2 exception silently closes a J1 failure |

Do not fill native-derived fields with nulls, placeholder versions or fixture data
in an executable profile. Generate the ordinary closed-schema files once those
values exist, validate with the same implementation used for execution and retain
the generated hashes. A sealed operation may authorize that bounded generation
from reviewed discovery rules; it must not require new-OS observations before the
new OS can be commissioned. This is not permission for unbounded discovery or
unreviewed configuration changes.

### Fleet commissioning ownership and verification

Follow the [governing foundation-first order](ntp-architecture-deployment-plan-v1.0.md#foundation-first-commissioning-order):
base OS, fleet application baselines, clockmaker GPSD/NTPsec, then service-dependent
integration and acceptance. Webmin, mail, needrestart, watchdog and Munin baseline
installation/configuration precede the core trial. Explicitly control watchdog
reset behavior and defer only NTP-dependent checks/triggers until NTP is ready.

Base OS imaging, full update and required reboot precede the core trial. Bind
firmware/EEPROM behavior and package simulation to the image; do not repeat the
J2 historical update wrappers. Provision runtime accounts, UART/PPS/RTC/network
through their owners. Resolve hardware details from retained J1 boot configuration
and fresh native state, not assumed equivalence with J2's HAT revision.

Webmin, watchdog and needrestart belong to server-configs; mail to its fleet
owner; Munin and ntpviz integration to monitoring. The foundation directory's
application procedures are not a ready-made J1 installer. Bind J1-specific owner
inputs before using them. Keep these dependencies explicit in the final review:
core installation success is not completion of host maintenance, mail delivery,
watchdog recovery, graph integration or final production observation. No notification
test or failure injection is authorized by this preparation.

### Commissioning command binding — December 1 preparation

The release date and successful write verification are now operator-reported.
Imager version and image provenance details remain unrecorded. Keep the old card
running until an approved operation verifies both Kuma pauses. Preserve the
November 30 preparation records as historical inputs; do not reseal them to
imply that imaging had already occurred then.

Use the existing [clockmaker command sequence](FLEET-QUALIFICATION.md#execution-sequence-after-approval)
for the core installation, with phase-specific preflight and current-run receipts.
Complete the following owner bindings in the same rebuild review before sealing;
these are remaining preparation tasks, not instructions to run on a target now.

| Commissioning boundary | Reusable implementation and remaining binding |
| --- | --- |
| New OS admission | Bind console-verified hostname, DHCP address and new SSH fingerprint; record image, root medium, OS/architecture, package state and current boot. Do not reuse the old card's key as proof of the new OS. |
| Base OS and build prerequisites | Bind native package refresh, simulation, full update, dependency installation and required reboot commands to the selected image. Include firmware/EEPROM effects, package-hook notification effects, pending package state and old-card recovery. A package list alone is not an executable update procedure. |
| Accounts, boot and network | Bind the fleet-owned non-root ntp account, actual UID/GID, UART/PPS/RTC settings and network-owner transition from DHCP to planned static addresses. Preserve the .51 NAT pair and J2 antenna power. Do not copy legacy or J2 SHM mappings. |
| Webmin | Use the [Webmin owner](../../../homelab-server-configs/Webmin/README.md) with Aaron's December 1 host-specific exception: direct HTTP at `http://ntp.local.theama.co:10000`, restricted to trusted LAN management. Caddy onboarding and the proposed webmin-ntp alias are cancelled. Bind exact listener/access configuration, authenticated browser checks and restoration; require only `10.1.0.50:10000` and `[fd36:5aa8:6971:1::50]:10000`, with no localhost listener requirement. |
| Watchdog | Use the [watchdog owner](../../../homelab-server-configs/watchdog/readme.md): identify and adopt or explicitly change the native owner/settings. No generic daemon installation or replay of a J2 panic test. Fresh J1 recovery qualification remains distinct. |
| Needrestart and mail | Bind the [Needrestart owner](../../../homelab-server-configs/Needrestart/README.md) producer, Raspberry Pi kernel filter and schedule to the fleet mail configuration. Establish supported recipient/sender and notification authority before enabling jobs; no delivery test follows from preparation. |
| Core NTPsec | Use only clockmaker prepare/build/configure/install/apply/activate/check-client/accept-service. Generate closed-schema inputs from the approved discovery rules and validate with the execution implementation. Preserve the approved 1800/2700-second limits and separate stability period. |
| Monitoring and closeout | Bind J1 Munin objects, dashboard source and Kuma IDs 14/3 to their actual endpoints; require fresh results after resume. Use current-run restore commands and old-card fallback without changing J2. Bind reboot persistence and the separate 48-hour observation before their execution. |

The foundation README explicitly excludes use as a standalone fleet installer;
its existing application inventory must not be used as a shortcut for j2-svntp.
Local lifecycle qualification already exists, but it does not qualify these
unbound owner transitions or establish native compatibility with the replacement
image. Finish those command/result/recovery bindings together; do not claim an
executable seal on the basis of policy tables alone.

The native trial must preserve complete build/test logs, fresh phase-specific
preflight results, installation/configuration receipts, real client-challenge
results, recovery outcomes and reboot measurements. Export them off-node. Require
no unresolved installation error, configuration drift or unexplained acceptance
failure. Explain benign diagnostics individually; do not suppress all warnings.
Do not broaden tests or add orchestration merely to reproduce target hardware in
a fixture. Existing local lifecycle tests support contracts, not J1 qualification.

## Concrete next checkpoint

[Readiness](PRODUCTION-READINESS.md#decision-and-next-action) owns the current next
action. The preparation checkpoints retained below describe their dated stage;
the December 2 whole-commissioning reassessment supersedes them as a work queue.

The [December 1 commissioning review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-commissioning-20261201-v1/review.md)
binds inspected boot inputs, approved lowercase `j2-svntp`, KVM public-key
installation, native input generation and bounded GPSD pairing. The full offline
suite and local Windows boot-pair publication/restoration qualification pass.
The [network-owner procedure](../../../homelab-network/Ubiquiti/ntp-primary-host-network.md)
binds the DHCP-to-fixed-address transition and KVM recovery; actual new-OS profile
and connectivity remain native admission checks.

The coordinated candidate now binds the foundation owner phase entrypoint,
signed runtime package resolution, guarded Munin publication/containment and
native clockmaker deadline recovery, independent acceptance, stability and
ordinary persistence reboot. Local qualification supports these contracts;
actual new-host behavior remains live admission/acceptance. Review its exact
seal before execution. P4-W-012/013 track preparation and native acceptance;
P4-W-010 owns Kuma readback/restoration. Later NTP-dependent integration and the
48-hour final observation are separate, not implicit in core qualification.
Aaron approved two attended windows of up to four hours each: foundation
acceptance first, then clockmaker/recovery/stability. In each window, stop forward
work at hour three and reserve the final hour for recovery. Choose each start
when ready; J2 continues serving throughout. Between windows retain verified
foundation state and the recorded Kuma maintenance/restoration disposition.

The November 30 transfer is complete and consumed. J2 supplies antenna power;
both IPv4 NAT targets remain .51. The old card stays running until verified
maintenance of Kuma monitors 14 and 3 and an approved shutdown. This preparation
made no card writes, target connection, monitor changes or shutdown. Preserve
accepted J2 state, historical preparation records and separate obligations.

### Foundation Webmin RAM selection

Follow the governing foundation-first sequence and the Webmin owner's RAM policy:
apply memory caps only to hosts with at most 1 GiB RAM. Above that threshold,
select no Webmin memory or swap cap using current host facts. Keep accounting
and require working authenticated dashboard content over both families with no
new OOM/restarts before foundation acceptance. This does not modify accepted
peer deployments or reopen their historical acceptance.

## Whole commissioning reassessment — December 2

The required deliverable is a repeatable **complete host commissioning and NTPsec
installation**, with clockmaker as the NTP entrypoint and fleet applications in
their owning repositories. It is not a collection of successful continuation
receipts. j2-svntp1 production acceptance remains valid; the replacement has not
proved that end-to-end build process. Local component tests did not establish it.
No new target operation or successor is authorized by this reassessment.

### What the accepted peer actually established

The accepted [peer configuration](../configs/j2-svntp1-ntp.conf) already defines
drift, leapfile, statistics/protostats, preferred PPS, selectable NMEA, NTS and
access restrictions. Those directives are also in the fleet template and the
replacement's applied configuration. They were not missing. The stale candidate
comment is corrected in the repository mirror and template; active directives
are unchanged. Frozen deployments, captured originals and seals retain their
original bytes. A repository comment correction does not change a deployed file.

The retained [October 14 commissioning result](/home/aaron/code/.local-evidence/homelab-ntp/current/service-monitor-20261014-v5/outcome.md)
used PPS-first acquisition and promoted the final sources without restarting
ntpd. The [October 15 inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/production-inspection-20261015-v1/outcome.md)
then observed learned drift on that host. Its capture has an unrelated assumed
GPSD-account failure, which remains recorded; the drift observation is retained.
The later [ordinary all-source transition](/home/aaron/code/.local-evidence/homelab-ntp/current/production-transition-20261015-v2/convergence-outcome.md)
passed convergence, followed by separately accepted client/restart/boot checks.
This chronology does not prove that a fresh host without learned drift follows
the same startup behavior or converges within the same bound.

Before this correction, `prepare-fleet-inputs.py` emitted ordinary all-source
startup directly. That omitted the accepted peer's first acquisition sequence.
The corrected generator binds the existing supervisor/PPS helper with this host's
observed units and declared upstreams; absent drift selects PPS-first promotion,
and present numeric drift selects ordinary startup. Both retain the 30-minute
precision gate. Present drift alone is not evidence of learned-frequency quality.
Historical records explain this design gap; they must not become installation
inputs or require copying another host's drift, UID/GID, SHM mapping or old bundle.

### Lessons mapped to current owners and remaining work

| Accepted lesson or observed failure | Current reusable owner/path | Disposition before another successor |
| --- | --- | --- |
| Foundation installs use one signed package selection/cache, explicit stdin and native prerequisites | Server-configs `foundation/ansible/prepare.yaml`, `configure.yaml`, package-root/cache helpers | Cache, mail EOF and Socket6 corrections exist. Bind the same owner entrypoint from preparation through acceptance; do not add missing executable behavior in reviews. Successful continuations do not prove a fresh uninterrupted install. |
| Webmin must tolerate generated settings, use host-appropriate resources and prove its real browser session | Server-configs `foundation/ansible/commission-ntp.yaml`, `correct-webmin.yaml`, shared Webmin start tasks and browser finish | V9 passed on the replacement after the preceding failures. Preserve that accepted baseline; do not reinstall it. Future fresh commissioning must use the same corrected tasks and native predicates, with canonical-hostname dashboard and independent family transport checks. |
| Monitoring installation includes its actual downstream consumer | Monitoring Munin installer and master registration procedure | V9 proved node plugins and master queries, not dashboard registration. P4-W-025 remains an owner integration; node installation is not complete monitoring onboarding. |
| Every host has its own network identity and permits | Network-owner per-host NTS admission, followed by clockmaker authenticated-peer checks | Replacement permits and native NTS exchange now pass. Keep this prerequisite before activation; a peer MAC permit or fixture cannot substitute. |
| First frequency acquisition differs from a restart using learned drift | NTP `prepare-fleet-inputs.py`, `clockmaker-service.py`, existing supervisor/PPS helper | P4-W-030: local implementation binds observed drift state and reuses PPS-led commissioning for absence; qualify that path natively. Preserve all-source production startup and selectable NMEA; changes to commissioning behavior/duration require a reviewed decision. Do not just retry or increase a timeout. |
| Runtime evidence must survive failure | Clockmaker native measurement/journal/export boundary | Capture bounded drift metadata/content and protocol/loop/peer statistics before and after the relevant transition, recording absence on a fresh host. Canonical path directives do not prove runtime contents were collected. Preserve learned state through recovery; do not delete it or seed an unsettled/foreign frequency. |
| Independent recovery is a separate result from controller recovery | Clockmaker service helper and FLEET-QUALIFICATION recovery procedure | P4-W-029: the new prove-recovery mode reaches its timer handoff after service start without requiring precision. It shares activation's guard/restoration and cannot commit production. Ordinary activation still restores on health failure. Native expiry remains required. Keep both deadlines and failure containment; never report early controller recovery as timer-expiry proof. |
| Acceptance covers the final host, not just installation | Foundation owner, clockmaker and monitoring/maintenance owners | Still require actual independent clients, stability, boot persistence, maintenance/statistics/dashboard integration, the 48-hour observation and production acceptance before Kuma resumption. Keep accepted foundation/build/pairing/configuration results; no replay to obtain a clean history. |

### Small implementation scope and order

1. Use the retained peer sequence above as the design baseline. Finish the
   first-start/learned-state decision in the existing fleet inputs and owner
   lifecycle. Record present, absent or unusable drift as an observation; absence
   is a valid fresh-install condition, not a prerequisite requiring pilot data.
2. Close only the missing native evidence with bounded read-only drift and
   protocol/statistics capture. That informs the startup decision; it does not
   replace this whole-procedure reassessment or authorize another activation.
3. Reuse existing supervisor, journal and recovery functions for the selected
   transition. Qualify the actual owner path and its relevant failure boundary;
   do not build a parallel commissioning runner or simulate oscillator convergence
   to claim target acceptance. Preserve the presently approved precision limits.
4. Reconcile the remaining owner handoffs, including Munin master registration,
   before assembling one coordinated review. Bind executable owner files and
   declared inputs; state unfinished native checks. Retain the healthy foundation
   and installed source release instead of rebuilding them.

P4-W-031 tracks this transfer of accepted lessons into the reusable procedure.
P4-W-030 and P4-W-029 remain the concrete startup and recovery obligations.
Foundation V9 acceptance remains valid; repeatability of the complete fresh-host
procedure remains unproved. No accepted-host tuning or sealed operation is changed.

## Implementation and retirement assessment — December 2

Aaron authorized repository correction and retirement assessment using the
accepted peer's evidence, without target contact or deletion. The existing
Phase 4 ledger remains the work record; no new deployment runner is introduced.

### Implementation result and evidence limits

The [local qualification record](/home/aaron/code/.local-evidence/homelab-ntp/analysis/commissioning-lessons-20261202/qualification.json)
binds source digests and retained test logs. The full NTP offline suite passed in
the native local runtime, as did the focused foundation regressions. The initial
sandbox run exposed different `/home` ownership to an unchanged maintenance guard;
native metadata resolved that environment mismatch without changing permissions,
fixtures or production checks. Markdown, file-link and whitespace checks passed.
The workspace-root vexp completion check was unavailable; repository tests supplied
the executable validation.

| Lesson | Implemented owner path and local verification | Remaining native result |
| --- | --- | --- |
| Acquisition precedes ordinary production startup | `prepare-fleet-inputs.py` binds version 3 of `pps-startup.py`; its existing state machine uses observed SHM units and declared upstreams. Tests run the real input generator, bootstrap construction, promotion decisions and file handling for absent/present/invalid drift. Legacy trial policies remain unchanged. | Observe replacement drift before selecting the next reviewed transition; prove PPS acquisition, frequency events, same-process promotion and final precision on the host. A numeric file is not acceptance. |
| Completed source installation is preserved | `clockmaker.py refresh-cli --include-startup` stages the two CLI helpers and startup helper from the current owner source against the retained release. Release hashes bind the runtime dependency; other payloads and build provenance remain unchanged. Existing update/install/reverse recovery owns publication. | Install only the qualified delta under a new approved review; verify the actual installed helper and profile. No build replay. |
| Failure must retain useful observations | Service preflight records drift identity/content; activation and restoration save bounded runtime records, including statistics inventory, protocol tail and supervisor decision before stop. Local file tests cover bounds and non-following of protocol symlinks. | Capture actual replacement files and native journal/timer records; tails are not complete or atomic history. Diagnostic errors do not suppress restoration. |
| Independent recovery must not depend on precision | `prove-recovery` shares activation admission, start, 45-minute guard and restore. It returns `awaiting_recovery`, emits no acceptance challenge and does not enable startup. Tests exercise that execution/recovery path and reject early expiry. | Observe actual expiry and restored bootstrap after controller exit, with same-boot continuity and native service journal. Local command seams do not prove systemd execution. |
| Repairs must reach fresh foundation installation | Fresh foundation configure and Webmin correction import the same owner configure/start/accept tasks. The existing parity test now covers the fresh path as well. Native local APT cache resolution and actual localhost Ansible package-root, mail EOF/timeout and start-predicate regressions pass. | A future fresh host must exercise the complete installation; replacement V9 repairs are retained as repairs, not relabeled uninterrupted success. |
| Integration includes downstream consumers | The fleet handoff sequence requires per-host network permits before activation, then Munin master registration, leap/statistics maintenance and ntpviz onboarding through their owners. | P4-W-025 master registration passed December 3 with two scheduled updates; replacement ntpviz onboarding and producer acceptance remain open. |

The local PPS tests use controlled measurement inputs to verify decisions, not
to simulate or certify oscillator convergence. No target startup, native expiry,
reboot, live source update or production acceptance is claimed. Foundation V9,
source build/install and receiver pairing remain valid completed stages.

### Retirement dispositions

Aaron owns retirement decisions. Component maintainers own the replacements
listed below. Eligibility requires both a verified replacement and discharged
consumers/obligations; a historical label alone establishes neither.

| Material and purpose | Consumers and verified replacement | Disposition and retirement trigger |
| --- | --- | --- |
| The 32 retired review paths repaired under P4-W-033 | Historical links use the verified locator table in OPERATIONS-HISTORY. Twenty reviews resolve in the historical archive; twelve match the original hash/size in three retained nested archives. The private resolution record retains that verification. | Duplicate working copies are already retired. Do not recreate them or count their bytes as a new saving. Keep the archive copies while their linked decisions/acceptance/recovery obligations remain. |
| OPERATIONS-HISTORY and PHASE4-PREPARATION-HISTORY | Current procedures are replaced by OPERATIONS, fleet qualification and owner procedures; referenced failure/decision history remains unique. | Superseded as instructions, retained as supporting evidence. Trim a section only after its unique lessons, inbound anchors and recovery references have verified replacements. No whole-file deletion candidate. |
| MAINTENANCE-UPDATE-EXECUTION and monitoring-job-success-review | `review-maintenance-update.py` and `run-munin-readiness.py` still bundle these files; Munin owner documents also link the latter. | Defer retirement until those executable consumers bind current owner procedures and their exact inputs are qualified. Removing the documents first would break preparation. |
| PRODUCTION-OBSERVATION-CONTRACT | Munin `review_ntp_observation.py` bundles it; attribution/statistics docs consume its coverage anchor. It also retains accepted OBS-02 limitations. | Retain contract/limitations. Migrate producer/schema detail only with consumer updates and preserved acceptance provenance. |
| MAINTENANCE-NATIVE-RUNBOOK and historical maintenance reassessment | Dated host-specific recovery context; current maintenance mechanics belong to foundation. | Retain while EEPROM inhibition/protected-backup obligations remain. Owner transfer and explicit discharge, not completion of a documentation cleanup, permit retirement. |
| Consumed Phase 4 continuations and their release/controller/backups | Current fail-forward state and reverse-order source/configuration recovery depend on them; P4-W-029/030/031 still use failure evidence. | Keep until corrections are natively verified and each recovery obligation has a verified replacement or explicit discharge. Local tests alone do not release these records. |
| Accepted J2/ntpviz/OBS records | Support deployed state, D1–D7/OBS-02 limitations and deferred dashboard reboot persistence. | Retain while those systems/limitations remain supported. Preserve the smallest verified acceptance and recovery set when obligations eventually close. |
| NTP task staging under `.local-workspaces` | No NTP/foundation/Webmin-named task directory was present in the checked shared parent. Current task tests use scoped temporary directories. | No registered inactive NTP staging was identified for removal in this assessment. This is not a claim about unrelated workspace directories. |

This assessment establishes **no new deletion set**. Existing duplicate removal
is verified; the remaining named material has current consumers, unique evidence
or unresolved recovery obligations. Reassess those specific triggers rather than
retain every future copy indefinitely or defer all assessment to project closeout.

## Replacement runtime observations and native preparation — December 2

P4-W-030's missing runtime input is now observed: [bounded read-only collection](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-drift-observation-20261202-v1/outcome.md)
found no configured drift file. Both retained protocol starts entered frequency
acquisition; neither establishes learned frequency. Bootstrap synchronization and
foundation service health passed, NTPsec remained inactive/disabled, and boot
continuity and the retained release manifest digest matched. Protocol/loop files
and legitimate mixed-owner active/dated aliases are retained. An initial metadata
command failed; its receipt remains alongside the successful declared-path reads.

The [native qualification preparation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-drift-observation-20261202-v1/native-qualification-preparation.md)
binds three helper updates with 162 payloads preserved, generated PPS policy v3,
independent 45-minute recovery expiry plus five-minute restoration, intended
30-minute convergence, client/commit, 30-minute stability and planned reboot checks.
No observed drift is seeded or discarded. P4-W-029 and native P4-W-030/031 acceptance
remain open. Assemble exact generated inputs and owner invocations and verify
provenance before sealing; this preparation grants no execution authority.

## Exact continuation assembly — December 2

The [unsealed candidate](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v2/review.md)
binds the verified installed stage, three helper updates with 162 preserved
payloads, exact configuration/service inputs, current-phase command bindings and
reverse-order configuration/helper recovery. The fresh renderer cannot represent
this continuation without new same-boot pairing; P4-W-035 is resolved by the owner
`refresh-service` path, which preserves bound installed mapping and configuration.
It makes no fresh pairing or native-readiness claim.

Actual owner generation and 18 lifecycle command forms pass locally, along with
focused regression, candidate schema checks and repository-wide pre-commit.
Source-to-bundle provenance and member integrity are checked before sealing.
The initial local candidate validation substituted retained NTP account IDs.
The refreshed assembly instead calls shared offline profile validation without
account substitution; native identity/account/configuration admission remains mandatory. No target
contact, activation, archive or seal is part of assembly. Native cold acquisition,
timer expiry, client/commit, stability and reboot remain open. Start deadline and
execution approval must be recorded separately; no historical receipt is replayed.

## Shared installer-contract reassessment — December 2

P4-W-036 follows Aaron's challenge to the update-only refresh path. The initial
local resolution of P4-W-035 did not establish fresh-install correctness.

| Concern | Finding and disposition |
| --- | --- |
| Same-boot pairing | Justified for a fresh native observation within one operation. It is not a permanent host-identity requirement or permission to fabricate pairing for a helper update. Refresh preserves bound installed mapping and still requires fresh native admission. |
| Common validation | Defect: generators had separate partial checks while native admission owned the complete service-profile contract. `validate_service_profile` is now shared by both generation paths and live admission. Native account lookup remains in admission, without an offline bypass parameter. |
| Duplicate generation | Defect: two file/profile writers could diverge. Both now use `publish_service_inputs`, validating before output. Paths differ only as declared inputs; policy, health, client and file checks are common. |
| Retained-release scope | The refresh label alone was insufficient. Refresh now verifies the previous manifest bound by the service profile and rejects any non-helper payload addition, removal or change before reusing mapping. |
| Verification | Both entrypoints reject a non-independent client before writing output. Fresh same-boot/partial-pairing rejection remains; refresh rejects foreign predecessor/host and runtime payload changes. Actual CLI generation from the verified installed stage preserves NTP/unit/leap bytes, mapping and health/client criteria. |

Evidence is in [shared-contract qualification](/home/aaron/code/.local-evidence/homelab-ntp/analysis/shared-input-contract-20261202/).
Tests establish local input/transition contracts, not uninterrupted fresh installation
or target acceptance. No larger framework or operation-only installer was added.
The prior V2 assembly and integrity result are preserved as historical preparation
in [the refresh record](/home/aaron/code/.local-evidence/homelab-ntp/analysis/shared-input-contract-20261202/assembly-refresh/).
V2 now binds the corrected source, regenerated release/service inputs and explicit
predecessor-release argument. All 50 members pass provenance/integrity; 18 lifecycle
command forms parse. Three helpers change; 162 payloads, mapping, raw configuration
and acceptance limits remain unchanged. Recovery references verify. The sealed review requires admission to start by December 3, 2026 at 3:45 p.m.
CST (21:45 UTC). All 50 members, archive contents and recovery references verify.
Execution approval and actual start remain pending; no target contact or activation
occurred.

## Installed-release inspection correction — December 2

P4-W-037's initial diagnosis (missing predecessor arguments) was incomplete.
`inspect` dispatched to the pre-install snapshot validator. That validator requires
predecessor bytes still installed; adding predecessor arguments cannot verify a
completed update. The owner CLI now verifies the supplied installed release when
no predecessor is given. Update preflight/install still require and verify the
predecessor. The legacy explicit-predecessor inspection form remains compatible.

The defect was reproduced with V2's retained 165-payload release and verified
export. Real CLI dispatch and filesystem comparisons now pass before update,
after copying the three candidate helpers, and after restoring predecessor bytes.
Old-manifest and corrupt-helper checks fail with expected/observed records. Only
host identity and the filesystem root were substituted; installed bytes, modes,
links, manifest validation and comparison logic were real. No target operation ran.

| Remaining invocation | Contract and qualification boundary |
| --- | --- |
| inspect before/after | Verify the manifest representing the current files. Actual retained before/update/after/drift/restored checks pass. Neither check supplies installation preflight state. |
| refresh-cli / refresh-service | Retained generation already exercises real owner functions; the changed clockmaker helper requires a new release digest before future assembly. Shared service validation and predecessor payload restrictions remain. |
| install preflight / install / rollback | Candidate plus predecessor are required before publication. State comes from the matching preflight, not inspect. Existing actual file-publication/rollback regression now verifies the new release and restored predecessor through the CLI. Root metadata/package/daemon observations in that local test are substituted; native publication remains unproved. |
| apply / proof / intended activation | Each uses its own matching preflight state and new journal. Existing owner transition tests cover configuration, failures and recovery. Actual accounts, hardware, unit parser, journal, sockets and service behavior remain native admission/acceptance; local service responses are not proof of these. |
| independent expiry / recover / restore | Use the current journal plan and its digest. Proof returns awaiting_recovery without requiring precision or permitting commit; completed restoration differs from incomplete recovery. Owner regression coverage does not prove native expiry. |
| client / accept | Fresh challenge and actual fixed-family observations bind nonce, boot, invocation, sources and age. Acceptance requires the intended activation and live guard margin. No historical successful response can be substituted. |
| stability / reboot sample | Require actual first/final client boundaries and current boot health. Reboot changes boot identity deliberately; never reuse old-boot recovery plans. Local model responses cannot qualify this target. |

The prior parser check was not semantic qualification. The correction does not
turn the remaining native checks into passes or add an operation-only executor.
V2 stays consumed and immutable; no successor is assembled or sealed by this work.
Evidence: [retained CLI qualification](/home/aaron/code/.local-evidence/homelab-ntp/analysis/installed-inspection-20261202/retained-cli-qualification.json).

## V3 continuation assembly — December 2

The [new unsealed review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/review.md)
binds P4-W-037's corrected installed inspection. Actual owner release/service
generation preserves the installed V1 baseline, changes three helpers and leaves
162 payloads unchanged. Before/after inspect requires installed_release_verified;
installation state still comes from predecessor-aware preflight. The review no
longer attributes the installation receipt state to preflight output.

All 55 manifest members pass owner provenance/integrity; 15 retained references
verify. V2's seal/archive and all sealed payloads are unchanged. Its exact seven
controller files and empty directories have conditional retirement inputs, with
export identity, current content/metadata and no-usage/dependency checks. No
recursive deletion, installed payload or recovery backup is included.

Local qualification retains its actual limits: real retained-file inspection,
actual offline generation, semantic file-transition regressions and separately
identified native service/network checks. V3 was subsequently sealed with a December 3, 2026, 4:30 p.m. CST (22:30 UTC)
start-by deadline. All 55 members, archive contents and 15 retained references verify.
Aaron subsequently approved V3 and confirmed attendance. Execution started
December 2 at 4:18:29 p.m. CST; read-only admission was retained while a controller
output-retrieval issue was diagnosed and corrected. Retained preliminary admission
was followed by refreshed three-host continuity, verified controller/client publication
and a successful native installed-release inspection of all 165 payloads. Helper
installation and service activation remain pending.
The approved timing extension is recorded in
[V3's execution record](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/execution.json):
forward cutoff 8:18:29 p.m. CST, window end 9:18:29 p.m. CST on December 2.
Preserve the original start and recheck remaining-tail time before the next phase.
V3 source staging is published; installed helpers/configuration/services are unchanged.
Native service acceptance remains unproved.

V3 subsequently generated the exact sealed update candidate: three changed helpers,
162 unchanged payloads. Native predecessor-aware installation preflight passed;
all 165 predecessor entries and the root0600 state digest were verified. See the
[candidate/preflight assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/candidate-preflight-assessment.json).
Helper installation remains next, subject to the remaining-tail budget. No
installed helper, configuration or service was changed by these steps.

V3's bound helper installation subsequently passed: exactly three helpers changed,
no removals, 162 unchanged payloads. Native inspection verified all 165 installed
files against the candidate, and 161 regular-file recovery backups matched the
predecessor. The receipt remains `copied_not_activated`; configuration and services
are unchanged. Bound service refresh and configuration preflight/apply are next,
subject to the unchanged timing limits. See the
[helper-install assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/helper-install-assessment.json).

V3 service generation matched all six bound inputs exactly. Fresh configuration
preflight/apply completed as `configured_inactive`: only supervisor startup policy
and upstream settings changed; NTP/unit/leap bytes stayed unchanged. Recovery
backups and export passed verification; the apply guard was disarmed. Same-boot
bootstrap synchronization and active Webmin/Munin passed native readback. NTPsec
remains inactive/disabled. Independent recovery proof is next within the existing
window; it has not started. See the
[configuration assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/configuration-apply-assessment.json).

V3 independent recovery proof completed December 2: original 45-minute expiry
started recovery at 18:14:48 CST and finished at 18:14:52. Same-boot synchronized
bootstrap, stopped/disabled core, absent core processes/UDP123, unchanged protected
configuration and active Webmin/Munin passed. Native guard result was successful;
raw post-teardown transient-unit lookup warnings remain retained. No additional
post-arm reload was exercised, so this run does not add that separate proof.

The trial restarted three times after `partial or unexpected promotion membership`.
P4-W-038 holds intended activation for whole startup-path reassessment against the
retained measurements and accepted peer lessons. Recovery success does not establish
acquisition/stability or allow a retry. No manual expiry, intended activation,
client acceptance, stability run or reboot occurred. See the
[proof assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/proof-assessment.json).

### P4-W-038 whole startup-path reassessment — December 2

All three failed promotions have a native `REFCLOCK: SHM shmget (unit 0):
Permission denied` immediately before `partial or unexpected promotion membership`.
The failure is an NMEA shared-memory access boundary, not evidence of slow timing
convergence or an upstream-provider fault. The bound helper matches repository
source; relaxing membership or extending the wait would not fix this denial.

The accepted peer's October 14 review explicitly required a metadata-only NTP0
handoff from root:root 0600 to root:ntp 0660, with exact segment identity, a durable
receipt and stopped-consumer restoration. Its retained handoff receipt confirms
that grant ran. `service-monitor-stage.py` integrates the existing `shm-access.py`
and native helper; the reusable `clockmaker-service.py`/`timeservice.py` path does
not. The earlier extraction transferred PPS-first promotion but omitted its access
prerequisite. Do not copy the peer's segment ID, ownership assumptions or receipt.

The existing missing-NMEA regression already reproduces an acknowledged command
followed by SHM permission denial. Its focused rerun passes: it proves failure
recording, not successful commissioning. The isolated native promotion test starts
ntpd without the production `-u ntp:ntp` boundary and with empty IPC. That test did
not establish access to an existing restricted segment after privilege drop.

A second gap affects diagnosis: fleet startup records are held in the runtime
directory, and automatic restarts replace them. The captured runtime record is
from the subsequent invocation. The raw journal preserves the three denials, but
exact failed association snapshots and segment metadata are not retained. Do not
claim that the replacement's segment owner/mode was measured as root:root 0600.

The smallest correction is to integrate the existing metadata-access mechanism
into the common owner commissioning/activation/recovery path, with live identity,
credential and attachment checks, write-ahead grant/restore state and unchanged
unrelated segments. Its reusable interface must not depend on a historical monitor
transaction or private archive. Fresh segment creation, disappearance/replacement,
interruption and stopped-consumer restoration need explicit decisions. Preserve
bounded terminal startup observations across automatic restarts without retaining
control secrets. Keep all final membership, NTS, process-continuity and precision
criteria unchanged.

Qualification must exercise the actual owner entrypoint through preparation,
credentialed attach/promotion and recovery, using the retained denial and a
representative successful permission boundary. Component failure tests or an
unprivileged-mismatch-free fixture do not close this gap. Stop local testing when
those correctness questions are answered; remaining target segment observations
and native startup acceptance require the smallest approved operation. No retry,
new seal, target contact or executable correction occurred in this reassessment.

The successful original timer expiry/restoration remains valid. It did not prove
startup stability or post-arm reload behavior. Preserve installed helpers/applied
configuration, successful foundation/build/pairing, protected recovery material,
paused Kuma monitors and the serving peer. See the
[retained reassessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/startup-reassessment.json).

#### P4-W-038 implementation and local qualification

The common installer now packages `shm-access.py`, its C source and a native
metadata helper. Fresh build and startup refresh share compilation; service-input
refresh shares native admission's helper binding. The supervisor uses the existing
write-ahead grant/restoration state machine with this boot's segment and configured
ntpd credentials. Clockmaker restores interrupted grants after bootstrap recovery.
No convergence deadline, membership, NTS or precision criterion changed.

Local private-IPC qualification used actual UID999/GID985 attachment: denial before
grant, success afterward, denial after restoration, and unchanged sample bytes.
Attached/replaced identities were rejected. An interrupted grant recovered through
`clockmaker-service.restore_shm`; the supervisor stopped its substitute daemon
workloads and restored access on failure. Separate attempt records survived restart.
Hardware discovery and daemon workloads in that containment check were substituted;
this is not native GPSD/NTPsec acquisition or promotion acceptance.

Actual retained V3 payloads were reconstructed by digest for both owner refresh
entrypoints. The local result preserves 161 existing files, changes four Python
helpers and adds three SHM payloads. NTP/unit/leap bytes, health and client criteria
are unchanged. The compiled helper is local architecture qualification only; bind
an actual ARM build before deployment. Retained evidence is in
[SHM qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v3/run/shm-qualification).
No target contact, retry, cleanup, successor assembly or seal occurred. Current
segment admission, native promotion, clients and stability remain unproved.
