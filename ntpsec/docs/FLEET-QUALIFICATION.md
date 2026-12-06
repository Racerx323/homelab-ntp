# Second-host fleet qualification

Status: reusable commissioning procedure under qualification. Phase 4 is
validating replacement `j2-svntp`; completed stages, remaining gaps and execution
authority are recorded in readiness. This generic procedure grants no live execution authority. Use [clockmaker](../README.md) from a clean, reviewed
checkout. The [architecture plan](ntp-architecture-deployment-plan-v1.0.md) defines
requirements; [readiness](PRODUCTION-READINESS.md) retains production status.
OBS-02 acceptance and D1–D5 limitations are unchanged. This procedure establishes
the repeatable core install; it does not close all production observation gates.

## Scope and prerequisites

Select and deploy a second host only after the accepted production deployment of
J2-SVNTP1. Meanwhile, keep procedure implementation and qualification local.
For the later trial, qualify one fresh host while a different host serves time. Identify
both hosts explicitly. A disposable second host may qualify the procedure;
promotion to the existing other production node still requires the plan's
Phase 3 completion and Phase 3A review. Do not change DNAT or peer configuration.

The implemented server platform contract is Debian 13 aarch64 Linux with systemd, native
source builds under `/usr/local`, `/dev/serial0` at 115200 baud and `/dev/pps0`.
The devices must resolve to root-owned character devices. This is the current
supported interface, not a claim that every Pi, receiver or Debian release works.
Record OS, architecture, kernel, receiver/HAT, UART/PPS mapping, Python version
and module directory for the selected host. Other hardware needs qualification
before adapting the contract; do not substitute pilot hardware observations.

| Prerequisite | Owner and required input |
| --- | --- |
| Base OS and tools | `homelab-server-configs`: updated supported OS, completed required reboot, clean package state, declared recipe build packages and versions. Preserve any explicit update exceptions. |
| Accounts and access | Fleet baseline: non-root NTP user/group, root execution access, independently usable console and recovery media. Confirm peer/shared-power continuity. |
| Hardware | Fleet/platform configuration: working UART/PPS devices and observed TOFF/PPS SHM unit mapping. Receiver provisioning is outside clockmaker. |
| Network and naming | Owning inventory, network and DNS repositories: unique hostname, fixed IPv4/IPv6, approved clients, upstreams, DNS and firewall policy. |
| Service baseline | Loaded `systemd-timesyncd.service`, active/inactive and enabled/disabled; timeservice inactive/disabled or absent; competing GPSD/time services and sockets inactive. Package-provided GPSD/NTP applications must be absent. |
| Fleet services | Webmin, watchdog, needrestart and Munin remain in their owning repositories. Record required integration readiness; these are not installed by clockmaker. |
| Artifacts | Reviewed recipe, authenticated source releases matching its digests, current leapfile and pinned repository revision. Clockmaker checks archive hashes; it does not independently authenticate publisher signatures. |

Resolve missing facts through a single scoped current-state assessment within the
approved deployment outcome. Do not require historic pilot receipts. Do not start
installation while hardware mapping, account identity or recovery access is unknown.

## Per-host upstream admission

Before activation, bind current network-owner evidence for this host's actual
interface/MAC, IPv4 and global IPv6 source selection, routes and configured
upstreams. Verify applicable UDP/123 and TCP/4460 permits, referenced lists and
ordering before rejects, including exemption from client NTP redirection.
A peer's MAC-specific permit and this host's management ULA do not establish
coverage. Replacement hardware requires fresh source/permit verification.
Use the network owner's [IPv6 NTP procedure](../../../homelab-network/Ubiquiti/ntp-ipv6/README.md).

The approved operation must include bounded fixed-family TCP/4460 observations
from the intended host/account to its configured upstreams before activation.
Record expected/observed source, destination, result and time. A refusal requires
network-owner diagnosis before retry, not presumed provider failure or disabling
IPv6/NTS. Network changes need their own explicit scope. TCP success does not
prove authenticated UDP service or service-sandbox access: activation still
requires reachable authenticated associations with cookies and client acceptance.
Keep these observations in the current run record; no historical receipt is a
fresh-install dependency.
This is a required network-owner commissioning handoff, not an automatic UniFi
check in `clockmaker preflight`. Clockmaker does not publish firewall rules or
interpret controller policy; its activation checks require authenticated,
reachable upstream associations. Reviewers must bind the earlier transport and
permit evidence explicitly rather than treating later health checks as admission.

Fleet configuration comes from [ntp-fleet.conf](../templates/ntp-fleet.conf),
rendered by `prepare-fleet-inputs.py` with declared host inputs and observed SHM
pairing. Preserve `tos minsane 1`; accepted host mirrors are references, not a
second template. Journal handling belongs to `clockmaker-service.py`: only the
exact peer-qualified minsane advisory and bounded paired NTS read/cookie startup
telemetry may pass. Counts, provenance, current ntpd PID and the native invocation
start bound the allowance to 120 seconds. Errors, late/duplicate telemetry and
incomplete exchanges fail. This allowance does not prove NTS connectivity.
Recovery restores bootstrap before clearing a genuinely failed, stopped service;
already inactive units need no `reset-failed` call. Native recovery remains a
required trial result.
The recovery timer uses `OnStartupSec` calculated from the persisted monotonic
deadline and systemd's native `UserspaceTimestampMonotonic`. Before any activation
workload, `busctl` reads the timer's actual next monotonic deadline; an early or
more-than-one-second-late schedule stops admission. Integer-second rounding avoids
an early serialized deadline. The timer's one-second accuracy allowance is separate.
Local native reload qualification does not replace the target's system-manager
readback and recovery proof. Never substitute a new relative timer on resume.

## First-start commissioning status

The fleet generator now binds the repository PPS startup policy (version 3).
The supervisor observes the local drift file before choosing a path:

- **Absent:** acquire PPS first, then add the declared NMEA and three NTS
  associations in the same ntpd process. Use this host's observed SHM units.
  Promotion requires the ordered frequency-initialization events, ten minutes
  of settling and three fresh passing PPS updates from the accepted peer's
  procedure. The complete activation still has its existing 30-minute deadline.
- **Present:** preserve the bounded numeric file and start the final all-source
  configuration. Presence is not proof of precision, provenance or convergence;
  normal health/client/stability gates still apply.
- **Unsafe or unusable:** stop for assessment. Never remove, replace or seed
  drift to force a different path. Never copy another host's frequency.

Preflight binds the observed drift state into the current-run state record.
Activation retains drift metadata/content, statistics inventory, a bounded
protocol tail and the supervisor decision before restoration removes runtime
state. Tail reads are not atomic multi-file snapshots; measurement errors are
retained separately and must not prevent bootstrap restoration.

The [readiness ledger](PRODUCTION-READINESS.md#phase-4-work-ledger) records native results and the remaining fresh-install repeatability obligation. Historical trial policies remain unchanged;
new fleet inputs require the current helper in the installed release. No private
archive or historical receipt is an installer input.

### SHM access and persistent startup evidence

Fresh builds and `refresh-cli --include-startup` package the same Python access
manager, C source and compiled metadata helper. Compilation occurs during release
preparation, never during service startup. A helper built on another architecture
is local qualification only; the deployment must bind its native build result.
A CLI-only update rejects missing or stale startup dependencies.

Both build paths install `clockmaker.py` and `clockmaker-service.py` under
`/usr/local/bin`, and the SHM Python manager, C source and native binary under
`/usr/local/libexec`. Runtime recovery explicitly uses the installed native binary
at `/usr/local/libexec/shm-access-native`, regardless of whether the caller is
controller source, the installed CLI or the independent two-file recovery runner.
Do not copy a compiled binary beside controller sources or compile during recovery.
Receipt-bound binary hashes and ownership/mode checks still apply; an absent or
changed installed binary stops recovery with retained failure evidence.

For an observed source on private `NTP0`, the supervisor checks the configured non-root ntpd
credentials before either daemon starts. It accepts only an unattached,
root-created/root-owned 96-byte segment with mode 0600; if absent, it creates that
empty segment. The existing write-ahead state machine grants root:configured-group
0660 without attaching or writing sample data. Identity, metadata and attachment
checks remain mandatory. Other segments are untouched. Private NTP1 is unsupported
and stops before daemon startup; public-unit mappings do not use this NTP0 grant.

After both daemons stop, restore exact original permissions. Clockmaker also
recovers an interrupted supervisor's grant, after restoring bootstrap time, and
records a failure if identity changed or consumers remain. Never replace or
remove an unexpected segment. Receipts are boot-specific: a later boot cannot
apply an earlier kernel's segment identity.

`/var/lib/ntpsec-startup` is root-private. It retains the current boot's grant
receipt and separate attempt records containing bounded startup observations,
errors, command status and restoration results, without control keys. Automatic
restarts cannot overwrite earlier attempts. Limits are eight boot directories,
64 attempts per boot and 512 KiB per attempt; reaching a limit stops startup for
explicit export/retirement. Unfinished atomic writes also fail closed rather
than discarding evidence. Include this directory in diagnostic/recovery export;
retirement requires resolving outstanding receipts and retaining needed failures.

The opt-in `tests/test_shm_fleet_linux.py` runs only in a disposable private-IPC
container. Supply the local binary built by `clockmaker.compile_shm` at
`/qualification/shm-access-native` and the configured UID999/GID985 account.
It checks real credentialed attachment and owner restoration from source-only
controller, installed CLI and two-file runner layouts, plus missing-binary
rejection; its supervisor containment check substitutes hardware discovery and
daemon workloads.
It does not establish GPS acquisition, native NTPsec promotion or target capacity.

## Commissioning lessons and owner handoffs

The accepted peer first acquired PPS, promoted final sources without restarting
ntpd, then had learned drift observed before its later ordinary all-source
transition. The [host evidence comparison](../HISTORY.md#phase-3a-tuning-disposition-by-host) records recovery and postboot results. This sequence explains the missing first-start
contract; it is not authority to run the old PPS-first bundle on a new host.

For a new host, distinguish absent, present and unusable learned-frequency state.
Retain bounded drift metadata/content and relevant protocol/loop/peer statistics
around the selected transition, including failure. Absence is a valid first-start
observation. Do not copy another host's drift, numeric identities, SHM mapping,
boot IDs or private receipts. The fleet template owns baseline directives;
validated host input owns addresses/devices, and the current run owns observations.
The [dated input reconciliation](FLEET-INPUT-RECONCILIATION.md) is provenance only.

Bind these handoffs in the coordinated procedure, using the owners' executable
entrypoints and declared inputs:

1. Foundation: accepted OS, accounts, hardware prerequisites, mail, Webmin,
   needrestart, controlled watchdog and generic Munin before clockmaker.
2. Network: this host's actual source/MAC permits and fixed-family upstream
   observations before NTP activation; a peer permit is insufficient.
3. NTP: source release, observed receiver pairing, configuration, explicitly
   selected first-start behavior and separate controller/independent recovery.
4. Integration: leap/statistics producers, NTP monitoring, master registration
   and dashboard collection through their owners after the service exists.
5. Acceptance: independent clients, stability, reboot persistence and the
   separately approved final observation before production acceptance and Kuma
   restoration. Existing successful foundation/build stages are not replayed.

P4-W-029/030/031 retain native acceptance and complete fresh-install repeatability.
Local tests establish the owner transitions and failure handling, not oscillator
convergence or actual independent expiry. Precision and safety limits are unchanged.

## Final observation and recurring evidence

Use the host's approved contract with independent node/master/fixed-source client
measurements. An always-on controller must survive workstation disconnection;
operator DNS/discovery/authenticated-browser checks have explicit boundary windows.
Do not assume WSL provides native Windows mDNS visibility. A controller reboot or
source change must be handled by the contract, not silently adopted.

The [J2 contract](FINAL-OBSERVATION-CONTRACT.md) and
[historical master-hosted observation](OBS09-OBSERVATION-REVIEW.md) preserve useful
criteria and failure lessons. Reuse applicable measurement definitions, not their
consumed authorizations or J2-only exceptions. Missing/duplicate samples, late
boundaries, identity changes and unmeasured checks need explicit disposition.
Actual scheduled job completion, fresh master graphs, bounded storage and ordinary
hardware health remain distinct from a successful installation or plugin query.
Readiness records the replacement's approved 48-hour observation and open work.

## Inputs, outputs and approval

Choose absolute paths for `CHECKOUT`, `CACHE`, `INPUTS`, `WORK` and `JOURNALS`.
`CACHE` holds immutable source archives once. `WORK` is private, writable by the
unprivileged builder; `JOURNALS` has protected root-owned ancestors and mode 0700.
Use new output/journal directories for each operation. Root commands must use the
same reviewed checkout and hash-bound inputs; never execute build steps as root.

Prepare these files; paths within profiles are relative to the containing file:

| File | Contents |
| --- | --- |
| `host.json` | Closed schema: `schema: 1`, exact `hostname`, `recipe: {path, sha256}`, installed `packages` mapping and `python: {executable, version, module_directory}`. Python executable is `/usr/bin/python3`; version is `[major, minor]`. Packages cover recipe `build_roots` plus Python/compiler/runtime prerequisites checked by `prepare`. |
| `configuration.json` | `schema: 1`, matching `hostname`, hash-bound `ntp_config`, `unit` and `leapfile` objects (`path`, `sha256`), plus `timeservice` configuration. Use the maintained unit template and explicit daemon arrays, UART device and startup gate. |
| NTP/supervisor inputs | Canonical storage paths from the README, non-root `-u USER:GROUP`, foreground daemons, NTP mDNS flag, observed SHM mapping, approved upstream/ACL configuration. Gate: 30 seconds, five matches per source, distinct observed `TOFF`/`PPS` units; declare acquisition policy. No invented mapping or unbound NTP includes. |
| `service.json` | The [service profile schema](../README.md#fresh-configuration-and-service-lifecycle): matching hostname, hash-bound generated release and configuration profile, explicit health peers/addresses, observed daemon credential arrays, independent client identity/source addresses and timing bounds. |
| Run record | Target/peer identities, revision and input digests, permitted actions, selected deadlines, independent recovery arrangement, external client vantage, outputs and acceptance decisions. |

The release digest exists only after building. Approval may cover the declared
build and generation of its manifest from pinned inputs, with review before root
installation; declare this branch explicitly. Likewise, preflight state and backup
digests are runtime outputs. Record them without pretending they were known in
advance. Bind executable/configuration changes and changed effects to renewed
approval, not unrelated documentation or appended results.

Use one operational approval covering the named host, preflight, build, file and
service changes, bounded diagnostics, recovery and one conditional reboot.
Notifications, failure injection, firmware updates or additional reboots require
explicit inclusion. No such live scope is approved by this document.

## Native input rendering and pairing discovery

`prepare-fleet-inputs.py` renders the existing closed-schema clockmaker inputs
without installing anything. Bind its policy and source/template digests. A host
policy is a future definition, not a deployment receipt; the selected example is
`configs/j2-svntp-fleet-policy.json`. Use a new output directory for each call.

```sh
/usr/bin/python3 -I -B "$CHECKOUT/ntpsec/scripts/prepare-fleet-inputs.py" host \
    --policy "$POLICY" --sha256 "$POLICY_SHA" --output "$HOST_INPUTS"
```

This reads the actual installed package map and Python paths. Then use the
ordinary prepare/build/install commands below. Refresh the library cache with
`/usr/sbin/ldconfig -X` after source installation and before native observation.
For service input generation, observe the installed GPSD before applying NTP
configuration. Run this command only as the reviewed native transient service;
its cgroup bounds children even if the controller is lost:

```sh
sudo systemd-run --unit=clockmaker-pair-observation --property=Type=exec \
    --property=RuntimeMaxSec=1830s --property=TimeoutStopSec=15s \
    --property=KillMode=control-group --remain-after-exit \
    /usr/bin/python3 -I -B "$CLOCK" observe-pairing \
    --input "$RELEASE" --sha256 "$RELEASE_SHA" --output "$PAIR_OUTPUT"
```

Require the unit name absent before launch. Submission is not completion. Retain
its native terminal state, result and partial streams before stopping the owned
unit. The observer has a 1800-second acquisition bound and 8 MiB per child stream,
starts GPSD with `-b`, starts no NTP daemon and requires 60 independently matched
serial/PPS samples. It records credentials and same-boot/release provenance,
then reaps children. A result requires `observed: true`, `cleanup_complete: true`
and no error. Native systemd/device behavior remains a live admission/acceptance
check; local tests do not establish it. No retry or consumed-directory overwrite.

Copy the non-secret observation result into the reviewed input workspace with its
hash; leave raw private streams protected. Generate service inputs on the same
host/boot using the observed mapping, explicit fixed addresses and real ntp UID/GID:

```sh
/usr/bin/python3 -I -B "$CHECKOUT/ntpsec/scripts/prepare-fleet-inputs.py" service \
    --policy "$POLICY" --sha256 "$POLICY_SHA" \
    --release "$RELEASE" --release-sha256 "$RELEASE_SHA" \
    --pairing "$PAIR_RESULT" --pairing-sha256 "$PAIR_SHA" \
    --leapfile "$LEAPFILE" --leapfile-sha256 "$LEAP_SHA" --output "$SERVICE_INPUTS"
```

Rendering does not accept GPSD privileges, leapfile validity or service readiness;
review the observed credentials and apply the same native preflight used for
execution. Freeze the generated configuration/service inputs under protected
root-owned paths before privileged phases. Configuration staging may follow
source installation when it depends on this native pairing discovery; install
it only after configure/apply preflight. Do not copy pilot SHM units or IDs.

## Bounded build and protected handoff

Use the same `build` arguments below in a native transient unit when controller
loss must not abandon compilation. Select the admitted non-root builder through
`User=`, set `Type=exec`, `RuntimeMaxSec=2700s`, `TimeoutStopSec=15s`,
`KillMode=control-group` and `UMask=0077`; retain the unit after exit for readback.
Do not use blocking `systemd-run --wait` behind a shorter SSH/subprocess timeout.
Require the operation-specific unit name absent before submission. Read terminal
`Result`, `ExecMainStatus` and the current candidate's `release.json` and build
log before proceeding. Submission alone is not a successful build. A timed-out
build is retained and assessed, not automatically repeated.

After the build unit is terminal and has no remaining processes, copy its
`release.json` and `stage` together into a new root-owned release directory.
Preserve relative layout, file modes and legitimate manifest-listed symlinks;
do not retain builder ownership. Verify the release digest and run the actual
root install preflight against this protected copy. It verifies every payload
identity before installation. Keep the original build output until required
logs and receipts have been exported. Do not make a user-writable build tree a
privileged recovery dependency.

Before the first independent-client challenge, stage the reviewed clockmaker
entrypoint and sibling helpers in an operation-owned private directory on the
named Linux client. Verify their hashes, Python capability, host identity and
fixed-address routes. No client packages or services change. Each challenge and
result is a new file; retain the exact bytes and digest. The checker verifies
actual UDP source addresses against the challenge; its mDNS observation uses the
client's native multicast route. Neither a fixture nor WSL proves that path.
Remove this owned staging only after terminal checks and verified export.

Budget each remaining transition before starting it. A 45-minute build, a
30-minute pairing acquisition, a 45-minute recovery proof plus five-minute
restoration, two 30-minute convergence allowances and 30-minute stability do
not all fit a three-hour forward window. Use measured completed durations and
reserve the remaining bounds; do not reduce accepted timing to fit. Follow the
approved operation's hold policy when there is insufficient time. A safe
inactive core with working bootstrap time, or a committed healthy service, can
be retained without replaying completed work. Deadline expiry alone does not
require source or old-card rollback. An armed activation recovery timer remains
binding and must not be cancelled merely to keep an unfinished activation alive.

## Execution sequence after approval

The following are command templates, not a shell script. `CLOCK` is
`CHECKOUT/ntpsec/scripts/clockmaker.py`; every uppercase path/digest is an explicit
run input. Invoke with `/usr/bin/python3 -I -B "$CLOCK"` followed by the arguments
below. Capture stdout, stderr and exit status separately for every command; stop
on failure. For preflight, preserve unmodified stdout JSON as `STATE` and hash it
only after a zero exit status. Do not mix diagnostics into that JSON.

| Step / privilege | Arguments and result |
| --- | --- |
| Prepare / unprivileged | `prepare --input HOST --sha256 HOST_SHA --artifact-cache CACHE --output PREPARED`; retain `PREPARED/profile.json` and its digest. |
| Build preflight / unprivileged | `preflight --for build --input PROFILE --sha256 PROFILE_SHA --artifact-cache CACHE`; verify current native identity, package and Python assumptions. |
| Build / unprivileged | `build --input PROFILE --sha256 PROFILE_SHA --artifact-cache CACHE --output CANDIDATE`; retain `CANDIDATE/release.json`, staged payload and `build.log`. Upstream checks must pass. |
| Configuration check / unprivileged | `preflight --for configure --input CONFIG --sha256 CONFIG_SHA`. |
| Configuration staging / unprivileged | `configure --input CONFIG --sha256 CONFIG_SHA --output CONFIGURATION`; review rendered files. Create the service profile bound to this configuration and the generated release. |
| Install preflight / root | `preflight --for install --input RELEASE --sha256 RELEASE_SHA`; save a fresh install state. Daemons must be stopped; bootstrap time may remain active. |
| Install / root | `install --input RELEASE --sha256 RELEASE_SHA --state STATE --state-sha256 STATE_SHA --journal INSTALL_JOURNAL`; require `copied_not_activated` in `receipt.json`. |
| Apply preflight / root | `preflight --for apply-configuration --input SERVICE --sha256 SERVICE_SHA`; save a new apply state. This invokes the real systemd unit parser and checks installed release/device/service state. |
| Apply / root | `apply-configuration --input SERVICE --sha256 SERVICE_SHA --state STATE --state-sha256 STATE_SHA --journal APPLY_JOURNAL`; require `configured_inactive` in `status.json`. |
| Activate preflight / root | `preflight --for activate --input SERVICE --sha256 SERVICE_SHA`; save a new activation state after application. |
| Activate / root | `activate --input SERVICE --sha256 SERVICE_SHA --state STATE --state-sha256 STATE_SHA --journal ACTIVATE_JOURNAL`; require `awaiting_acceptance`; boot enablement remains disabled and the timer remains armed. |
| Independent client / operator | Transfer `ACTIVATE_JOURNAL/client-challenge.json` with its digest to the declared client using the approved channel. Run `check-client --input CHALLENGE --sha256 CHALLENGE_SHA`; return captured JSON and its digest. |
| Accept / root | `accept-service --input RECOVERY_PLAN --sha256 PLAN_SHA --client-result RESULT --client-result-sha256 RESULT_SHA`; repeat native checks, enable startup and require `active_enabled`. |

Each mutation repeats its preflight. Never reuse another phase's state, overwrite
a consumed journal or run a successor solely because a command returned nonzero.
Retain the generated release and current-run backups outside the target's sole
failure domain before reboot. Artifact and record paths are configurable; no
historical evidence directory may be mounted, copied or imported as a prerequisite.

## Health and reboot acceptance

Record actual observations and failed criteria, not just a final pass flag.

| Gate | Required evidence / implementation boundary |
| --- | --- |
| Automatic activation | Same unrestarted invocation, exact GPSD/NTP credentials, mapped PPS selection, both refclocks reachable, three authenticated/reachable NTS associations with cookies, leap 0, stratum 1, precision limits, clean service/Avahi error journal and local dual-stack replies. Trial remains disabled at boot until external acceptance. |
| Governing timing criteria | Three consecutive samples at least 30 seconds apart, absolute selected PPS offset at most 5 ms and jitter at most 1 ms. Set these explicitly in the profile; choose and approve the cold-acquisition deadline within the implemented 90–1800-second bound; the independent recovery activation timer expires after 2700 seconds. Record system and peer measurements. |
| Additional native checks | Retain the native measurements supporting the checks above. Inspect intended listeners and SHM mapping/access against current platform inputs; successful startup/peer checks do not independently measure physical pulse accuracy. |
| Independent clients | From approved external IPv4/IPv6 vantage points, verify PPS/stratum-1 responses, administrative queries denied and required mDNS advertisement. Local UDP checks do not establish external ACLs or discovery. Use `clockmaker.py check-client`, which invokes the pinned client library and binds the result to this trial. Never hand-author a passing result. |
| Recovery | Demonstrate the approved recovery branch below and verify bootstrap state; distinguish bootstrap availability from precision NTP acceptance. Local transaction tests are not native recovery evidence. |
| Reboot | Only after pre-reboot gates and backup/access checks pass, perform the single approved ordinary reboot. Record old/new boot IDs and external outage times. Verify automatic start, addresses, device mapping, release/configuration hashes, timing, NTS, journal and external-client checks again. |
| Resilience and observation | Measure usable-NTP recovery against the operator's five-minute normal-operation requirement. A longer testing outage does not satisfy it. Record any precision/convergence miss separately. Use the separately approved sustained-observation duration and reset/tolerance rules; a successful boot does not close them. |

Activation now separates trial from persistence and provides independent systemd
recovery. Client results must match the challenge, boot, service invocation and
source addresses, be at most 120 seconds old and arrive with at least five
minutes remaining before expiry for bounded commit/recovery. Native
acceptance rechecks health before enabling startup. These are repository-qualified
controls; actual systemd expiry, external client behavior and reboot persistence
still need the later authorized native trial. The selected Phase 4 replacement and its execution authority are recorded in readiness.

### RTC write and reboot receipt for fresh hosts

After commit and stability, run the RTC write once in its approved scope. Use
the admitted service profile and digest and a fresh output directory under a
protected root-owned parent. The fresh build installs the RTC worker and its
bounded command helper. Before authorizing the write, compare the host's
hwclock package and binary with the worker's reviewed pins and verify the
RV3028 driver, UTC policy and absence of fake-hwclock. A mismatch needs owner
review. Package installation and clock-policy changes have separate scope.

```sh
clockmaker.py commission-rtc --input "$service" --sha256 "$service_sha" --output "$pre"
sha256sum "$pre/rtc.json"
```

Review and retain the accepted write receipt and its digest before the attended
reboot. Preserve a partial receipt for investigation if the write started.
After the planned boot transition and PPS convergence, supply the reviewed
digest and the same service profile. Use a new protected output directory.

```sh
clockmaker.py verify-postboot-rtc --input "$service" --sha256 "$service_sha" \
  --rtc-receipt "$pre/rtc.json" --rtc-receipt-sha256 "$receipt_sha" --output "$post"
```

Fresh-host reboot acceptance requires the accepted postboot rtc.json alongside
the normal precision and independent client results. It identifies the original
write by digest and records the new boot's kernel initialization epoch. Ordinary
service sampling remains read-only. Battery retention requires a power-loss test.

## Committed-service and post-reboot measurements

Use `clockmaker.py sample-service --input SERVICE --sha256 SERVICE_SHA --output NEW`
as root for a read-only sample after commit and after a planned reboot. Each new
output preserves partial results and native command streams on failure. The
command reuses activation's health predicates, checks installed release and
configuration identities, requires enabled startup, and binds the current boot.
It does not reuse the activation recovery plan's old boot or create acceptance.
Activation and commit assess time-service and Avahi errors from the recovery plan’s
monotonic start. Stability and postboot samples assess both units from the running
service’s native start on the sampled boot, including errors between samples.
The journal assessment retains earlier rows under `before_interval`. Unknown
in-interval errors and truncated captures still fail the check.

A successful sample emits a fresh `client-challenge.json` for the existing
`check-client` command on the declared independent client. Match its digest,
nonce, boot, invocation, sources and all four required checks; retain actual
results. This post-commit challenge is observation evidence, not permission to
call `accept-service` again on a consumed activation.

For the approved 30-minute stability period, collect 61 successful samples at
30-second scheduled offsets from the first measurement, using new directories.
Require at least 1800 seconds between first/last sample, no interval over 60
seconds, the same boot and invocation throughout, unchanged installed/configured
identities and fresh independent-client results at both boundaries. A failure or
interruption preserves partial records and stops that interval; no automatic
restart or silent gap removal. The `observe-stability` mode runs this schedule with the same sample-service
predicates, records every completed slot and preserves partial failure output.
Native execution still requires the selected review. An isolated passing sample
does not satisfy the duration or external-client gates.

Run the committed-service observation in a native bounded unit so workstation
loss does not terminate collection. The reviewed `RECORD` must be a new directory
under a protected root-owned parent; `CLOCKMAKER` is the absolute path to the
frozen entrypoint with its sibling helpers. `SERVICE` and its digest are bound inputs:

```sh
sudo systemd-run --unit=clockmaker-stability --property=Type=exec \
  --property=RuntimeMaxSec=1920 --property=TimeoutStopSec=10 \
  --property=KillMode=control-group --property=UMask=0077 --remain-after-exit \
  /usr/bin/python3 -I -B "$CLOCKMAKER" observe-stability \
  --input "$SERVICE" --sha256 "$SERVICE_SHA" --output "$RECORD"
```

Require that unit name absent before launch; retain command stdout/stderr/status.
Keep the completed unit available for readback with --remain-after-exit; stop
only that owned unit after its terminal status and records are retained.
Successful submission is not completion: retain native terminal Result and
ExecMainStatus plus result.json. Require 61 records spanning at least 1800 seconds,
measurement_complete true and no error; accepted remains false until external
boundary checks and operator assessment. No restart policy or automatic replay.
Use sample-000/client-challenge.json for the fresh start client check while the
observer runs, and sample-060/client-challenge.json for the end check. Run the
existing check-client command on the independent host and bind each result to
its challenge digest, nonce, boot, invocation and source addresses. Do not reuse
accept-service on an already consumed activation plan.

## Installed helper corrections without a source rebuild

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

For this startup correction, use `refresh-cli --include-startup` to stage both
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

## Recovery and interruptions

- Before effects, preserve the serving peer, attended console/media access and
  current-run backups. Declare stop/escalation deadlines in the run record.
- A failed configuration/activation attempt tries same-boot restoration. Inspect
  `status.json`, command output and backups. For an incomplete attempt, use
  `recover-service --input RECOVERY_PLAN --sha256 RECOVERY_SHA`, where the plan is
  that journal's `recovery.json`. Use `restore-service --input RECOVERY_PLAN --sha256 RECOVERY_SHA` for deliberate
  reversal of a completed phase, preserving its completion record. Recovery rejects
  changed boot, corrupt backups and unrelated file drift. Retain all partial results.
- Qualify deadline recovery with one deliberately unaccepted activation. Use a
  fresh `preflight --for prove-recovery` state and journal, run `prove-recovery`
  with the same input/state/journal arguments as activation, and require its
  actual `awaiting_recovery` result. This starts the disabled service and returns
  without waiting for precision or emitting a client/commit challenge. It uses
  the same 45-minute native guard and restoration code as activation. Do not
  call accept-service for this trial.
  Record that the controller has exited while the independent recovery timer
  remains active, then observe expiry at the original recovery.json monotonic
  deadline. This proves recovery without a running controller; it does not claim
  an abrupt-crash experiment. Local interruption tests cover the separate code path.
  Require journal state `restored`, inactive/disabled timeservice, restored
  bootstrap state, unchanged applied configuration and unchanged host boot.
  Retain native timer/service journal output and the recovery receipt. Allow the
  recovery unit its existing 300-second stop/restore bound after the deadline.
  Failure or a missing receipt stops the trial for attended recovery; no replay.
- During activation, allow time for PPS convergence and incomplete startup exchanges.
  An unexpected error journal entry, truncated journal or observed service restart
  ends activation and invokes recovery immediately. The PPS-first path can load
  its single runtime control key at launch. Its bounded NTS exchanges occur when
  the same daemon receives the upstream configuration at promotion. Review
  `journal-health.json` for the classified records and timing boundaries.
- After that proof passes, issue a new activate preflight and a different journal
  for the intended activation. The first journal remains consumed; do not modify
  its deadline or reuse its client challenge. Perform independent client checks
  and accept-service only for the new successful activation. Observe the separate
  stability period after commit, then the reviewed persistence reboot and fresh
  current-boot sample/client checks.
- The current-run systemd timer protects an unfinished trial against controller
  exit/SIGKILL. It does not survive reboot/power loss. Preserve native recovery
  failures and use console recovery for a wedged host. Completed restoration is
  attended and resumable, without arming a new trial timer. Do not replay work.
- Source `rollback --input INSTALL_RECEIPT --sha256 RECEIPT_SHA` supports completed
  installs and interrupted installs with completed pre-mutation backups. It
  requires stopped daemons and original/intended file state, verifies all backups
  before effects, and can resume an interrupted rollback. Reverse activation,
  then configuration, then source files; do not remove a running service's code.
  A failed backup phase has no source-file effects and requires state inspection.
- Preserve statistics/drift data. Confirm restored file/service state, peer
  continuity and client health. Record whether recovery restored bootstrap only
  or the accepted precision service. Recovery cannot undo clock corrections.

## Completion and remaining work

A second-host result must identify the exact revision, profile/artifacts, native
build results, installation/configuration receipts, acceptance measurements,
recovery outcome and reboot outcome. Missing gates remain open. Confirm no prior
pilot evidence was used and that the same procedure works from the supplied
checkout/cache/host inputs. Preserve failed criteria and OBS-02/D1–D5 limitations.

J2 production acceptance is complete; the Phase 4 review binds the selected
replacement host, current inputs, client/recovery commands and deadlines to this
reusable procedure. Selection is not execution approval.
Do not execute this generic document or treat local tests as native acceptance.
NTP maintenance scheduling (leap refresh, statistics retention and reporting)
and fleet monitoring integration remain separate reusable-procedure work; core
service qualification does not install or accept them. After native qualification,
map remaining callers before retiring historical wrappers. Evidence deduplication
or deletion requires a separate retention scope.

The independent client runs on the explicitly named Linux host with Python 3
and working dual-stack/mDNS paths; it does not need the server's Debian 13/aarch64
platform. Check actual probe capabilities before activation. The current checker
is not a native Windows implementation; WSL multicast failure cannot establish
absence of discovery. Configuration-only recovery retains its 1800-second bound.
