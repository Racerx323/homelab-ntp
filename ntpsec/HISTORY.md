# NTPsec deployment history

## December 8 — commissioning controller retirement

Fresh commissioning uses [Clockmaker and the fleet procedure](docs/FLEET-QUALIFICATION.md).
The October RTC, mail, Webmin, package elevation, base OS update, pre-rebuild,
source build and service-monitor controllers have been retired from new use.
The RTC worker and postboot verification, maintenance producers, observation
checks and network/watchdog diagnostic dependencies continue to have callers.
The network owner's legacy NTS review binds the checkout's Python file digests.
Reconstruct a consumed review from its approved source revision when investigating it.

Completed phase proposals, observation reviews and the earlier readiness snapshot are available in the [December 8 project tree](https://github.com/Racerx323/homelab-ntp/tree/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs). Use the [fleet guide](docs/FLEET-QUALIFICATION.md) for installation and [readiness](docs/PRODUCTION-READINESS.md) for current host status.

## Phase 8 host evidence reconciliation, December 6

| Requirement | Replacement j2-svntp (.50) | Serving j2-svntp1 (.51) |
| --- | --- | --- |
| RTC and fake clock | December 1 base reboot identified rtc-rv3028 at 1-0052 and /dev/rtc0. December 6 readback verified UTC, synchronized RTC agreement, December 3 kernel clock initialization and absence of the inspected fake-clock package/hooks. Commissioning write evidence remains open. See [replacement RTC evidence](#replacement-rtc-evidence). [Base reboot](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-commissioning-20261201-v1/base-reboot-admission.jsonl) | October set/readback passed the two-second bound. Boot verification covered kernel initialization, UTC and fake-clock absence. [Set/readback](/home/aaron/code/.local-evidence/homelab-ntp/current/rtc-set-readback-20261015-v3/outcome.md) · [Boot](/home/aaron/code/.local-evidence/homelab-ntp/current/production-boot-20261015-v2/outcome.md) |
| Debian 11 recovery card (Aaron, December 6) | Available for recovery. Retire at this host’s production acceptance. | Retired following this host’s production acceptance. |
| RTC battery | Power-loss retention open. | Power-loss retention open. Preserve antenna power when planning any later test. |
| Static IPv4/ULA and NTP | December 3 reboot and independent fixed-family replies passed. PPS precision passed. Production observation in progress. [Outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) | October reboot verified dual-stack SSH and NTP; November observation accepted with documented limitations. [Observation](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md) |
| Global IPv6, default route and resolver selection | Commissioning readback shows global IPv6, a link-local default gateway and only .55/::55 in the reported DNS lists. [Readback](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-commissioning-20261201-v1/admission/fixed-v6.stdout) | The network acceptance checks passed addresses, RA, routes, DNS and DNS reachability. [Receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/host-network-20261013-v1/accept-ssh.stdout) |
| DNS persistence under lease or RA updates | [Replacement readback](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-resolver-persistence-20261206-v1/j2-svntp.jsonl): fleet-ntp-primary retained only .55 and ::55 across the ordinary December 6 15:43:14 CST RA. | [Peer readback](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-resolver-persistence-20261206-v1/j2-svntp1.jsonl): ntp-static-host-network-20261013-v1 retained the same resolver pair across the same RA. |
| Foundation, monitoring, leap and inventory | Foundation, maintenance reporting, dashboards and inventory have dated results. Four-week leap recurrence and final production decision remain open. | Serving-peer acceptance and leap recurrence passed; preserve dashboard endpoint and watchdog limitations. December 6 readback showed the post-reboot timer waiting for January 2, 2027 at 22:08:39 CST. |
| Cutover and reproducibility | Final handback, native IPv6 client redirect and uninterrupted fresh-host repeatability remain open. | Continues serving the IPv4 redirect and powering the antenna; preserve its accepted state during observation. |

Both postboot NetworkManager profiles use manual IPv4, automatic IPv6 and
ignore automatically supplied DNS for both families. No DHCPv4 lease renewal
applies. The active UUID, boot ID, NetworkManager DNS and /etc/resolv.conf
were unchanged across the observed RA on each host. The router advertised the
configured IPv6 DNS VIP, so handling a conflicting advertisement was not tested.

Fleet-wide SRV, A, AAAA and PTR checks passed December 6. The retained Default LAN configuration enables DHCPv4 Option 42 with .50 and .51. Client consumption of a DHCP time option requires a client-specific check. The [two-host inventory comparison](#phase-8-inventory-comparison) is complete with the limits recorded below. Final project validation remains open. The replacement RTC result and remaining limits are recorded below.

### Phase 8 inventory comparison

| Host | Platform and expansion boards | Image and boot medium |
| --- | --- | --- |
| [j2-svntp (.50)](../../homelab-server-configs/inventory/prod/hosts/j2-svntp.yaml) | Pi 4B rev 1.4, 8 GB, GNSS PCB 6.4, original Raspberry Pi PoE HAT | December 1 Raspberry Pi OS Lite 64-bit Trixie on a 128 GB SanDisk High Endurance card. The operator reported successful write verification. The December 1 record leaves Imager version and full-image digest empty. The plan calls for a published digest when a separately downloaded image is used. [Media record](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-commissioning-20261201-v1/media-record.json) · [Post-reboot entry](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntp-observation-20261206-v1/run/master-entry.out) |
| [j2-svntp1 (.51)](../../homelab-server-configs/inventory/prod/hosts/j2-svntp1.yaml) | Pi 4B rev 1.4, 4 GB, GNSS PCB 5.9, original Raspberry Pi PoE HAT (2018 marking) | October 6 Raspberry Pi OS Lite arm64 Trixie on a 128 GB SanDisk Max Endurance card. Image integrity was verified and the operator confirmed the spare-card swap. [First boot](HISTORY.md#october-8-media-recovery-readiness-and-first-boot) · [Post-reboot entry](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1-run/entry.json) |

Both native entries agree with their host inventories on the Pi revision and partitions: VFAT on mmcblk0p1 for /boot/firmware and ext4 on mmcblk0p2 for root. Card brands and installed HAT models come from commissioning and operator identification. Aaron confirmed neither original PoE HAT carries a revision identifier. Both are PoE devices on PoE+ switch ports. Inventory is complete by model and port capability. Aaron reported a 1.8–5.9 W range in the console; the API exposed port draw but no per-port allocation field. [Fleet inventory evidence](../../homelab-server-configs/inventory/README.md)

### Phase 3A tuning disposition by host

Aaron’s [November 26 decision](docs/ntp-architecture-deployment-plan-v1.0.md#phase-3a-evaluate-and-accept-measured-optimizations) retained the serving peer’s tuning. No optional experiment was adopted. Phase 8 therefore has no tuning change that needs a before/after comparison, rollback trial or additional reboot. The retained baseline has the following host-specific evidence.

| Phase 3A decision | Replacement j2-svntp (.50) | Serving peer j2-svntp1 (.51) |
| --- | --- | --- |
| OPT-001, OPT-002 and OPT-005 — timing service, pairing, antenna and receiver | The [host profile](configs/j2-svntp-fleet-policy.json) binds the service and [NTP template](templates/ntp-fleet.conf) to the replacement. Commissioning paired its devices. The antenna is on DC BLOCK. Reboot readback verified device identity, service startup, configuration hashes and PPS selection. | The [peer configuration](configs/j2-svntp1-ntp.conf) uses SHM 0 for NMEA and 2 for preferred PPS. The peer powers the antenna on DC PASS. Reboot verified hardware, daemon/SHM state and saved-frequency reuse. Neither host required a receiver-write or calibration experiment. |
| OPT-004 and OPT-007 — acquisition, polling and authenticated upstreams | The fleet template retains NMEA, preferred PPS and the three named NTS servers. V5 observed three NTS upstreams. After reboot, both clients received stratum-1 replies and the precision samples selected PPS. | The peer configuration names the same three NTS servers. Reboot and the November observation supplied host-specific timing and client results. Provider diversity remains limited. |
| Optional parts of OPT-001 through OPT-007 | CPU/governor, serial/IRQ, polling, receiver and system tuning experiments remain deferred or rejected under the November decision. No replacement-specific tuning gain was measured. | The accepted baseline remains the comparison point for any future experiment. Its precision figures belong to this host. |

**Recovery and persistence evidence.** On .50 the [V5 recovery record](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v5/outcome.md) covers service and SHM restoration. The [December 3 reboot](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) verified all 168 installed files and independent dual-stack service. Its 48-hour production observation remains open. On .51 the [October reboot](/home/aaron/code/.local-evidence/homelab-ntp/current/production-boot-20261015-v2/outcome.md) and [November observation](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md) cover persistence and sustained service. The [peer watchdog recovery disposition](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-timing-disposition-20261030-v1/acceptance.md) preserves the exception for independent reset timing and hardware attribution.

### Replacement RTC evidence

The December 1 [network admission](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-20261201-v1/run/network.stdout)
records LocalRTC=no and NTPSynchronized=yes. System and RTC times both display
19:01:00 CST. CST is the display timezone; the hardware clock policy is UTC.
This establishes agreement at the reported one-second resolution. The output
contains no timed before/after bracket or commissioning write receipt.

The [foundation export](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v3/run/terminal-supplement.tar)
contains the copied /var/lib/dpkg/status as dpkg-status-before. Its 702 package
stanzas include none for fake-hwclock. This establishes package absence at
capture; locally retained unit, init, cron or udev hooks require separate evidence.
The December 3 terminal journal query covered service errors. It cannot establish
whether the kernel initialized system time from rtc0. Kernel header configuration
and the existence of /dev/rtc0 alone do not establish that event.

On December 6 at 15:36 CST, the [native read-only check](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-replacement-rtc-read-20261206-v1/native.json)
matched the December 3 boot ID at both boundaries. The kernel reported that
rtc0 initialized system time at 14:30:56 UTC on December 3; hctosys was 1.
The UTC RTC reported epoch 1796593017 between system reads at
1796593017.151437 and 1796593017.153229. The integer-second RTC reading
agreed within the two-second tolerance while NTP reported stratum 1, PPS and
leap 00. The package, named units, saved-time file, executable and inspected
cron, init, systemd and udev hooks showed no fake-hwclock installation.
A commissioning write receipt and power-loss retention remain open.

### Fresh-install RTC audit

Foundation verifies the RTC driver and device after boot. At the time of the replacement build, the [clockmaker lifecycle](scripts/clockmaker.py) did not invoke an RTC write or require its receipt. The [commissioning runner](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/scripts/run-rtc-commissioning.py) separately binds a prior inspection, host, boot and utility inputs. Its [worker](scripts/rtc-commissioning.py) checks UTC policy, synchronization and PPS before writing the RTC, brackets readback with system timestamps, enforces two-second agreement and saves the command results. UTC policy is a prerequisite. The worker does not configure it or remove fake-hwclock.

The [boot verifier](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/scripts/production-boot.py) checks fake-clock package, units and paths, UTC readback and the new boot’s kernel initialization record. The peer has both a [write receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/rtc-set-readback-20261015-v3/outcome.md) and a [boot receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/production-boot-20261015-v2/outcome.md). The replacement has the read-only evidence above. Its successful clockmaker run alone could not produce a write receipt.

The corrected [fresh-host commissioning sequence](docs/FLEET-QUALIFICATION.md#rtc-write-and-reboot-receipt-for-fresh-hosts) uses the shared write/readback and boot checks through clockmaker. An accepted postboot receipt binds the preboot receipt digest, host and service profile. Local CLI regression followed a commissioning receipt into postboot and rejected the same boot and a changed digest. Offline replay also passed the shared checks on the peer’s October write/readback and kernel records. Native qualification on a fresh host remains open.

## December 3, 2026 — Replacement-host core reboot persistence passed

The [attended reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) records synchronized dual-stack service return, three precision samples, independent client acceptance and verified evidence export.

## December 3, 2026 — V7 stability accepted

Aaron accepted the [V7 stability timing exception](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-assessment.json). The attended window expired before reboot. Reboot persistence remains open.

## December 2, 2026 — V6 activation and clients passed, stability stopped

The [V6 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v6/outcome.md) records the first committed replacement activation and dual-stack acceptance. Stability rejected earlier-invocation journal records at its first sample. Same-boot restoration, verified export and owned staging retirement completed. Reboot persistence remains open.

## December 2, 2026 — V6 native activation sealed

Regenerated the helper-only update and service inputs from V5's terminal export.
The [V6 review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v6/review.md) carries forward V3's expiry proof and V5's SHM restoration proof.
The verified 40-member seal sets December 3 at 7:30 p.m. CST as the start deadline.
Native activation, clients, stability and reboot checks await separate execution approval.

## December 2, 2026 — V5 native recovery passed; journal acceptance blocked

The one-helper update and all 168 installed files passed. The bounded native SHM
check restored through the controller path, resolving P4-W-039's target check.
Intended startup reached same-process promotion with five associations and three
NTS upstreams, but journal classification rejected control-key loading entries.
The owner kept retrying that permanent blocker; after Aaron challenged the wait,
its verified interruption handler restored bootstrap/SHM and removed V5 guards.
Verified export preceded scoped upload/client retirement. Protected recovery
material remains; no client acceptance, stability or reboot occurred. V5 is
consumed, partial/recovered; P4-W-041 owns reassessment before another successor.
See the [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v5/outcome.md).

## December 2, 2026 — V5 continuation sealed

Sealed the one-helper continuation with a December 3, 7:30 p.m. CST start-by
deadline. All 54 members, owner provenance, archive contents and prior-record
digests verify. V4’s native binary and 167 payloads remain unchanged; V3’s expiry
proof is retained. Execution approval and native checks remain pending. No target
contact occurred.

## December 2, 2026 — V5 helper-only continuation assembled

Bound V4’s retained release to the common recovery-path correction. Actual owner
refresh commands preserve 167 payloads and change only clockmaker-service.py.
The service-input generator now accepts a verified CLI-only update without
rebuilding startup/native payloads; configuration and acceptance remain unchanged.
V5 is unsealed; no target contact occurred. Native recovery and commissioning
remain open, with V3’s completed timer proof retained.

## December 2, 2026 — Common recovery uses installed SHM helper

The reusable recovery helper explicitly selects the installed native binary,
independent of the controller/Python module location. Retained V4 code reproduced
the controller-path failure; corrected source passed real private-IPC restoration
from controller, installed CLI and two-file recovery-runner layouts. Missing
installed binaries still reject with retained evidence. The existing fresh-build
staging test now verifies full fleet helper packaging, compilation and canonical
paths/modes. These checks do not prove native systemd or full fresh-host acceptance.
No target contact, operation-only fix or new seal occurred.

## December 2, 2026 — V4 SHM startup passed; controller recovery path failed

Native ARM build, exact template checks, seven-path installation, 168-file
inspection and configuration application passed. SHM grant and daemon credentials
passed. Explicit recovery looked for the native binary beside controller sources;
the supervisor restored metadata and bootstrap recovered, but owner cleanup failed.
Aaron approved recovery through identical installed code; restoration and guard
cleanup completed at 19:38:53 CST. Verified export preceded upload retirement.
V4 is consumed; intended activation, clients, stability and reboot did not run.
P4-W-039 requires common helper resolution across actual invocation layouts.

## December 2, 2026 — SHM continuation sealed with native build binding

V4 binds the current V3 installed baseline, common SHM/startup correction and
native ARM helper compilation through the owner refresh entrypoint. Exact templates
permit only the native binary hash and its derived release/service digests to vary.
Retained-input generation preserves configuration and acceptance; 161 predecessor
files are unchanged. Timing, metadata and membership controls remain intact.
V4 is sealed for separate execution approval, with start-by December 3 at
7:30 p.m. CST. It retains V3's expiry proof and uses a bounded 5+5-minute SHM
startup/restoration check; the 45-minute production guard is unchanged.
Execution approval remains pending; no target contact.

## December 2, 2026 — Common SHM lifecycle and failure retention qualified locally

Fresh builds and startup updates now bind the existing SHM grant/restoration
mechanism. Supervisor startup grants before daemons; stopped-consumer cleanup and
clockmaker recovery restore exact metadata. Per-attempt private records preserve
failure observations across restarts. Private-IPC credentialed attachment,
interruption recovery and supervisor containment passed; actual retained V3 inputs
passed both refresh entrypoints without changing NTP/unit/leap or acceptance limits.
Native ARM compilation and host acquisition/promotion remain unproved. No target
contact or retry occurred; P4-W-038 remains open for native acceptance.

## December 2, 2026 — Promotion reassessment found omitted SHM prerequisite

All three V3 promotion failures report NMEA SHM unit 0 permission denial. The
accepted peer's verified metadata grant/restoration remained in the historical
monitor path and was omitted from generic commissioning. Existing regression
coverage proved failure recording; the native promotion test omitted production
credentials. P4-W-038 now binds common-path access/recovery and durable failure
evidence corrections. No target contact, executable change or retry occurred.

## December 2, 2026 — Native recovery expiry passed; startup promotion held

V3 retained its full 45-minute recovery allowance. The native guard fired at
18:14:48 CST and completed restoration at 18:14:52. Bootstrap synchronized; core
processes/listener stopped, configuration and boot remained unchanged, and
Webmin/Munin stayed active. Three promotion-membership failures caused trial
restarts before expiry. P4-W-038 holds intended activation for reassessment;
precision, client, stability and reboot acceptance remain pending. No additional
post-arm reload was exercised during this proof. Protected evidence is retained.

## December 2, 2026 — V3 startup configuration applied, inactive

All six service inputs matched sealed bytes. Configuration preflight/apply passed;
only supervisor startup policy/upstreams changed. Protected NTP/unit/leap bytes,
recovery backups/export and guard cleanup passed verification. Bootstrap remains
synchronized and foundation services active on the same boot. NTPsec remains
inactive/disabled; independent recovery proof and intended activation are pending.

## December 2, 2026 — V3 helper update installed and verified

The approved update installed exactly three helpers, removed none and preserved
162 payloads. Native inspection verified all 165 installed files against the sealed
candidate. All 161 regular-file recovery backups matched predecessor hashes.
Configuration and services remain unchanged; activation has not started. V3
continues under its existing deadlines with the receipt and backups retained.

## December 2, 2026 — V3 candidate and native installation preflight passed

Native candidate generation matched the sealed release exactly: three helper
changes and 162 unchanged payloads. Predecessor-aware installation preflight
passed with all 165 predecessor entries verified. Its unmodified state digest and
root0600 permissions passed native readback. Installation and activation remain
pending; the existing operation deadlines are unchanged.

## December 2, 2026 — V3 native installed-release inspection passed

Refreshed replacement/master/peer continuity passed. Seven controller and four
master client sources were published with verified hashes and permissions.
The corrected owner inspection verified all 165 installed payloads against the
retained release. No helper installation, configuration application or activation
occurred. V3 remains in progress under its recorded timing amendment.

## December 2, 2026 — V3 admission reviewed; timing extended

Aaron approved V3 and attendance; execution started at 4:18:29 p.m. CST.
Read-only admission observed synchronized bootstrap, healthy foundation and peer
PPS. A controller retrieval hold was resolved without target mutation. Retained
admission was assessed; full installed-release inspection remains pending.
The bounded one-hour extension sets forward cutoff 8:18:29 p.m. CST and window
end 9:18:29 p.m. CST, preserving the original start, seal and acceptance criteria.
Volatile continuity checks precede publication; no V3 install/activation occurred.

## December 2, 2026 — V3 sealed for execution approval

V3 is sealed with a December 3, 2026, 4:30 p.m. CST start-by deadline. All 55 members,
owner provenance, archive contents and 15 retained references verify. The actual
four-hour window starts only after approval and fresh attendance. No target contact
or execution occurred; V2 and prior preparation remain preserved.

## December 2, 2026 — V3 continuation prepared, unsealed

V3 binds corrected installed-release inspection and regenerated owner inputs from
the unchanged V1 baseline. Three helpers change; 162 payloads remain unchanged.
All 55 members and 15 retained references verify. V2 stays consumed and byte-identical;
its source-only staging has an exact conditional retirement scope. Native acceptance,
start deadline, sealing and execution approval remain pending. No target contact.

## December 2, 2026 — installed-state inspection contract corrected

The V2 failure exposed a semantic mismatch, not just missing flags: `inspect`
reused pre-install predecessor validation. The owner now verifies the supplied
installed release independently; preflight/install preserve predecessor checks.
Actual CLI checks against the retained 165-file release cover before/update/after,
wrong manifest, corruption and restored predecessor. Install/rollback regression
also calls the corrected CLI. Host identity/root were substituted locally; no
native service or target acceptance is claimed. Remaining runtime contracts and
native uncertainties are recorded under P4-W-037. V2 stays consumed; no successor
assembly, seal or target contact occurred during this correction.

## December 2, 2026 — V2 stopped at installed-release inspection

Fresh admission and source staging passed, then the bound owner inspection rejected
its update manifest because the invocation omitted predecessor arguments. Parser
qualification had missed runtime semantics. No installed helper/configuration or
service changed; recovery proof and activation never started. Verified export
preceded upload/client retirement. Empty operation ROOT/source-only CODE remain
pending explicit retirement; predecessor records are preserved. P4-W-037 requires
reassessment of both inspection commands and remaining bindings before a successor.

## December 2, 2026 — V2 sealed for execution approval

The refreshed continuation is sealed with a December 3, 2026, 3:45 p.m. CST
start-by deadline. All 50 members, owner provenance, archive contents and retained
recovery references verify. The four-hour window begins at the recorded actual
start; approval, fresh attendance and native admission remain required. No target
contact or execution occurred. Prior preparation and consumed records are preserved.

## December 2, 2026 — shared-contract continuation bindings refreshed

V2's frozen sources, release/service digests and generator invocation now bind the
P4-W-036 shared contract, including the explicit predecessor-release input. Actual
owner generation and all 18 lifecycle command forms pass; 50 assembly members and
retained recovery references verify. Three helpers change and 162 payloads remain
unchanged. Prior preparation is preserved separately. V2 is unsealed, with no
start deadline or execution authority; native qualification remains pending.

## December 2, 2026 — fresh/update contract reassessed together

P4-W-036 corrects the initial update-only response: fresh generation, refresh and
native admission now share one service-profile validator, and both generators
share one writer. Refresh verifies the predecessor release and rejects changes
outside the three helper payloads before preserving receiver mapping. Actual native
account lookup and fresh same-operation pairing requirements remain intact.

Focused regressions and retained-input CLI generation pass locally. The prior
unsealed V2 source/release/input bindings are stale and require refresh before
sealing; its earlier integrity result is preserved, not promoted. No target contact
or deployment occurred. Native startup, recovery and fresh-install acceptance remain
open. See the [Phase 4 reassessment](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE4-PROPOSAL.md#shared-installer-contract-reassessment--december-2).

## December 2, 2026 — cold-start continuation assembled, unsealed

The owner generated a three-helper update from the verified installed stage,
preserving 162 payloads and build provenance. Exact startup/service inputs preserve
NTP/unit/leap bytes, receiver mapping, credentials and health/client criteria.
Assembly exposed the fresh renderer's same-boot pairing requirement; the narrow
owner refresh-service path now supports this installed-state transition without
inventing new pairing evidence. Regression and actual candidate generation pass.

[Review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v2/review.md)
binds independent recovery expiry before activation, current-phase challenges,
stability and reboot, plus reverse-order recovery. Eighteen lifecycle forms parse;
repository-wide pre-commit passes. No target contact, archive or execution seal.

## December 2, 2026 — replacement drift/protocol observation

Aaron authorized bounded read-only replacement observations. Pinned SSH/hostname,
boot continuity and installed release-manifest identity passed. The configured
drift file is absent; retained protocol records show frequency acquisition on both
prior starts. Complete bounded protocol/loop captures are retained. NTPsec remained
inactive/disabled; bootstrap synchronized and Webmin/Munin active. No target change.
The initial statistics metadata command failed; corrected declared-path reads
completed, with both receipts preserved.

[Outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-drift-observation-20261202-v1/outcome.md) and
[native preparation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-drift-observation-20261202-v1/native-qualification-preparation.md)
separate cold startup from learned frequency and timer-expiry proof from precision.
Three helper updates preserve 162 payloads. Assembly/integrity checks and execution
approval remain future work; no seal or deployment occurred.

## December 2, 2026 — commissioning lessons implemented; retirement assessed

Repository-only work connects the accepted peer's PPS-led acquisition to the
fleet generator and existing supervisor. The new fleet policy uses observed SHM
units and declared upstreams, preserves present local drift, rejects unsafe or
unusable drift, and retains unchanged precision/recovery bounds. Runtime records
now survive restoration. A separate prove-recovery mode removes the precision
prerequisite from independent expiry testing without creating production acceptance.
The existing retained-release refresh can explicitly include the startup helper;
source binaries and original build provenance remain unchanged.

Local qualification covers the actual owner generator/helper/state transitions,
file preservation, recovery handoff and foundation fresh/correction task parity.
Native acquisition, expiry and complete fresh-host repeatability remain open;
no target was contacted, source rebuilt, operation sealed or accepted state changed.
The [Phase 4 assessment](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE4-PROPOSAL.md#implementation-and-retirement-assessment--december-2)
records implementation limits and retirement consumers/triggers. Already removed
review duplicates remain verified; no new deletion set was established. Active
acceptance records, failure evidence and protected recovery copies are retained.

## December 2, 2026 — historical review locators repaired

P4-W-033 is resolved. The twelve reviews previously reported unresolved were
byte-identical duplicates removed during the approved October 14 retention cleanup.
The duplicate-removal manifest identifies nested copies in three retained archives.
Every review matches its original SHA-256/size, and each containing archive matches
the original inventory. The earlier lookup searched only standalone paths and the
historical archive manifest; its incomplete conclusion is superseded.

[Historical evidence locators](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
now cover all 32 retired review paths. Editable documentation links use those
verified locators. The prior readiness snapshot and sealed/consumed evidence remain
unchanged. Retention preserves unique decisions, failure and recovery evidence;
it does not justify duplicate working copies or stale executable instructions.
No target contact, evidence deletion, restoration to active paths or replay occurred.

## December 2, 2026 — documentation consolidation

Repository-only cleanup separates current procedures from historical handoffs.
README identifies each canonical document; fleet qualification owns commissioning,
OPERATIONS owns installed-service use, and readiness remains the sole current work
queue. The original operations text is retained in OPERATIONS-HISTORY.md, and
completed Phase 4 preparation is retained in PHASE4-PREPARATION-HISTORY.md.
Detailed OPT assessments now live only in FUTURE-OPTIMIZATIONS.md; approved ntpviz
P1–P6 policies live in ntpviz/PERMANENT.md with proposal anchors retained.

Foundation maintenance and producer contracts are linked to their owning components.
Legacy script-bound documentation stays at its existing paths with historical
status explicit. No executable, configuration, sealed input, accepted limitation,
protected evidence or target state is changed. This does not resolve P4-W-029/030/031
or establish fresh-host repeatability. P4-W-032 closes the documentation work:
focused Markdown and whitespace checks pass in all three edited repositories;
cross-repository links/anchors, original ledger states, all 54 OPT entries and
transferred P1–P6 policies were checked. The original operations snapshot matches
its recorded digest; the earlier readiness snapshot is unchanged. Changed-document
secret scanning passed. Vexp verification was unavailable from the parent workspace;
explicit document and consumer-path checks supplied the applicable validation.

Twenty retired review links were resolved to the retained historical archive, with
archive/member digests and sizes verified without extraction or mutation. Twelve
older review locators remain unresolved in the local evidence tree; P4-W-033 records
that retention limitation. Their original references remain visible, not fabricated
or removed. No target or executable tests were run for these documentation edits.

## 2026-12-02 — Whole commissioning lessons reconciled

The peer configuration and fleet template already contain drift/leap/statistics
and final source policy; corrected their stale candidate comments without changing
active directives. Updated the template digest for future rendering only. The
retained peer sequence proves PPS-led commissioning, learned drift, then ordinary
all-source transition; the replacement generator had no explicit equivalent
first-start decision. PHASE4-PROPOSAL now maps that gap and the foundation failures
to existing owner paths and remaining acceptance. V9 foundation acceptance is
preserved; complete fresh-host repeatability is not claimed. P4-W-031 tracks the
whole procedure, with P4-W-030/029 retaining startup evidence and timer proof.
No target contact, code-path change, deployment, retry or new seal occurred.

## 2026-12-02 — Retained frequency assessment identifies missing startup evidence

All 59 measurements fail combined offset limits. Frequency correction changes
from zero to 138.929 ppm at 5.60 minutes, then falls to 100.801 ppm. Earlier NTP1
records describe a similar startup transient. Runtime drift-file state and
protostats were not exported, so the cause remains unproved. P4-W-030 now calls
for bounded read-only capture before another activation, without drift seeding,
calibration, limit or startup-policy changes. The existing recovery proof also
depends on successful convergence; health-timeout restoration disarms its timer.
P4-W-029 retains independent expiry verification. Assessment only; no target
contact, code change, new seal or retry.

## 2026-12-02 — Convergence failed; controller recovery and closeout passed

The approved continuation exhausted its 30-minute proof health allowance. Final
PPS/system offset -33.520729 ms and jitter 2.050124 ms exceeded 5 ms/1 ms limits.
Journal handling passed; all three IPv6 NTS peers had cookies and full reachability.
Controller failure restoration stopped NTPsec/GPSD and synchronized bootstrap at
12:48:22 CST. Timer readback stayed fixed after reload, but expiry was not exercised.
Verified exports preceded owned upload/client retirement; protected recovery,
configuration and foundation state remain. No intended activation, stability,
reboot or retry occurred. P4-W-030 owns the retained-data convergence assessment;
P4-W-029 retains independent timer-expiry verification. Operation consumed.

## 2026-12-02 — Clockmaker continuation started; recovery proof running

Aaron approved execution and fresh attendance. Started 12:13:53 CST. Admission,
one-helper publication, native activation preflight and post-reload timer deadline
readback passed; 164 other payloads are unchanged. Proof activation is running
without acceptance. Automatic restoration, intended activation, client acceptance,
stability and reboot remain pending. The live operation checkpoint owns resume
state; no build, configuration application or previous operation was replayed.

## 2026-12-02 — Clockmaker journal/recovery continuation sealed

The 34-member continuation is sealed and unexecuted. Owner provenance, archive
contents, manifest and retained recovery references verify. It preserves the
one-helper delta, 164 unchanged payloads and omission of completed configuration
application. Four-hour attendance and fail-forward limits remain unchanged.
Execution approval and fresh attendance are pending; no target contact occurred.

## 2026-12-02 — Clockmaker journal/recovery continuation prepared

The unsealed continuation derives its candidate from V3’s verified staged release:
one helper changes, 164 payloads remain unchanged, and completed configuration
application is omitted. It binds bounded startup journal handling, bootstrap-first
restoration and the reload-safe recovery deadline. All 34 members pass owner
provenance/integrity checks; 14 command forms parse and 77 focused tests pass.
No target contact, archive or seal occurred. Native restoration, activation, client
acceptance, stability and reboot remain pending under a later approved operation.

## 2026-12-02 — Replacement IPv6 permits passed settled acceptance

Approved V2 completed at 12:00:23 CST. Admission reproduced IPv6 refusal; after
180 seconds both families passed all twelve root/ntp TCP checks, then passed
again after 30 seconds. Exact controller state and protected host continuity
held. The two permits remain installed; no recovery or host-service change
occurred. The operation is consumed. Authenticated NTS, UDP exchanges and native
clockmaker recovery/activation remain separate acceptance work.

## 2026-12-02 — Settled IPv6 permit V2 sealed for approval

All 12 archive members and five executable provenance bindings verify, including
the owner runner’s offline unpack check. Start before December 3 at noon CST;
two attended hours cover execution and conditional recovery. Three-minute
settling and paired observations remain bound. Execution approval and current
availability are pending. No target contact or policy change occurred; V1 and
its consumed receipts remain unchanged. Native acceptance remains unproved.

## 2026-12-02 — Settled IPv6 permit successor assembled, unsealed

V2 binds the qualified three-minute publication/recovery settling periods and
two observations at least 30 seconds apart, with at most 60 TCP connects. All
12 members and five executable owner bindings verify against the retained
controller baseline and current source. No archive, seal, target contact or
policy change occurred. Finalize the start deadline and seal before execution
approval; native gateway convergence and target clockmaker recovery remain open.

## 2026-12-02 — Network settling and recovery observations corrected locally

Retained receipts show the failed acceptance observation began 8 ms after
controller publication readback. The owner now waits three minutes after
publication and rollback, then requires two complete observations at least
30 seconds apart with policy readbacks. Recovery must reproduce the admission
connectivity matrix; unexpected connectivity is no longer reported as completed
recovery. Local runner sequencing and failure tests pass. Three minutes is a
conservative allowance, not proof of native gateway convergence. No new seal,
target contact or policy change occurred; the prior operation remains consumed.

## 2026-12-02 — IPv6 permit trial failed acceptance; controller baseline restored

Approved replacement-host policy publication and exact readback passed. Immediate
IPv6 TCP checks were refused; automatic recovery removed the two owned permits
and verified the original controller state. IPv6 recovery probes subsequently
passed. This suggests an application-timing question but does not establish its
cause or restored gateway behavior. The consumed operation took approximately
nine seconds; all receipts are retained. Host boot/configuration continuity held;
no service or package change occurred. Reassess this transition before a successor.

## 2026-12-02 — Replacement IPv6 permit review sealed

The network-owned replacement-host review is sealed with all 12 archive members
and five executable provenance bindings verified. Start deadline: December 3,
11:30 a.m. CST; two attended hours from start cover execution and conditional
recovery. Execution approval and current access/availability confirmation remain
pending. No target contact or mutation occurred; target network acceptance and
clockmaker recovery verification remain required.

## 2026-12-02 — Replacement IPv6 permit runner bound locally

The network owner now assembles the replacement's profile and retained baseline
without requiring peer-specific historical diagnostic receipts. Its existing
policy transaction uses pinned SSH/stdin observations and the NTP TCP helper,
with fresh boot admission, continuity checks and partial failure retention.
Local tests exercise publication and recovery through that capture path with
simulated SSH/API responses. The assembly remains unsealed and no target contact
or policy change occurred. Native connectivity and target recovery remain open.

## 2026-12-02 — Permit correction prepared; reload-safe timer qualified locally

Replacement-host IPv6 UDP/123 and TCP/4460 candidates and rollback are prepared
in the network owner. Existing policy tests and retained-baseline transaction
checks pass; replacement-input binding and live publication remain pending.
Clockmaker now anchors recovery to the persisted deadline using the native
manager origin and verifies actual timer timing before workload admission.
Local systemd 255 reproduced the old relative timer's reload delay; the corrected
deadline remained fixed and fired within its bound. Qualification units were
retired and earlier failed experiments retained. Target systemd 257 and complete
native restoration remain unproved. No target change or successor seal occurred.

## 2026-12-02 — V3 export verified; IPv6 permit gap and delayed recovery established

[Authorized read-only verification](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-v3-network-export-20261202-v1/outcome.md)
confirmed the replacement MAC is not covered by the peer's IPv6 NTP permits.
Both account contexts passed IPv4 TCP/4460 and received IPv6 refusals. No policy
changed. Complete V3 export matched before/after hashes and metadata, preserving
library links. Monotonic recovery timing was approximately 1803 seconds late and
aligned with the reload during failed restoration; qualify deadline preservation
across reload before a successor. Bootstrap/foundation health and installed
hashes remain unchanged; all target staging and recovery records are retained.

## 2026-12-02 — Owner journal/recovery correction qualified locally

Clockmaker now permits the accepted, bounded ntpd startup advisory and paired
NTS read/cookie telemetry with current-PID, provenance, count and invocation-time
checks. Retained V3 journal replay passes; real errors remain failures. Recovery
restores bootstrap before failed-state bookkeeping and does not reset inactive
units. Focused tests exercise these owner paths; native recovery remains unproved.
The fleet template already contains minsane 1 and remains unchanged. Per-host
IPv4/IPv6 NTS source/permit verification is now explicit in the reusable install
procedure and governing commissioning sequence. No target contact, cleanup or
successor seal occurred. IPv6 refusals and the V3 timer discrepancy remain open.

## 2026-12-02 — Accepted startup policy missing from reusable lifecycle

Reassessment confirms V3 already carries the accepted peer's explicit minsane 1.
The older owner classifier accepts its actual retained startup advisory with
bounded provenance/count/time checks; clockmaker's blanket journal gate lost
that behavior and the accepted NTS startup telemetry policy. IPv6 transport
refusals remain separate and require current network-owner verification.
Recovery reset bookkeeping prevented bootstrap restoration; timer timing needs
complete retained export. Prepared bounded export/staging retirement without
contact, deletion, code changes or another seal.

## 2026-12-02 — V3 partial; bootstrap restored

V3 installed its single-helper correction and applied configuration. Proof
activation timed out; native restoration failed at reset-failed before bootstrap
restart. The journal predicate, NTS refusals and recovery/timer behavior remain
open. Aaron approved a narrow bootstrap start, which synchronized successfully;
after WSL crashed, current readback confirmed health without replay. NTPsec is
stopped/disabled, no qualification operation is running, and protected recovery
records/staging remain pending closeout. No stability or reboot acceptance.

## 2026-12-01 — Window 2 V3 sealed, unexecuted

Sealed the corrected continuation from V2's installed release. All 43 members
pass archive, provenance, integrity and recovery-reference verification. Only one
service helper changes; 164 payloads remain unchanged. Execution approval and
fresh attendance remain pending. No target contact occurred; V2 remains consumed.

## 2026-12-01 — V3 receipt predicate corrected

Corrected the unsealed continuation's receipt predicate to `removed`, matching
its frozen installer and retained V2 receipt. Refreshed the two changed document
manifest entries; all 43 members pass provenance and integrity verification.
No executable, release payload or recovery input changed. No seal, archive or
target contact occurred.

## 2026-12-01 — Unsealed Window 2 V3 review

Release/service/recovery digest bindings and the one-helper/164-unchanged delta
pass local review. The command document incorrectly expects `deleted`; the
installer and retained receipt use `removed`. Correct that predicate and stale
integrity-pending wording before sealing. The candidate remains unchanged and
unsealed; no target contact occurred.

## 2026-12-01 — Window 2 V3 assembled without a seal

Assembled the continuation from V2's retained installed release and verified
export. The owner refresh path reproduces the qualified single service-helper
delta, leaving 164 payloads unchanged. New release/service inputs, frozen owner
sources, the predicate reassessment and reverse-order recovery receipts are bound;
18 command forms parse; all 43 assembly members pass provenance and integrity
checks. V1 remains unexecuted; V2 remains consumed. No target
contact, execution archive or new seal was created. Native acceptance is pending.

## 2026-12-01 — Remaining Window 2 predicates reassessed together

P4-W-027 now distinguishes native service, socket and timer properties and retains
preflight unit observations before rejection. Qualification exercises the real
reader in the existing apply test with retained socket output, rejects an active
conflict, and checks incomplete-state/error evidence. Thirty-three lifecycle tests,
repository checks and local native systemd reads pass. Remaining recovery,
activation, client, stability and reboot boundaries were assessed with their
native limits recorded. The retained V2 stage supports a one-helper update;
164 files remain unchanged. No target contact, successor seal or live acceptance
occurred. V2 remains consumed with its installed release and recovery intact.

## 2026-12-01 — Window 2 V2 updated CLI, stopped at socket admission

The approved continuation installed only the two corrected clockmaker CLI files;
full installed-release verification and the target journal selector passed.
Apply preflight then rejected absent gpsd.socket because the shared unit parser
requires the service-only MainPID property. No configuration, activation,
recovery trial, stability or reboot began. V2 is consumed; installed CLI and
protected recovery remain in fail-forward hold. Native digests verified 326
exported regular files before owned upload/client staging retirement. Bootstrap,
Webmin and Munin remain healthy. P4-W-026 is resolved for installed parity;
P4-W-027 requires whole remaining-procedure reassessment before another seal.

## 2026-12-01 — Installed clockmaker CLI correction qualified

Added an owner-supported CLI-only update before continued core qualification
(P4-W-026), replacing the earlier proposal to defer the installed copies.
Qualification against the retained 165-file release changes only clockmaker.py
and clockmaker-service.py; source binaries, other payloads and original build
provenance remain unchanged. The shared installer skips unchanged files and keeps
its existing backup/receipt/rollback path. New service inputs bind the candidate
release. Thirty-three installer and 31 lifecycle tests pass locally; native
publication and service preflight remain pending. Sealed continuation V2 binds 34 verified payloads and eight owner-source files,
superseding unexecuted V1 without modifying it. Execution approval is pending. No target contact, source build or install
replay occurred; accepted production state and consumed records are preserved.

## 2026-12-01 — Window 2 continuation sealed

The [continuation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261201-v1/review.md)
binds corrected repository-owned journal handling, unchanged installed release
and service inputs, and fresh apply/activation/recovery journals. Completed
build/install/pairing are excluded. Remaining command/result, timer, client,
stability, reboot and cleanup transitions were reassessed; target behavior remains
explicit native admission/acceptance work. Exact-source local qualification is
retained and all 13 selected CLI forms parse. All 29 payloads and eight source
bindings pass provenance/archive verification. One scanner finding is a verified
source-file digest, not a credential. P4-W-026 tracks the unchanged installed CLI
copies separately before production closeout. No target contact or new execution
occurred; approval and fresh attendance remain pending.

## 2026-12-01 — Clockmaker journal boot selector corrected

The shared service helper now validates boot UUIDs and passes their compact
hexadecimal form to journalctl. Stored boot IDs and operation continuity remain
unchanged. The retained failure is covered by the command-boundary regression;
boot offsets are rejected and monotonic/error checks remain intact. All 31
lifecycle tests pass. The actual local systemd 255 parser reproduced the old
rejection and accepted the corrected helper. Target systemd 257 and unfinished
native transitions remain unproved; no live repair or replay occurred. The
successful Window 2 release/install and consumed evidence are preserved.

## 2026-12-01 — Window 2 build/install/pairing passed; apply preflight stopped

The [approved operation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-20261201-v1/outcome.md)
completed native GPSD/NTPsec build and upstream checks, root-owned release
installation, receiver pairing and configuration preview. Apply preflight then
failed because the installed journalctl rejected the shared helper's hyphenated
boot descriptor. Configuration, activation, recovery proof, stability and reboot
were not run. The operation is consumed; no retry or rebuild occurred.
Verified export preceded inactive build/client staging cleanup. The installed
release and exact recovery dependencies remain in a safe fail-forward hold;
Webmin/Munin/bootstrap health and protected hashes passed. Kuma stays paused.
P4-W-024 records the journal-boundary correction and remaining native obligations.

## 2026-12-01 — Window 2 core qualification sealed

Prepared the clockmaker installation/pairing/recovery/stability/persistence review
from V9's accepted foundation. Retained build prerequisites, policy hashes and
actual CLI forms pass; existing local lifecycle/pairing/input tests pass without
new fixture expansion. The reusable procedure now binds bounded native build
completion, protected release handoff, client staging and cumulative timing.
Fail-forward holds preserve completed work; native activation recovery remains.
Munin master dashboard registration is explicitly open, separate from node probe
acceptance. All 46 payloads and 22 owner-source bindings pass seal/provenance verification;
execution approval remains pending. No target contact, source build or clockmaker execution occurred.

## 2026-12-01 — Foundation V9 acceptance completed

[The approved continuation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v9/outcome.md)
completed canonical-hostname Webmin dashboard/refresh acceptance and independent
IPv4/IPv6 transport/native continuity without OOM or restarts. The owner installed
15 signed Munin packages once; all 29 generic plugins passed both fixed-source
master acceptance paths. Existing packages and protected hashes were unchanged.
Verified export preceded owned staging/cache retirement and restoration of APT
masks/timers. Webmin, Munin and bootstrap time remain running; protected recovery
records, EEPROM inhibition and Kuma pauses remain. Controller argument, cache-path
and local comparison mistakes are retained in the outcome. No core install,
reboot, notification or completed package/scan/DNS replay occurred. V9 is consumed;
Window 2 and production acceptance remain separate.

## 2026-12-01 — Foundation V9 prepared after DNS correction

[The continuation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v9/review.md) binds the unchanged owner Webmin
correction/start and canonical-hostname/fixed-family acceptance before Munin.
The inventory uses its own identical trusted host-key file; completed DNS and
prior recovery evidence are referenced by digest. All payload/source bindings,
current-path syntax and sealed archive checks pass. Existing regression results
are retained because executable bytes are unchanged; native acceptance remains
pending. No target contact, package replay or run claim occurred. V8 and DNS
remain consumed; Webmin containment and Kuma pauses remain in force.

## 2026-12-01 — Primary NTP IPv6 DNS correction completed

The [approved operation](/home/aaron/code/.local-evidence/homelab-dns/current/phase4-ntp-aaaa-20261201-v1/outcome.md) published the exact AAAA/PTR addition
on .54 then .53 with native validation and full Unbound/Pi-hole restarts. Paired
service, resolver, linked-VIP and ordinary workstation dual-stack DNS checks passed.
An intermediate generic dig failure converged within the approved bounded gate;
its query/cause remain unestablished and retained. Original zone bytes/metadata
remain in protected per-node backups; rollback was not needed or exercised.
Operation consumed. P4-W-023 is resolved; fresh Webmin/foundation continuation
and its acceptance remain separate. No Webmin startup or Kuma change occurred.

## 2026-12-01 — Primary NTP IPv6 DNS execution review sealed

Completed effective-configuration, per-node publication/recovery and resolver bindings
for [the DNS-owner review](/home/aaron/code/.local-evidence/homelab-dns/current/phase4-ntp-aaaa-20261201-v1/review.md). Thirteen archive members and four
tracked owner executables verify; 42 existing tests pass. Both installed parsers
accepted the full expanded candidate; six reverse node/VIP observations agree on
the absent PTR. Source retrieval succeeded and no longer blocks preparation.
The 90-minute proposal retains both full DNS restarts, paired linked-VIP health,
exact rollback and a separate downstream-cache hold. Sealed/unexecuted; execution
approval and live/consumer acceptance remain pending. No DNS writes/restarts,
Webmin startup or foundation replay occurred.

## 2026-12-01 — DNS effective configuration binding

Both DNS-node include graphs, protected metadata and installed binary identities were captured with the unchanged DNS-owner collector. Full expanded AAAA/PTR candidates passed both native Unbound parsers without target writes or restarts. Evidence: `phase4-ntp-aaaa-preparation-20261201-v1/effective-binding.json` in private DNS evidence. Review remains unsealed: exact remaining owner-command inspection was interrupted by tool-output compression markers; transaction/query/recovery assembly and provenance/integrity checks remain. No DNS execution authority was inferred.

## 2026-12-01 — Primary NTP IPv6 DNS absence verified

The DNS owner inspected both authorities and node/VIP forward paths. The
primary NTP hostname has its IPv4 answer but no AAAA; the intended ULA reverse
record is also absent. A two-record additive candidate and exact rollback are
prepared from matching live zone bytes. Native fragment validation passes on
both nodes; full transaction/include binding and execution approval remain.
No DNS publication, service restart or Webmin continuation occurred. P4-W-023
remains open through actual DNS/consumer acceptance; V8 remains consumed.

## 2026-12-01 — V8 stopped on controller IPv6 DNS admission

After approval and attendance confirmation, V8's controller checks found only
IPv4-mapped resolution for ntp.local.theama.co in the IPv6 lookup. IPv4 resolution
and both routes passed. No local hosts override exists; the DNS repository mirror
contains only an A record. Current authoritative state was not independently
inspected. P4-W-023 records the missing DNS-owner prerequisite and assembly gap.
No target SSH or mutation occurred; no Webmin start, Munin work or cleanup was
needed. V8 is consumed and its inputs/results are preserved. Prior Webmin
containment, protected recovery records and Kuma pauses remain unchanged.

## 2026-12-01 — V8 foundation continuation sealed

V8 binds the owner canonical-hostname browser confirmation and independent
controller fixed-family transport check before native continuity and the Munin
receipt gate. Its admission hashes describe the helper/drop-in published by V7;
the drop-in was reproduced through the exact frozen Ansible content locally.
Fresh target admission must verify those expected bytes. Controller tool/DNS/
route checks precede startup. No target facts were refreshed during preparation.

Frozen regression and syntax checks passed. The owner verifier passed before
and after sealing, including source provenance, archive members and retained
recovery references. The sole secret-scan match was the public-keyring digest.
V8 is sealed and unexecuted; approval and actual native acceptance remain pending.
V7 remains consumed and contained, with its original criteria and recovery export
preserved. No package/scan replay, target contact or Munin execution occurred.

## 2026-12-01 — Owner hostname/browser and dual-stack transport contract

The owner finish phase now separates canonical-hostname dashboard confirmation
from independent management-controller DNS/fixed-family HTTP observations.
The existing native generation/health checks follow those observations; the
Munin gate requires the combined current-run receipt. Owner and NTP plan wording
are aligned. Local native curl socket, receipt and Ansible decision tests pass,
as does imported-task syntax. DNS was substituted only in the local socket test;
service results were substituted only in finish-decision tests. No target
reachability or fresh login is claimed. V7 and its sealed criteria are unchanged;
no new seal or target contact occurred. P4-W-022 awaits continuation assembly
and native acceptance.

## 2026-12-01 — V7 browser boundary and canonical-hostname reconciliation

V7 passed native uncapped Webmin startup with zero restarts/OOM. Aaron reported
IP-login rejection followed by the configured hostname redirect; a second
hostname login loaded the full dashboard. Independent authenticated IPv6 was
not established. Approved containment passed; recovery copies were exported and
verified, and Munin never started. V7 is consumed, with its original inputs and
criteria preserved.

Retained configuration and Webmin login source explain the IP/name session
boundary. The owner procedure proposes canonical-hostname dashboard acceptance
plus independent forced-family management-client checks and unchanged native
health/continuity checks. P4-W-022 tracks receipt/command qualification and future
review; no target contact or restart occurred during this reconciliation.

## 2026-12-01 — V7 foundation continuation sealed from owner sources

V7 binds the repository-owned correction and shared start tasks, browser receipt
gate and streamed Munin probe. Frozen local regressions, exact three-phase syntax,
source/embedded-module identity and all 104 manifest members passed. Archive and
prior recovery references verify. The single secret-scan finding matched the
public signing-key digest. Native Webmin/browser and Munin acceptance remain open.
No target contact, run claim or execution approval; V6 remains consumed and its
backups are preserved. New owner files were staged for provenance, not committed
or pushed.

## 2026-12-01 — Assembly provenance rule and owner check

Workspace AGENTS.md now requires repository-owned executable inputs and links
the foundation assembly verifier and review contract. The read-only verifier
extends the former operation-local integrity check with source digest matching,
explicit qualification/native limitations and a bound reassessment disposition.
Real-file regression checks passed for matched/sealed inputs and rejection of
source drift, unowned code and missing/blocked records. The check does not judge
the truth of review assertions or replace target acceptance. No successor was
sealed, no consumed record changed and no target contact occurred.

## 2026-12-01 — Foundation continuation moved into its owner

The repository now owns the Webmin-only admission/backup/configure/accept/
containment play instead of reconstructing it in each continuation. Fresh and
continued configuration share the native start tasks; zero-counter inactive
state skips reset, required resets retain ordinary failure handling. Observed
baseline limits are separated from the desired RAM policy, and direct-LAN
instructions no longer require loopback. Existing browser/Munin handoffs and
native evidence limits are mapped in the foundation commissioning procedure.
Local predicate, wiring, receipt, Munin and syntax checks passed. No simulated
host, target contact, service change or new seal; V6 and its recovery records
remain intact. Native startup/dashboard and Munin acceptance remain pending.

## 2026-12-01 — V6 stopped at native Webmin failure-state reset

Admission and exact recovery backup/readback passed. The reset-failed command
failed for an unloaded unit before configuration/startup; no retry or Munin action.
Read-only closeout confirmed unchanged originals/boot, Webmin contained and bootstrap
time active. Protected backups were exported and digest-verified; target recovery
copies remain. V6 is consumed. Native reset/start behavior requires reassessment
under P4-W-020; previous local checks did not establish this transition.

## 2026-12-01 — Corrected Munin generator bound into V6

Sealed V6 with the current Munin preparation helper and its tests. Five preparation/
selection and seven installer tests pass, along with exact Ansible syntax and
operation-path checks. All 118 members, current owner sources and recovery references
verify. Unchanged qualification retains V5 provenance; V5 itself still verifies.
No target contact or execution occurred. Native dashboard and Munin acceptance
remain pending fresh V6 execution approval.

## 2026-12-01 — Munin installer input normalization corrected

The owning preparation helper now normalizes absolute archive filenames within
the declared cache to the basenames required by apply. Original manifest digest
verification and exact package metadata/hash comparison remain. Outside paths,
traversal, noncanonical paths and duplicate normalized names fail. Five preparation/
selection and seven installer tests pass locally. Sealed V5 is unchanged and lacks
this latest correction; no target contact or new execution authority.

## 2026-12-01 — V5 foundation continuation qualified and sealed

Bound current owner admission to a fresh continuation, preserving Webmin-generated
settings, safe root:bin metadata and unrelated caches. Exact backup/readback and
drift rejection, browser-to-Munin gating and Munin package/probe/recovery contracts
passed local qualification. Corrected manifest filenames to basenames and accounted
for apply's automatic containment. All 111 members and retained recovery references
verify. V5 is unexecuted; V4 remains consumed. Native dashboard and Munin acceptance
remain open. No target contact, package replay or service action occurred.

## 2026-12-01 — Reusable Webmin post-browser admission corrected

Owner admission now checks managed settings and safe metadata rather than a
pristine whole-file hash or blanket root group. Generated error handlers and
safe root:bin configuration are preserved. Setup checks leave unrelated caches
untouched. Thirteen owner tests and nine setup-state scenarios pass locally,
including the actual read-only owner tasks. No target contact or new execution
seal; V4 remains consumed and native dashboard/Munin acceptance remains open.

## 2026-12-01 — V4 stopped before mutation on post-browser residue

After approved admission reconciliation, the correction play stopped in preflight
because the installation-only setup-directory rule rejected a root-owned theme
cache file. Ansible reported zero changes; Webmin stayed contained. No package,
service start, browser finish or Munin work occurred. V4 is consumed. Current
continuation assumptions require reassessment; preserve all partial evidence.

## 2026-12-01 — V4 Webmin correction and browser/Munin continuation sealed

Prepared V4 from the verified V3 fail-forward hold. It binds shared RAM-based
resource publication, protected backups, one Webmin start, full authenticated
browser finish before the unchanged Munin transaction, and bounded containment.
No completed Socket6/package/needrestart phase is repeated. Local checks and
101-member integrity verification pass; native admission, dashboard and Munin
acceptance remain unproved. No target contact occurred. Execution requires
approval of the new seal; previous operations remain consumed.

## 2026-12-01 — Installer distinguishes startup from browser acceptance

The owner installer now records startup-only status and offers a read-only
browser finish phase. It requires explicit authenticated dashboard confirmation
on both families, fresh native health and unchanged boot/service generation.
Failure receipts are retained; no package/configuration/scan replay occurs.
Local success, login-only rejection, restart rejection and measurement-failure
retention cases pass. Native uncapped Webmin acceptance remains pending.

## 2026-12-01 — Fleet Webmin memory policy uses RAM, not hostname

Aaron clarified that Webmin memory caps apply only to hosts with 1 GiB RAM or
less. Current owner automation, architecture, operations, commissioning and
Phase 4/readiness documents now select policy from current RAM facts. Larger
hosts are uncapped for Webmin; other-service limits remain unchanged. Historical
outcomes and sealed reviews are preserved. This is not a live deployment.

## 2026-12-01 — V3 Socket6 resolved; dashboard cap failed acceptance

V3 installed only the signed Socket6 prerequisite and passed native dual-stack
startup and its single guarded needrestart scan. Operator dashboard use then
caused two 192 MiB-cap OOM kills and automatic restarts. Approved containment
and verified export/owned-stage cleanup passed. Aaron removed the Webmin memory
cap for j2-svntp; the owner correction is repository-only. Munin/clockmaker remain
unexecuted. P4-W-017 is resolved; P4-W-018 tracks actual dashboard acceptance.

## 2026-12-01 — Corrected needrestart scan binding; V3 sealed

Correction to the preceding command-gap claim: foundation configure already imports acceptance, which imports the guarded scan. V2 mistakenly added a duplicate manual invocation and is withdrawn unexecuted without altering its seal. The installer path is now covered by a regression checking exactly one guarded default invocation; all 22 needrestart tests pass. V3 removes the duplicate, preserves existing scan controls and passes assembly/integrity verification. No target contact occurred; fresh execution approval remains required.

## 2026-12-01 — Socket6 foundation continuation V2 sealed

Prepared and integrity-verified [V2](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v2/review.md), binding the explicit signed Socket6 prerequisite, native import gate, two-LAN-listener profile, retained setup-state contract and exact guarded needrestart scan. The remaining Munin and recovery path remains included. The 90-member archive references protected originals and consumed results without nesting them. A renewed four-hour window is proposed, not started; no target contact occurred. Native package/module/service acceptance and execution approval remain pending.

## 2026-12-01 — Installer selects the Webmin IPv6 dependency automatically

Foundation preparation now resolves its explicit package roots through the owner helper, adds libsocket6-perl whenever Webmin is selected and publishes a single package-roots.txt for simulation, acquisition and installation. Version pins are preserved and conflicting roots fail before mutation. Four tests pass, including actual localhost preparation/publication. This changes future installer inputs only; no target installation or consumed-operation replay occurred.

## 2026-12-01 — Webmin IPv6 prerequisite identified and locally guarded

Verified the retained Webmin 2.680 archive against its digest: miniserv requires Socket6 for IPv6, but libsocket6-perl is only recommended and was absent from the captured no-recommends installation. The foundation procedure now requires explicit signed resolution of that package; owner configuration reports and checks its native import before changing configuration or permitting startup. Ten local tests pass. Actual target package resolution, import and dual-stack LAN acceptance remain pending; no live repair or replay occurred.

## 2026-12-01 — Direct Webmin access uses LAN listeners only

Aaron removed the localhost-listener requirement for the rebuilt host. The owner direct-browser profile and HTTP/listener acceptance now use only the fixed IPv4/IPv6 LAN pair; the separate SSH-loopback profile is unchanged. Nine owner tests pass, including native Ansible expression checks for both profiles. No target change occurred. The consumed four-listener failure remains historical evidence; native LAN IPv6 startup still requires diagnosis under P4-W-017.

## 2026-12-01 — Retained Webmin setup state admitted by installer

The foundation owner now shares a read-only metadata check between preflight and configuration: accept absence or the approved root-owned setup directory/log, preserve contents, and reject unsafe or unexpected entries. Eight localhost Ansible cases passed. Consumed bundles remain unchanged; this repository-only correction does not resolve native Webmin IPv6 startup or authorize execution.

## 2026-12-01 — Foundation continuation contained after Webmin startup failure

The [approved continuation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v1/outcome.md) passed admission and explicit-EOF non-sending mail verification. Native Webmin failed IPv6 initialization, so four-listener acceptance stopped progression. Approved containment disabled Webmin and withdrew its permit, preserving installed packages/configuration and recovery records. Munin and clockmaker were not run. P4-W-017 tracks native prerequisite reconciliation; no retry or repair is authorized.

## 2026-12-01 — Foundation continuation sealed

Prepared and integrity-verified the [remaining foundation review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v1/review.md) from the verified fail-forward hold. The 80-member archive binds corrected mail/package boundaries, two-listener Munin publication and explicit replacement-host master probes; ten probe tests and the full scaffold pass. Existing recovery copies are referenced by digest, not nested. A fresh four-hour continuation allowance is proposed for approval; no target contact or execution occurred. Original consumed inputs and accepted limitations are preserved.

## 2026-12-01 — Foundation continuation boundaries locally qualified

Munin package installation now waits without a kill deadline, records output
from launch and refuses recovery while the package outcome is uncertain. The
foundation resume accepts the already removed owned policy while preserving
foreign-policy rejection. Exact command review also corrected the future Munin
listener selection to its supported fixed IPv4/IPv6 pair.

Thirty-seven foundation tests, seven installer tests and the full Munin scaffold
pass. Both retained Webmin configuration inputs passed local owner apply/verify
and restoration. These qualify preparation, not live foundation acceptance. No
target contact, replay or new seal occurred; next is continuation assembly.

## 2026-12-01 — Reusable foundation archive cache bound

The fleet foundation preparation now requires the declared archive cache and
binds it in the shared APT configuration used for package operations. Two local
tests cover missing input and native effective-cache/acquisition behavior without
installation. The consumed package continuation and sealed inputs remain intact;
no target contact or package replay occurred. Remaining foundation work stays open.

## 2026-12-01 — Foundation packages installed; configuration held

The approved cache-corrected continuation installed all 61 exact foundation
packages. The next non-sending mail check inherited terminal stdin and stalled;
it was stopped before Webmin startup. Explicit-EOF diagnosis passed, and the
owner correction passes input/timeout regression tests. Whole-procedure review
also identified an unexecuted Munin package-wait boundary (P4-W-015).

The fail-forward hold retains installed packages and protected recovery records.
Owned temporary package policy/APT masks were removed and prior-active timers
restored; Webmin remains stopped/guarded. No notification, additional reboot,
package rollback or clockmaker execution occurred. Foundation acceptance remains
open; consumed failures and accepted peer limitations are preserved.

## 2026-12-01 — Replacement base commissioned; foundation continuation approved

Kuma monitors 14/3 were paused and the legacy primary shut down. The replacement
j2-svntp passed independent SSH identity, fixed dual-stack networking and base
package update. Its approved reboot activated the new kernel and memory control;
EEPROM inhibition and exported boot recovery material remain. The first
foundation package invocation failed before dpkg on a missing cache-path option.
Package state stayed unchanged. Native cache-only qualification passed and Aaron
approved the exact corrected continuation. Foundation/core acceptance remain open.

## 2026-12-01 — Commissioning Window 1 admitted

Aaron approved execution and a fail-forward amendment: elapsed commissioning
time alone does not trigger old-card rollback; Kuma maintenance review is at
j2-svntp production acceptance. Current peer PPS/dual-stack checks passed.
Replacement-card boot publication and protected originals are verified after
resolving Windows invocation failures, retained in the operation record.
At that admission checkpoint the legacy host was running and monitors active;
the subsequent replacement-base milestone above supersedes those states.

## 2026-12-01 — Coordinated foundation/core review sealed

Bound the owner foundation phases, authenticated runtime package selection,
Webmin pre-start resource admission and Munin's actual spec/apply/recovery path.
Isolated native Munin success and failure containment passed; Ansible command
rendering, Webmin predicates and clockmaker argument/lifecycle checks passed.
The review includes controller-absent deadline recovery and one core persistence
reboot, with the approved two-window bounds. Native new-card facts and acceptance
remain live checks. The digest-bound archive and current source comparison pass;
owned qualification staging was exported and retired. No execution occurred;
later NTP integrations and the
48-hour final observation remain separate.

## 2026-12-01 — Two commissioning windows and foundation publication qualification

Aaron approved two attended windows of up to four hours: foundation acceptance,
then clockmaker/recovery/stability. Each stops forward work at hour three and
reserves the final hour for recovery; starts remain unset and J2 keeps serving.
The signed Webmin 2.680 candidate and its native allow-list parser are qualified
locally. Munin foundation installation and injected configuration-failure
containment passed in isolated systemd containers, which were removed. Target
fitness, remaining owner command bindings and coordinated sealing remain pending.
No target contact or deployment occurred.

## 2026-12-01 — Foundation profiles and stability observer qualified locally

Webmin now selects the explicit direct-LAN HTTP exception without changing the
loopback default. Munin can render the complete generic foundation selection
separately from NTP-dependent readers. Native installation/access acceptance is
still pending; no target was contacted. Clockmaker's observe-stability mode
records 61 samples over 30 minutes with continuity/deadline checks and partial
failure retention. Independent client boundaries and native recovery remain
separate acceptance checks. Package/source binding and Munin publication/recovery
still prevent sealing the coordinated operation.

## 2026-12-01 — Direct Webmin access selected for the replacement

Aaron cancelled the proposed Caddy onboarding and webmin-ntp alias. The rebuild
will use direct HTTP at `http://ntp.local.theama.co:10000`, an explicit host-specific
exception with trusted-LAN management scope. Exact listener/access configuration
and recovery remain preparation work. Peer access at ntp1.local.theama.co:10000
is operator-reported. No deployment or peer change occurred.

## 2026-12-01 — Foundation owner gaps and Webmin browser scope identified

Aaron selected `webmin-ntp.local.theama.co` with Caddy/DNS onboarding for the
replacement. Owner inspection found that current foundation tasks assume native
vendor/kernel/watchdog inputs, while the Munin installer requires active NTP and
its old selection differs from the canonical expanded profile. P4-W-012/013
track the fresh-host and browser-path work; no consumed installer is reused.
The owner matrix binds installation, verification and recovery responsibilities.

Clockmaker now provides a read-only committed-service sample using its existing
health predicates, current boot and a fresh independent-client challenge. All
28 service tests pass, including partial-result retention and drift rejection;
this is local qualification, not stability or reboot acceptance. The coordinated
review remains unsealed. No target contact or deployment occurred.

## 2026-12-01 — Foundation-first commissioning required

Aaron approved base OS commissioning followed by fleet application installation
and baseline verification before the clockmaker GPSD/NTPsec trial. The governing
Phase 4 plan now requires that order, explicit watchdog reset controls and later
activation of service-dependent monitoring/maintenance. Readiness and the rebuild
proposal identify complete owner command/recovery binding as the next preparation
step. No live action is authorized by this documentation change.

## 2026-12-01 — Card inputs inspected; native commissioning helpers qualified

Read-only Windows boot-partition inspection confirms the December 1 release and
lowercase `j2-svntp`/`ama`, with password SSH but no provisioned public key. Aaron
approved installing the existing public key through KVM before remote login.
The old Debian 11 card remains running and intact. No card or target mutation.

Added reusable native package/profile rendering and bounded GPSD pairing
observation through clockmaker. The full offline suite passes. Windows local
boot-pair tests cover publication, partial failure, restoration, drift and replay;
they do not establish FAT-media or target behavior. Fleet/network owner procedures
bind base commissioning and DHCP-to-fixed-address recovery. The current review
remains unsealed pending native recovery-demonstration and post-commit/reboot
stability command qualification. Existing J2 acceptance is unchanged.

## 2026-12-01 — Replacement image written and verified by operator

Aaron reports Raspberry Pi OS Lite 64-bit, release 2026-12-01, written and
verified to the replacement SD card. This supersedes the earlier same-day
not-imaged report below. Imager version and exact image provenance were not
supplied; provisioning remains subject to first-boot verification. No shutdown
or first boot is reported. Keep the old card running until verified Kuma
maintenance and approved shutdown; the execution review remains in preparation.

## 2026-12-01 — Replacement media pending; commissioning bindings reconciled

Aaron reconfirmed that the new card is not imaged. Image release, Imager version
and write verification remain pending. The Phase 4 proposal identifies remaining
fleet command bindings and corrects stale pre-transfer wording against the
completed November 30 handover. Existing preparation records remain unchanged;
no executable seal or target action. The old card stays running until approved
shutdown follows verified maintenance of both scoped Kuma monitors.

## 2026-11-30 — Replacement identity and clockmaker validation bound

Aaron defines the primary rebuild as native validation of the reusable
clockmaker installation. New hostname J2-SVNTP, ama login, existing SSH public key
and DHCP first boot are selected; Aaron supplies the DHCP address. Raspberry Pi
Imager/Lite 64-bit Trixie remain selected, card not yet imaged. Legacy j1-svntp
Debian 11 card stays intact for recovery. Four attended hours approved, last hour
reserved for recovery; start unset. Production .50/::50 remains the later network
step. Existing 32 clockmaker and 26 service tests pass locally, not native J1
acceptance. V2 preparation preserves V1 and records the remaining native-derived
inputs; no target contact, imaging, pause or shutdown occurred.

## 2026-11-30 — J1 shutdown/rebuild and Kuma restoration draft prepared

Prepared the [review-only operation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-rebuild-preparation-20261130-v1/review.md)
against the completed J2 handover. It requires exact J1 host/NTP monitor identity,
prior-state capture and verified pause before shutdown; partial-pause restoration
and post-recovery heartbeats are explicit. The working Debian 11 card remains
intact, with J2 antenna power/NAT preserved during fresh-card commissioning.
Aaron confirms the card is not imaged, identifies Kuma host ID 14 and NTP ID 3
as UP, and approves 30-minute stability plus 48-hour J1 observation. Image/J1/fleet
inputs and monitor configuration/state readbacks remain required; the attended
window remains proposed. No executable seal, target
contact, monitor change, imaging or shutdown. P4-W-004/010 retain the next work.

## 2026-11-30 — Antenna and IPv4 redirect handed to J2

Approved V3 completed: operator transferred DC PASS to J2; three fresh PPS and
dual-stack sets passed before both existing NAT rules moved to .51. Controlled
Volumio correlation and two ordinary appliance exchanges over 15 minutes passed.
Final policy, protected hashes and boot continuity passed. No rollback needed;
J1 remains running and monitored. The [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-handover-20261130-v3/outcome.md) retains timing and observation limits.
Next is J1 shutdown/rebuild preparation with verified Kuma host/NTP maintenance.

## 2026-11-30 — Executable antenna/J2 handover review sealed

Assembled the [V3 review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-handover-20261130-v3/review.md) from the qualified paired publication helper,
repaired J1 baseline and repository-owned client measurements. Eighteen frozen
publication tests and exact master-command checks pass; source, candidate and
manifest integrity verified. Local host-key inspection corrected the proposed
Volumio algorithm to its existing trusted ECDSA key before sealing. No target
contact, receipt, cable move or policy change. Approval remains pending. J1 stays
running during this operation; Kuma host/NTP maintenance remains a later shutdown
gate, with prior-state restoration required.

## 2026-11-30 — Paired NAT handover and partial recovery qualified

The existing publication helper now admits only the two reviewed J2 address
changes and supports repaired-J1 restoration from partial/full saves. Eighteen
local tests pass, including the same suite against full retained API objects,
lost forward/inverse responses, one-use intents, deadline boundaries and retained
partial failures. Network pre-commit passed; CI coverage added. No target contact
or mutation. Next: assemble and integrity-check the executable transfer/handover
review. The later Kuma host/NTP shutdown-maintenance gate remains required.

## 2026-11-30 — Renewed handover and Kuma shutdown gate prepared

Prepared the [renewed review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-handover-20261130-v2/review.md) against the completed J1 repair.
Verified exactly two NAT target changes, unchanged groups and exact repaired
rollback. Paired publication and partial-state recovery qualification remain
before executable sealing. The handover leaves J1 running and monitored.
Aaron requires individual Kuma host/NTP maintenance before later shutdown or
upgrade, with verified pause and prior-state restoration after recovery.
No target contact or physical/network/monitoring change occurred.

## 2026-11-30 — J1-first NTP return path corrected

Approved restricted SNAT, UDP-only redirect and server-exemption correction
completed. Both controlled queries and 48 ordinary appliance exchanges passed;
final J1 PPS health, protected rules and boot/configuration continuity passed.
The record retains the preservation-comparison sequencing deviation and lack of
live rollback rehearsal. Operation consumed; no antenna work or J2 handover.

## 2026-11-30 — J1-first return-path correction prepared

Bound exact SNAT, UDP-only redirect and server-list candidates with full-object
inverse publication. Retained-object transition tests cover drift, uncertain
create, duplicate prevention and partial failure evidence. Local native syntax
checks do not establish target enforcement. One bounded correction/recovery
review is prepared; no target contact, policy change or J2 handover occurred.

## 2026-11-30 — Persistent NAT and ordering inputs captured

Approved focused API inspection completed all nine GETs without mutation.
Three ordering responses match retained policy IDs; persistent redirect, group
and interface mappings are verified. Full parsed NAT/group baselines are retained
for candidate/inverse preparation. Native writes, effective SNAT matching and
restoration remain unproved. The inspection is consumed; no replay is needed.

## 2026-11-30 — Focused local API follow-up prepared

Bound three relevant ordering reads and persistent NAT/group/network collections
to a closed nine-GET operation including TLS/site checks. Reused the existing
credential-safe transport with an explicit additional-path allowlist; default
callers remain integration-only. Local tests cover scope, identity, field
preservation and denial evidence. No target contact, packet probe or gateway
export occurred. Current v2 support and exact restoration objects remain native
questions; correction execution is not authorized.

## 2026-11-30 — Ordering scope qualified; persistent NAT interface identified

Corrected selection to LAN forwarding, upstream and return zone pairs. The full
retained API capture yields three pairs and 22 policies, preserving both server
allow-list consumers; five local tests pass. Pinned public client implementation
identifies v2 NAT and legacy ID mappings, full-object recovery and rule_index
requirements. Native path authentication and actual persistent objects remain
unverified; only the source-level interface is established. No target contact,
new seal, gateway replay or policy change occurred. P4-W-009 remains open.

## 2026-11-30 — NAT baseline retained; ordering collection incomplete

Approved inspection consumed at 13:36:55 CST. Gateway exports passed and confirm
the J1 redirect without a LAN source-NAT companion. Local API retained Network
11.1.61, both lists and all 99 firewall policies. Collector selection included
35 zone pairs against its 16-pair bound, stopping before ordering reads. Partial
results survive; this is a tooling scope defect, not target failure. P4-W-009
requires retained-capture selection qualification and persistent NAT interface
resolution. No retry, packet probe, target mutation or remote cleanup occurred.

## 2026-11-30 — Read-only NAT baseline inspection prepared

Prepared one bounded local-controller-API/gateway inspection for P4-W-009, pairing
persistent rule/list IDs and order with native exports. Local capture checks
cover both streams, partial failure, output bounds and timeout; native capability
and persistent representation remain unproved until inspection. No target
contact, packet probe or policy mutation occurred. Execution requires approval
of the sealed review; correction and rollback writes remain separate.

## 2026-11-30 — Return-path correction design approved

Aaron approved the network-owned J1-first correction and exact-state rollback
proposal, including scoped source NAT, UDP-only redirection and removal of the
client upstream exemption. Prepared the remaining controller/gateway baseline
inspection scope in that proposal; exact read commands and limits still require
qualification before an inspection seal. No target contact or policy change
occurred. P4-W-009 remains in progress; execution is not yet authorized.

## 2026-11-30 — Network-owned return-path correction and rollback proposed

Prepared one narrowly scoped LAN-source-NAT companion to the existing NTP
redirect, with J1-first verification, UDP-only refinement, server-exemption
correction and exact-state rollback. Retained server configuration confirms
limited/kod controls; aggregate-source effects and direct-query scope are explicit.
Official UniFi guidance supports the control types but does not establish the
installed rule representation/order. Those baseline inputs remain prerequisites
before an executable deployment review. No target contact, NAT change or handover
occurred. P4-W-009 remains in progress.

## 2026-11-30 — NTP redirect return-path defect demonstrated

The approved direct-SSH observation ran one gateway capture and one unprivileged
Volumio query. Exact nonce/payload correlation shows forward DNAT with the client
source preserved; the matching response arrives from J1's real address while
gateway conntrack remains UNREPLIED. This establishes the same-LAN return-path
problem for this transaction. Native admission, query readiness, capture bounds
and ending boot continuity passed; no staging, cleanup, retry or configuration
change occurred. P4-W-008 measurement is resolved; P4-W-009 owns correction/recovery
preparation. Volumio clock difference is recorded without accepting precision or
authorizing clock repair.

## 2026-11-30 — No-install reply-source query qualified

Prepared an ordinary unconnected UDP query that retains actual sender and nonce,
with direct SSH coordination after gateway capture readiness. Four contract tests
and a real different-loopback-sender test pass. Python 3.7 syntax and the exact
compile-only input/digest check pass. No sudo, remote staging or capture package
is needed on Volumio. Aaron's passwordless-sudo update is recorded separately
from the earlier observed denial. Execution review awaits approval; no target
contact, NTP query or NAT change occurred during preparation.

## 2026-11-30 — Volumio native capture path unavailable under current access

Approved reads executed directly over SSH as volumio. Tcpdump was not found in
the login path; noninteractive sudo required a password. Preserve per-command
failures despite the outer shell's zero exit. No capture/query/install or target
staging occurred, so no cleanup was needed. Gateway root login is operator-confirmed
but unused. A no-install reply-source measurement remains a proposal, not live
authority; packet visibility and the return-path diagnosis remain unresolved.

## 2026-11-30 — Minimal client capture-capability inspection prepared

Prepared a separate Volumio-only read-only review to establish existing native
capture tools and privilege before another measurement. Filter compilation sends
and captures nothing. No target contact, installation, query or policy change
occurred. Missing capability will be retained as a measured result; no substitute
collector or tool installation is implied. P4-W-008 remains open.

## 2026-11-30 — Return-path V2 stopped before capture

Native admission found no tcpdump on J1, so the approved procedure stopped before
client staging, captures or query. V2 is consumed; no cleanup or target mutation
was required. J1's direct eth0 route to Volumio supports a return-path hypothesis
but does not establish reply emission or delivery. Resolve a feasible endpoint
observation before another review; package installation and NAT changes remain
unauthorized.

## 2026-11-30 — Query coordination and return-path inspection corrected

Reassessed the two incomplete transfer measurements together. The successor
provides complete client setup and one explicit launch command before capture,
filters out unrelated appliance traffic and adds J1 packet/return-route evidence.
Local staging, collision rejection, cleanup, existing probe cases and retained
capture selection pass. Native J1 capture capabilities remain unproved admission
inputs. The successor is prepared for new approval; no target contact, query,
NAT or physical change occurred. P4-W-008 retains the unresolved reply-path gate.

## 2026-11-30 — Packet capture establishes forward translation only

Operator capture ended at its packet limit. Identical ordinary Volumio NTP
payloads correlate the original destination with J1's translated destination;
no server reply is visible. This narrows the unresolved question to the return
path without establishing loss or server failure. Aaron confirms no controlled query ran: `py` returned command not found.
Optional state output remains unavailable. Preserve the consumed capture and
reassess capture scope/operator coordination before another operation.

## 2026-11-30 — Narrow NTP packet/state inspection prepared

Prepared a separately sealed operator-assisted gateway/Volumio inspection after
the consumed transfer admission stopped. The network-owned procedure permits
one bounded capture/request and optional filtered state reads, with no policy or
physical changes. Three local cases retain tuple/nonce evidence on success and
failure without retry. Native gateway availability and capture visibility remain
unproved; approval is pending and no target contact occurred. Current readiness
and the Phase 4 proposal replace the stale admission-pending handoff; historical
entries and accepted outcomes remain preserved.

## 2026-11-30 — Transfer/network admission stopped on missing NAT evidence

The supplied UniFi detail view lacked translated destination and applied policy;
it showed one sent packet and no received packet. The operation stopped before
controlled probes, staging or physical/network changes. This is an evidence
limitation, not a finding that DNAT is broken. Native tuple/reply inspection is
the next preparation; the consumed operation must not be replayed. No target
cleanup or service recovery was required.

## 2026-11-30 — Approved transfer/network admission started

Aaron approved the sealed operation and confirmed attendance. The 90-minute
window started at 11:05:56 a.m. CST. Pinned J1/J2 SSH reads recorded current
identity, timeservice and NTP reference state, including J2 selected-association
timestamps. Volumio capabilities and UniFi baseline/flow detail remain pending
operator input. No probe staging, cable move or policy edit occurred; admission
is incomplete and the operation must not be replayed.

## 2026-11-30 — Combined transfer/network operation sealed

Aaron elects powered cable swapping and confirms existing UniFi flows are
visible. Exact source-bound Volumio/master probes and local ntpq reference reads
are bound in one attended review; native capability and translated-flow detail
must pass before cable/policy edits. The operation stops short of J1 shutdown.
Existing nonce/freshness and real-loopback binding tests pass; initial sandbox
socket denial is retained as an environment limitation. Wrapper scope, timeout
evidence and helper-digest checks pass locally. The governing plan now reflects
the three-output splitter and final J1 rev6.4/J2 rev5.9 correction. No target
contact, live acceptance or mutation occurred; execution approval is pending.

## 2026-11-30 — Combined transfer/network draft prepared

Final operator hardware correction is J1 rev6.4 and J2 rev5.9; Aaron performs
the antenna move. Volumio 10.1.0.48 is selected for DNAT queries after Aaron
confirmed terminal access; the 10.1.3.1 appliance cannot run a manual query.
One draft binds the three UniFi rule/list states, operator UI publication and
rollback without an unqualified NAT API writer. Declarative state invariants
pass, but physical handling and exact native measurements remain unqualified.
Manufacturer splitter documentation supports the DC-pass design, not powered
handling of these HAT revisions. Preparation integrity is recorded; no executable
seal, target contact or mutation occurred.

## 2026-11-30 — Transfer and single-rule handover qualification assessed

All 16 retained V2 integrity entries match. Preparation now distinguishes direct
master NTP probes from real redirected-client evidence, and single snapshots
from post-transfer reference updates. Failure branches retain J1 service and
explicitly account for restoring the unwanted client exception. Existing network
firewall tooling does not establish a DNAT API contract. Physical handling,
a listed test client and exact native publication/readback inputs remain open;
no new seal, target contact or mutation occurred.

## 2026-11-30 — Redirect-client exception disposition

Aaron identifies 10.1.3.1 as a client that must remain redirected and must not
have direct upstream NTP access. The planned network correction removes it
from Local Servers: NTP while preserving all nine redirect members. Consumer
checks, effective denial and J1/J2 upstream verification remain required before
acceptance. No controller contact or list/policy mutation occurred.

## 2026-11-30 — DNAT list completeness and IPv6 requirement confirmed

Aaron confirms all nine redirect-list addresses were visible in the supplied
view. Local Servers: NTP contains .50, .51 and 10.1.3.1; the last address also
belongs to the redirect list and needs role/translation disposition. J1/J2
are not redirect-list members. No IPv6 redirect exists; Aaron requires it
before project closeout. Phase 6 and readiness now retain that open requirement,
separate from the Phase 4 IPv4 handover. No target or policy changes occurred.

## 2026-11-30 — Single-rule NTP DNAT handover clarified

Aaron confirms no secondary policy and NTP/NTPsec-only intent. Supplied UniFi
views establish the IPv4 TCP/UDP port-123 redirect to J1 and visible members of
its source list. The proposal now uses the existing rule for J2 handover and
J1 return, with a proposed UDP-only refinement. Full source-list contents,
rule ID/order and firewall behavior still require verification. Screenshots
do not establish complete list membership or actual translated-client results.
No controller contact or policy change occurred.

## 2026-11-30 — Transfer and recovery sequence prepared

The Phase 4 proposal now orders baseline checks, occupied splitter-output swap,
J2 reference/client qualification, owner DNAT handover, and only then J1 shutdown
and card replacement. Recovery preserves the old card and J2 antenna power.
Exact current primary/standby rule details were requested from Aaron; existing
IPv6 policy tools do not establish DNAT coverage. Electrical compatibility and
safe connector handling remain explicit preparation inputs. No live action
or new execution seal was performed.

## 2026-11-30 — J1 physical arrangement and DNAT destination clarified

Aaron supplied the splitter mapping: J1 on DC PASS, J2 on DC BLOCK, third
DC BLOCK capped, with a Uputronics GPS+RTC revision 6.4 HAT reported. The
proposed transfer swaps the occupied outputs; reversal restores J1 antenna
power. New SanDisk High Endurance microSDXC 128 GB media, retained Debian 11
recovery card and operator KVM are confirmed. Current DNAT destination is
operator-confirmed as 10.1.0.50; exact rules and standby disposition remain
open. No target contact, cable/card change or cutover occurred.

## 2026-11-30 — Phase 4 physical recovery inputs refined

Aaron proposes moving the powered antenna cable from ntp to ntp1 and reversing
that move for restoration; the original Debian 11 card will remain intact for
recovery. Exact splitter/HAT mapping, replacement medium and J1 console access
remain to confirm. The Phase 4 proposal records the continuity and recovery
sequence and required current primary/standby DNAT fields. Historical evidence
of one IPv4 redirect is not a current rule baseline. No target/controller
contact, cable change, card swap or cutover occurred.

## 2026-11-30 — Phase 4 readiness inspection completed

All three V2 captures completed by09:26:41CST. J1 ama key/sudo admission passed;
Debian11 microSD layout, IPv4-only addressing, legacy active/exited timeservice,
UART/PPS and boot configuration recorded. J2 PPS timing and J1-SVMF fixed-source
IPv4/IPv6 responses passed. No target configuration change, staging or cleanup.
All roles are consumed; V1 remains preserved. Exact antenna/media recovery and
network-owner DNAT inputs remain before cutover preparation; native inspection
does not establish physical continuity or authorize rebuild. See the
[outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-readiness-20261130-v2/outcome.md).

## 2026-11-30 — Corrected J1 inspection account; V2 sealed

Aaron corrected the J1 account to ama and reports SSH key login verified.
Prepared a successor changing only node.target and review wording; executable,
key and host-trust bytes remain unchanged. Three role integrity checks pass.
No target contact or new execution receipt. V1 remains consumed after the
incorrect pi account failed authentication; no collector or peer/master ran.
See the [V2 review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-readiness-20261130-v2/review.md).

## 2026-11-30 — Phase 4 inspection stopped at J1 authentication

Approved read-only inspection attempted the sealed pi@10.1.0.50 login once.
J1 rejected the explicit workstation public key before collector execution.
Native stderr and the consumed node receipt are retained; the generic missing
capture-record error is secondary. J2 and J1-SVMF were not contacted. No password
fallback, key installation, target mutation or cleanup occurred. Resolve the
existing authentication method before a corrected review; do not replay the role.
See the [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-readiness-20261130-v1/outcome.md).

## 2026-11-30 — Bounded Phase 4 readiness inspection sealed

Aaron supplied J1 login pi. Bound existing local J1/J2/master host keys and the
verified workstation identity fingerprint. Reused the bounded collector with
an added peer role; J1-SVMF's retained fixed sources are freshly checked by the
reviewed master capture and one ordinary NTP query per J2 address family.
Five collector and nine client tests passed; all three exact payloads compiled
and rejected the local wrong host before commands. Three local seal checks pass.
No target contact or execution receipt exists. Authentication and native paths
remain admission uncertainties; no new trust, credential or privilege fallback.
NAT ownership and physical antenna/media continuity remain separate prerequisites.
See the [inspection review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-readiness-20261130-v1/review.md).

## 2026-11-30 — Phase 4 lifecycle audit corrections

Implemented the approved 30-minute convergence ceiling and separate 45-minute
activation recovery deadline. Configuration-only recovery remains 30 minutes;
recovery timers derive remaining time from the protected recorded deadline.
Separated independent Linux client identity from server Debian 13/aarch64
admission, retaining bound checker, source-address and fresh-result checks.
Focused lifecycle qualification passes; native J1 acceptance remains pending.
Current observation/dashboard entrypoints and readiness registers now distinguish
accepted outcomes from consumed procedures. No target contact or storage cleanup.

Codebase Memory's November 4 graph was stale because this parent-workspace
session did not own its watch. Explicit refresh and source-coverage checks passed
November 30. Both watcher switches are enabled; stable 0.12.1 only watches MCP
session roots. Aaron chose to retain stable CBM and explicitly refresh target graphs until a
supporting release; current upstream main supports multi-repository watching,
the installed/latest stable release does not.

The bounded J1 inspection draft records exact read limits and missing SSH
identity/client-source inputs; it is not executable or approved for contact.
The full pre-commit suite hit the existing maintenance-test ancestor-ownership
limitation at /home; other applicable hooks passed. No safety guard was weakened.

## 2026-11-30 — Phase 4 primary rebuild proposal prepared

Prepared the [J1 readiness/rebuild proposal](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE4-PROPOSAL.md) after
accepted J2 and dashboard deployment. Aaron confirmed antenna continuity and
replacement media are available; exact physical arrangements remain to be
recorded and verified. Proposed inspection covers missing native inputs and
network-owner DNAT state before any primary outage.

Aaron approved 30-minute fresh convergence and a separate 45-minute independent
recovery deadline. The old 20/30-minute executable bounds still require shared
implementation and local qualification (P4-W-003/AB-W-006). No target contact,
mutation, power change or deployment occurred. Earlier accepted limitations and
master persistence deferral remain unchanged.

## 2026-11-30 — Permanent ntpviz dashboard accepted

The original November 28–29 interval passed all 24 scheduled pairs. Maximum
render duration was 21.732 seconds; peak memory was 234.64 MiB. Current native
monitoring, retention, DNS, protected continuity and dual-stack pages passed.
Aaron reconfirmed browser/plots November 30; these late boundary checks do not
establish the exact November 29 endpoint. The stale commissioning peer-plot
404 is retained; all current page references passed without repair.

Aaron approved bounded closeout and deferred reboot persistence to his next
separately approved master maintenance reboot, including a genuine scheduled pair.
Verified export preceded owned staging/build cleanup; permanent services/keys/
timers and protected recovery records remain. No manual workload, restart or
notification test occurred. Aaron approved final dashboard acceptance with the
late-boundary and retained limitations; accepted J2 outcomes are unchanged.
Reboot persistence remains deferred, not technically demonstrated. See the
[acceptance record](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/acceptance.md).
See the [closeout assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/closeout-assessment.md).

## 2026-11-28 — Permanent DNS/contacts published; 24-hour acceptance started

After the delayed checkpoint, Aaron approved a bounded continuation with unchanged
inputs. Five resumed calendar pairs and native Munin health passed. Paired DNS
publication completed .54 then .53; ordinary-name trusted dual-stack HTML/PNG
and operator browser/plot-label acceptance passed. Exact contact publication
passed native parsing and integrity checks, with no synthetic notification.
The fixed 24-hour window runs November 28 17:28:35–November 29 17:28:35 CST and
requires 24 new hourly pairs. Final acceptance, retention/monitoring/continuity
closeout, staging cleanup and persistence disposition remain open. No workload
replay, package change, reboot or J2 configuration/source-permission change.

## 2026-11-28 — Scheduled refresh and restoration/resume passed

The noon permanent ntpviz calendar pair passed with complete accounting after
one bounded concurrent-directory rescan. Stopped-job rejection and backward/forward
restoration reproduced exact pages over both families. The final permitted prime
and timer resume passed at 12:35:18 CST; its immediate render passed separately
from calendar acceptance. Existing protected hashes, boots and service health
remained unchanged. Next is the 13:00/13:03 pair, then DNS/contact activation
and the 24-hour window within the approved operation. No additional prime or
manual render is authorized; controller caller errors remain in the run record.

## 2026-11-28 — Permanent successor reaches hourly commissioning

Aaron approved ntpviz-permanent-20261128-v1. Admission, exact publication, native
build/resource admission, release readback, restricted credential and initial
render passed. Initial render completed in 18.920 seconds at 248,791,040 bytes
peak with complete accounting. All 57 private HTML/PNG objects passed over both
families. Timers enabled at 11:43:57 CST; first calendar pair is 12:00/12:03.
A controller journal interpretation error was retained and reconciled through
the unchanged sealed predicates within the successful prime freshness margin;
no workload replay or target repair. Protected service/configuration continuity
passed. Restoration, DNS/contact activation and 24-hour acceptance remain pending
within the consumed ongoing operation. No package/reboot/NTP/source changes.

## 2026-11-28 — Permanent ntpviz successor assembled and sealed

Prepared ntpviz-permanent-20261128-v1 from current repository implementations,
qualified accounting and exact remaining transition commands. Fresh paired DNS
identity/validity and contact marker bind retained baseline expectations to new
admission. Archive/member/source hashes, seven named block syntax checks,
56 frozen focused tests (one existing root-only skip), owner archive verification
and exact contact publication/restoration passed. Sealed, unexecuted and awaiting
execution approval; no target contact or predecessor replay. Native scheduling,
DNS/contact/browser and 24-hour acceptance remain open under AB-W-013.

## 2026-11-28 — Concurrent accounting and remaining transitions qualified locally

Implemented complete descriptor-relative accounting with bounded whole-pass
rescans inside the existing command deadline and strict final checks. Qualified
real pipeline staging/publication, rejection, backward/forward restoration,
subsequent render/prune and failure evidence retention. Bound remaining timer,
DNS/contact and 24-hour closeout commands/predicates; retained timer captures and
owner tests pass. AB-W-021 is locally resolved; target acceptance remains open.
No target contact, successor seal or replay; accepted J2 limitations are unchanged.

## 2026-11-28 — V5 accounting and remaining transitions reassessed

Retained traceback and unchanged source identify path-based storage accounting
racing renderer generation rename. Local native-file reproductions confirmed
both the missing-PNG exception and silent zero accounting after root movement.
Documented one coherent correction/qualification scope and reviewed remaining
restoration/resume, DNS, contact, closeout and persistence boundaries in the
existing Phase 3A/3B proposal. No code correction, target access, retry or successor
seal occurred. AB-W-021 remains open for implementation and end-to-end qualification;
V5 is consumed/withdrawn and accepted J2 limitations are unchanged.

## 2026-11-27 — Permanent ntpviz V5 failed scheduled render; withdrawn

The genuine 19:00 collection passed, but 19:03 rendering failed when recurring
storage accounting attempted to stat a disappearing temporary PNG. Resource
admission and SSH collection passed; the controller terminated its renderer and
preserved the last-good report. Timers stopped; content-verified exports preceded
key revocation/authentication denial, exact publication restoration and owned
site/plugin/account/unit/tree cleanup. Protected hashes, original services,
containers, TCP listeners and dual-stack Munin checks passed. No DNS/contact
activation, 24-hour window, package change or reboot. V5 is consumed. AB-W-021
requires whole-procedure reassessment of concurrent accounting before any new
successor; accepted J2 outcomes and limitations remain unchanged.

## 2026-11-27 — Permanent ntpviz V5 reaches hourly commissioning

Aaron approved the V5 seal. Native admission, named file publication, build and
release access passed. The permanent restricted key denied arbitrary commands
and forwarding; initial collection/render succeeded in 18.530 seconds at about
238 MiB peak. Private dual-stack publication and existing Munin checks passed.
The new plugin preserves prior selection. Both timers started at 18:01:06 CST
with a verified fresh prime. The 18:03 render passed at 20.426 seconds/about
237 MiB; it used the prime and is not a paired cycle. First genuine pair is
19:00/19:03 CST.
Restoration rehearsal, DNS/contact activation and 24-hour acceptance remain
pending within the approved scope. No NTP change, package change or reboot.
Retained controller interpretation corrections cover public status metadata and
an omitted empty timer property, verified directly through native D-Bus. Neither
required a target repair or replay. V1–V4 remain consumed; J2 acceptance unchanged.

## 2026-11-27 — Permanent ntpviz V5 successor sealed and verified

Bound AB-W-019/020's exact named command blocks and shared predicates in the
coordinated successor. Current-source digests and qualified block hashes match;
exact contact candidate publication/restoration, frozen focused tests and renewed
DNS owner verification passed. All 66 final archive members read back exactly;
local import bytecode was removed before the final seal. V5 is unexecuted and
requires approval. V4 remains consumed/withdrawn. No target contact, notification
or deployment occurred. Native account creation/admission, DNS/browser/contact
activation and the genuine 24-hour window remain acceptance requirements.

## 2026-11-27 — V4 publication and supervision command gap qualified locally

Replaced prose-directed publication-loop assembly with a named executable runbook
block. The same block now preflights every row, exclusively creates its private
record parent, publishes with existing helpers and restores recorded rows in
reverse. Tests reproduce the missing-parent failure and exercise complete
node/master manifest rows, partial claims and drift refusal. The shared
supervision predicate passes retained native evidence under timeservice.service;
standalone gpsd.service is not required. Named markers also identify bootstrap
and DNS blocks, avoiding positional extraction. No target contact, retry or new
seal occurred; V4 remains consumed/withdrawn. AB-W-019/020 are locally resolved;
next is exact successor assembly and verification, with native admission and
permanent acceptance still required.

## 2026-11-27 — Permanent ntpviz V4 failed first publication and was withdrawn

Approved all-host read-only admission completed; a mistaken standalone GPSD unit
predicate was dispositioned against protected timeservice configuration and native
process cgroups. The execution controller then omitted the publication-record
parent directory. First publication rejected before a destination write. Verified
export preceded exact removal of node staging/account/empty directories; protected
hashes and existing service health passed. Master remained read-only. No build,
key, render, timer, DNS/contact change or acceptance window occurred. V4 is
consumed. AB-W-019 reopened and AB-W-020 records the unqualified execution-command
boundary; no narrow retry or successor is authorized. Earlier successful timer
qualification and J2 acceptance remain unchanged.

## 2026-11-27 — Permanent ntpviz V4 successor sealed

Assembled and verified the coordinated successor after AB-W-018/019 qualification.
It binds current repository implementation, shared result/cycle predicates,
explicit fresh-source activation/resume, exact observed contact baseline and a
new DNS transaction identity. All 66 archive members read back exactly; nested
DNS owner verification, source/baseline/contact binding and command syntax passed.
The first local nested check exposed a manifest separator error; corrected it
before sealing and preserved the qualification disposition. No target contact
or live action occurred. V3 remains consumed and withdrawn. V4 requires approval;
600-second freshness, 24 genuine hourly successes and retained limitations stay
unchanged. Native immediate-trigger cause and final permanent acceptance are not
claimed resolved.

## 2026-11-27 — Whole-procedure qualification progressed locally

Qualified initial timer activation, stale-source rejection, exact restoration and
fresh-prime resumption using local native systemd and existing helpers. Two later
calendar pairs passed; target immediate-trigger causation remains unproved.
Shared read-only predicates passed six retained V3 inputs. Reviewed DNS, contact,
ordinary-name and acceptance/recovery boundaries together. Shared cycle aggregation and activation-observation requirements now complete
AB-W-019 local qualification; successor assembly/integrity review remains.
No target contact, retry, notification, new seal or deployment occurred. V3 stays
consumed/withdrawn; J2 acceptance and all retained limitations are unchanged.

## 2026-11-27 — Repeated-failure design reassessment required

Aaron identified that repeated successor fixes did not meet AGENTS.md's required
design reassessment. Retained V3 results support the component/native work but
not the complete scheduler/recovery transition. The proposal now assesses the
baseline, publication, timer and improvised measurement failures together and
holds successor sealing for complete transition and remaining owner-predicate
qualification (AB-W-018/019). Corrected stale proposal/ledger wording to reflect
verified withdrawal. No target contact, new execution, policy waiver or evidence
deletion occurred. Successful results and accepted J2 limitations remain intact.

## 2026-11-27 — Permanent ntpviz V3 withdrawn after timer-resume failure

The genuine hourly pair and both directions of exact restoration passed. Starting
the render timer after rehearsal caused an immediate off-boundary invocation;
its forced reader rejected the stale spool before rendering. No retry or manual
refresh occurred. Verified exports preceded key withdrawal/authentication denial,
reverse publication restoration and owned account/unit/tree/staging removal.
Protected hashes, original listeners, container identities and existing-service/
dual-stack Munin checks passed. DNS/contact files were unchanged and 24-hour
acceptance never started. Two renders completed; the third invocation failed
collection. V3 is consumed. AB-W-018 requires timer-resume/freshness qualification
before another successor; successful build, rendering and restoration evidence
and all accepted J2 limitations remain preserved.

## 2026-11-27 — Permanent ntpviz V3 commissioning started

Approved V3 passed current admission, native build, corrected release permissions
and ARM version access, restricted credentials and initial rendering. Private
dual-stack dashboard checks and existing Munin/listener continuity passed. New
site/plugin selection and hourly timers are installed; first scheduled pair is
16:00/16:03 CST. DNS/contact publication, restoration rehearsal and the 24-hour
acceptance interval remain pending. Commissioning deadline is 18:49:45 CST.
Retained native HTML and explicit Munin-host responses resolved two controller
measurement assumptions without repeating a render, publication or restart.
The operation is in progress, not accepted; previous consumed failures and J2
acceptance remain unchanged. See readiness for the next checkpoint.

## 2026-11-27 — Permanent ntpviz V3 successor sealed

Sealed the coordinated successor with explicit readable root-owned release modes
and the corrected captured contact baseline. Existing executable helpers are
unchanged; V3's marker identifies the new operation. Exact candidate publication/
restoration, command syntax, current-source readback and unchanged DNS owner
archive verification passed. Four retained-release permission tests remain the
local qualification; native version acceptance and all live admission are still
required. V1/V2 are preserved and consumed. V3 is unexecuted and needs exact-hash
approval; no target contact or deployment occurred during preparation.

## 2026-11-27 — Release permissions corrected and locally qualified

Replaced inherited release modes with explicit root:root 0755 directories and
0644 regular files in the permanent runbook. The existing publication suite now
executes those exact commands in an optional disposable root namespace. Using
V2's retained 17-file build, four tests reproduced the original traversal denial
and verified unprivileged reads, denied writes, ownership/modes and preserved
bytes. ARM launcher/version validation remains a live acceptance requirement.
No target contact or deployment occurred; V2 remains consumed. Bind this correction
in the next successor before requesting execution (AB-W-016 locally resolved).

## 2026-11-27 — Permanent ntpviz V2 withdrawn after release-permission failure

All-host admission and the corrected contact baseline passed. One native build
completed with effective resource admission and verified export. The controller
copied its private release-directory mode and then changed ownership to root;
ntpviz could not traverse it for the required version check. No key or render
started. Approved recovery exported/read back records and removed owned files,
accounts, trees and staging from both hosts. Protected hashes, existing service/
container state and dual-stack Munin checks passed. V2 is consumed; no DNS write,
site/contact activation or recurring timer occurred. Qualify explicit release
permissions before a successor (AB-W-016); preserve native-build success.

## 2026-11-27 — Permanent ntpviz V2 baseline correction sealed

Bound the successor to the exact installed contact marker captured by V1 and
verified its worker identity against the accepted canonical specification.
Recorded archive provenance separately and clarified the reusable runbook.
Retained-byte qualification rejects the erroneous binding and proves publication
and exact restoration with the corrected baseline. Nine focused tests, command
syntax and the unchanged DNS owner archive check pass. Executable inputs remain
unchanged; V1 is preserved. V2 is sealed and unexecuted, awaiting exact-hash
approval. No target contact, send or deployment occurred in this preparation.

## 2026-11-27 — Permanent ntpviz V1 stopped before mutation

Approved V1 passed local integrity checks but stopped during read-only node/master
admission: its reconstructed contact-enable marker substituted the old archive
digest for the canonical worker-specification digest. The live marker matches the
accepted worker specification; contact config/helper/gate hashes match. Retained
exact observed bytes and command evidence diagnose a preparation error. V1 is
consumed with no DNS contact, target mutation, build, render, restart or send.
Correct provenance and qualify the baseline comparison before a successor;
remaining admission and permanent-service acceptance are open (AB-W-015).

## 2026-11-27 — Permanent ntpviz coordinated execution review sealed

Finished the native commissioning/recovery command contract, exact file and locked
contact bindings, and DNS owner's paired baseline/candidate transaction. Sealed
one unexecuted operation covering admission, permanent restricted credentials,
private publication, recovery rehearsal before new contact activation, DNS and
24 ordinary hourly scheduled cycles. The retired Kuma Webmin alias stays absent;
no expiry/renewal schedule was added. Local integrity, command syntax, owner
archive and publication tests passed. No target contact or mutation occurred in
preparation. Live approval/acceptance and reboot-persistence disposition remain
separate; existing J2 acceptance and limitations are unchanged.

## 2026-11-27 — Paired DNS baseline inspected

The approved read-only inspection completed on both DNS nodes at 13:18 CST.
Exact zones match; the retired Kuma Webmin alias and ntpviz are absent, with
32 NXDOMAIN responses across direct Unbound and dual-stack Pi-hole paths.
Native configuration, sampled service health and linked VIP ownership passed;
per-capture boot/configuration continuity held. Both captures are consumed.
Rebuilt the local DNS draft from observed bytes with only the ntpviz additions.
No target writes, restarts, notifications or permanent deployment occurred.
Coordinated deployment/recovery sealing remains the next preparation action.

## 2026-11-27 — Permanent publication qualified; DNS baseline correction

Qualified exact file backup/atomic publication/restoration and the existing Munin
gate's locked config/helper/enable-marker change, including failure restoration.
Full NTP offline and Munin scaffold checks passed; no target operation occurred.
Aaron clarified that Webmin on the Kuma Pi was retracted/purged. Removed the
mistaken repository alias addition and excluded it from future ntpviz inputs.
The November 23 DNS transaction is historical, not current authority. Prepared
a sealed, non-sending paired DNS baseline inspection; the coordinated deployment
remains unsealed until actual post-retraction state is reconciled. Existing J2
acceptance and all retained limitations are unchanged.

This is a dated record, not an execution queue. Statements such as “next”,
“pending” and “unexecuted” describe the state when each entry was written.
Later outcomes supersede earlier handoffs without erasing their failures or
limitations. Use [production readiness](docs/PRODUCTION-READINESS.md#decision-and-next-action)
for current deployment work and separate scheduled follow-ups; no history entry
grants execution authority.
New entries should record concise milestones and link detailed run evidence,
not duplicate the readiness ledger.

## Permanent dashboard policies approved; local implementation — November 27, 2026

Aaron approved all P1–P6 policies and repository-only implementation/local
qualification. Added a separate recurring job, permanent calendar units, bounded
retention/status and owning Munin/DNS/IPAM candidates. The key remains permanent
and restricted. Existing contact integrity pins require a coordinated config/helper
and enable-marker update; consumed installers are not reusable. Forty focused pipeline/lifecycle/monitoring tests, native unit syntax, full
NTP offline checks outside the sandbox, Munin scaffold and pre-commit passed.
The first full-suite sandbox attempt rejected /home ownership; guards were not
weakened. Exact coordinated publication/restoration and contact/DNS inputs
remain tracked in readiness before sealing execution. See the
[local qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-implementation-20261127-v1/outcome.md).
No target contact or deployment.

## Permanent dashboard key policy selected — November 27, 2026

Aaron selected a non-expiring restricted SSH key with no scheduled renewal or
expiry alerts. Updated P4, monitoring scope and readiness; source/command
restrictions, private-key protection and revocation remain. Other permanent
policies await decision. No key was created or changed, and consumed trial
credentials and archives remain untouched.

## Permanent ntpviz policy proposal prepared — November 27, 2026

Extended the existing [Phase 3A/3B proposal](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE3AB-PROPOSAL.md#permanent-dashboard-proposal--november-27)
with V4-based hourly scheduling, bounded copies/reports/records, independent
freshness/failure monitoring, restricted credential rotation and recovery,
owner-managed DNS/browser acceptance and a proposed 24-hour scheduled window.
Reconciled stale host/OBS-05 wording; readiness tracks policy decisions and
remaining implementation/native acceptance. Markdown, scoped local links/anchors,
budget arithmetic and changed-document secret checks passed. Retained measured
input sizes and all accepted limitations; no target contact, implementation,
seal or deployment.

## ntpviz V4 native trial completed and cleaned — November 27, 2026

[Approved V4 completed](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v4/outcome.md).
Build and actual resource admission passed. Benchmark and scheduled refresh took
16.393/16.606 seconds with 239.0/227.1 MiB peak memory. Restricted collection,
private dual-stack pages/graphs and exact last-good restoration passed. Verified
exports preceded credential/site withdrawal and owned cleanup; existing services
and protected J2 state passed. No reboot, package change or permanent scheduling.
Controller status/host-key selection discrepancies and unexplained SSH closes are
retained in the outcome. Permanent dashboard policy and DNS/browser acceptance
remain open; earlier consumed failures and accepted J2 limitations are unchanged.

## ntpviz resource-admission successor V4 sealed — November 27, 2026

Prepared [bounded successor V4](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v4/review.md)
with 13 current repository inputs and the accepted master controller correction.
Shared pre-workload admission and build-journal acceptance are explicit; caps,
three-hour/two-start scope, conditional publication/refresh and recovery remain.
Executable sources match retained local qualification; Python compilation,
runbook checks, archive integrity and source correspondence passed. No target
contact or execution; approval pending. Earlier consumed outcomes and J2 accepted
limitations are unchanged; corrected resource availability is not capacity proof.

## Master memory controller and native admission accepted — November 27, 2026

The [approved correction completed](/home/aaron/code/.local-evidence/homelab-server-configs/current/svmf-memory-boot-20261127-v1/outcome.md).
One reboot returned in about 25 seconds; memory cgroups and both native resource
admission probes passed. Kernel/root/firmware and application continuity passed,
with operator access confirmed. Existing warning patterns were retained and
compared, not repaired. Owned staging/probes were removed; protected original boot
backup remains. AB-W-010 is resolved; a new bounded ntpviz trial still needs
preparation and approval. No build/render or J2 changes occurred.

## Master boot correction execution review sealed — November 27, 2026

[One supervised correction/reboot/recovery review](/home/aaron/code/.local-evidence/homelab-server-configs/current/svmf-memory-boot-20261127-v1/review.md)
binds exact boot bytes, native commands and shared resource admission. Two local
file-contract tests passed, including restoration, drift and failure retention;
native user-unit checks passed at both task limits and were collected. Target FAT,
DynamicUser, kernel/service continuity and actual resource admission remain live
checks. No target contact or mutation; execution approval is pending. AB-W-010
remains open and earlier consumed trials/accepted J2 limitations are unchanged.

## Master boot correction prepared — November 27, 2026

Prepared the [fleet-owned procedure](../../homelab-server-configs/foundation/docs/MEMORY-CONTROLLER.md)
and [exact retained-input candidate](/home/aaron/code/.local-evidence/homelab-server-configs/current/svmf-memory-boot-preparation-20261127-v1/review.md).
The candidate appends only the memory-enable override and preserves all prior
bytes/line ending. Aaron confirmed master console and boot-file recovery access.
The procedure covers backups, atomic replacement, reboot, resource admission,
co-resident services and rollback. Exact execution commands and native-unit
qualification remain pending; the preparation digest is not executable authority.
No target contact, boot change or reboot occurred. AB-W-010 remains open.

## Shared pre-workload resource admission — November 27, 2026

Build and render now invoke the same effective cgroup check before source work
or collection. It records expected/observed memory, CPU, task and accounting
inputs before rejecting missing or mismatched controls. Build journals and render
attempt results retain failures. Local tests reproduce the inspected master
controller list and verify rejection before compilation, SSH or rendering.
This is implementation qualification only; no target contact, boot correction,
reboot or new execution seal. AB-W-010 still requires native qualification.

## Master memory-controller cause established — November 27, 2026

The [approved read-only inspection completed](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-memory-readiness-20261127-v1/outcome.md)
and is consumed. Effective boot parameters and kernel journal establish explicit
memory-cgroup disablement despite compiled MEMCG support. No boot-file override
was present; the exact injected-default origin was not inspected. No mutation,
reboot or workload occurred. AB-W-010 now requires fleet-owned correction/recovery
and effective workload admission. Existing services remained active; resource
enforcement and ntpviz capacity remain unqualified.

## ntpviz memory-controller inspection sealed — November 27, 2026

Prepared a [master-only read-only review](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-memory-readiness-20261127-v1/review.md)
under AB-W-010 using the existing bounded inspector. Five runner contract tests,
payload compilation and manifest verification passed. The missing controller's
cause requires current kernel/boot/hierarchy inputs; no boot-option fix is assumed.
The review defines effective resource admission before build/render, without
claiming enforcement or capacity. No target contact occurred. V3 remains consumed
and cleaned up; accepted J2 outcomes and limits are unchanged.

## ntpviz v3 stopped at memory accounting; cleanup passed — November 27, 2026

[V3 is consumed and cleaned up](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v3/outcome.md).
The corrected build launcher and native release checks passed. Restricted
source-bound collection and node spool passed; one render generated reports,
then failed before publication because the master exposes no cgroup memory
controller/peak interface. Configured MemoryMax did not establish enforcement.
No timer or Apache deployment occurred. Verified export, key-withdrawal denial,
owned-object cleanup and existing-service checks passed. AB-W-010 tracks native
resource admission; earlier failures and J2 acceptance remain preserved.

## ntpviz build-controller successor v3 sealed — November 27, 2026

Prepared [successor v3](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v3/review.md)
with the qualified repository launcher, retained native completion checks and
file-backed timeout diagnostics. Twelve frozen source inputs match current
qualified/unchanged implementations; provenance and archive integrity verify.
Existing 17-test/native controller qualification remains applicable. No target
contact occurred. V3 is unexecuted and awaits approval; V2 and earlier consumed
outcomes remain unchanged. Native authentication, rendering and publication
acceptance remain pending.

## ntpviz native build control corrected locally — November 27, 2026

[Controller qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-build-control-20261127-v1/outcome.md)
replaces the ad hoc blocking launch with a small repository-owned submission
helper. File-backed command output survives timeout/failure; the native build
retains its result until explicit cleanup. Submission and completion are separate,
and dependent mutation waits for accepted build evidence. Seventeen focused
tests and local user-systemd success/failure/timeout/cleanup checks pass. Target
capacity is not inferred; consumed v2 and its successful native spool/build
results are preserved. No target contact, new seal or retry occurred.

## ntpviz v2 controller timeout; native spool/build passed — November 27, 2026

[Successor v2 stopped and was cleaned up](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v2/outcome.md)
after its controller's 60-second wait expired around a native build with an
approved 45-minute bound. The native build completed and its exported manifest
verified; the combined node spool and reader isolation also passed. No key,
render, timer start or Apache deployment occurred. Verified export, owned-object
cleanup and existing-service checks passed. The operation remains consumed;
AB-W-009 tracks controller invocation/partial-output correction. Existing
acceptances and earlier failures are preserved.

## ntpviz combined-input successor sealed — November 27, 2026

Prepared [successor v2](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v2/review.md)
with the combined ownership/alias contract and unchanged bounded trial scope.
Frozen inputs match qualified source; retained qualification logs, provenance
and archive integrity verify. Fifteen focused tests and the native combined
access fixture remain applicable. Both consumed trials are preserved. No target
contact occurred; execution approval and native confinement/collection/capacity
acceptance remain pending. Existing J2 and OBS-05 acceptance are unchanged.

## ntpviz combined input contract qualified — November 27, 2026

Reassessed both collector-design failures together. The [qualified contract](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-input-contract-20261127-v1/outcome.md)
preserves mixed-owner access and admits verified active aliases without exporting
them. Directory/file identity checks, append prefixes, alias rotation and safe
failure on truncation/replacement are covered by 15 focused tests and the existing
native mixed-owner/alias fixture. Source permissions and both consumed archives
are unchanged. No target contact or new seal; native admission/capacity remain
unproved. Snapshot consistency limits are explicit in the runbook.

## ntpviz successor rejected active aliases — November 27, 2026

The [approved successor failed read-only admission](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v1/outcome.md)
before any target mutation. Four selected statistics files have verified
same-directory undated hardlink aliases; the new single-link guard incorrectly
rejects them. No master contact, installation, rendering or cleanup mutation
occurred. This second collector-design failure requires a combined input-contract
review before another seal. Existing local access evidence and consumed archives
are preserved; J2 and OBS-05 acceptance are unchanged.

## ntpviz successor trial sealed — November 27, 2026

Prepared the [new bounded execution review](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v1/review.md)
with the qualified mixed-ownership spool correction and unchanged trial limits.
Source/archive integrity, ten focused tests and unit syntax pass; prior full
qualification is retained. The local root spool and unprivileged SSH reader are
explicit. Fresh target admission, benchmark, conditional publication/refresh and
cleanup remain subject to this new approval. No target contact occurred; the
previous failed trial remains consumed. OBS-05 acceptance is unchanged.

## OBS-05 accepted — November 27, 2026

Aaron [accepted the genuine four-week recurrence evidence](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/acceptance.md).
OBS-05 is closed; the earlier pending assessment remains historical. Ordinary
recurrence review continues under Aaron’s ownership. No new execution, forced
fetch or guarantee of future success follows. Phase 3B and retained J2 limitations
are unchanged.

## OBS-05 genuine recurrence observed — November 27, 2026

The approved one-use read-only inspection completed within its window. Timer,
service and journal evidence correlate successful four-week maintenance at
November 26 17:54:07 CST; no leapfile replacement was needed. Accepted leapfile
bytes, protected configuration and boot continuity match. The next timer trigger
is observed for December 24 at 17:59:59 CST. The [technical assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/outcome.md)
recommends acceptance; Aaron’s decision remains pending. No forced job, repair or
retry occurred. Existing J2 acceptance and Phase 3B work remain unchanged.

## ntpviz spool access reconciled — November 27, 2026

The repository candidate now copies mixed root/ntp-owned statistics through a
local root-owned spool job with supplementary ntp membership, no capabilities
and read-only source mounts. The SSH reader stays unprivileged; source permissions
remain unchanged. Dated hardlinks are rejected. Local native access tests reproduce
the original denial and verify collection, denied writes and last-good preservation.
See the [qualification outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-spool-access-20261127-v1/outcome.md).
This does not qualify target systemd confinement or rendering capacity. The failed
trial remains consumed; a successor must bind the changed identity and ownership.

## ntpviz native trial stopped and cleaned — November 27, 2026

Native master dependency installation/build passed. Node spooling failed on a
root-owned 0640 protostats file before transfer/render/publication. The
[consumed outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261126-v1/outcome.md)
retains failure evidence, verified export, key denial and complete owned-object
cleanup. Eight approved dependencies remain; existing time/Munin/Apache health
and protected continuity passed. Source permissions were unchanged. Resolve the
read-access contract before a successor; J2 acceptance and OBS-05 are unchanged.

## Bounded ntpviz trial prepared — November 26, 2026

Qualified private node spooling without source ACL changes, restricted SSH
command/forwarding/expiry/removal, native Apache TLS/access and publication
restoration, and Debian 12 unit syntax. The [trial review](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261126-v1/review.md)
binds one benchmark and one scheduled refresh with conditional private exposure,
resource limits and cleanup. This is a manual/native runbook, not a new deployment
framework. Target capacity and permanent dashboard acceptance remain unproved;
no live access occurred. Existing J2 acceptance and OBS-05 remain unchanged.

## ntpviz pipeline preparation — November 26, 2026

Added bounded snapshot, validated receive, staged rendering and atomic publication
helpers, with an isolated pinned-source plotting build. Local Debian 12/Python
3.11 build and synthetic 1/7/30-day rendering passed after correcting the minimal
image dependency and upstream output handling. Apache candidate configuration
lives in its owning monitoring repository. Deployment/recovery qualification
and the executable review remain pending; no target contact occurred.

## ntpviz readiness captured — November 26, 2026

Executed both approved read-only captures once; identity, continuity and complete
record checks passed. Master Debian 12/Python 3.11 differs from J2 Debian 13/3.13;
plotting dependencies were absent from inspected master paths. Apache/Munin/cron
were active; resource snapshots and source-specific routes are recorded without
a capacity claim. Node permissions require a deliberate read-only collector
design; ntp-group membership alone would grant directory write access.
AB-W-004 is resolved. Next is reusable collection/publication and a bounded
actual-host benchmark/recovery review. No target mutation or rendering occurred.
See the [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-readiness-20261126-v1/outcome.md); both captures are consumed.

## Fleet inputs reconciled; ntpviz inspection prepared — November 26, 2026

Recovered the accepted J2 supervisor JSON from retained content and verified its
OBS-09 hash. Located the deployed supervisor in Git and proved the repository
change is an equivalent validator extraction. NTP/unit/daemon comparisons match;
AB-W-003 is resolved without runtime changes or historical installation inputs.
Prepared a bounded node/master readiness review for selected J1-SVMF and
ntpviz.local.theama.co, reusing existing bounded SSH capture primitives. Native
readiness, rendering capacity and deployment remain unproved; execution requires
its own approval. Five focused tests, the full offline suite, targeted Markdown,
working-tree secret scan and sealed-payload integrity/compilation checks passed.
The initial offline suite hit sandbox filesystem metadata; the unchanged suite
passed outside it. OBS-05 and all accepted limitations remain unchanged.

## Readiness workstreams reconciled — November 26, 2026

Audited readiness and history against retained J2 acceptance and subsequent
operator decisions. Readiness now leads with Phase 3A/3B preparation and keeps
OBS-05 as a separate approved, unexecuted timed follow-up. Corrected stale
host-selection and acceptance wording and restored AB-W-006 to the ledger table.
Prior history entries remain dated records, not current pending decisions.
Dashboard deployment/capacity and complete fleet-input equivalence remain
unproved. No target contact or change to accepted limitations.

## Phase 3A decisions and dashboard qualification scope — November 26, 2026

Aaron accepted current J2 tuning and retained optional OPT-001–007 work in
FUTURE-OPTIMIZATIONS.md. J1-SVMF qualification and ntpviz.local.theama.co are
approved design choices. Repository reconciliation records accepted-hash
comparisons, explicit host inputs, acquisition-policy provenance and the separate
fresh-activation/watchdog timing contracts. Complete supervisor equivalence and
actual dashboard capacity remain unproved. The bounded readiness scope is
prepared, not executable or deployed. No target contact or runtime edits;
OBS-05, OBS-02/D1–D5 and accepted J2 limitations remain unchanged.

## Phase 3A/3B proposal prepared — November 26, 2026

Reviewed the governing optimization and required private plotting phases after
J2 acceptance. Proposed retaining accepted tuning, reconciling reusable
clockmaker inputs, and qualifying J1-SVMF/private ntpviz naming as candidates.
Resource bounds and refresh cadence await actual-host measurements. The
[proposal](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE3AB-PROPOSAL.md) defines scope, ownership, recovery and
AB-AC-01–06; readiness owns AB-W-001–005. Decisions and live qualification remain
pending. No target contact or deployment occurred; OBS-05 and all retained
acceptance limitations are unchanged.

## J2 Phase 3 accepted — November 26, 2026

Aaron explicitly approved D6/D7 and final J2 Phase 3 acceptance with all retained
limitations. OBS-09 is accepted with bounded exceptions for unattributed SSH
resets and master UDP sockets; this does not establish their causes or an
unconditional errors/network pass. OBS-02/D1–D5 remain unchanged. OBS-05 remains
open under its approved deferral and separate read-only execution window.
No target contact or mutation occurred. See the [acceptance record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md).

## OBS-09 exceptions proposed — November 26, 2026

Retained-evidence review deduplicated three SSH resets and correlated surrounding
successful captures. Master listener changes were limited to two high IPv4 UDP
sockets per rich snapshot, without process attribution; node and master TCP
listeners were unchanged. Proposed D6/D7 preserve those unknowns and all earlier
limitations while recommending acceptance of the completed observation. Aaron's
explicit decision is pending. No live contact or replay occurred. See the
[acceptance disposition](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance-disposition.md).

## OBS-09 finished and retired — November 26, 2026

All 577 scheduled slots completed across four streams; native timing, fixed-source
client responses and protected continuity passed. Workstation finish checks and
Aaron's authenticated dual-stack Webmin confirmation met the boundary. Verified
export preceded dedicated-key, gateway, unit and operation-root cleanup. Three
distinct SSH connection-reset entries remain for disposition, with no observed
collection or NTP-response failure. Final acceptance remains Aaron's; OBS-02/D1–D5
and other limitations are unchanged. The separate OBS-05 capture is approved and
awaits its permitted time. See the [finish assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/finish-outcome.md).

## OBS-05 recurrence capture qualified — November 24, 2026

Prepared a [separate read-only review](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/review.md)
for the expected November 26 leap-maintenance recurrence. It admits the current
boot, retains bounded command/file evidence and partial failures, and prevents
replay. Initial activation and successful service exit alone do not establish
recurrence provenance. Execution approval and genuine-result acceptance remain
pending; OBS-09 and OBS-02/D1–D5 are unchanged. No target contact occurred.

## OBS-09 closeout prepared — November 24, 2026

Prepared [finish and retirement steps](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/closeout.md),
an evidence-based acceptance template and the separate OBS-05 read-only command
plan. Local syntax, schedule and integrity checks preserve the deployed seal.
No target contact, finish capture, cleanup or final acceptance occurred.

## Master-hosted OBS-09 started — November 24, 2026

Executed the approved deployment once. Native restricted authentication, fixed
probe sources, eleven entry gates and workstation boundaries passed. The 48-hour
window started at **3:50:28.978 p.m. CST** on J1-SVMF; all four first-slot streams
completed. Final scheduled sample is November 26 at the same time, with the
workstation finish boundary due by **4:20:28.978 p.m. CST**. The [execution outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/outcome.md)
records active paths, cleanup ownership, the local prelaunch directory correction
and resource-measurement limits. Final acceptance and cleanup remain pending;
OBS-05 recurrence remains open. OBS-02/D1–D5 and accepted limitations are unchanged.

## Master-hosted OBS-09 deployment prepared — November 24, 2026

Qualified a source-restricted, named-sample SSH gateway and dedicated on-master
key lifecycle, fixed-source probes, finite native systemd execution and owned-key
retirement. Local tests cover real loopback NTP source binding, one-use receipts,
concurrent-key preservation, expiry/boot continuity and workstation boundary
binding; unchanged entry predicates pass against retained captures. Full offline
checks and native unit parsing passed. The [sealed review](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1/review.md)
is unexecuted and needs approval. Native authentication/runtime and final
acceptance remain live gates. No target contact or sampling; OBS-02/D1–D5 and
other accepted limitations remain unchanged.

## Master-hosted observation readiness captured — November 24, 2026

Executed approved v2 once; both targets completed scoped reads. Fixed master
IPv4/ULA binds and routes passed. Native tools/systemd and Munin cache metadata
are present; use `/usr/sbin/runuser`. No outbound key was found in inspected
master SSH directories, so the deployment must provision a restricted dedicated
identity. Node host-key fingerprint matches pinned trust. [Outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-controller-readiness-20261124-v2-run/outcome.md)
retains evidence limits. No onward login, configuration change or sampling;
OBS-05 remains open and OBS-02/D1–D5 unchanged.

## Readiness helper-import failure corrected — November 24, 2026

Approved controller-readiness v1 reached J1-SVMF but exited before collector
output because the helper loader omitted `__file__`. The node stage never ran.
Preserved the consumed receipt and partial evidence. Corrected module filenames
and added an actual generated-payload regression using the real helper/collector.
Focused tests and full offline pre-commit passed; six optional cases skipped.
[Successor v2](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-controller-readiness-20261124-v2/review.md)
was sealed with unchanged scope; its later execution is recorded in the
November 24 readiness-captured entry above. No deployment or sampling occurred.

## J1-SVMF observation readiness inspection sealed — November 24, 2026

Prepared the [read-only access/source inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-controller-readiness-20261124-v1/review.md)
using the existing bounded observation runner. It inventories public key and
permission metadata, native controller prerequisites, routes and fixed-source
bind availability without onward login, packets from the bind checks, or target
writes. Local qualification covers one-use scope, current-boot admission,
mid-capture change, key-output privacy and loopback binding. Full offline checks
passed outside the sandbox. Sealed and unexecuted; actual authentication and
master-hosted deployment remain pending. No new OBS-09 interval or OBS-05
recurrence is claimed. Accepted limitations remain unchanged.

## OBS-09 interruption reconciled; controller moved in plan — November 24, 2026

Retained terminal evidence shows the November 9 observation stopped at
12:38:48 p.m. CST after six slots because the client IPv6 source changed.
Both client responses remained synchronized; node/master identity and protected
hashes were unchanged. Aaron reported a workstation reboot and selected
J1-SVMF for the successor. Updated the existing contract/procedure/readiness;
no new capture, deployment or sampling occurred. OBS-05 recurrence verification
is approved in intent and pending bounded execution; its last recorded trigger
is November 26, with review due November 27. OBS-02/D1–D5 remain unchanged.

## OBS-09 entry accepted; observation started — November 9, 2026

Executed the approved renewal once after current operator confirmations.
All eleven entry gates passed; all 275 selected RRDs were fresh and finite,
configured limits were OK, and native/client timing passed. Started the 48-hour
window at 12:08:43 p.m. CST; first four-stream sample and boundaries completed.
The final sample was scheduled for November 11 at 12:08:43 p.m. CST.
**Subsequent outcome:** the observer stopped November 9 at 12:38:48 p.m. CST
after six recorded slots on client-source change; the interval did not complete.
See [the November 24 reconciliation](#obs-09-interruption-reconciled-controller-moved-in-plan--november-24-2026).
Final acceptance remains pending. [Run record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1-run/outcome.md)
preserves that run’s baseline and OBS-05 trigger/follow-up deadlines. Accepted
OBS-02/D1–D5 and other limitations remain unchanged; no production mutation.

## OBS-09 start deadline renewed without execution — November 9, 2026

V2 approval arrived after its November 6 start deadline. Verified its intact
seal and unexecuted state; no receipt, target contact or sampling. Prepared a
[deadline-only renewal](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1/review.md)
through November 11 at 23:59 CST. Repository executable sources and qualified
selection match v2; existing qualification reused. Fresh approval and entry
checks remain required. Original artifacts and accepted limitations unchanged.

## OBS-09 successor v2 prepared — November 4, 2026

Prepared the [new executable review](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261104-v2/review.md)
from current repository sources and the qualified 55-graph/275-RRD selection.
Both timing booleans included; seven retired historical RRDs preserved. Retained
capture qualification exercises entry/continuity schemas; native/parser tests
pass. Sealed and unexecuted, awaiting exact-hash approval. No target contact,
new baseline or sampling. Prior receipts and accepted limitations unchanged.

## OBS-09 master selection inspection completed — November 4, 2026

The [approved inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-selection-20261104-v1-run/outcome.md) recovered ten nested
configurations and confirmed two retired zram child graphs plus overview fields,
accounting for all seven stale historical RRDs. Both timing booleans are fresh
and OK. Qualified a 55-graph/275-RRD active selection; historical files preserved.
Protected hashes/identity unchanged; no production changes or sampling. Next:
prepare a new observation review with this selection. Accepted limitations stand.

## OBS-09 master selections combined into one inspection — November 4, 2026

Added the two omitted timing booleans to the proposed RRD selection and retained
seven stale zram files for comparison. Prepared one
[master-only read-only review](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-selection-20261104-v1/review.md)
for corrected native cache selections and fresh RRD evidence. The shared observer
rejects entry/observe phases for this scope; 35 focused tests passed. No target
contact, observation successor, sampling start or changed acceptance limitation.

## OBS-09 retained-entry audit and schema correction — November 4, 2026

Corrected the RRD envelope and native multigraph paths. Qualified entry, boundary,
start-grant and continuity predicates against complete retained captures and
Munin's installed parser: 33 focused tests passed. The
[assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-entry-assessment-20261104/assessment.md)
records all eleven entry decisions and exposes remaining stale/omitted master
field selections. No successor sealed, target contacted or sampling started.
Original attempts and accepted OBS-02/D1–D5 limitations remain unchanged.

## OBS-09 November 4 entry stopped on RRD schema handling

Executed the approved successor once. Complete remote/client captures and all
Windows/DNS/HTTPS boundaries passed, including the corrected Munin hostname.
Entry validation then treated the master RRD envelope as the host map and raised
an exception; hosts are under `rrd.data`. The [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261104-v1-run/outcome.md)
retains all evidence. No entry acceptance, sampling, retry or target mutation.
Qualify master schema handling and downstream predicates against retained
captures before a successor. Accepted limitations remain unchanged.

## OBS-09 successor sealed — November 4, 2026

Sealed the [November 4 executable review](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261104-v1/review.md)
with the qualified record namespace fix and unchanged runtime scope. Source-byte,
scope and integrity checks bind the local qualification. V3 remains consumed;
no target contact or sampling occurred. Fresh execution approval and current
entry acceptance remain required. OBS-02/D1–D5 remain unchanged.

## OBS-09 record namespace corrected — November 4, 2026

Separated imported passive command records under `passive_commands.*`, preserving
the dedicated capacity payload, incremental failure evidence and duplicate
rejection. Local emitter/parser regressions and replay of retained v3 output
passed: all 34 node records preserved; unchanged master output parsed. No target
contact, retry, HTTPS check or sampling occurred. V3 remains consumed; prepare
and approve a new successor before execution. OBS-02/D1–D5 remain unchanged.

## OBS-09 v3 duplicate record stopped entry — October 30, 2026

Executed v3 once. Protected hashing completed, but the rich node collector
emitted `capacity` twice and the parser rejected it. No boundary probes or
sampling start occurred. Raw outputs and the [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261030-v3-run/outcome.md)
are retained; no retry or target changes. Reassess collector composition and
qualify the emitted-record/parser contract before a successor. Accepted
OBS-02/D1–D5 and bounded limitations remain unchanged.

## OBS-09 v3 collector and endpoint correction — October 30, 2026

Replaced the protected-file buffer with bounded streaming SHA-256, retaining
regular-file, symlink and change-during-read checks and adding path-specific
errors. Corrected all Munin HTTPS requests to Aaron's `munin.local.theama.co`,
matching repository Apache ServerName. TLS verification remains enabled.
Prepared the [v3 successor](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261030-v3/review.md)
for fresh approval; v2 and its partial evidence remain unchanged. No target
contact or sampling under v3; OBS-02/D1–D5 remain unchanged.

## OBS-09 v2 entry stopped before sampling — October 30, 2026

Executed the approved bounded entry once. Retained partial node evidence shows
native timing passes but protected hashing exceeds its fixed read bound. Munin
HTTPS rejects the certificate hostname. Both client probes and DNS boundaries
passed; these snapshots do not establish entry acceptance. Full partial streams,
exit status and [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261030-v2-run/outcome.md)
are preserved. No retry, target mutation or sampling start. The next checkpoint
is collector correction and certificate/endpoint resolution before a successor;
OBS-02/D1–D5 remain unchanged.

## Executable OBS-09 successor prepared — October 30, 2026

Qualified the bounded node/master/client collector and sealed the
[successor review](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261030-v2/review.md).
One scope covers entry capture, reviewed start and 48-hour sampling; no target
installation or historical executable dependency. Aaron accepted the explicit
power-reserve and external-filtering limitations. Local subprocess/guard tests,
native decoder syntax, Windows parser/address checks and repository validation
passed. The initial sandbox ownership-test failure remains recorded; native
validation passed without weakening its guard. Execution approval remains pending.
No node/master contact or sampling; OBS-02/D1–D5 and original evidence unchanged.

## OBS-09 bounded preparation scope approved — October 30, 2026

Aaron approved the integrity-sealed observation proposal. The appended
[approval record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-review-20261030-v1/approval.json)
binds the unchanged manifest. Its `execution_ready: false` boundary remains:
finish collector qualification, concrete inputs and entry dispositions before
sealing an executable successor for separate approval. No target contact or
sampling occurred; OBS-02/D1–D5 remain unchanged.

## Bounded OBS-09 observation review prepared — October 30, 2026

Prepared the [node/master/client review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OBS09-OBSERVATION-REVIEW.md) with
missing entry checks, 577 scheduled slots, approved completeness/tolerance rules,
bounded effects and interruption handling. Aaron confirmed dual-stack workstation
access, trusted-LAN Webmin, master-persistence ownership and PoE+ capability on
USW-Pro-48-POE with reported 600 W total availability. Per-port reserve remains
unmeasured. Existing component checks passed (55 tests); combined scheduler,
full selectors and concrete trust/client bindings remain to qualify. The sealed
preparation snapshot is not executable. No target contact or sampling; OBS-02
D1–D5 and all accepted limitations remain unchanged.

## Remaining OBS-09 contract criteria approved — October 30, 2026

Aaron explicitly approved the remaining completeness, tolerance, reset/response
and handoff criteria in the [final contract](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/FINAL-OBSERVATION-CONTRACT.md).
The 48-hour window, five-minute sampling and bounded OBS-05 deferral remain agreed.
Next: prepare the bounded node/master/client observation review with missing
read-only entry checks. Unresolved prerequisites and separate execution approval
remain required; no observation started. OBS-02/D1–D5 remain unchanged.

## Final observation contract and recurrence disposition — October 30, 2026

Reconciled retained prerequisites after the accepted J2 watchdog exception.
Aaron selected a new 48-hour OBS-09 window, five-minute node/client samples and
existing Munin records. He approved deferring the OBS-05 Phase 3 gate, with Aaron
owning genuine recurrence review within 24 hours of its verified next trigger.
OBS-05 remains open; no current trigger date is inferred from an older boot.
The [final contract](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/FINAL-OBSERVATION-CONTRACT.md) proposes detailed
completeness/tolerance/reset criteria. Hardware/power, Wi-Fi, client/access and
master-persistence dispositions remain explicit. No live contact or observation
started; accepted OBS-02/D1–D5 and original recovery evidence are unchanged.

## J2 recovery accepted with timing exception — October 30, 2026

Aaron [approved the sealed acceptance exception](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-timing-disposition-20261030-v1/acceptance.md).
The J2 Phase 3 watchdog recovery prerequisite is satisfied; independent reset
timing and hardware attribution remain unproved. Original verdicts and fleet
requirements remain unchanged. No repeat panic solely for timing is required.
Next: remaining Phase 3/OBS-09 contract decisions, including OBS-05 disposition.
No live action, final production acceptance or second-host rollout is authorized.

## Reset-timing disposition proposed — October 30, 2026

Prepared the [acceptance-exception review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-timing-disposition-20261030-v1/review.md) from verified retained evidence.
Recommend qualified acceptance of the J2 pilot recovery prerequisite while keeping
independent reset timing and hardware attribution unproved; no repeat panic solely
for the missed timing measurement. Decision pending Aaron's approval. Original
verdicts, fleet requirements, OBS-02/D1–D5 and final production gates are unchanged.
No target contact, execution or configuration change.

## Controlled panic recovered; independent reset timing unmeasured — October 29, 2026

The [approved attempt](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261029-v1/outcome.md) completed at 18:55:04 CDT:
boot/network 50.643 seconds; usable native/dual-stack NTP 119.119 seconds;
convergence 882.997 seconds; stability 1801.631 seconds, all 31 samples passing.
Final protected/native/watchdog/network and client-denial checks passed. One panic,
one new boot, no manual intervention, retry or persistent configuration change.
Aaron confirmed panic text; the approximately five-second reset interval was an
untimed visual estimate. Exact reset-timing attribution and overall watchdog
acceptance remain open. Next: review that limitation, without automatically
repeating the panic. OBS-02/D1–D5 and separate final-observation gates remain.

## KVM successor sealed — October 29, 2026

Prepared the [single-attempt review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261029-v1/review.md)
with the accepted bounded readiness snapshot and operator-confirmed ordinary KVM
visibility. A checked snapshot adapter advances boot identity without claiming
sustained stability or reset attribution; shared live preflight remains mandatory.
All 99 focused tests passed. Manual panic/reset notes, separate recovery/timing
gates and attended recovery remain explicit. Sealed and unexecuted; next is
exact-hash execution approval. No target contact or retry. Earlier outcomes and
OBS-02/D1–D5 remain unchanged.

## Watchdog successor readiness snapshot accepted — October 28, 2026

The [approved read-only inspection](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-successor-readiness-20261028-v1/outcome.md) completed at 15:38:26 CDT.
Expected boot and service identities were stable; PPS offset/jitter were
-0.01155/0.0043 ms, both client families passed, and inspected configuration/native
hashes matched. Existing tty1/printk/panic/debugger settings were captured without
changes. They do not establish panic visibility. No fault, restart, send or retry.
Next: resolve independent panic/timing evidence, then bind the current snapshot
into a successor review. Historical recovery gaps, OBS-02/D1–D5 and OBS-09 remain.

## Watchdog successor evidence gaps made explicit — October 28, 2026

Prepared a [successor decision review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-successor-review-20261028-v1/review.md)
and separate ten-minute [read-only readiness review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-successor-readiness-20261028-v1/review.md).
The successor is not execution-ready: current post-panic state and an adequate
independent panic/timing observation method remain unresolved. Aaron cannot record
with a seconds clock; recording is not required, and manual elapsed notes remain
an option. The previous black screen is not a witnessed panic. The readiness scope
reads existing console state without changing it; it cannot guarantee panic output.
No target contact or new fault. Original outcomes, OBS-02/D1–D5 and final OBS-09
boundaries remain unchanged. Next: approve/assess the snapshot and resolve the
observation method before sealing a single executable successor.

## Separate recovery gates locally qualified — October 28, 2026

The watchdog observer now separates boot/network return, synchronized native and
dual-stack NTP availability, precision convergence and sustained stability.
Availability uses the five-minute budget; convergence uses 30 minutes from the
original trigger submission, followed by 30 uninterrupted minutes of stability.
Both client probes run despite precision/native collection failures. Fixed
windows, retained stage results and the 70-minute cap have local regression
coverage. Strict pretrigger checks, one-use grants and `timeservice.service`
ownership remain intact. No target contact, panic, notification or new seal.
Validation: 58 panic/observer tests, 23 readiness tests and 15 Phase 3 tests pass.

Next: prepare a review bound to current target facts and an explicit independent
reset-attribution evidence method. The consumed attempt and its old verdicts
remain unchanged; local qualification does not fill its missing observations.
OBS-02/D1–D5 and final OBS-09 boundaries remain unchanged.

## Recovery availability and precision separated — October 28, 2026

Aaron accepted boot/network return within 60 seconds and selected up to
30 minutes for convergence, followed by 30 minutes of stability. Five minutes
now explicitly governs synchronized NTP availability, not steady-state precision.
The governing plan/procedure and watchdog contract define independent client
probing and stage verdicts. `timeservice.service` remains unchanged; the runner
still implements the former combined gate and needs alignment/qualification.
The [v2 addendum](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261028-v2/acceptance-contract-addendum.md)
accepts its 41.5-second boot/network return only. Early NTP availability is unproved,
30-minute convergence/stability unobserved, and attribution inconclusive. Original
sealed failures remain intact. No target contact, retry or new execution approval;
OBS-02/D1–D5 and final OBS-09 boundaries are unchanged.

## Watchdog attempt rebooted; recovery acceptance failed — October 28, 2026

The approved [v2 attempt](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261028-v2/outcome.md)
passed full preflight and submitted one panic grant at 13:39:52 CDT. A new boot
was reachable about 41.5 seconds later. All 52 post-trigger health samples failed;
at the final five-minute sample, PPS offset/jitter were -6.177337/36.048430 ms.
No three-sample acceptance or stability phase completed. The controller stopped;
no retry. Aaron reported no manual intervention, but no panic text and only
minute-level console times, leaving reset attribution inconclusive. Transport
CRITICAL delivery was operator-confirmed. Next assess retained startup convergence
and arrange any further observation within a new approved scope. Aaron confirmed a running hold with KVM available and an attended check
within 60 minutes. OBS-02/D1–D5 and prior timing limitations remain unchanged.

## Corrected watchdog successor sealed — October 28, 2026

Prepared the [v2 review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261028-v2/review.md)
with [seal](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261028-v2/sealing.json)
`af4ec32b74098fa8d5d185697d2e9360e1e6493d2d17a1367cf614df2c81670a`.
It includes corrected executable hashing and failure evidence, binds the local
reassessment, and preserves `timeservice.service`, native preflight and attended
single-panic recovery. Qualification covers 79 focused tests; the 41 panic tests
were rerun after review wording changed. Archive/source integrity and frozen
Python compilation passed. No target contact or execution receipt. Next exact-hash
approval, then fresh operator conditions at execution. Latest start October 29
at 11:56:58 CDT; expiry 13:26:58 CDT. Prior attempts remain consumed, the earlier
five-minute miss remains recorded, and OBS-02/D1–D5 are unchanged.

## Watchdog file validation corrected and preflight reassessed — October 28, 2026

Native executable hashing now uses a bounded streaming reader instead of the
small-file capture helper. Specific file errors, preceding successful records
and failed timing measurements are retained. `timeservice.service` and its
supervisor/child model are unchanged. The original live file-rejection reason
was discarded and remains unproved; local tests reproduce the size-limit defect.
Seventy-nine focused tests pass. The
[reassessment](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-preflight-reassessment-20261028-v1/assessment.md)
separates completed native checks from the unexecuted preflight tail and recovery
gates. Next prepare one successor review; no target contact, new seal or retry.
OBS-02/D1–D5 and the prior five-minute miss remain unchanged.

## Watchdog attempt held before arming — October 28, 2026

The approved successor stopped in its first full observation at the native
`/usr/local/sbin/ntpd` file check. No panic, sync or restart was reached;
partial evidence and terminal status are retained in the
[outcome](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261028-v1/outcome.md).
Native startup-journal classification passed. The file guard discarded the
specific failure reason; daemon absence or ill health is not established.
Next qualify executable-file validation and diagnostic retention, and reassess
the remaining preflight before another review. No replay; recovery and final
Phase 3 gates remain open. OBS-02/D1–D5 and the prior timing miss are unchanged.

## Watchdog successor sealed — October 28, 2026

The fleet watchdog component prepared a single-panic successor bound to the
accepted post-update observation. Only expected boot identity advances; native
source/policy/protected-file checks remain mandatory. Seventy-three focused
tests and archive integrity passed. No target contact or trigger; next is
exact-hash approval and fresh attended execution conditions. The previous
five-minute precision miss and final Phase 3 limitations remain unchanged.

## Post-update observation completed — October 28, 2026

All 31 scheduled timing samples passed; maximum selected absolute offset/jitter
0.096152/0.036947 ms. Both client families passed at start/end; Windows-native
discovery passed after Aaron corrected the known WSL path limitation. Boot,
service and protected configuration continuity passed; no new priority-error
records appeared. OBS-06 initial leap invocation/schedule is now observed.
The five-minute recovery miss, OBS-05, watchdog recovery and final Phase 3 gates
remain open; OBS-02/D1–D5 and bounded OBS-04 are unchanged. Next prepare the
watchdog successor using this baseline and the exact startup-journal dispositions.
No restart, panic, service/configuration change or notification was performed.

## Bounded post-update observation review — October 28, 2026

Prepared a sealed manual node/workstation review: 31 ordinary-operation timing
samples over 30 minutes, two dual-stack client checks, bounded native baseline,
journal and leap reads, with a 45-minute overall cap and explicit stop rules.
Reused repository client code and native command definitions; no new deployment
framework or remote staging. Local syntax, client compilation and SSH configuration
parsing passed; native availability/state remains an execution-time observation.
No target contact, notification, restart or panic. Execution approval is pending;
OBS-02/D1–D5, bounded OBS-04 and the failed five-minute precision result remain.

## Post-update prerequisite reconciliation — October 28, 2026

Reconciled retained v5 results with Phase 3 gates and corrected stale watchdog,
leap schedule and package-maintenance handoffs. Availability recovered within
about 99 seconds; the five-minute precision miss and bounded 30-minute pass remain
separate. Prepared one non-mutating observation scope in the existing prerequisite
record before a watchdog successor. The reported Avahi warning ends with successful
registration and does not establish a timing fault. No target contact, restart,
injection or notification; OBS-02/D1–D5 and bounded OBS-04 remain unchanged.
Second-host deployment remains deferred until J2-SVNTP1 production acceptance.

## Guarded trial, external acceptance and reusable recovery — October 27, 2026

Fresh activation now checks mapped refclock/NTS health, credentials and journal
errors, then waits for a bound independent-client result before enabling startup.
A protected current-run systemd timer recovers abandoned trials; committed state
precedes timer cancellation. Added explicit completed-service restoration and
partial-install rollback using atomic records and pre-mutation backups. Runtime
data and completion records remain preserved. Native timer/recovery qualification
is not claimed by local tests. Second-host selection/deployment is deferred until
J2-SVNTP1 production deployment is accepted. No target contact, notification,
commit/push or evidence deletion; OBS-02/D1–D5 remain unchanged.
Validation: 32 source lifecycle and 25 service/recovery tests passed, along with
full repository pre-commit, 16 runbook CLI templates, document links, whitespace
and working-tree secret checks. Local systemd option availability was checked
without starting a unit; native timer/recovery behavior remains unproved.

## Second-host qualification procedure — October 27, 2026

Prepared the [fleet qualification runbook](docs/FLEET-QUALIFICATION.md) from the
current clockmaker interface and governing plan. It covers host/artifact inputs,
unprivileged builds, root installation, activation, recovery and conditional
reboot with no historical evidence prerequisite. It explicitly retains native
NTS/client/journal checks and the independent recovery/persistence gap. No target
selected or contacted; no live execution or historical cleanup. OBS-02/D1–D5
and production outcomes are unchanged.
Validation: all 13 runbook command templates passed the current CLI parser;
Markdown, runbook file links, whitespace and working-tree secret checks passed.

## Fresh configuration and service lifecycle — October 27, 2026

Clockmaker now applies fresh configuration and activates the supervised GPSD/NTP
service using shared preflight inputs, explicit health bounds and current-run
backups. Fresh builds carry runtime/health helpers. Failure and catchable
interruption restore prior configuration/bootstrap state; incomplete same-boot
recovery is explicit. Runtime data and partial results are retained. Local tests
exercise application, activation, failure and recovery with native-service seams;
no target was contacted. Native second-host/reboot acceptance remains open.
OBS-02/D1–D5 and production outcomes are unchanged.
Validation: 32 existing lifecycle tests plus 14 service tests, full repository
pre-commit, working-tree secret scan and whitespace checks passed. New document
links resolve; pre-existing unavailable historical evidence links are unchanged.

## Clockmaker fresh source lifecycle inputs — October 27, 2026

Added offline preparation from explicit host inputs and a pinned recipe, with
caller-selected artifact cache/output. Build, configuration and install preflight
share execution validators. Local two-host profile/configuration checks and
isolated second-host file installation/rollback need no pilot receipts or private
evidence tree. Legacy callers remain supported; source-native second-host builds,
configuration application and activation/boot acceptance remain unqualified.
Validation: 32 focused lifecycle tests, full repository pre-commit, working-tree
secret scan and new-document link checks passed. Legacy tests bind synthetic
current-code releases in private fixtures; the accepted production mirror is
unchanged. No target access, fleet package installation or historical evidence
changes. OBS-02/D1–D5 and all production limitations remain unchanged.

## Fleet build policy and migration map — October 27, 2026

Revised repository instructions around clockmaker, explicit fleet ownership,
complete operational approval scopes and proportional validation. Added the
[initial lifecycle map](README.md); implementation and fresh-host qualification
remain pending. Preserved existing changes, historical evidence, OBS-02/D1–D5
and all production acceptance limitations. No target access or evidence deletion.

## Native update completed; final timing recovered with an earlier miss — October 27, 2026

The [v5 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v5/outcome.md)
records all 22 approved upgrades completed at 12:51:57 CDT, exact inventory/clean
dpkg audit, unchanged protected inputs and verified generated initramfs. The ALSA
override passed native validation and its old errors are absent on the new boot.
One reboot returned both fixed-address PPS/stratum-1 clients within about 99 seconds.
Owned EEPROM/APT controls were removed; original APT timers and firmware policy
were restored. No firmware flash, second reboot, fallback or manual send occurred.

The +5-minute sample failed offset/jitter limits (15.1021 ms / 18.0712 ms).
At 13:25:56 CDT the +30-minute sample passed (-2.0126 ms / 0.0630 ms) with stable
service identities and active PID1 watchdog. Accept the completed package/ALSA
maintenance and final healthy snapshot; retain the failed five-minute precision
criterion and unproved continuous timing stability. Aaron confirmed transport
CRITICAL/OK and timing CRITICAL receipts, later jitter-only, then timing OK
reported at 13:20 CDT. The timer listing records a leap trigger, not
its service result; OBS-06 remains open with partial evidence.

The receipt preserves a controller sequencing deviation: approved read-only
preflight preceded receipt creation after a local manifest-count assertion;
all 70 archive members were verified before mutation. Both bounded evidence
exports, original failures and all consumed stages/backups remain. Earlier
unexecuted and controls-held wording is historical; no replay is permitted.

Next reconcile the new baseline and delayed precision recovery before a watchdog
successor. OBS-02/D1–D5 and bounded OBS-04 remain unchanged; panic/OBS-09 and the
other final-observation requirements remain open.

## Native APT cause reproduced; retained-control continuation sealed — October 27, 2026

The [v5 review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v5/review.md)
is sealed and unexecuted, SHA-256
`56590b00c2ba74a2ab7749a01ec934d8f47ac0a0479455c795ecfe318a107be0`. APT 3.0.3's canonical cache-name lookup explains
v4's relative installation pathname: short package.deb names with --no-download
passed simulation but failed the actual install path. Offline same-version APT
reproduced the error. The reviewed tzdata payload then actually installed using
the canonical filename; all 22 exact payloads passed native path processing with
dpkg intentionally suppressed for ARM qualification. No target script/firmware
acceptance is inferred. Package bytes, versions and download prohibition are unchanged.

V5 retains v4's verified controls using frozen ownership records and new
repository-owned check/restoration code. Wrong ownership or republishing is refused.
Its exclusive stage/intent/unit is separate; all consumed evidence is preserved.
Forty-three focused tests and shell/Python/Markdown/integrity checks passed.
No target contact occurred. Next exact-hash approval and fresh attendance within
the original window: latest start 15:42:16 CDT, metadata expiry 17:12:16 CDT.
OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA open, panic/OBS-09 held.

## Native update v4 held after APT exit 100 — October 27, 2026

The [v4 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v4/outcome.md)
records successful complete baseline health, dual-stack client checks, backup/input
verification, native simulation and owned containment. At 12:13:29 CDT the single
APT job exited 100 because an installation pathname was not absolute, before
unpacking. The successful simulation did not exercise this install-time path.

Held-state checks proved the package inventory, dpkg status, backup/boot and
protected files unchanged. No package job/lock remains; PPS/stratum-1 time service,
cron and Munin continue. EEPROM inhibition and four APT masks remain under the
post-intent failure branch; automatic APT timers are stopped/masked. No retry,
ALSA publication, reboot or fallback occurred. Thirteen stage evidence files were
exported and hashed. Preserve the consumed stage and receipt.

Next assess the native local-file failure and qualify continuation or explicit
owned-control restoration; do not replay v4. Metadata expiry remains 17:12:16 CDT.
Earlier unexecuted wording is historical. OBS-02/D1–D5 and bounded OBS-04 remain
unchanged; base OS/ALSA open and panic/OBS-09 held.

## Native command paths corrected; v4 continuation sealed — October 27, 2026

The [v4 review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v4/review.md)
is sealed, unexecuted and awaiting approval, SHA-256
`b4201bcc03a87a86546172b4e662f15dc7e136a1792ceda89007a03b7ba2a951`. The wrong health-script path was a preparation
error: retained successful node evidence already used `/usr/bin/ss`.
The corrected command set checks all 37 native executable paths and completes
baseline health before staging. The consumed v3 stage and partial evidence stay
intact. V4 uses a new stage without changing the package delta, backup or recovery
scope. No target contact occurred during preparation.

Forty-one focused tests and final shell, Python, Markdown, secret and integrity
checks passed. The command audit distinguishes retained native proof from future
runtime checks; it does not claim update/reboot acceptance. Next obtain v4 approval
and fresh attendance within the unchanged window: latest start 15:42:16 CDT,
metadata expiry 17:12:16 CDT. OBS-02/D1–D5 and bounded OBS-04 unchanged;
base OS/ALSA open and panic/OBS-09 held.

## Native update v3 held before containment — October 27, 2026

The approved [v3 attempt](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v3/outcome.md)
passed cleanup preflight, frozen input/backup checks, native 22-upgrade simulation
and ALSA parsing. Baseline health then exited 127 at the incorrectly authored
`/usr/sbin/ss` path. Partial evidence is retained; later health fields are unproved.
Both fixed-address client probes passed independently.

Only private staging and evidence files were created. No maintenance controls,
packages, ALSA override, reboot or retry occurred. The consumed archive and both
retained stages remain unchanged. Next audit/correct the health paths and qualify
a continuation, with new approval for changed execution bytes. Original metadata
expiry remains 17:12:16 CDT. OBS-02/D1–D5 and bounded OBS-04 unchanged;
base OS/ALSA open and panic/OBS-09 held. Earlier unexecuted wording is historical.

## One attended native maintenance review sealed — October 27, 2026

The [v3 review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v3/review.md)
is sealed and unexecuted, bound to
`b981ae109026ad4425f078cfc5aaf89d9ac7415260ba74872a62d7f8ffafc638`.
One scope covers cleanup/state preflight, the fixed native APT transaction, a
conditional reboot, health checks, owned restoration and operator-selected card
fallback. The retained v2 stage stays intact. No old installer is replayed and
no target contact occurred during preparation.

Forty-one focused tests passed. Native local condition JSON and systemd unit
parsing, shell/formatting, Markdown, source/member/package integrity and secret
checks passed. Runtime checks remain mandatory. The new condition parser checks
structured tuples instead of systemctl's unprintable text. APT runs once in a
native transient job with durable output and no automatic retry or kill timeout.

Next obtain exact-hash approval and fresh attendance, then execute the attended
runbook. Latest start is October 27 at 15:42:16 CDT; original metadata expiry is
17:12:16 CDT. No deadline extension is implied. OBS-02/D1–D5 and bounded OBS-04
unchanged; base OS/ALSA open and panic/OBS-09 held pending actual results.

## Local maintenance simplification assessed — October 27, 2026

Aaron approved stepping back from repeated inspection/approval cycles. The
[consolidated plan](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/MAINTENANCE-SIMPLIFICATION.md) records the missed base-OS
commissioning gate, the two runner defects and the limits of prior local tests.
It proposes native APT with one bounded update/reboot/verification/recovery scope,
retaining independent backups, exact package policy and EEPROM containment.
Cleanup verification becomes preflight; generated boot hashes are assessed within
the approved operation instead of automatically requiring a new approval.

This is repository-only preparation. No target contact, mutation, notification,
reboot or retry occurred. Consumed stages and raw evidence remain unchanged.
Next qualify the concise runbook, resolve hook/native-condition checks and
metadata freshness, then seal one executable review. A material scope change or
failed recovery predicate still stops execution. OBS-02/D1–D5 and bounded OBS-04
remain unchanged; base OS/ALSA remain open and panic/OBS-09 held.

## Update v2 stopped before package intent — October 27, 2026

The [v2 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v2/outcome.md)
records verified independent backups and successful preflight, exact native solver
and ALSA parser checks. Temporary controls were published, but the EEPROM query
returned `Conditions=[unprintable]`. The substring guard rejected that response;
absence of the effective condition is not established. No package installation,
ALSA override publication, firmware invocation, reboot or retry occurred.

Cleanup reported owned controls removed; reload and both APT timer-start commands
returned zero. No independent post-cleanup state/health snapshot exists. The stage
and backups remain, and the receipt is consumed. All 130 exported evidence files
were hash-verified. Earlier sealed/unexecuted wording is historical.

Next prepare a scoped read-only post-cleanup/native-condition inspection. Qualify
the condition representation and explicit stage-preserving continuation before
another update review; reassess metadata freshness. OBS-02/D1–D5 and bounded OBS-04
unchanged; base OS/ALSA open and panic/OBS-09 held.

## Corrected pre-reboot update successor sealed — October 27, 2026

The [v2 review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v2/review.md)
is sealed and unexecuted, bound to
`d17188503a2be51dfb250eaba12199b5f98527568ba079c333db24a2efc96112`.
It replaces the incorrect standalone GPSD requirement with the accepted combined
lifecycle and validates both baseline service snapshots during sealing/checking.
Both preflight paths retain completed evidence on failure; the controller saves
failed backup reports before rejecting transport. Incomplete backup cannot reach
installation. Consumed v1 evidence remains unchanged.

All 48 focused tests passed, including contradictory-baseline and partial-evidence
regressions. The retained baseline, 22 payload identities, rendered payloads and
native local mask restoration passed qualification. No target contact occurred.
Next obtain fresh exact-hash approval and current operator confirmation; latest
start remains October 27 at 16:12:16 CDT. No deadline extension, reboot, package
retry or live acceptance is implied. OBS-02/D1–D5 and bounded OBS-04 unchanged;
base OS/ALSA open and panic/OBS-09 held.

## Pre-reboot update stopped at incorrect service guard — October 27, 2026

The approved [v1 attempt](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v1/outcome.md)
consumed its receipt and stopped during the first read-only connection. The guard
required active gpsd.service although the frozen baseline records it absent and
the accepted design runs GPSD under timeservice.service. Qualification missed
this contradiction. No package-stage connection, backup export, package change,
control installation, ALSA override, reboot or retry occurred.

The raw traceback is retained; partial collector data was not exported. Current
complete health is not established by this attempt. Next correct and qualify the
guard, audit remaining preconditions against the retained baseline, retain partial
failure evidence, and seal a successor for fresh approval after checking metadata
freshness. Do not replay v1. Earlier sealed/unexecuted wording is historical.
OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA open, panic/OBS-09 held.

## Guarded pre-reboot update review sealed — October 27, 2026

The [execution review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v1/review.md) is sealed and unexecuted, bound to
`6ebba32d31948716ffa77426e3a3bcee6225cafcc4c687f6d61777466b2b5650`. Latest controller start is October 27 at
16:12:16 CDT, with fresh operator confirmation. No new target contact occurred.
The previous input-inspection checkpoint is superseded; its accepted evidence and
consumed receipt remain intact.

The scoped stage verifies independent backups before any package change, binds
all 22 authenticated upgrades, preserves source/key/pin and automatic/manual
package policy, and publishes the native-parser-qualified ALSA override. Persistent
EEPROM and automatic-update controls survive interruption and remain at the
pre-reboot stop. Package failure retains controls; no generic repair, replay,
notification, panic or reboot is included.

Forty-three focused tests passed. Native local persistent-mask/condition checks,
exact retained target solver parsing, payload identity checks, shell policy,
Markdown, whitespace and working-tree secret checks passed. File-level backup and
restoration tests do not prove FAT crash recovery or post-reboot NTP acceptance.
The runner reuses only the qualified durable command primitive, not the consumed
foundation installation.

Next obtain exact-hash approval, execute once and assess the native output. Only
then bind generated initramfs identities into a separate reboot/restoration review.
The skipped EEPROM oneshot may remain inactive after later policy restoration;
never invoke it just to restore a label. OBS-02/D1–D5 and bounded OBS-04 unchanged;
base OS/ALSA acceptance open and panic/OBS-09 held.

## Successor installed-effects inspection accepted — October 27, 2026

The [inspection outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-effects-inspection-20261026-v2/outcome.md)
records one completed read-only execution at 08:57:22 CDT. Protected state and
all five repeated input groups matched; required commands passed and dpkg audit
was empty. The archive and predecessor outcome remain unchanged; the receipt is
consumed. Earlier sealed/unexecuted wording is historical.

Trigger receivers, firmware defaults, full shared initramfs tree, helper
bookkeeping and eight boot hashes are captured. Only ama's user manager was
present; its Connect units were inactive. Initramfs watchdog-disarm and first-
boot/resize paths require explicit command-line disposition in update/reboot
qualification. Hashes do not establish recoverable off-node backups.

Next finish guarded update/recovery qualification and seal a separate execution
review. No package, containment, service, firmware or reboot action occurred.
OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA open, panic/OBS-09 held.

## Referenced inputs scoped; containment locally qualified — October 26, 2026

The [successor read-only review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-effects-inspection-20261026-v2/review.md) is sealed, unexecuted and awaiting
approval bound to `07ffadecf903972bd4abc86dc23cd78aef158edd1b245589f9abe833e739dd29`. Start before October 27, 2026 at 17:55:04 CDT, with transport margin.
It binds the accepted installed-effects capture rather than replaying the
consumed resolution or inspection. No new target contact or mutation occurred.

Coverage includes installed trigger receivers, firmware defaults, full shared
initramfs tree, modprobe/ld.so configuration, helper bookkeeping, boot artifact
hashes and bounded existing user managers. These target facts remain unresolved
until approved execution and assessment; no current-node closure is claimed.

Nine focused and fourteen shared snapshot tests passed. The actual captured
helper, exact vendor unit and real controller systemctl in an isolated root
preserved the inhibit drop-in/marker through helper actions. Native condition
checks proved absent/present/restored eligibility only, not live manager/reboot
behavior. The containment/recovery contract defines durable publication,
interruption handling, independent boot backups and restoration limits, including
the skipped oneshot's potentially inactive state. No updater was invoked.

Next accept the scoped native inputs and finish guarded update/recovery
qualification before sealing update execution. Operator-confirmed old-card
10.1.0.51 remains an exclusive replacement; usable-NTP/firmware restoration is not
proved. OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA open, panic/OBS-09 held.

## Installed-effects inspection accepted — October 26, 2026

The [outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-effects-inspection-20261026-v1/outcome.md) records one completed read-only execution at October 26, 2026 at 17:44:52 CDT.
Protected state and collected input records matched before/after; dpkg audit was
empty. No updater, package script, service mutation, notification or reboot ran.
The previous sealed/unexecuted entry below is superseded as current status; the
archive and preparation evidence remain intact and the receipt is consumed.

Running bootloader timestamp matches the September 23 default candidate image;
SPI/configuration identity is not claimed. Ama's Connect units were inactive and
service/path disabled. Installed control files match the inspected candidates,
except one comment-only trigger difference. Two redacted Connect script texts
were resolved by matching their raw-file hashes to authenticated candidate bytes.

Next qualify guarded maintenance/EEPROM containment and exact restoration,
including the remaining initramfs/firmware-default/trigger-receiver references and
other affected user-manager scope. Automatic initramfs .bak retention is disabled;
independent recovery is required. Old-card address 10.1.0.51 is operator-confirmed
for exclusive replacement, not proof of usable-NTP or firmware recovery.
OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA open, panic/OBS-09 held.

## Installed-effects inspection sealed; recovery address confirmed — October 26, 2026

The [read-only inspection review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-effects-inspection-20261026-v1/review.md) is sealed and unexecuted,
bound to [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-effects-inspection-20261026-v1/sealing.json) `85477914fad8e40e237bfc07fb6aee7ef6f271d812f4e4a9e271083e0005bc96`.
Scope approval is recorded; this newly frozen bundle requires exact-hash execution
approval. Start before October 27, 2026 at 17:36:16 CDT, with transport margin.
No target contact, service change, package action, reboot or notification occurred.

Seven focused tests plus fourteen shared snapshot tests passed. The new collector
retains partial evidence, forbids credential content reads, rejects indirect paths,
and compares collected inputs and protected state before/after. Native controller
condition evaluation proves only marker-condition rejection and restoration of
eligibility; full target containment/restoration is not yet qualified.

Aaron confirms the prior card uses 10.1.0.51, the same address as the rebuilt node.
Its previously reported hostname is j1-svntp1. The card must replace the current
node exclusively; never run both at that address. Address discovery is resolved
by operator attestation, not independent network verification. DHCP/static mode,
usable-NTP recovery and firmware restoration remain separate unknowns.

Next execute the approved-hash inspection, assess installed helpers/hook references,
then qualify containment through package configuration/reboot and exact restoration.
OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA completion open, panic/OBS-09 held.

## Exact package effects assessed — October 26, 2026

The [controller-only assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-payload-assessment-20261026-v1/assessment.md) covers all 22 hash-bound candidate
payloads; 20 control scripts passed syntax-only checks. Public downloads were
retained privately. No node contact, package code execution, installation or
reboot occurred. Old EEPROM updater/config/default/unit members match captured
installed hashes; the old package is a comparison reference, not rollback proof.

EEPROM postinst requests updater restart during configuration. The Pi 4 default
firmware files are unchanged, but actual running EEPROM state is not established.
The updater may remove/stage boot files; its new pending-state path also disables
suspend until reboot. ntfs-3g triggers initramfs regeneration and Connect requests
user-service restarts, independently of list-only needrestart policy.

Next prepare the scoped installed-script/hook, firmware-state and user-unit
inspection, then qualify containment/restoration and resolve recovery-media
identity before sealing update execution. Base OS/ALSA completion stays open;
OBS-02/D1–D5 and bounded OBS-04 unchanged; panic and OBS-09 remain held.

## Isolated metadata resolution accepted — October 26, 2026

The [accepted outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-metadata-resolution-20261026-v1/outcome.md) records completion at October 26, 2026, 17:12:16 CDT.
Five signed Release records and 19 Packages indexes passed validation. Native and
Python APT agree on 22 upgrades, with zero additions/removals/downgrades, holds or
kept-back candidates. Webmin source/key/pin remain intact; Webmin is not selected.
The plan includes `rpi-eeprom` 28.33-1 to 28.34-1, requiring package-script,
firmware and update-on-boot recovery assessment before update/reboot approval.

Protected configuration/package state, live APT lists, services/runtime and boot
identity remained unchanged; owned scratch was removed. No package installation,
service change, reboot or retry occurred. The prior sealed/unexecuted entry below
is preparation history, superseded by this accepted execution outcome.

Next prepare payload/script/hook assessment and explicit EEPROM/recovery controls,
then a guarded update/ALSA correction/post-update verification review. This is not
base OS completion. OBS-02/D1–D5 and bounded OBS-04 unchanged; panic/OBS-09 held.

## Isolated full-update metadata resolution sealed — October 26, 2026

The [execution review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-metadata-resolution-20261026-v1/review.md) is bound to
[SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-metadata-resolution-20261026-v1/sealing.json)
`a10bafed79bf099de75ac7739dc2198d1a15dcda88e6d362d4dc5325b88c7ee4`. Sealed, unexecuted and awaiting separate approval.
Start before October 27, 2026, at 16:21:11 CDT, with transport margin. No target
contact, remote repository access, package action or firmware/service change.

The dedicated resolver reuses authenticated-metadata primitives while preserving
the captured Webmin source/keyring and package-only origin pin. It compares native
full-update simulation with Python APT, records exact provenance and kept-back
candidates, and flags removals/additions/downgrades, NTP/GPSD conflicts and kernel/
firmware effects. Owned scratch cleanup and unchanged live state are acceptance
gates. Neither the consumed foundation installer nor snapshot is replayed.

Forty-two focused tests passed, including real local GPG/APT signature rejection,
solver agreement, pinning and package-change classifications; shell, Markdown,
whitespace and NTP working-tree secret checks passed. Native local APT 2.8.3 evidence
is partial for target APT 3.0.3; execution must establish target agreement.

The snapshot's broad sanitizer redacted four package-name rows. The accepted
journal-inputs predecessor retains unredacted inventory/selections and has the
identical before/after dpkg-status hash, also equal to the fresh snapshot. Both
records are frozen into this review, preserving package/hold evidence without a
new node inspection. One retained controller log was tightened from 0644 to 0600;
its bytes/hash are unchanged. Original executed archives remain intact.

Next approve and execute only this isolated resolution, then assess payload and
EEPROM update-on-boot/recovery effects before any update/reboot review. The EEPROM
boot unit is not changed here. OBS-02/D1–D5 and bounded OBS-04 unchanged; ALSA/base
OS completion, panic testing and OBS-09 remain open/held.

## Maintenance snapshot and native parser accepted — October 26, 2026

The approved [snapshot/parser stage](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-snapshot-20261026-v1/review.md)
completed at 16:37:12 CDT. [Accepted outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-snapshot-20261026-v1/outcome.md)
binds the receipt/capture/transport hashes to archive
`ee1cf2b99ad83ee94e19f1375ebd259f3709cec8230c9523206675c69e5d936d`.
The one-use attempt is consumed; no replay. Original frozen artifacts and the
preparation outcome remain intact.

Native udev 257 rejected the baseline's two missing-label references and accepted
the candidate; exact scratch cleanup passed. Boot, selected configuration/package
state, APT-list metadata and service/process identities were unchanged. Package
locks were unheld at both samples and dpkg audit was empty. No metadata refresh,
package/configuration publication, service action, reboot, panic or notification.
This accepts a bounded snapshot and syntax check, not a maintenance transaction.

The capture identifies a separate reviewed Webmin source/keyring and origin pin,
arm64/armhf, no held selections, list-only needrestart with notifications disabled,
and an EEPROM update-on-boot unit. Exact package/hook/firmware effects remain open.
Next qualify and seal isolated signed-metadata/full-update resolution with these
inputs; do not substitute the old pinned-foundation solver or drop Webmin silently.
Resolution needs separate approval. OBS-02/D1–D5 and bounded OBS-04 unchanged;
ALSA deployment, base OS completion, panic testing and OBS-09 remain open/held.

## Maintenance snapshot/parser qualified and sealed — October 26, 2026

The [executable snapshot review](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-snapshot-20261026-v1/review.md) is bound to
[SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-snapshot-20261026-v1/sealing.json)
`ee1cf2b99ad83ee94e19f1375ebd259f3709cec8230c9523206675c69e5d936d`. Sealed, unexecuted and awaiting its own scoped
execution approval. This is preparation only; no target contact or metadata
refresh occurred. The earlier maintenance draft remains review-only.

The dedicated collector covers bounded package/configuration/hook/firmware-policy
inputs, package concurrency, protected service processes and native static ALSA
parsing in exclusive private scratch. Exact-inode cleanup, interruption/partial
retention, wrong-hash rejection, strict authentication and one-use receipts were
qualified locally. The exact baseline fails controller udevadm 255 and the exact
candidate passes; target-version compatibility remains unproved. Four focused
suites passed 78 tests; shell syntax, ShellCheck and canonical shfmt passed.

Next execute only after approval, review capture/cleanup and resolve missing inputs,
then qualify/seal isolated signed-metadata resolution against that accepted fresh
snapshot. Existing foundation resolution selects pinned additions; its 20 passing
regressions do not qualify a full-OS-upgrade solver. No fresh package plan is claimed.
Package scripts/firmware effects, exact maintenance recovery and affected watchdog
proofs remain later gates. OBS-02/D1–D5 and bounded OBS-04 unchanged; panic and
OBS-09 remain held. Prior entries' implementation checkpoints are superseded here.

## Base OS maintenance review prepared — October 26, 2026

The [review-only packet](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-review-20261026-v1/review.md) is bound to [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-review-20261026-v1/sealing.json)
`84d716745b6e87a15502d67d2d1916d7c0413e0799be87d8b37da074827a57df`. It explicitly has execution_ready=false and cannot authorize
an upgrade, metadata refresh, rule publication or reboot. No target contact occurred.

The packet binds the cached 22-upgrade simulation and retained inputs, exact
one-line ALSA candidate/diff, local native-parser comparison, recovery and
post-update acceptance. Controller udevadm 255 rejects the retained baseline
and accepts the candidate; node udev 257 validation is still required. Prefer a
verified fixed package; otherwise review a managed override with exact restoration
and later retirement. No package/firmware rollback is inferred from file backups.

[Prerequisites](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-maintenance-review-20261026-v1/prerequisites.md) specify the next bounded maintenance snapshot
and native-parser qualification, followed by separately approved isolated signed
metadata resolution. Effective hooks, firmware effects, exact payloads and usable
recovery-media identity remain blockers to an executable maintenance seal.
Next implement and qualify that prerequisite stage; do not request execution of
the non-executable draft. The reusable procedure is BASE-OS-MAINTENANCE.md.
OBS-02/D1–D5 and bounded OBS-04 remain unchanged; panic testing and OBS-09 held.

## Package inputs accepted; base OS maintenance remains open — October 26, 2026

The [approved read-only capture](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-journal-inputs-20261026-v2/outcome.md) completed once at 15:51:33 CDT with
stable boot, NTP process/start/invocation and package metadata. Cached-index
simulation proposes 22 upgrades, no additions/removals/kept-back packages and
no held selections. It includes security-origin packages and rpi-eeprom, but
not alsa-utils. No index refresh, installation, notification, panic or retry occurred.
The capture does not establish current repository freshness or update history.

Seven NTP startup entries pass the bounded policy with captured live provenance.
The two remaining errors are explained by the installed alsa-utils 1.2.14-1+rpt1
rule: two GOTO references to a missing alsa_restore_std label and duplicate
alsa_restore_go labels. Same-named /etc and /run overrides are absent. Do not
claim vendor-byte integrity or harmless device impact from this scope. Correct
the defect through a reviewed fixed package or minimal maintained override;
no journal exemption was applied and pending upgrades do not inherently fix it.

Next prepare reviewed base OS maintenance with fresh signed metadata, exact
transaction/hooks/firmware impact, recovery, reboot and post-update acceptance,
plus explicit ALSA correction. The governing update gate remains open; panic
qualification stays held. Requalify affected proofs after maintenance. Preserve
OBS-02/D1–D5 and bounded OBS-04; OBS-09 unstarted. The inspection is consumed.

## Base OS update requirement approved; inspection export corrected — October 26, 2026

Aaron identified the missing commissioning update requirement and approved its
addition to the governing plan. The Trixie rebuild contract now requires verified
fresh repository metadata, reviewed application of applicable base OS updates,
explicit dispositions for deferrals, required reboot and installed/running
baseline acceptance before service deployment/recovery qualification. Existing
nodes lacking this evidence require reviewed maintenance and affected-proof
requalification; historical acceptance is not rewritten. This requirement does
not authorize package changes by itself.

The [approved journal/package inspection](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-journal-inputs-20261026-v1/outcome.md) failed final JSON
export because APT-list metadata keys were Path objects. No usable structured
observation was exported; package/udev assessment remains pending. No update,
metadata refresh, panic or retry occurred. The receipt is consumed.

The one-line string-key correction and real-Path JSON regression passed with
56 focused tests. The [successor read-only review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-journal-inputs-20261026-v2/review.md) is sealed,
unexecuted and requires fresh approval bound to [SHA-256](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-journal-inputs-20261026-v2/sealing.json):
`4c03e7e8e023efa94797a4ce272dc338a5f114bf4e77bf9b7994c49625024d28`. Scope is unchanged; consumed evidence remains intact. Read-only
package/rule inputs must be assessed before maintenance or another panic review.
OBS-02/D1–D5 and bounded OBS-04 remain unchanged; OBS-09 unstarted.

## Journal policy reconciled; update readiness inspection prepared — October 26, 2026

The reusable watchdog guard now delegates NTP startup classification to the
existing accepted classifier, with fresh current-child PID, process-start
monotonic time and service invocation. It rejects pre-origin records instead
of allowing the cutover classifier to skip them, requires context continuity,
and rejects a reached journal cap. All non-NTP errors remain blocking; no
udev exception was added. Independent native/client health gates are unchanged.
Fifty-five focused tests pass (32 guards and 23 readiness).

The [read-only inputs review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-journal-inputs-20261026-v1/review.md) is sealed and unexecuted, bound to
[SHA-256](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-journal-inputs-20261026-v1/sealing.json)
`a18b2b7b00f4f0398cfe331e679fb84ce9499f3918e40e30508b91d8aa4471f6`. It covers exact ALSA rule/override contents and package ownership,
NTP startup provenance, the bounded journal, installed package/held selections,
a cached-index upgrade simulation, and package/list/history metadata continuity.
It performs no index refresh, installation, udev action, notification or panic.
Fresh execution approval is required; no target contact occurred in preparation.

Aaron reports many pending updates in Webmin. The October 12 foundation record
accepted seven additions and no upgrades; it does not establish a fully updated
base OS. Whether current updates were available then remains unknown. The retained
package manifest lists alsa-utils 1.2.14-1+rpt1; this is historical evidence, not
fresh installed state. Debian bug 1104719 documents matching missing-label errors
and a fix in 1.2.14-2, but the Raspberry Pi derivative and live rule bytes require
confirmation. Disposition: unresolved package-rule defect; investigate/correct or
review a narrow evidenced exception, never declare harmless from matching text.

Pause new panic sealing pending package-update and udev disposition. Any accepted
kernel/systemd update invalidates the corresponding old source/reset-path proof
and needs renewed qualification. Do not treat simulation as an upgrade approval
or fresh repository metadata. Preserve OBS-02/D1–D5 and bounded OBS-04; OBS-09
has not started. Frozen consumed attempts remain intact.

## Watchdog journal capture accepted; policy reconciliation pending — October 26, 2026

The [approved capture](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-error-journal-20261026-v1/outcome.md) completed once at 15:06:35 CDT, with matching
accepted boot and nine retained error-priority entries from the first 65 seconds
of the October 15 boot. Two concern invalid ALSA udev-rule GOTO labels. Seven
NTP messages match formats already covered by the accepted bounded minsane/NTS
startup policy in OPERATIONS. This capture does not establish the rule's device
impact, fresh NTP health, complete retention or full classifier acceptance.

The blanket watchdog journal guard overlooked existing NTP policy and was not
qualified by the metadata-only baseline. Next reconcile the bounded policy and
explicitly disposition the two udev errors before another panic seal. Preserve
provenance, timing, duplicate/count and independent health gates. No exception,
remediation, panic, notification or retry occurred. The inspection is consumed.
OBS-02/D1–D5 and bounded OBS-04 remain unchanged; OBS-09 unstarted.

## Journal inspection sealed; partial evidence retained — October 26, 2026

The [journal-only review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-error-journal-20261026-v1/review.md) is sealed, unexecuted and awaits
[exact-hash approval](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-error-journal-20261026-v1/sealing.json):
`4a57c68bc79298d9147cf34449665385591bab0e3d46fbc9e07d89aa5fc180d9`. It reads only target identity/boot and up to 200 current-boot
priority 0–3 journal entries, with boot continuity and existing stream/time bounds.
The inspect entrypoint rejects panic purpose; panic execution rejects inspection
purpose. No target contact, notification, failure injection or retry occurred.
No new panic execution review is sealed pending assessment of the actual entries.

The prior readiness scope explicitly excluded journal message bodies and collected
configuration/storage metadata. Phase 3 collected only leap-service journal entries.
Adding a strict zero-error condition without evaluating it in that baseline was
a preparation gap. The v2 exception also discarded completed observations. The
reusable worker now exports completed full-preflight fields and failed bounded
command output before rejecting; uncollected data remains absent and partial
capture cannot pass. The zero-error guard remains unchanged pending disposition.

All 52 focused tests pass: 29 panic/inspection/retention guards and 23 readiness
tests. These are offline checks, not journal assessment or recovery proof. Before
another panic seal, newly introduced hard preflight conditions must be evaluated
against read-only evidence and unresolved conditions explicitly dispositioned.
Frozen v1/v2 artifacts are preserved. OBS-02/D1–D5, bounded OBS-04 and five-minute
usable-NTP recovery remain unchanged; OBS-09 has not started.

## Panic preflight held on current-boot errors — October 26, 2026

At 14:56:51 CDT, the approved v2 attempt authenticated successfully and ran its
read-only worker. Preflight stopped at `current boot errors require review`:
the bounded current-boot journal query at priorities 0–3 returned nonempty
output. The worker raised before emitting its accumulated capture, so the
entries and their cause/severity cannot be assessed from retained output.
The traceback establishes the failed guard, not a diagnosis of the host.

No panic was armed or submitted, no configuration change or recovery action
occurred, and no retry was performed. The execution receipt is consumed;
armed/submitted receipts are absent. Aaron was told to stand down from console
timing. The [outcome](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261026-v2/outcome.md) preserves this hold and the earlier preparation record.

Next: prepare a scoped read-only current-boot error-journal inspection with
boot continuity, then assess the actual entries before proposing any correction
or successor. Preserve frozen artifacts and the guard; do not replay v2 or
infer that the error is harmless. Retaining partial preflight evidence should
be addressed in reusable automation before another execution review is sealed.
Watchdog recovery remains unproved. OBS-02/D1–D5 and bounded OBS-04 are unchanged;
OBS-09 has not started.

## Explicit SSH identity qualified; successor sealed — October 26, 2026

The [successor review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261026-v2/review.md) is sealed and unexecuted, bound to
[SHA-256](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261026-v2/sealing.json)
`127ef29a3ec44112a04b13180f6768dbc89adc6242e0727b33d06d3710391164`. Fresh exact-hash approval and attended operator confirmation are
required. The consumed v1 archive and rejection evidence are preserved.

The controller's key has a non-default filename. The earlier runner supplied
neither an explicit identity nor the agent environment. The successor binds the
external private-key path and public fingerprint, validates owner/mode/link count
and noninteractive availability locally, and uses only that identity for every
SSH channel. Agent, password and keyboard-interactive authentication are disabled.
No private key content is bundled, hashed or logged. Native local SSH configuration
parsing passed; server acceptance remains unproved until approved live preflight.

All 74 offline tests passed (23 panic guards, 23 readiness, 13 ownership and
15 Phase 3). No target contact, panic, notification or retry occurred during
preparation. The one-use receipts, panic grant, independent KVM evidence,
five-minute usable-NTP requirement and restoration controls are unchanged.
OBS-02/D1–D5 and bounded OBS-04 remain unchanged; OBS-09 has not started.

## Approved attempt held before remote execution — October 26, 2026

At 14:41:54 CDT, the approved one-use runner attempted its first read-only SSH
observation. Authentication was rejected; the retained stderr reports
`Permission denied (publickey,password)` and the controller reports a broken
pipe. No remote worker ran, no panic was armed or submitted, and no recovery,
configuration change or retry occurred. The execution receipt is consumed;
armed/submitted receipts are absent. Current target health was not established.

The [retained outcome](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261026-v1/outcome.md)
records the hold. Next: resolve the controller's SSH authentication inputs
locally, qualify any correction, then seal a successor for fresh approval and
attended preflight. Do not replay this attempt. The runner's restricted
environment omits SSH_AUTH_SOCK; this is a source observation, not proof of the
authentication failure's cause. Preserve OBS-02/D1–D5 and bounded OBS-04;
OBS-09 remains unstarted and watchdog recovery remains unproved.

## Guarded single-panic runner qualified and sealed — October 26, 2026

The [executable review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261026-v1/review.md)
is bound to [SHA-256](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261026-v1/sealing.json)
`1bd175809c19d572137a9c1aa244ad2b47acf03fb9dc9c9a3bcb8eaf62050659`. It
contains the repository-owned one-use controller/worker, exact read-only/native
probe dependencies, accepted baseline, host pin, operator template and recovery
contract. Preparation is complete; no target contact, sync, panic, recovery,
notification or retry occurred. The former review-only archive remains intact.

Twenty new offline guard tests and 23 existing inspection tests pass locally.
Tests exercise exclusive durable receipts, archive/source/expiry rejection,
nonce/deadline controls, identity rejection through the actual streamed payload,
and a single write to a temporary regular file. They do not simulate or prove
hardware recovery. CI/pre-commit now cover the local guards; CI without the
sibling NTP checkout explicitly skips two cross-repository payload checks.

Execution still needs separate approval of the new archive's exact SHA-256 and
fresh attended preflight. Automated results leave KVM attribution, network/record
reconciliation and operator acceptance pending. Preserve five-minute usable-NTP
acceptance, qualified OBS-02/D1–D5 and bounded OBS-04; OBS-09 remains unstarted.

## Controlled-panic recovery review prepared — October 26, 2026

The [review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-review-20261026-v1/review.md)
selects one SysRq panic with unchanged systemd watchdog ownership and policy.
It defines 30-second reset observation, 120-second escalation, conservative
300-second usable-NTP recovery and 30-minute stability; precise event bounds,
one-use/interruption handling, attended KVM/controller evidence and node-only
recovery are recorded. These are proposed acceptance limits, not measured results.

Preparation is complete; the seal covers a review-only design, not an executable
operation. Implement and qualify the guarded controller/worker and health checks
before sealing executable inputs for approval. No target contact, mutation,
trigger, notification or retry occurred. Earlier native-gap/unselected-trigger
handoffs are superseded by the accepted snapshot and this design. OBS-02/D1–D5,
bounded OBS-04 and the five-minute requirement remain unchanged; OBS-09 unstarted.

## Watchdog debugger gap resolved for captured configuration — October 26, 2026

The approved [capture](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-debugger-inputs-20261026-v1/outcome.md) completed October 26, 2026 at 01:35:55 PM CDT, once with protected/native
continuity. Normal kgdboc is empty; selected normal/early debugger boot options are
absent; panic remains 0. Exact-package registration-path assessment resolves the
configured transport question for this snapshot, without reading kernel memory.
Aaron's ordinary KVM identification remains separate from panic-time evidence.

Next prepare one controlled panic watchdog-expiry execution/recovery review with
fresh preflight, exact reset timing, attended evidence and restoration boundaries.
No further broad discovery is needed. No trigger is authorized/executed. The capture
receipt is consumed; no device access, change, notification or retry occurred.
Five-minute usable-NTP acceptance, OBS-02/D1–D5 and bounded OBS-04 remain unchanged;
OBS-09 is unstarted. Historical unexecuted wording is superseded by this outcome.

## Watchdog debugger confirmation prepared — October 26, 2026

Aaron confirms ordinary KVM visibility: the displayed host is j2-svntp1.
This closes ordinary-console identification, not panic-time output or reset proof.
The [focused read-only review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-debugger-inputs-20261026-v1/review.md) is sealed/unexecuted, bound to
[SHA-256](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-debugger-inputs-20261026-v1/sealing.json) `0bdf7809714dd9b966004d8be602c68b2fa955c8430b0f2954e104c254ce95b9`.
Start before October 27, 2026, 01:04:54 PM CDT, after separate exact-hash approval.

The existing one-use runner adds only debugger transport parameter, allowlisted
normal/early debugger-console boot tokens, panic timeout and release reads to
its ownership/protected continuity checks. No broad package/module rediscovery.
Twenty-three focused tests pass. Missing, empty and error states remain distinct;
malformed selected tokens fail rather than being silently omitted.

The prior local outcome.json/controller.log permissions were narrowed from 0644
to 0600 to satisfy the existing input guard; bytes and evidence hashes are unchanged.
No target contact, console interaction, debugger change, trigger or notification
occurred. Next execute only after approval, assess transport registration paths,
then select a trigger only if justified. Preserve five-minute usable-NTP acceptance,
OBS-02/D1–D5 and bounded OBS-04; OBS-09 remains unstarted.

## Watchdog exact-source assessment completed — October 26, 2026

The [offline assessment](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-package-assessment-20261026-v1/assessment.md) maps linux 1:6.18.50-1+rpt1 through its descriptor,
verified source archives and 32 applied quilt patches. The exact binary package's
full config matches the retained target config hash. No package installation,
rebuild or node contact occurred; running-binary attestation and independently
trusted descriptor signature verification are not claimed.

Matched config/source resolves the absent kexec interfaces as a built-out path.
Panic=0 excludes the generic timed reboot. KGDB can intercept panic if I/O is
registered; ordinary/KDB reboot can use the same hardware reset mechanism. Narrow
remaining facts are normal/early kgdboc configuration and ordinary KVM visibility.
The consumed capture filtered out debugger boot keys, so it cannot establish their
absence. Next prepare only that focused non-mutating confirmation before selecting
a trigger. Preserve five-minute usable-NTP acceptance, OBS-02/D1–D5 and OBS-04;
OBS-09 remains unstarted. No trigger selected or execution authorized.

## Watchdog native inputs reviewed — October 26, 2026

The fleet [inspection outcome](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-native-inputs-20261026-v1/outcome.md) accepts the completed passive snapshot at
October 26, 2026 at 12:41:01 PM CDT. Boot/protected/vendor and native continuity passed. Kernel source package
identity and tty1 console configuration are established; exact downstream mapping,
runtime KGDB/KDB involvement and actual KVM visibility remain open. Missing crash
interfaces/units are retained without claiming a direct false loaded-kernel value.

Next assess exact package sources and competing panic/debugger/reset paths offline,
then define any essential remaining runtime check before choosing a trigger.
The approved receipt is consumed; no replay, mutation, trigger or notification
occurred. Five-minute normal-operation usable-NTP requirement, OBS-02/D1–D5,
bounded OBS-04 and unstarted OBS-09 are unchanged.

## Fleet native watchdog inputs review prepared — October 26, 2026

The fleet-owned [read-only review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-native-inputs-20261026-v1/review.md) is sealed/unexecuted with
[SHA-256](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-native-inputs-20261026-v1/sealing.json) `744a60a44bb6cfdb0673ba5d74887d0c4931cb8da13c7a48bc89ce4ae8bd1f71`.
Start before October 27, 2026, 12:29:46 PM CDT after separate exact-hash approval. No node contact,
console interaction, trigger or message occurred. Forty-seven focused/dependency
tests pass locally; no live qualification is inferred.

Next assess the approved capture for kernel provenance, competing crash/reset paths
and console configuration, then select a trigger only if the attribution gaps close.
Package records and module names alone cannot prove all callback behavior or visible
KVM output. Keep the five-minute usable-NTP recovery criterion, operator-confirmed
fallbacks and the separation from longer deployment-test downtime. OBS-02/D1–D5,
bounded OBS-04 and unstarted OBS-09 remain unchanged.

## Watchdog resilience requirement clarified — October 26, 2026

Aaron confirms local attendance and KVM on a separately powered laptop. Timestamped
console notes and controller records replace the earlier proposed video requirement.
Normal-operation outages must not exceed five minutes to usable NTP service;
longer deployment-test downtime is acceptable but cannot pass resilience acceptance.

The fleet [attribution analysis](../../homelab-server-configs/watchdog/docs/PILOT-RESET-ATTRIBUTION.md)
records reference-source findings and remaining installed-kernel/competing reset
path qualification. No target contact or trigger occurred. Next resolve those
inputs and console visibility before trigger selection and exact execution review.
Qualified OBS-02/D1–D5 and bounded OBS-04 remain unchanged; OBS-09 has not started.

## Watchdog evidence and recovery planning reconciled — October 26, 2026

The fleet [evidence/recovery record](../../homelab-server-configs/watchdog/docs/PILOT-EVIDENCE-AND-RECOVERY.md)
defines proposed external console recording, off-node event records, attribution
and test deadlines. Aaron confirms fallback KVM, working previous Debian 11 media,
j1-svntp serving time, PoE HAT node power and Uputronics HAT antenna power. Any
window and hours to days of outage are acceptable. Recorder/attendance and exact
antenna host/shared-power isolation remain pending; reports are not new live tests.
Next reconcile those details, qualify native attribution and freeze test timing
before selecting a trigger. No target contact, recording, reset or notification
occurred. OBS-02/D1–D5 and bounded OBS-04 are unchanged; OBS-09 remains unstarted.

## Watchdog readiness snapshot reviewed — October 26, 2026

The fleet-owned approved [capture](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-recovery-readiness-20261026-v1/outcome.md) executed once, completing at
11:46:49.422 CDT with protected continuity and matching baseline hashes.
Existing systemd watchdog ownership/policy persisted. Native versions, built-in
driver, vendor package ownership and selected panic/kernel inputs were retained.
Journald is configured volatile and pstore directories are empty; reset evidence
survival and attribution remain unproved. No device was opened and no mutation,
trigger, send or retry occurred.

Next define independent reset evidence and establish j2 console/media, attendance,
peer/shared-power, native trigger and exact deadline prerequisites. The inspection
receipt is consumed; its historical unexecuted wording is superseded. Recovery
and OBS-09 remain unstarted; OBS-02/D1–D5 and bounded OBS-04 are unchanged.

## Fleet-owned recovery-readiness review prepared — October 26, 2026

Prepared the [scoped review](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-recovery-readiness-20261026-v1/review.md) under homelab-server-configs/watchdog;
archive SHA-256 `8c741ccc9a1343f6a2526d50a02f16660d331bfe72e76d13a82624d55b538ea2`. It reuses unchanged repository-owned NTP
transport/passive/ownership sources and adds only bounded passive recovery inputs.
Eleven focused and 28 dependency tests passed. No target contact occurred.

The review is sealed/unexecuted and needs separate exact-hash approval before
October 27, 2026, 11:36:57 CDT. Console/media, peer/shared-power and actual reset-attribution
facts remain distinct from capture completion. No failure injection, notification,
mutation or final observation is authorized by preparation. Accepted ownership,
OBS-02/D1–D5 and bounded OBS-04 remain unchanged.

## Fleet watchdog policy and pilot contract drafted — October 26, 2026

Prepared the approved policy/adoption design and NTP pilot recovery contract under
homelab-server-configs/watchdog. Operator-provided legacy daemon/load/timeout/mail
instructions remain reference only. The proposed systemd hardware-watchdog standard
preserves the pilot's observed 60/120-second settings while requiring per-host
qualification and function-based exceptions; no fleet target configuration changed.

The recovery contract is explicitly non-executable pending native trigger and
reset-attribution facts, exact restoration inputs, node-specific console/media
recovery, peer/shared-power continuity and agreed timing limits. Ordinary reboot
or service-watchdog success cannot substitute for hardware-expiry acceptance.
Next prepare a scoped non-mutating recovery-readiness review; no live action,
notification or failure injection was performed or authorized by preparation.
OBS-02/D1–D5 and bounded OBS-04 are unchanged; OBS-09 remains unstarted.

## Watchdog ownership captured; fleet component documented — October 26, 2026

The approved [inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/watchdog-ownership-20261026-v1/outcome.md)
executed once at 11:08:00–11:08:01 CDT. PID 1/systemd held watchdog0 with a stable
identity recheck; 152 visible process leaders and 459 descriptors produced no
scan gaps. Manager runtime/reboot values were 1min/2min, matching the selected
40-rpi-enable-watchdog.conf assignments. Boot/core services, protected files,
configuration and manager properties were stable; accepted baseline hashes match.
No device open, feed, mutation, reset, message or retry occurred.

Accepted only the bounded ownership/configuration snapshot. Feeding cadence,
controlled reset/recovery, namespace-wide exclusivity and fleet deployment are
not established. The sealed review remains immutable; its preparation wording is
superseded by this outcome and the consumed receipt.

Aaron confirmed watchdog is fleet-managed under homelab-server-configs/watchdog.
Added that component's governing README, dated history and repository navigation.
No new daemon, timeout override or deployment implementation was introduced.
Next prepare fleet policy/adoption and pilot recovery contracts under that owner;
retain the NTP-specific Phase 3 recovery gate. OBS-02/D1–D5 and bounded OBS-04 are
unchanged; OBS-09 remains unstarted.

## Passive watchdog ownership review sealed — October 26, 2026

Prepared the [review](/home/aaron/code/.local-evidence/homelab-ntp/current/watchdog-ownership-20261026-v1/review.md) and
[integrity binding](/home/aaron/code/.local-evidence/homelab-ntp/current/watchdog-ownership-20261026-v1/sealing.json), based on the accepted current node
capture. Archive SHA-256:
`193718779b73bb9363d64b13d483605274c15ed11b71b88d682173cf0d1f6a70`.
No target contact or live execution occurred during preparation.

Repository-owned inspection reuses passive read and transport helpers. Scope is
manager watchdog properties, selected system.conf/drop-in assignments, bounded
process-leader descriptor stat metadata and matching holder identity/cgroup,
watchdog0 sysfs attributes and protected continuity. Device targets are never
opened; no cmdline/environment or unrelated descriptor contents are read.
Races, unavailable properties, indirect configuration and ownership uncertainty
remain explicit gaps. Snapshot attribution cannot establish recovery or feeding.

Thirteen focused tests and all 65 offline suites passed: 1,135 tests with one
existing skip. Shell syntax, ShellCheck, canonical shfmt and readonly/local
collision policy passed for the added test-runner line. One-use receipt, hash,
source/review binding, expiry and bounded interruption behavior are qualified.

Next: separate exact-hash execution approval; start before October 27 at
10:54:55 CDT. Assess retained attribution before proposing controlled recovery.
OBS-02/D1–D5, OBS-04 and accepted archives are unchanged; OBS-09 remains unstarted.

## Passive Phase 3 node capture accepted within scope — October 26, 2026

Executed the approved archive once at 10:47:34–10:47:35 CDT. The
[outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase3-node-readiness-20261026-v1/outcome.md)
binds receipt, raw streams, status and archive hashes. All fixed commands/profile
reads passed; boot, core service records and fixed files were stable. Historical
boot and four protected hashes match. No mutation, device open, job, send or retry.

Watchdog0 is active with timeout 60, but named watchdog services/configuration
files are absent; ownership remains unknown. Fixed network/DNS and RA state,
listeners, a 47.225 C thermal sample and existing leap records were captured.
Leap recurrence, physical-boot trigger, recovery, sustained hardware health,
controller policy and master persistence remain open. Prepare a separate passive
watchdog ownership/effective-configuration review before recovery design.
OBS-02/D1–D5 and bounded OBS-04 are unchanged; OBS-09 remains unstarted.
The earlier sealed/unexecuted entry is historical preparation, now superseded.

## Passive Phase 3 node inspection sealed — October 26, 2026

Prepared repository-owned collector/controller and focused safety tests for one
j2-svntp1 current-state capture. Reused bounded transport and owner-private input
helpers; code travels on SSH stdin, with an exclusive local receipt before any
contact. The [review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase3-node-readiness-20261026-v1/review.md) and
[SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/phase3-node-readiness-20261026-v1/sealing.json) are sealed and unexecuted.
Separate exact-hash authorization is still required.

The scope includes installed package/kernel and filesystem inventory, local
accounts, sanitized configured APT hosts/cache metadata, active and saved
allowlisted IP/DNS fields, routes/listeners, passive watchdog/sysfs/radio/thermal/
fan metadata, and existing leap unit/journal/header records. Core service/file/
boot continuity and historical accepted baseline comparisons remain distinct.
No character device is opened, no NSS/directory lookup or external probe runs,
and no package refresh, service/job/timer change, reset, send or retry is included.
Current security-update availability, firmware throttling, physical switch/HAT
facts, controller exposure and master persistence remain explicit gaps.

Fifteen focused safety tests and the full offline baseline passed on the final
sealed source: 64 suites and 1,122 tests, with one existing skipped test. Shell syntax, ShellCheck, canonical shfmt
and readonly/local collision policy passed for the one-line test-runner addition.
The old accepted controller log's local mode was tightened from 0644 to 0600 to
satisfy the unchanged private-input guard; its bytes and evidence hashes did not
change. All accepted artifacts retain their original contents.

Next review/approve this exact capture, then assess its retained results before
preparing watchdog recovery or final-observation stages. OBS-02/D1–D5 and the
observation contract remain unchanged. Bounded OBS-04 acceptance is preserved;
OBS-09 remains unstarted. No target contact or live fact acceptance occurred.

## Phase 3 prerequisites and final-window decisions reconciled — October 26, 2026

Compared governing Phase 3/baseline/observation requirements with retained
acceptance, operations procedures and the current readiness register. Added the
[reconciliation](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE3-PREREQUISITE-RECONCILIATION.md) with gate-specific
missing evidence, decision ownership, approval boundaries and preparation order.
Corrected stale readiness rows that still requested completed OBS-02 sampling
and accepted OBS-04 cron delivery. Marked the older OPERATIONS runtime handoff
historical; preserved its original table and all executed archives.

OBS-02 acceptance, D1–D5, original t0 and observation contract are unchanged.
OBS-04 retains its accepted controlled-route scope and limitations. No new
storage-fault test, threshold change, retry or blanket phase deferral is proposed.
Watchdog recovery acceptance remains a mandatory pre-window gate; leap recurrence
needs observed evidence or its explicit permitted phase-gate decision. RTC
battery retention stays untested under Phase 8; required ntpviz stays Phase 3B.

Next prepare a scoped non-mutating node current-state inspection review:
baseline software/access, current-boot network, management listeners, passive
watchdog metadata, available hardware/power facts and existing leap records.
Target contact, device opens, package refresh/updates, reset/reboot, job invocation,
notification and failure injection require their separate approved scope.
OBS-09 duration, cadence, tolerances, gaps, reset rules and handoff await agreement;
no final observation started, no target was contacted and no execution was sealed.

## OBS-04 genuine cron delivery accepted — October 24, 2026

Executed the separately approved v2 archive once. Cron launched the unique
command at 18:43 CDT; retained ancestry reaches the pinned cron daemon. The
controlled production failure wrapper returned 2 with the exact private
diagnostic and released the approved single marker once. Aaron confirmed the
matching subject/sender display and `!` through AppriseAPP at 18:43 CDT.
The private reviewed outcome binds raw records and receipt by SHA-256.

Withdrawal removed the authored test entry at 18:44:16 CDT. Terminal observation
at 18:44:17 confirmed absence and unchanged active/running cron, NTP and Munin
identities. Four authorized connections completed; controller session retired,
receipt consumed, no retry or ordinary service restart. Stage evidence retained.

OBS-04 is accepted for this controlled argument-failure delivery route. Exact
SMTP response/mailer exit are unobserved; receipt establishes downstream delivery,
not all provider fanout, full diagnostic delivery, scanner crashes or sustained
reliability. Historical controller results remain unchanged and do not themselves
claim acceptance. Qualified OBS-02 and D1–D5 remain unchanged.

Next: repository-only reconciliation of remaining Phase 3 prerequisites,
coverage/persistence and final-window decisions. No additional target access,
cleanup, reboot, notification or final-window start is authorized. Earlier
preparation entries describe their historical state, not the current resume point.

## OBS-04 native inputs and guarded test qualified — October 24, 2026

Resolved expected native inputs locally from the official cron 3.0pl1-197 ARM64
package, whose cron binary, service unit and defaults match the accepted capture.
Verified source tar checksums and applied all 85 versioned Debian patches.
Source and matching binary format strings establish the subject/mailer contract:
empty EXTRA_OPTS, log level 1, short hostname and no failure suffix. Actual daemon
argv/hostname must still pass exact checks before publication and release;
no fresh target observation is claimed or required merely to assume they match.

Native source also establishes that job stdout is an anonymous regular tmpfile,
not a pipe. Superseded the unexecuted pipe-based candidate. The v2 design validates
the installed reporter's full early-rejection diagnostic privately, then releases
one approved ASCII exclamation-mark byte. This has no nonempty partial prefix;
one terminal SMTP LF/CRLF is explicitly permitted. The diagnostic itself is not
sent. The message subject names the unique delivery-test stage and requires
separate exact-message execution approval.

Added repository-owned worker/controller, closed sealing/check interfaces and
focused safety regressions integrated into the existing offline/CI test path.
The transaction pins production/transport inputs, verifies cron ancestry, preserves
normal reporting and uses a private lock, exclusive attempt, release deadline,
independent authored-entry withdrawal timer and byte/identity-checked restoration.
It retains uncertain attempts and stage evidence; no reinstallation or send retry
is permitted. Real scheduled provenance, submission disposition and downstream
receipt remain live acceptance gates, not local-test claims.

The controlled-test review and message preview are sealed, unexecuted and
unapproved. The old draft and v1 archive remain historical, without any send.
No target contact, cron installation, production failure injection, notification
or ordinary service change occurred during this preparation. Qualified OBS-02
acceptance and D1–D5 are unchanged; OBS-04 and final observation remain open.

## OBS-04 non-sending inspection accepted — October 24, 2026

Executed the separately approved exact-hash node inspection once; capture
completed at 2026-10-24T17:51:29.283245-05:00. Archive/capture/spec/receipt bindings and protected
boot/file/service continuity pass. Selected protected files match the closing
baseline. Production cron/reporter and proposed test-path absence are confirmed;
no configuration, service or lock changes occurred.

Both sendmail links resolve to msmtp. Captured options and the installed manual
establish fixed sender policy `j2-svntp1@local.theama.co`, disabled envelope-from
overrides and enabled From-header replacement. No root transport override or
include was detected; two allowlist-excluded directives remain unexported.
Installed native cron/mail manuals and package identities are retained privately.

The cron unit uses `EXTRA_OPTS` from `/etc/default/cron`. That file was hashed,
not exported, and daemon arguments were outside scope. Exact runtime options and
native subject therefore remain unqualified. The next checkpoint is local
native-input qualification where possible, then controlled worker/payload/
recovery qualification before a send-capable seal. Any extra target reads need
a new review; no automatic follow-up or replay is authorized.

The prerequisite capture is accepted only within its bounded scope; OBS-04
remains open. No cron test, failure injection, notification, relay contact,
downstream-delivery claim or retry occurred. The receipt is consumed, controller
session retired, raw evidence private and prior sealed draft unchanged.
Qualified OBS-02 acceptance and D1–D5 remain unchanged.

## OBS-04 prerequisites and execution design prepared — October 24, 2026

Traced retained reporting/producer evidence and repository mail/cron sources.
Genuine scheduled reporting is accepted, but earlier instrumented failures ran
under a shell with captured mail; they do not prove cron-daemon failure delivery.
Clarified the historical October 15 handoff in OPERATIONS without erasing it.

Prepared a bounded non-sending node inspection, sealed and unexecuted, to read
current cron/reporter/success-producer bytes, native package/manual identities,
selected non-secret transport options and relevant file/service/boot continuity.
It excludes credentials, unrelated cron contents, message bodies and relay
contact. Exact-hash execution approval is still required; no target was accessed.

Prepared a separate non-executable controlled-test design using the installed
reporter's early rejection of `--obs04-controlled-failure`. The retained producer
reporter hash matches the closing node; its argument-handling section matches
the shared repository source despite a removed comment and appended success
hook. A local source-only check exited 2 with deterministic output before scanning,
direct sending or success recording. Normal reporting remains untouched.

The draft specifies a separate cron entry/private lock, one durable attempt,
expiry/quiet repeat handling, payload validation before cron output, scoped
withdrawal and uncertain-send containment. These are design requirements, not
qualified live recovery. The proposed failure recipient/body and no-attachment
preview are prepared; native envelope sender and subject remain unresolved.
No send-capable execution bundle is sealed. OBS-04 stays open for genuine
cron-originated evidence and operator-confirmed downstream receipt.

Qualified OBS-02 acceptance and D1–D5 are preserved. No target contact, cron
installation, failure injection, notification, retry or service change occurred.
The readiness checkpoint names the inspection approval and subsequent draft
completion; final observation and other owning-phase gates remain separate.

## OBS-02 accepted with D1–D5 dispositions — October 24, 2026

Aaron agreed to all five proposed dispositions in the named acceptance review.
Recorded qualified acceptance of the actual endpoint growth study and conditional
storage budget, preserving lateness/gaps, unmeasured protostats burst uncertainty,
composed failure-coverage evidence and the current native inode-alert rounding
limitation. Adopted additional planning reserves of 10 GiB and 386,433 inodes
(5% of closing total), above unchanged free-space floors. Projected remaining
availability is about 96.267 GiB and 93.399% of inodes; sufficiency for other
workloads remains a planning assumption, not a measurement.

A separate private decision record retains the operator's statement and binds
the unchanged review, review seal and reserve scenario hashes. OBS-02 is accepted
within that qualified scope; punctual cadence, a worst-case gross-growth bound
and actual storage-fault delivery are not claimed. No further information or
approval is needed for D1–D5. OBS-04 cron-originated failure receipt, remaining
coverage/persistence/recovery and final observation keep their separate gates.

No target access, sampling, code/threshold change, notification, retry or live
authorization occurred. Original t0 and frozen captures/outcomes/review remain
unchanged. The readiness checkpoint now points to separate OBS-04 review
preparation and remaining baseline reconciliation before final observation.

## OBS-02 acceptance review prepared — October 24, 2026

Prepared a private review from retained closing evidence; no acceptance decision
was recorded. Rechecked all eight node/master archive, capture, receipt and
accepted-outcome chains, each master/node binding and the closing assessment
binding. Original t0 and executed artifacts remain unchanged.

The review proposes explicit dispositions for late cadence and endpoint gaps,
quiet event-driven protostats and unmeasured bursts, other-consumer reserves,
failure-alert coverage and native inode-alert precision. The proposed additional
10 GiB and 5% of total filesystem inodes leave about 96.267 GiB and 93.399% of
inodes available after the conditional statistics model. Reserve sufficiency
requires owner workload confirmation; this is not a measured gross-growth bound.

The captured production native evaluator rounds to two decimals before comparing
limits. An inode percentage just below 5% can therefore compare as 5.00%; the
review requires an explicit resolution disposition or separately scoped
correction qualification. The source hash matches the closing master capture;
this is a source-derived limitation, not an observed production fault.

The review distinguishes reader/native-routing/common-contact evidence from
actual storage/maintenance fault delivery. Last-success age is not immediate
last-attempt failure detection. OBS-04 cron-originated failure receipt remains
separate. All D1–D5 decisions, OBS-02, sustained-growth and budget acceptance
remain open. No target access, new sampling, synthetic tests, configuration
change, notification or retry occurred. The readiness checkpoint links the
review-only sealed dossier; it contains no executable payload.

## Closing +48h inspections and conditional budget — October 24, 2026

Executed both separately approved exact-hash +48h inspections once within their
validity windows, node first. Node captured at 16:28:46.479 CDT, 48h 20m 18.313s
after original t0 and 20m 18.313s late against +48h. Accepted the complete late
closing snapshot for its exact master prerequisite, preserving t0 and every
cadence gap. No punctual follow-up or lateness tolerance is retroactively accepted.

Protected files and NTP service identity match t0 and earlier captures. Four
active streams retain matching writable ntpd descriptors; within-capture
continuity, mount identity, storage floors, exact 33-plugin selection and fresh
genuine maintenance records pass. Munin invocation changed since the prior day,
consistent with operator-confirmed overnight restarts, and remained stable/active
within capture. Quiet event-driven protostats and the bounded descriptor-scan
race remain explicit.

Master captured at 16:30:42.149 CDT; exact reviewed node archive/capture/receipt/
outcome runtime binding and protected continuity pass. Selected RRDs are fresh,
nine native graph configurations decode and thresholded states are ok. Existing
complete cycles began at 16:15:02, 16:20:01 and 16:25:01, rather than being three
new post-node cycles. Committed contacts and successful submission status remain
unchanged; no send or new downstream-delivery claim occurred.

Endpoint growth over the 174,018.313-second actual window is 878,135 logical
bytes and 921,600 allocated bytes with six new daily stream inodes. The second
daily interval is 84,994.516 seconds, with 428,320 logical bytes, 454,656 allocated
bytes and three new daily stream inodes. No endpoint removal/shrinkage is
observed. Retained endpoint arithmetic cannot exclude unseen transient activity.

Calculated the agreed 31-day scenario from the higher observed logical/allocated
rate and largest active allowance: 29,073,408 block-rounded bytes (27.727 MiB)
and 256 inodes. Subtracting only additional statistics allocation preserves the
existing floors and leaves about 106.267 GiB available before other reserves.
This is a conditional statistics-only scenario, not an accepted gross-growth
upper bound or whole-filesystem budget. The hash-bound private closing assessment
records input-capture hashes, interval rates, active allowances, rounding,
projected floors and explicit limitations.

OBS-02 and overall readiness remain open pending dispositions for late cadence,
endpoint history, protostats/event-burst representativeness, explicit other
filesystem reserves and remaining failure visibility. No automatic window reset,
new sampling schedule, target mutation, forced collection, plugin, job,
evaluator, notification or retry occurred. Both closing receipts are consumed;
all executed archives and master-bound node outcome bytes remain unchanged.
Next review the concrete closing assessment before selecting any follow-up.

## Separate +48h closing reviews sealed — October 23, 2026

Prepared separate one-use node/master +48h reviews for October 24 at
16:08:28.166 CDT without target access or sampling. Original t0 remains epoch
1792703308.1661916. Both scopes pin the accepted +24h pair and verify its full
historical chain through the late +6h pair to t0 and the operator's expected
overnight Munin restart disposition. Existing timing gaps remain unaccepted as
punctual cadence. No previous receipt or execution expiry was extended.

Kept the 24-hour archive lifetime and 15-minute controller reserve. Latest
starts are before October 24 at 16:47:50.678 CDT for node and 16:47:51.032 CDT
for master, leaving about 39 minutes after the due time. Node must execute and
be reviewed before master starts; a missed window requires fresh reviews and
new exact-hash approvals. No wait, timer, reminder or later target access was
created. Both new archives remain unexecuted, with no execution receipt.

Reused the bounded read-only node and native-master collectors. Controller and
target reject early observation; master requires the exact reviewed closing
node capture. Local closing analysis must use actual elapsed intervals, preserve
rollover/reclamation and endpoint/cadence limitations, and account for quiet
protostats and unknown non-statistics filesystem reserves. Capture completeness
accepts no sustained growth, 31-day budget or final readiness automatically.
No forced job, plugin, collection, limits evaluator, notification or retry is
part of either scope.

The 51 focused growth/observation tests and full Munin scaffold pass. Closing
scope/offset checks, both early controller roles and target, master acceptance
rejection, and a changed earlier proof inside the +24h chain are covered. Frozen
checks, exact repository-source equality and Python/payload compilation pass.
Local clock simulation verifies retained proofs at +48h after prior archives'
execution windows expire. Cross-repository runtime inputs still match CI pins.

## Daily +24h node/master observations executed — October 23, 2026

Executed the separately approved exact-hash +24h stages once, node first, within
their validity windows. Node captured at 16:52:11.963 CDT, 24h 43m 43.797s
after original t0 and 43m 43.797s late against +24h. Accepted the complete late
snapshot for its exact master prerequisite; punctual daily cadence remains
unaccepted and no lateness tolerance was invented. Original t0 is unchanged.

Protected files and NTP service identity match t0 and the morning sample;
Munin-node invocation matches the morning sample. Complete within-capture
continuity, mount identity, four active streams with matching writable ntpd
descriptors, storage floors, exact 33-plugin selection and valid fresh genuine
maintenance records pass. Endpoint growth from t0 is 449,815 logical bytes and
466,944 allocated bytes, including three new daily stream inodes. Since the
morning sample it is 128,141 logical bytes and 126,976 allocated bytes with no
additional observed inodes. No endpoint removal or shrinkage is observed.
Unseen transient file activity, quiet event-driven protostats and the bounded
descriptor-scan race remain explicit; no complete growth-budget claim follows.

Master captured at 16:54:18.646 CDT. Exact node archive/capture/receipt/outcome
runtime binding and protected continuity pass. Selected RRDs are fresh; nine
cached graph configurations decode; thresholded native fields and mail limits
are ok. Recent complete scheduled cycles began at 16:40:01, 16:45:01 and
16:50:02, rather than being three new cycles after the node snapshot. Committed
contacts and successful submission status are unchanged. No send or new
downstream-delivery claim was made.

Both one-use receipts are consumed and original archives remain unchanged.
No target mutation, forced collection, plugin, job, evaluator or retry occurred.
Next prepare separate +48h reviews for October 24 at 16:08:28.166 CDT and obtain
their execution approvals. No later sample or reminder is scheduled. Cadence
gaps, sustained growth, budget and remaining final-readiness gates remain open.

## Separate +24h growth reviews sealed — October 23, 2026

Prepared and sealed separate one-use node/master +24h reviews in advance at
Aaron's request, without target access, sampling or execution receipts. Both
preserve original t0 epoch 1792703308.1661916 and enforce October 23 at
16:08:28.166 CDT as the earliest observation. Master requires explicit reviewed
acceptance of the exact new +24h node archive before receipt or SSH. The scopes
pin the accepted t0 pair, accepted late +6h pair and operator-confirmed overnight
Munin restart disposition; late snapshots are not reclassified as punctual.

Separated retained evidence verification from execution validity: historical
proofs must pass archive/member integrity, completed capture, stable protected
continuity, reviewed acceptance and execution within their original validity
interval. Historical code is never imported or run. New archives have fresh
24-hour validity and retain the 15-minute controller reserve; original expired
or consumed archives gain no execution authority. No live or CLI bypass of
execution expiry was added. Local clock simulation verifies the exact accepted
historical proofs remain usable as data at +24h, after t0's execution deadline.

The latest controller starts are before October 24 at 09:53:59.014 CDT for node
and 09:53:59.385 CDT for master. Retained scopes read the same bounded statistics
metadata/writer/maintenance and native-master metrics/limits/contact evidence.
No forced collection, job, evaluator, send, retry, scheduler change or +48h
authority was introduced. Both new stages remain unexecuted and require
separate exact-hash approvals. Complete observation/budget acceptance stays open.

All 48 focused growth/observation tests and the full Munin scaffold pass,
including +24h early rejection on both controller roles and target, previous
proof drift, exact reviewed node acceptance, expired-proof reading with expired
execution rejection, and corruption/scope-expansion rejection. Frozen checks,
source equality and Python/payload compilation pass. The cross-repository
runtime inputs still match the CI-pinned NTP commit.

## Late +6h node/master observations executed — October 23, 2026

Executed the separately approved exact-hash node/master growth checkpoints once,
node first. Both complete read-only captures and protected within-capture
continuity pass. The node was captured at 09:51:32.482 CDT, 17h 43m 04.316s
after the accepted t0 and 11h 43m 04.316s late against +6h. Reviewed and accepted
the late snapshot for its exact master prerequisite without accepting punctual
+6h coverage or inventing a lateness tolerance. Original t0 is unchanged.

NTP service/writer and protected file identities match t0. All four active
streams retain matching writable ntpd descriptors; storage floors, exact
33-plugin selection and fresh genuine maintenance records pass. Endpoint inode
comparison records 321,674 logical bytes and 339,968 allocated bytes of growth,
three new daily stream inodes, and no observed endpoint removal/shrinkage.
Unseen transient file activity remains unexcluded; no complete gross-growth or
storage-budget acceptance follows from those sums. Quiet event-driven protostats
and the bounded process-descriptor race remain recorded.

Munin-node invocation changed since t0 but remains active/stable within this
capture. Aaron confirms routine overnight restarts explain the change. Recorded
that expected-behavior disposition in a separate private addendum, preserving
the reviewed node outcome bytes already bound by the master. No extra restart
diagnostic is required for this expected change.

Master captured at 09:55:27.919 CDT; exact node proof/runtime context and
protected continuity pass. Selected RRDs are fresh, nine selected graph
configurations decode and thresholded native states are ok. Recent complete
scheduled cycles began at 09:40:01, 09:45:01 and 09:50:02, rather than being
three new post-node cycles. Committed contacts and successful submission status
remain unchanged. No new downstream delivery claim is made.

Both one-use receipts are consumed and frozen archives remain unchanged. No
target mutation, forced collection, plugin, job, evaluator, send or retry
occurred. Next prepare separate +24h reviews for October 23 at 16:08:28.166 CDT
and obtain their execution approvals. +48h stays due October 24 at the same
local time. Sustained growth, budget and remaining readiness gates remain open;
no later sample or reminder is scheduled.

## Separate +6h growth reviews sealed in advance — October 22, 2026

Prepared separate one-use node/master +6h archives without target access or
sampling. Reused the bounded repository-owned t0 collector and retained every
accepted boot/service/file identity. Pinned both reviewed t0 archives, captures,
receipts, results and outcomes. The master additionally pins the newly sealed
node +6h archive and requires its reviewed accepted complete capture before
receipt or SSH. The accepted t0 epoch remains 1792703308.1661916.

Controller and remote guards reject observation before October 22 at
22:08:28.166 CDT. Controller rejection precedes receipt creation or transport
and never waits. Expiry is capped by both t0 proofs; the controller reserves
15 minutes, refusing starts at or after October 23 at 15:47:08.376 CDT. Actual
elapsed time and lateness remain findings for review; no tolerance was invented.
Selected master RRDs, cached native limits and committed contact state remain
read-only. New scope invokes no plugins, collection, evaluators, jobs or sends.
No reminder, scheduler change, retry or +24h/+48h authority was created.

The 42 focused growth/observation tests pass, including early rejection on both
roles, changed proof rejection, target-side timing rejection, and the exact
reviewed due-node prerequisite. Both frozen archive checks pass. Execution awaits separate approvals; acceptance requires evidence review. Both
new receipts are absent.

## OBS-02 t0 node/master accepted — October 22, 2026

Executed the separately approved exact-hash v2 node and master read-only stages
once, node first. Reviewed node metadata, all four active stream writer
identities, storage floors, maintenance records, exact 33-plugin selection and
protected before/after continuity. Accepted t0 epoch 1792703308.1661916,
October 22 at 16:08:28.166 CDT (21:08:28.166 UTC). Retained the transient process
descriptor race and quiet event-driven protostats finding without forcing activity.

Master verified that exact reviewed node context before target contact. Complete
capture and protected continuity pass; selected RRD files are present, all nine
selected graph configurations decode and thresholded native states are ok.
Three recent completed cycles predate t0 and establish baseline context only.
Committed contacts and successful submission status are stable. No new send,
delivery claim, target mutation, forced collection, job or evaluator occurred.
Both one-use receipts are consumed; original frozen archives remain unchanged.

The 48-hour sampling baseline is established, not sustained-growth acceptance.
Next checkpoint is +6h on October 22 at 22:08:28 CDT; +24h is October 23 and
+48h October 24 at 16:08:28 CDT. Prepare separate due-time node/master reviews
and obtain new exact-hash approvals. No later sample or reminder is scheduled.
Storage budget, remaining coverage, persistence and final-observation gates stay open.

## Node t0 v1 incomplete; corrected successors sealed — October 22, 2026

Executed the approved exact-hash read-only node t0 v1 once. SSH returned the
collector result successfully, but capture_complete was false with indirect
observation path. Protected preflight was exported; no observations object or
accepted baseline epoch was exported. Complete before/after continuity cannot
be accepted. The read-only collector attempted no target mutation or forced
metric/job/contact/send. Its one-use receipt is consumed. Master v1 was not
invoked and has no receipt because its exact node prerequisite was unaccepted.

Repository source review identifies the defect: mount_record used
/proc/self/mountinfo with a reader that rejects symlinked parents. Corrected it
to `/proc/<collector-pid>/mountinfo` without relaxing the guard or bounds. Added
a real local procfs regression proving the direct path passes while /proc/self
is rejected. Preserved both original frozen archives and their actual outcomes;
no retry or additional target diagnostic occurred.

Sealed corrected node/master t0 v2 reviews, with the master bound to the exact
new node archive and a reviewed accepted capture/epoch before receipt or SSH.
The unchanged 48-hour contract has no accepted start; no checkpoint is inferred
from the failed attempt. Both successor receipts are absent and require new
hash-bound approvals. Do not retarget master v1 or replay node v1.

The 36 focused growth/observation tests and full Munin scaffold pass for the
correction. Both frozen archive checks and working-tree secret scans pass;
the successor archives remain unexecuted.

## Separate t0 node/master growth reviews sealed — October 22, 2026

Prepared executable one-use node and master t0 archives against the selected
48-hour OBS-02 contract. Reused the existing statistics inventory/writer scan
and authenticated observation transport; no target contact or sampling occurred.
Node scope adds allocated bytes/ns timestamps, unique-inode totals, filesystem
capacity/mount identity and active-stream findings to bounded metadata snapshots,
plus actual writer FD identities and existing maintenance/link evidence. It reads
no statistics contents and schedules no later collection. Two immediate metadata
snapshots detect races; they are not the +6h checkpoint or a sustained growth rate.

Pinned the accepted timing-reader correction, genuine producer follow-up and
accepted committed-mail observation as baseline provenance. The corrected reader
is ntp_metrics.py, preserving its accepted bytes and mode. Master scope selects
only nine storage/statistics/job graph families and transport v4/v6/mail, native
cached thresholds/states and committed contact evidence. It performs no HTTPS,
plugin, evaluator, forced collection, cleanup, status edit or send.

The sealed master binds the exact node archive and requires its completed capture
plus reviewed growth_t0_node_accepted outcome, capture/receipt hashes and actual
first snapshot epoch before consuming its own receipt or contacting the master.
Existing pre-t0 samples remain labelled; no eligible cycles are manufactured.
All later checkpoints need fresh due-time reviews. No runtime loop, reminder,
service/timer change, renewal/reboot or automatic budget acceptance was created.
Both archive frozen checks pass; 35 focused growth/observation tests and the full
Munin scaffold pass. Added the growth tests to the existing scaffold/CI entry.
Adjusted only the contact-test baseline to reconstruct inactive authored contact
settings from the now-active canonical mirror; production config/renderer and
all consumed archives are unchanged. Shell syntax, ShellCheck, canonical format
and readonly/local collision checks pass for the test-runner change.
The readiness checkpoint links separate unexecuted reviews for exact-hash approval.

## Growth sampling contract selected and remaining gates reconciled — October 22, 2026

Aaron selected the OBS-02 measurement plan: 48 hours with t0, +6h, +24h and +48h
snapshots; budget 31 days at twice measured peak daily-equivalent gross growth
plus active-file allowance, retaining 10 GiB available-byte and 5 percent
available-inode alert floors. Recorded the decision in the governing statistics
policy and the production observation contract. No t0 sample, live access,
scheduler, reminder, target mutation or new alert test was started or authorized.

The contract accounts for per-inode growth, daily rollover, retention removals,
logical/allocated bytes, new inodes, quiet protostats, other filesystem reserves
and actual elapsed times. Unknown reserves or incomplete growth accounting
remain explicit limitations. Separate one-use node/master checkpoint reviews
must respect existing expiry/receipt controls; do not extend or replay an archive.

Reconciled stale Phase 3 Munin gate wording with accepted expansion, corrected
readers, source attribution, genuine jobs, committed contacts and delivered/native
mail recovery. Retained current-boot node RA/resolver reconciliation, representative
client/access coverage, master source persistence after separately approved
maintenance and final inventory as open. The 48-hour growth window does not
choose a final Phase 3 duration, cadence, tolerances or reset rules. Watchdog/
recovery, sustained hardware health, cron-originated failure mail, recurring/boot
maintenance and battery-retention dispositions remain with their owning gates.
Required ntpviz is Phase 3B; two-node end-to-end acceptance remains Phase 8.
Next prepare bounded t0 read-only node and master reviews without starting them.

## Native mail/limits/status observation accepted — October 22, 2026

Executed the approved exact-hash observation once at 15:07:04 CDT. Capture
completed with exit 0. Protected boot/service/file continuity and empty effective
includes passed; committed state remains accepted, enabled and not pending.
Submission status is valid, stable and successful, last attempted at 14:50:15.
Its schema lacks message identity; timestamp correlation is not exact attribution.
No suppression record exists; its optional absence is not a failure.

Native transport mail sample is 1 at 15:05:13, matching RRD lastupdate, and native
limits state is ok. Completed genuine scheduled cycles began at 14:50:02,
14:55:01 and 15:00:01. RRD AVERAGE data retains an earlier zero, fractional
recovery interval and later one-valued intervals; it is consolidated rather
than individual raw fetch data. Accepted the bounded native mail/current-state
and scheduled-collection evidence alongside operator-confirmed automatic
CRITICAL/OK arrivals. No replay, forced collection/limits/contact, notification,
HTTP request, status edit, service change or target mutation occurred.

The supplied Apprise logs already locate the initial partial-delivery failure
at a Pushover connection error; preserve the controlled problem SMTP 450 result
and separate downstream confirmations. The underlying connection cause and
permanent reliability remain unproven. This observation receipt is consumed.
Reconciled OBS-07's stale deployment wording. Next define representative OBS-02
four-stream growth/budget observation and reconcile coverage/persistence and the
final Phase 3 contract; overall production readiness remains unaccepted.

## Operator Apprise logs identify partial delivery — October 22, 2026

Aaron supplied Apprise API logs for 14:44:01–05 CDT. The request notified three
services: Discord and Mailgun reported success; Pushover ALL_DEVICES reported a
connection error. The API returned HTTP 424 to Mailrise. This establishes
partial delivery for that request and explains how downstream arrival can
coexist with the retained Mailrise failure and SMTP 450 result. Preserve those
results; do not rewrite them as successful submissions.

Requests at 14:45:14, 14:46:04 and 14:50:15 reported success for all three services
and returned HTTP 200. These logs do not identify the underlying connection
cause, prove permanent resolution, or map later requests to exact message IDs.
Retained the supplied facts privately beside the observation as supplemental
evidence. No target contact, retry, API query or service change occurred. The
sealed read-only observation is unchanged/unexecuted; native sample/limits
attribution still awaits its exact-hash approval.

## Read-only mail/limits/status observation sealed — October 22, 2026

Prepared a one-use master observation against accepted activation v3, consumed
problem/recovery v2 and both exact operator delivery confirmations. Pin current
main/helper/gate/marker and protected service/module hashes; export selected
submission/committed/suppression fields, existing cron/update evidence, only
transport mail RRDs, bounded native limits/sample snapshots and classified
limits-log markers. Decode snapshots in memory as munin; invoke no evaluator,
plugin, gate/helper, forced collection, HTTP or SMTP. Existing scheduled
contacts remain enabled and undisturbed. Missing or racing evidence remains a
finding, not a retry. No target contact occurred during preparation.

Aaron supplied matching Mailrise log evidence: Apprise API error 424 and
notification failure for the controlled problem recipient, which fits his
stated notification-address policy. Preserve it alongside the confirmed
arrival and SMTP 450 result. The log timezone and failed backend destination
remain unverified; partial delivery is a possibility, not an established cause.
No container/API/provider investigation was added to this sealed scope.
The readiness checkpoint links the unexecuted exact-hash review for approval.

## Automatic transport recovery received — October 22, 2026

Aaron supplied the automatic Munin OK: J1-SVMF/ntp_transport_j2 notification,
with warning, critical and unknown fields all none, after supplying the
transport CRITICAL mail-field notification. Recorded both as operator-confirmed
downstream arrivals. This establishes an observed automatic CRITICAL-to-OK
notification sequence. No extra send, target read, status reset or mutation
occurred. The SMTP 450 discrepancy and native limits/RRD sample attribution
remain open for the scoped read-only observation review.

## Contact activation accepted; exact tests received with SMTP discrepancy — October 22, 2026

Executed approved exact-hash activation v3 once. Publication reached prepared,
all six before and six after verified HTTPS checks passed, commit was accepted,
and repository reconciliation passed. The reviewed eight j2 NTP graph contacts
and J1-SVMF transport contact are enabled through the durable gated marker.
The commissioning proof was handled by the qualified narrow successor, with
no manual normalization or commissioning replay. No same-bundle inspection
was needed; post-commit changes require separate authorization.

Executed approved problem v2 once. The remote sender attempted the exact sealed
payload, received SMTP 450 failed to send notification, and recorded failure
status. Aaron supplied the exact downstream Apprise problem notification.
Recorded an operator confirmation bound to message/archive/consumed receipt;
do not overwrite the submission failure or retry the send.

That confirmation satisfied the approved recovery prerequisite. Executed
recovery v2 once: SMTP submission and genuine success status passed. Aaron
supplied the exact downstream recovery-test notification; recorded its separate
bound operator confirmation. Both controlled payloads are delivered by operator
confirmation, while problem SMTP acceptance remains failed.

Aaron also supplied an automatic CRITICAL J1-SVMF/ntp_transport_j2 notification
with critical field mail. Preserve that as downstream evidence; neither its
cause nor a current scheduled recovery is established. Next prepare a scoped
read-only master contact/limits/status observation review. No forced limits,
status reset, retries, unreviewed target reads or restoration occurred.

## Proof-preserving contact successors qualified and sealed — October 22, 2026

Qualified a narrow exception for the observed commissioning proof relationship,
without weakening other authored-file link checks. Pin proof device/inode,
size, mtime and hash plus exact root:root 0644 metadata; allow two links only
while main shares it, then require one. Never write/unlink/normalize the proof.
Restore changed main from saved bytes as a separate root:root 0644 single-link
file; preserve the original relationship if replacement never occurred. Foreign
proof edits or extra links hold recovery. The completed diagnostic and its
receipt/result/spec/capture/outcome are frozen provenance in each successor.

All 16 native systemd/gate/sender cases and 28 native limits cases pass with
unchanged final source inputs and all seven pinned native module hashes.
Qualification corrected two test-only assumptions: pre-replacement loss retains
the original pair, and hardlink tests must use the container's same filesystem.
Full scaffold and focused offline scope tests passed. Sealing initially rejected
an over-permissive local outcome record; tightened that controller-only record
to 0600 without changing its content, then sealed activation v3 and problem/
recovery v2. All frozen checks pass. Exact CRLF payloads and previews match the
prior approved test bytes; new dependencies/hashes still require approval.
No successor receipts, production contact/mutation or external sends occurred.
Contacts remain disabled. The readiness checkpoint links the three unexecuted
reviews; recovery testing still needs explicit downstream problem confirmation.

## Contact metadata diagnostic confirmed retained proof hardlink — October 22, 2026

Executed the approved exact-hash read-only metadata diagnostic once. Capture
completed with exit 0. Main config and commissioning config-proof share the same
device/inode and hash, with nlink 2: the sole failed activation predicate.
Both names retain expected root:root ownership, mode 0644 and content hash.
Repeated metadata and protected service/file continuity passed. No target
mutation occurred; contact helper/gate/control/status paths remain absent.
Contacts remain disabled; both controlled tests remain unexecuted and unsent.
The diagnostic receipt is consumed. Next qualify a provenance-bound successor
preserving the retained proof and restoration, then seal new activation and
dependent send reviews. No manual normalization, arbitrary link-check waiver,
activation replay or send was performed or authorized by this diagnostic.

## Approved contact activation rejected at metadata preflight — October 22, 2026

The user approved activation v2 and both separate controlled-message reviews.
Verified all three archive hashes and frozen local inputs before executing
activation once. Six verified IPv4/IPv6 HTTPS checks passed. The detached worker
rejected `/etc/munin/munin.conf` metadata during preflight, before owning contact
worker state or publishing config/helper/gate/status payload. Its error labels
the file but not the failed uid/gid/mode/nlink predicate. The approved root
launcher created audit staging and the transient guard; no service/package or
schedule correction occurred. Do not claim the precise metadata cause yet.

Consumed the expressly approved same-bundle read-only inspection once. It
reported preflight-failed, accepted false, contacts_enabled false and absent
gate-control directory. Both activation/inspection receipts are consumed;
privileged frozen inputs remain intact. No mutation replay or manual metadata
normalization was attempted. Both approved test sends remain unexecuted with
no send receipts because their activation prerequisite failed. No external
notification was sent and no delivery confirmation is due.

Prepared/frozen-checked a separate read-only contact-config metadata diagnostic.
It reports numeric ownership/mode/link count, hashes and inode/device for the
main config and fixed retained commissioning proof, plus bounded lstat metadata
for contact destinations/parents. It exports no config/source/status contents,
repeats protected continuity/metadata checks and invokes no parser/plugin,
limits/update/job, service/timer mutation, correction or message. A retained
proof hardlink is a source-derived hypothesis, not a live finding. Focused tests
exercise real local hardlink metadata, no-follow behavior and rejection of
broadened predicates. The diagnostic itself needs its new hash approval before
target contact. Corrected activation and dependent sends require new qualified
inputs/hashes/approvals. The readiness checkpoint retains this gate.

## Dedicated contact execution paths qualified and sealed — October 22, 2026

Implemented a separate contact installer/restorer, committed-marker gate and
exact-payload one-use sender. The commissioning installer is neither selected
nor replayed; only repository launch/lock/timer mechanics are reused. Preserve
the operator's repository stanza placement with its distinct before hash.
All nine selected graph origins remain explicit; generic metrics inherit none.
Production contacts remain disabled. No production target was contacted and
no external notification was sent during preparation.

The gate starts disabled and first permits a native send only after a durable
committed decision and hash-bound marker publication. Actual pre-commit calls
exit 75, retain suppression evidence and prevent commit. A lost committer after
the decision remains committed-disabled for inspection; automatic recovery
does not undo or complete that decision. Uncommitted rejection/loss restores
only matching authored bytes/inodes with an independent current-boot guard;
foreign config/helper/state and real submission/suppression evidence survive.
No cron/service/schedule, package, collection, limits, job, network or RRD change
is included in the production operation.

Thirteen real native systemd cases pass against unchanged final inputs,
including interrupted publication, actual suppression, idempotent restoration,
worker/controller loss, foreign state, preflight drift, commit loss and
ambiguous SMTP acknowledgement. All seven protected native module hashes match
accepted production provenance. The 28 native limits cases pass with the gated
candidate. Isolated loopback SMTP proves exact wire bytes and consumed-receipt
replay rejection; it does not prove production Mailrise or downstream delivery.
The full scaffold suite also passes.

Sealed and frozen-checked `munin-contacts-activate-20261022-v2`,
`munin-contacts-problem-20261022-v1` and
`munin-contacts-recovery-20261022-v1`. None is executed. Unsealed activation v1
was rejected because qualification initially covered four of seven pinned
modules; its failed proposal is retained, not offered for execution. Earlier
review-only drafts remain archival. Native setup/binding failures were corrected
before final qualification; no failed proof was used to seal execution.

Each controlled send has its own exact CRLF payload and local/remote fsynced
one-use receipts, with no retry after timeout or uncertainty. Recovery requires
explicit operator acknowledgement bound to the exact problem archive, message
and consumed receipt. Next obtain separate execution approvals in order:
activation, problem, confirmed problem receipt, recovery. Genuine scheduled
activation and both downstream receipts remain open; other readiness gates
remain unchanged. The readiness checkpoint links all three executable reviews.

## Separate contact activation and delivery review drafts — October 22, 2026

Prepared local review-only proposals for contact activation/conditional
restoration and exact-message delivery. No target was contacted, no production
file changed and no message sent; contacts remain disabled. The active main
candidate preserves the operator's repository stanza placement. Parsed
directives match accepted production before rendering despite different byte
hashes. Both exact before-to-candidate diffs are retained privately.

The proposal retains global/j2 contacts none and selects exactly eight NTP
graphs plus master transport. Accepted native module hashes and real in-memory
parsing of production/repository baselines and active/inactive candidates
passed in the existing network-disabled Podman image. This proves parsing,
not contact activation or recovery. Prior native limit/contact qualification
remains separate evidence.

Prepared exact CRITICAL and OK recovery test emails with explicit test labels,
fixed headers, reviewed routes, no attachments and distinct payload hashes.
Each future send needs its own exact-message approval, consumed receipt, one
attempt without retry, and Aaron's downstream receipt confirmation. No synthetic
submission success is created by preparation.

Both proposals explicitly remain non-executable. The commissioning transaction
forbids contacts; a dedicated guarded contact installer/restorer and one-use
sender still need implementation and qualification. The first possible ordinary
scheduler send must be part of the qualified publication/commit boundary;
rollback cannot recall submitted messages. Next complete those execution paths
and seal new executable reviews. Review-only archive hashes authorize no live
action. The readiness checkpoint and contact review procedure retain this hold.

## Timing reader correction and scheduled master acceptance — October 22, 2026

Executed the approved `munin-generic-timing-20261022-v2` once. The guarded
reader correction committed and reconciled at 11:35:57 CDT. Both complete
post-change source-bound IPv4/IPv6 probes passed for all 33 plugins, separated
by 305 seconds. Both timing-health flags passed the full-precision checks;
raw seconds remained intact without misleading native critical directives.
Twelve before/after verified HTTPS continuity requests passed. Commit disarmed
the independent recovery guard; no restoration was needed. Only munin-node
was briefly stopped/started; protected NTP/GPS and configuration checks passed.

After waiting locally, executed the separately approved
`munin-timing-master-acceptance-20261022-v1` once at 11:54:45 CDT. Native
11:40/11:45/11:50 cycles completed with cron provenance and both node finishes.
All twelve exact health/timing GAUGE RRDs are fresh with three finite post-commit
300-second samples each. Both new flags are 1. Current selected offset is
0.0000595 seconds and jitter 0.0000124 seconds. Historical pre-creation unknowns
remain visible. All ten verified dual-stack HTTPS resources passed, including
both day PNGs; numeric freshness is independently established by the RRDs.
Protected continuity, contacts-none bytes, native modules and empty effective
includes passed. No collection, limits, job, plugin or notification was invoked
by the master capture.

Private outcomes retain both hashes, consumed receipts and capture bindings.
Do not replay either operation. Contacts remain disabled; no contact helper or
active definition was installed. Next prepare separate guarded contact
activation/restoration and exact-message problem/recovery delivery reviews.
Sustained storage budget, client coverage, source/client persistence and final
observation remain open in the readiness checklist.

## Guarded timing correction qualified and reviews sealed — October 22, 2026

Extended the existing repository transaction with a closed reader-only timing
role. It changes one root-owned 0644 module, preserves all 33 links/settings,
briefly stops/starts only munin-node, pins its accepted startup guard and uses
the existing independent 600-second recovery. Companion master probes require
both new flags healthy and preserve raw seconds configuration across two warm
passes separated by 305 seconds, with existing dual-stack HTTPS continuity.
No contact helper/definition or master configuration mutation is included.

Seventeen actual native systemd cases pass against final source bytes: the
original nine plus eight reader-specific commit/recovery, worker/controller
loss, foreign file/link/settings preservation and preflight rejection cases.
Completed recovery is idempotent and cannot restart the node again on a later
guard. Nine closed-scope/prerequisite rejection checks also pass. Installed
native update code requests plugin configuration in ordinary polling; no forced
master collection is introduced. Native timing/contact semantics retain their
separate 28-case acceptance.

Sealed and checked the unexecuted node review `munin-generic-timing-20261022-v2`
and master-only `munin-timing-master-acceptance-20261022-v1`. Unexecuted node v1
is explicitly superseded. The master review requires this exact node archive's
accepted/committed/reconciled result before contact and derives its actual
commit cutoff as hash-bound runtime context. It reads twelve exact RRDs and ten
verified HTTPS resources after three eligible genuine scheduled cycles; it does
not invoke update, limits or plugins. Later read-only successors can reuse an
accepted commit without repeating its mutation.

Preparation and isolated qualification contacted no production target and sent
no message. Production reader/contacts remain unchanged and disabled. Next
obtain separate exact-hash execution approvals, execute node v2, then master
acceptance only after sufficient real post-commit cycles. Contact activation,
exact-message delivery, sustained budget, coverage/persistence and final
observation remain later gates. The readiness checklist retains both reviews.

## Timing precision and contact scope corrected in repository — October 22, 2026

Implemented the correction candidate without production target contact. The
reader now evaluates inclusive ±5 ms offset and 0–1 ms jitter at full available
precision, exposing two health flags with native critical 1:1. Unknown queries
leave both flags U. Existing timing series retain names, raw values and seconds;
misleading native critical directives are removed. Plugin/graph selection is
unchanged; two ntp_health RRD fields are added.

The future contact candidate now defaults globally and on j2 to contacts none.
Only eight explicit NTP limit graphs and J1-SVMF transport select the contact;
the helper uses that exact graph scope. Generic statistics remain collected,
and neither unrelated hosts nor unselected master graphs inherit the contact.
The profile also reflects the already accepted genuine producer installation.

The corrected candidate passed 28 real native 2.0.73 cases in the existing
pinned network-disabled image with matched module hashes. Exact boundaries,
unknowns, state transitions, suppression, per-message pipes and actual candidate
inheritance passed. Eight NTP and one transport message were captured locally;
generic and unrelated/unselected origins invoked no contact. No SMTP/status
function, production message, service or configuration action occurred.

The correction manifest records repository source hashes and accepted deployed
baselines separately. Production retains its previous reader and disabled
contacts. Next qualify guarded coordinated node/master update and recovery,
then seal new deployment reviews. Fresh two-field collection/serving must be
accepted before separate contact activation and exact-message delivery reviews.
Prior receipts cannot replay. Other readiness gates remain in the checklist.

## Native master maintenance consumption accepted — October 22, 2026

Executed the separately approved `munin-master-maintenance-observation-20261022-v1`
once. Controller/SSH exit 0, complete capture at 10:28:57 CDT, unchanged protected
continuity, empty effective includes and matching four native module hashes.
Accepted contacts-none bytes remain installed. The receipt is consumed.

Both real maintenance evidence fields are 1. All four exact RRDs are fresh;
retention/reporting ages are numeric and agree with the sealed genuine producer
completion epochs. Six finite 300-second samples per field and the lastupdates
support bounded monitoring consumption. Native cycles at 10:10/10:15/10:20 CDT
have matching cron/update and node/master/global finishes. All ten verified
IPv4/IPv6 HTTPS requests passed, including both maintenance PNGs. Consolidated
samples do not attribute an individual raw fetch.

This closes the initial producer-to-master observation gap for OBS-01/OBS-03 and
the maintenance-field portion of OBS-07. It does not accept ongoing recurrence,
corrected limits or delivered alerts. Fresh module hashes confirm applicability
of the known native timing-precision defect. The candidate graph/contact scope
mismatch remains unresolved. Contacts stay disabled.

No job, update/limits/contact/plugin invocation, service/configuration/network
change or message occurred. Private outcome files retain acceptance and raw
capture references. Next prepare the coordinated full-precision timing-health
correction and explicit contact scope before requalification and separate
exact-message delivery reviews. Growth/storage, coverage/persistence and final
observation gates remain open in the readiness checklist.

## Native limits/contact blockers characterized — October 22, 2026

Ran the installed native 2.0.73 engine in the existing pinned local Bookworm
image with networking disabled and read-only source/root. Four native module
hashes matched the accepted master capture. Fourteen cases passed with real
native state/evaluation and local-only contact capture: state transitions,
unknown/stale handling, repeat suppression, contacts-none and separate message
pipes work as characterized. This involved no production target contact or
message delivery.

Qualification exposed two activation blockers. Native two-decimal formatting
makes 4 ms jitter healthy against the intended 1 ms seconds threshold, and
makes the inclusive ±5 ms offset boundary critical. The candidate host-wide
contact also exceeds its helper's original graph allowlist; a df alert is
rejected. Keep contacts disabled. Recommended next correction preserves raw
seconds plots while adding full-precision threshold-health flags, and selects
an explicit contact graph scope. No live payload correction was applied.

Prepared and locally checked `munin-master-maintenance-observation-20261022-v1`
for four exact maintenance RRDs, native scheduled evidence, two dual-stack job
graphs, native module pins and empty effective includes. It needs its own
exact-hash execution approval; current master maintenance consumption remains
unobserved. The readiness checkpoint and monitoring qualification report
retain the findings, correction gate and independent observation review.

## Canonical source and genuine producer follow-ups accepted — October 22, 2026

Both separately authorized sealed inspections ran once, with controller/SSH
exit 0, complete captures and unchanged protected continuity. Receipts are
consumed. The node retained the exact 33-plugin expanded selection.

At 09:55 CDT, both protected schema-1 records were valid/fresh: retention
completed at 00:45:58 CDT, reporting at 05:30:03 CDT. Reporting matches its root
cron event; retention's rule-specific completion correlates with timer/unit
events. The filtered journal omits logrotate verdict labels, so global unit
success is not accepted. Genuine rule completions and bounded scheduled
correlation are accepted from records and pinned producers together.

The passive master capture ran 09:55–10:01 CDT (360 scans). Actual canonical
sockets used 10.1.3.83 -> 10.1.0.51:4949 during the 09:55 and 10:00 cycles.
Socket ownership reached munin-update, munin-cron and the pinned cron daemon;
matching native starts/finishes corroborate both cycles. Two transport-plugin
sockets were separately identified and excluded from canonical evidence.
Accept actual canonical IPv4 source attribution. No job, probe, update/limits
invocation, message, configuration or service action was performed.

Private `outcome.md`/`outcome.json` under `munin-canonical-source-20261022-v1`
and `munin-producer-followup-20261022-v1` retain the scoped conclusions. Next
qualify native limits/contact transitions, and prepare read-only master
observation of maintenance evidence/age consumption. Contacts stay disabled;
exact-message delivery, sustained budget, coverage/persistence and final
observation remain separate gates. The readiness checklist owns the resume point.

## Read-only monitoring follow-ups prepared — October 22, 2026

Resumed the readiness checkpoint with a separate passive native-master source
attribution review and an independent expanded node/producer follow-up. The
master scope samples existing canonical-endpoint TCP sockets, matched process
ownership/ancestry and native scheduler evidence for six minutes. It invokes no
collection, probe or maintenance job; contacts remain disabled. Sampling misses
and ambiguous provenance remain inconclusive, with no automatic acceptance.

The producer follow-up inspects actual rule-specific records and scheduler
provenance after the October 22 retention/reporting schedules; elapsed time is
not success evidence. Both new reviews require their own exact-hash approval.
Preparation performs no target contact and consumes no historical receipt.
After accepted evidence, qualify native limits/contact transitions before
separate exact-message delivery reviews. All other readiness gates remain open.

The [architecture plan](docs/ntp-architecture-deployment-plan-v1.0.md) owns
approved design and acceptance criteria. [OPERATIONS](docs/OPERATIONS.md) owns
the reproducible procedure. This history records milestones, deviations,
observations and the next deployment gate. Entries do not authorize live action.

## Current deployment state

Last reconciled: October 21, 2026, including the approved producer/node outcomes
below. Earlier baseline facts are retained observations, not newly inspected here.

| Component | Accepted state | Still pending |
| --- | --- | --- |
| Rebuilt node | Former j1-svntp1 renamed j2-svntp1; spare-card first boot accepted | Full hardware/time/network acceptance |
| OS/access | Debian 13 Trixie, aarch64, kernel 6.18.50+rpt-rpi-v8; earlier network acceptance and latest dual-stack boot/client checks passed | Full current-boot RA/resolver/egress reconciliation; Wi-Fi disablement unproven |
| Foundation | 701 accepted foundation package records, including RTC utility, Webmin and mail dependencies; additional Munin packages are now retained after contained node failure | Capture current inventory before any new continuation; do not reuse the old 701-package pre-install pin |
| Source candidate | GPSD 3.27.5 and NTPsec 1.2.5; mDNS-enabled build, native installation and runtime prerequisites accepted; 159-entry manifest | Preserve accepted source and installation records |
| Runtime | All-source startup, saved-drift restart, warm reboot/RTC initialization, convergence, post-reboot clients/discovery and leap-maintenance activation accepted | Remaining per-node production gates and final observation |
| Reporting and management | Needrestart policy installed, microcode checking disabled; Webmin local HTTP/configuration checks passed and operator confirms ama login over IPv4/IPv6; mail transport, both synthetic delivery routes and daily reporting activation accepted | Webmin temp-storage suitability and controller exposure, first scheduled needrestart run and cron-generated failure-mail acceptance, Munin and hardware-watchdog acceptance |
| Monitoring | Genuine producer hooks installed/accepted; classifier correction and guarded node runtime accepted with all nine plugins, both literal TCP paths and NTP continuity; guarded native master commissioning committed/reconciled; expanded 33-plugin node/master committed/reconciled; three expanded scheduled cycles, 280 fresh RRDs and all 120 verified HTTPS checks accepted | Actual maintenance records, canonical source attribution, limits/transitions, client coverage/persistence and delivered alerts |
| Optimizations | OPT-001 through OPT-007 reviewed offline; Phase 3A and proposal register added | Accepted live timing/antenna/network baseline before any optional experiment |
| Primary | Preserved during standby rebuild, including shared antenna power | Its own fresh inspection and later separately approved rebuild |

The current accepted source stage is
`/home/ama/.ntp-source-build-mdns-20261012-v1`; the earlier v5 stage is preserved.
User-managed passwordless sudo for ama remains in place; its removal is an
end-of-project operator action. No cleanup here changes it.

## Repository checkpoint — October 21, 2026

Preserve the committed-source checkpoint for accepted DNS/network prerequisites,
expanded 29-generic/four-NTP monitoring and the bounded three-cycle/all-graph
observation below. Production actions and their exact consumed approvals remain
recorded in private evidence; this publication checkpoint authorizes no new live
change, replay, cleanup or notification.

Resume with scoped read-only canonical collector TCP source attribution, then
native limits/contact-transition qualification and separate exact-message delivery
reviews. Keep contacts disabled. Genuine producer follow-up remains after the
October 22 retention/reporting schedules plus completion time; inspect actual
records/provenance rather than inferring success. Sustained statistics budget,
client coverage, persistence, final observation and later separate-host ntpviz
remain in the [readiness checklist](docs/PRODUCTION-READINESS.md).

## Expanded scheduled collection and all graph families accepted — October 21, 2026

Both approved expanded observations completed with controller/SSH exit 0 and
unchanged protected continuity. Node capture at 19:13:59 CDT verifies the exact
33 enabled root-owned links. Retention and reporting success records remain
absent, and no matching scheduler events were captured; producer completion
and provenance remain unaccepted. The next retention trigger observed is
October 22 at 00:45:39 CDT; reporter configuration is 05:30 America/Chicago.
Allow completion and inspect records under a new read-only review. A future
schedule, old test delivery or global timer state cannot establish job success.

Master capture at 19:14:41 CDT accepts three genuine expanded collection cycles
at 19:00, 19:05 and 19:10 CDT, correlated with actual cron and both node/global
finishes after finalization. All 56 j2 graph families and master transport are
covered: 280 RRDs, no missing fields, all latest updates about 268–281 seconds
old at capture. Required finite fields contain values at the reviewed three
300-second sample timestamps. Only maintenance ages and disabled mail status
are null; both transport values and query_ok/synced/pps_selected remain 1.
Consolidated averages do not prove exact raw fetch timing or TCP attribution.

All 120 hostname/CA/leaf-verified HTTPS checks passed over both literal IP
families: 114 PNGs, four HTML pages and two CSS responses. All diskstats device
subgraphs/overviews are included. df and df_inode each have six recent native
field files, matching accepted deployment counts; actual filenames are retained.
No production configuration, service, job, RRD update or notification was invoked.

Next: prepare scoped read-only canonical collector TCP source attribution,
qualify native limits/contact transitions, and separately preview/approve exact
problem/recovery delivery tests. Keep contacts disabled. Producer follow-up
after the October 22 schedules, client coverage/persistence, sustained statistics
growth/storage budget, final observation and mandatory later separate-host
ntpviz remain open. Both inspection receipts are consumed; no replay. See the
[node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-expanded-node-observation-20261021-v1/outcome.md),
[master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-expanded-master-observation-20261021-v1/outcome.md)
and [readiness checkpoint](docs/PRODUCTION-READINESS.md), including OBS-01/03/07.

## Expanded observations prepared; stanza intent confirmed — October 21, 2026

The operator approved preparation of separate read-only node/producer and native
master observations, keeping alerts disabled. Both new one-use reviews are sealed
and unexecuted, with target contact still requiring their exact-hash approvals.
Preparation used retained committed expansion/native qualification data only.
All 56 accepted j2 graph names and the master transport graph are covered;
nested diskstats CGI paths and native hyphenated RRD names are handled explicitly.
Fixed field names/types are pinned. Filesystem mount fields are dynamic: df and
df_inode reported six each during deployment, so observation retains current
RRD names/timestamps and stale history for membership review rather than treating
nine-field isolated qualification mounts as today's required set.

The three-cycle cutoff is conservatively after finalization's controller
completion. Older initial-selection cycles cannot qualify. Require actual
consecutive cron/update evidence, per-field RRD freshness and all selected
IPv4/IPv6 HTTPS graphs; no synthetic updates, job invocation, waiting loop,
limits transition or notification is authorized. Actual producer success and
scheduler provenance remain separate from collection and delivery acceptance.
The [observation procedure](/home/aaron/code/homelab-monitoring-observability/Munin/docs/ntp-expanded-observation.md)
links both new reviews and the readiness checkpoint retains all other gates.

The operator also confirmed the main-config stanza was moved intentionally for
human readability with no code/directive change. The retained comparison found
identical active lines grouped by section. Preserve the readable repository
layout and production's accepted configuration; document their byte difference
as intentional presentation, not an unexplained functional defect. No layout
synchronization or main-config deployment was performed or authorized here.

## Expanded generic monitoring deployed and reconciled — October 21, 2026

Executed all three approved v2 stages in order. Each controller completed with
exit 0; accepted, committed and repository-reconciled are true. Compatibility
verified the inspected two-link baseline and exact retained commissioning proof,
then atomically replaced the live transport pathname. Node expansion added the
24 reviewed links and expanded settings through a guarded Munin-node restart.
All 29 generic readers retain munin:munin; only ntp_statistics/jobs retain root.
Protected NTP/GPS inputs and service continuity passed. Master finalization
requires exactly the expanded 33-plugin selection without a daemon restart.

The node seeded both actual source-bound families, waited 305 seconds and passed
warm full config/fetch in 7.92/8.06 seconds, within 25 seconds per family.
query_ok/synced/pps_selected and existing verified dual-stack HTTPS passed.
Finalization passed both expanded protocol families and HTTPS before/after.
Canonical transport, node settings and profile mirrors reconciled. The main
master configuration was preserved. Historical proofs and ordinary RRD/plugin
state remain retained; every execution receipt is consumed and cannot replay.

Next: prepare separate read-only expanded node/producer and master observations,
first extending coverage beyond the original graphs to every selected generic
and NTP graph family, including device-specific diskstats. Require three genuine
expanded scheduled cycles, fresh canonical RRDs and all selected dual-stack
HTTPS graphs. Existing initial-selection observations and deployment probes do
not close those gates. Both maintenance-job ages remained unknown at deployment;
require genuine records/provenance, never infer scheduled success from time.
Canonical collector source attribution, limits/transitions, delivered alerts,
client coverage, sustained storage/growth, persistence and final observation
remain open. Contacts stay disabled. See the
[final outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-expanded-20261021-v2/outcome.md)
and [readiness checkpoint](docs/PRODUCTION-READINESS.md).

Main-config mirror bookkeeping remains open: repository `Munin/master/configs/munin.conf`
differs from the pinned production file by j2-svntp1 stanza placement and
whitespace. Active lines grouped by section match in the retained local
comparison; byte-for-byte equality does not. Preserve the local edit pending
explicit reconciliation. Production's main configuration remained pinned
throughout these stages; no main-config deployment occurred.

## Transport hard-link baseline reconciled; v2 successors sealed — October 21, 2026

Approved read-only metadata inspection completed with controller/SSH exit 0,
unchanged protected continuity and identical repeated target metadata. The
transport hash matches the accepted baseline, root:root owns it, mode is 0755,
and link count is 2. Only the single-link predicate caused compatibility v1's
preflight failure. The original installer retains a hard-link publication proof;
the inspection did not independently read that proof.

Corrected compatibility requires the inspected target inode and verifies the
exact retained proof's hash, inode, owner/mode and link count at preflight.
Publication replaces only the live pathname, retaining the historical proof.
New/restored sources have one link; recovery restores bytes/ownership/mode,
without recreating shared linkage to the historical proof. Foreign proof drift
holds recovery. No production correction, restart or expansion was performed.

Nine native Munin/systemd cases passed against current source, including real
two-link master baselines, independent timer recovery after controller loss and
foreign-proof preservation. Three v2 successors are sealed with updated
predecessor hashes; each is unexecuted and requires new exact-hash approval.
Compatibility v1 remains consumed; its unexecuted dependents are superseded.
The [deployment procedure](/home/aaron/code/homelab-monitoring-observability/Munin/docs/ntp-generic-deployment.md#sealed-execution-order)
links all three reviews; the [readiness checkpoint](docs/PRODUCTION-READINESS.md)
retains scheduled collection, graphs, genuine records, source attribution,
limits/delivery and other independent gates.

## Generic compatibility execution stopped at preflight — October 21, 2026

The operator approved all three sealed generic-expansion stages in order.
Compatibility v1's controller completed with exit 1; SSH returned 0 with a known
`preflight-failed` result, `update target baseline changed`. The target-file
check compares SHA-256, mode, uid, gid and link count without identifying which
predicate failed. No transport publication occurred; accepted, committed and
repository-reconciled are false. Transaction staging/logging is retained; no
recovery was reported. The consumed execution must not be replayed.

Before apply, both source-bound IP families completed all nine selected plugins
and six existing HTTPS HTML/CSS/PNG responses passed. Generic fields were
numeric; the two maintenance-job ages remain unknown. These checks do not
accept expanded graphs or scheduled collection. Node expansion and master
finalization were not submitted because compatibility did not commit.

Next: prepare a scoped read-only transport metadata/hash inspection, reconcile
the baseline, then seal successors with correct predecessor bindings. Preserve
the existing production selection and disabled contacts. See the private
[outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-compatible-20261021-v1/outcome.md)
and the durable [readiness checkpoint](docs/PRODUCTION-READINESS.md).

## Guarded generic update/recovery qualified; three stages sealed — October 21, 2026

Implemented repository-owned node/master update continuations using the existing
exclusive-lock, detached-worker and independent-timer transaction machinery.
Node updates own only 24 links and the expanded settings; NTP/GPS are untouched.
The original package unit, effective startup drop-in and permit are pinned before
the restart. Master stages atomically replace only the existing transport source,
with no restart, main-config/settings change or CGI refresh. Publication records
the temporary inode before rename; restoration requires matching authored
inode/hash and verified backup, and preserves foreign file/link drift.

Final [native qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-update-qualification-20261021-v3/qualification.json)
passes all eight cases: node/master commit, ordinary restoration, node worker
SIGKILL after publication, master controller loss, foreign link/file and
preflight drift. Actual independent systemd timers restored uncommitted changes;
delayed guards preserved commits. The running master daemon saw new plugin
source without restart. Tests used actual Trixie 2.0.76 bytes/Bookworm Munin,
networking disabled and workspace read-only. Twenty-second local guard tests
qualify the same machinery; production guards are 600 seconds. No production
timing/routing or NTP data is claimed from local cases.

Three reviews are sealed and unexecuted, each requiring separate exact-hash
execution approval in order:

- [Master compatibility](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-compatible-20261021-v1/review.md)
  / [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-compatible-20261021-v1/sealing.json:1).
- [Node expansion](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-node-20261021-v1/review.md)
  / [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-node-20261021-v1/sealing.json:1).
- [Master finalization](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-expanded-20261021-v1/review.md)
  / [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-expanded-20261021-v1/sealing.json:1).

Each later stage requires its predecessor's accepted/reconciled local result and
committed private root receipt. Node acceptance includes actual source-bound
seeding, 305 seconds of genuine elapsed time and complete warm native protocol
over both families before commit; qualification state is never copied. All stages
include independent dual-stack HTTPS continuity. Accepted source/settings/profile
mirrors synchronize conditionally after committed readback; concurrent repo
edits are held. Source aliases let offline checks follow the accepted selection
without hardcoding nine after future synchronization.

No new production contact or mutation occurred while preparing these stages.
The selected production profile remains nine plugins; contacts remain disabled.
The readiness checkpoint now starts with compatibility approval/execution.
Scheduled expanded graphs, genuine job records, actual canonical-source
attribution, limits/delivery, clients, growth/persistence and later ntpviz remain open.

## Native generic v2 accepted; coordinated candidates prepared — October 21, 2026

Approved [v2 execution](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v2/outcome.md)
completed with controller/SSH exit 0, a complete 334.20-second capture and
unchanged service identities, all 71 protected hashes and production selection.
The receipt is consumed; isolated stage/state remains retained. No package,
production plugin, service, schedule, NFS/radio policy or master change occurred.

All 33 proposed instances worked: 29 generic and four NTP readers. Both NFS
proc3/proc4 counters are present; no reference generic graph group is omitted.
Individual config/fetch took 13.14 seconds; after a genuine 305-second wait,
concurrent full workloads took 15.50/15.33/15.33 seconds within 25 seconds.
All generic warm fields were numeric. Only the already-pending maintenance-job
ages remained unknown. All three health samples retained query/sync/PPS success.
Native diskstats state/readback passed at munin UID/GID 103/106, mode 0600, with
51 numeric fields for loop0/mmcblk0/zram0 and four overview families. Temperature,
CPU frequency, Ethernet and Wi-Fi counters worked without new root privileges.
Wi-Fi speed metadata is unavailable as munin; preserve that optional metadata
limitation without root escalation or radio activation.

The [candidate manifest](../../homelab-monitoring-observability/Munin/node/profiles/ntp/generic-expansion.candidate-manifest.json)
binds the full selection, expanded least-privilege settings and separate
compatible/final-expanded transport sources to the accepted capture. Offline
protocol tests reject partial/superset sets and correct self-referencing CDEF
field handling. Both candidates parsed all real captured warm outputs offline
over the two simulated family bindings. That accepts parsing only, not actual
TCP or master scheduling. Production transport/config mirrors remain unchanged.

Next finish/qualify guarded existing-node/master update continuations and their
owned-file recovery, then seal ordered deployment reviews. Native qualification
bypassed systemd-property simulation; daemon confinement, actual source-bound
protocol, real scheduled RRD/graph freshness and per-source diskstats warm-up
remain deployment acceptance. Genuine maintenance completion, delivered alerts,
clients, sustained growth, persistence and mandatory later ntpviz remain open.
The readiness checkpoint and coordinated draft retain this resume point.

## Native generic v1 stopped before staging; corrected v2 sealed — October 21, 2026

Approved [v1 execution](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v1/outcome.md)
returned controller exit 1 and SSH exit 0: the protected reader rejected the
normal /proc/net alias before staging or plugin invocation. All 71 pinned
files, native 2.0.76-5 package versions, dependency-command files and Perl module
loads passed. Timeservice and munin-node identities, production links/settings
and protected bytes remained unchanged. No qualification stage/state was
created, no restart or restoration occurred, and the one-use receipt is consumed.
NFS capability and native plugin/output/state/runtime acceptance remain pending.

Corrected the repository-owned collector to read only the current worker's
/proc/PID/net/rpc/nfs, retaining general symlink rejection. Eleven offline
contracts pass, including actual current-process procfs ancestry. The
[v2 review](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v2/review.md)
is separately sealed to its
[SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v2/sealing.json:1).
No successor contact/execution is authorized yet. The readiness checkpoint now
requires v2 approval/execution and review of its findings before coordinated
deployment implementation/sealing. Frozen v1 artifacts remain unchanged.

## Native generic qualification sealed; coordinated deployment drafted — October 21, 2026

Prepared the [qualification review](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v1/review.md),
bound to [its archive SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v1/sealing.json:1).
No live execution or new target contact. This is scoped native qualification
with isolated staging/state writes, not a read-only inspection or deployment.
All selected installed package/helper bytes are pinned against the approved
2.0.76-5 packages. Generic readers run munin:munin; the two existing NTP root
readers retain root. Capture actual dependencies and NFS markers, individual
config/fetch, a genuine 305-second diskstats warm-up, three concurrent complete
native workloads within 25-second budgets, and state readback/continuity.
Unsupported NFS and unknown fields remain explicit disposition requirements.

Local offline contracts and real 2.0.76-5 plugins in a network-disabled Trixie
container verified native interface names, unprivileged diskstats, isolated
state, concurrent atomic updates and readback. Native evidence exposed the empty
diskstats cold fetch and self-referencing interface CDEF requirements; the
qualification handles these explicitly. Production transport bytes remain
unchanged; its successor must fix CDEF field classification before expansion.
Local results do not accept target hardware, daemon confinement, actual network
polling, the target warm interval or deployment recovery.

The [coordinated draft](../../homelab-monitoring-observability/Munin/docs/ntp-generic-deployment.md)
defines master compatibility for exactly old or fully expanded sets, guarded
node continuation, then exact-expanded master finalization. Each stage restores
its own prior compatible state; no consumed installer replay or arbitrary
superset acceptance. Final implementation/sealing follows reviewed target
qualification and recovery checks. The readiness checkpoint retains this exact
resume point and every other observation/delivery/client/ntpviz gate.

## Generic comparison accepted; expanded selection recorded — October 21, 2026

Approved [node inventory](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-node-inventory-20261021-v1/outcome.md)
and [master inventory](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-master-inventory-20261021-v1/outcome.md)
completed at 16:30 CDT: controller/SSH exit 0, complete captures, unchanged
continuity and four verified index requests passed. Receipts consumed. No plugin,
autoconfiguration, sensor/device command, install or service change; no contact
to the reference node. Ordinary HTTPS may refresh native caches/access logs.

The reference has 33 top-level generic graph groups, consistent across both
families and native RRD names. The target currently has five generic plugins and
four NTP readers. All proposed source template names are present in its core
2.0.76-5 pool. Offline exact-package inspection maps the graph groups to 29
generic plugin instances (24 additions), retaining the four NTP readers. The 33
unparsed child filenames resolve to diskstats device-field series, not extra
plugins. Stale old-device series are not target-device assignments.

The separate [candidate and comparison](../../homelab-monitoring-observability/Munin/docs/ntp-generic-comparison.md)
are recorded without changing the accepted profile. Qualify NFS proc3/proc4
capability, thermal/cpufreq counters, installed bytes/dependencies, effective
privileges, diskstats ordinary state and complete runtime. Preserve inactive
Wi-Fi policy and adapt disk instances to actual target devices. The existing
node installer and master still expect exactly nine plugins; finish their
guarded coordinated transition/restoration before sealing deployment. Expanded
collection and all new generic/NTP graphs require acceptance after deployment.
Maintenance follow-up and the other readiness gates remain independently open.

## Generic statistics parity requested; comparison reviews prepared — October 21, 2026

The operator requires j2-svntp1 to have every applicable generic system statistic
from j2-svpi4mf in addition to the four NTP readers. The current profile selects
only five generic package plugins. The governing plan now records the expanded
requirement and explicit treatment of unsupported hardware/application differences.

Separate node/master inventory reviews are sealed and linked at the readiness
checkpoint. Node scope inventories existing links, package availability, safe
privilege selectors and capability names. Master scope compares existing native
RRD names/mtimes and verified index links for both hosts; it does not contact
j2-svpi4mf. No plugin, autoconfiguration, sensor/device read, install or service
change is included. No live contact occurred during preparation.

The current installer and master protocol checker both enforce the exact
nine-plugin set. Expansion therefore requires coordinated profile/settings,
guarded continuation, expected-set and runtime qualification; enabling extra
links alone would fault transport checks. Preserve accepted production and NTP
readers until the expanded change is qualified, approved and deployed. Accept
fresh scheduled data/graphs for the expanded set afterward. Maintenance-record
follow-up and the other existing readiness gates remain open.

## Read-only scheduled collection and graph observations accepted — October 21, 2026

The [node/producer outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-observation-20261021-v1/outcome.md)
and [master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-observation-20261021-v1/outcome.md)
completed at 16:00 CDT: controller/SSH exit 0, capture complete, continuity
unchanged. Receipts consumed; no replay. No forced job/collection, limits/plugin,
service change, RRD write, packet capture or notification. Approved ordinary
HTTPS requests may refresh native CGI caches/access logs.

Cron/log evidence confirms consecutive native cycles at 15:45, 15:50 and 15:55.
Both transport samples remain 1. All 71 RRD last-update timestamps are fresh;
all nonpending series have finite samples through the reviewed interval.
NTP query/sync/PPS=1, reach=255, stratum=1, leap=0; sampled timing, storage floors
and active statistics-age bounds pass. All 40 verified HTTPS checks pass over
both literals, including every one of the 16 j2 day PNGs and master transport
PNG. RRD consolidation is not an exact raw fetch or extended timing acceptance.

Both real maintenance records are absent, matching evidence=0 and ages unknown.
Master mail is unknown because no submission evidence exists. These are open
health gates, not suppressed failures. The captured next retention timer is
October 22 00:45:39 CDT; reporting is configured for October 22 05:30 CDT. Wait
for actual completion evidence under a new read-only review; do not force jobs
or infer future success. Next preparation also retains actual canonical source
attribution and native limits/transitions before exact-message delivery reviews.
Client refresh/coverage, OBS-02 growth/budget, persistence, final observation and
later mandatory separate-host ntpviz remain open. The readiness register now
reflects these current outcomes instead of the old pre-install task state.

## Separate read-only scheduled observations prepared — October 21, 2026

The node/producer [review](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-observation-20261021-v1/review.md)
and native-master [review](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-observation-20261021-v1/review.md)
are sealed separately for exact-hash execution approval. They pin accepted
producer, corrected node and committed master state. Preparation made no target
contact or production change. Repository-owned collectors and offline contracts
cover record validation, unknown data, three-cycle/cron correlation, closed
archives, actual stdin bootstrap and no receipt replay.

Node scope reads the two genuine records and bounded scheduler events. Master
scope reads native logs/cron and last-update/300-second RRD samples, then checks
the 16 j2 graph PNGs and master transport graph via verified HTTPS over both
families. Ordinary CGI may refresh native caches. No job, plugin, update, limits,
service change, RRD write or message is invoked. Three consecutive scheduled
cycles require actual completion/provenance evidence; missing records or samples
remain faults/open gates. The capture does not attribute the actual canonical
TCP source or close longer growth, persistence, delivery or ntpviz obligations.

Next: approve each review's own SHA-256, then review captured evidence. Do not
infer daily reporting completion before its next actual schedule or collection
acceptance from elapsed time. See the readiness checkpoint for both hashes.

## Native master commissioning accepted — October 21, 2026

The approved [commissioning outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-commissioning-20261021-v1/outcome.md)
completed at 15:34:46 CDT under archive
`a51f6f5cce01f4fd0df3ef94112082c720fccb4146e1ce7ce3ec67616e97185c`.
Controller and both SSH stages exited 0. Installed CLI/native protocol accepted
IPv4=1, IPv6=1 and mail=U; independent verified HTTPS HTML/CSS/existing PNG passed
before and after over both literals. Commit accepted, recovery timer disarmed,
no recovery errors. Munin-node restarted; verified native CGI workers refreshed;
Apache/cron/network/package and unrelated-plugin guards passed.

The preserving master config removes the stale cache directive and registers
one canonical j2 series plus the transport overrides with contacts none.
Plugin/settings/link are installed. The privately scanned, atomically imported
repository mirror matches accepted production SHA-256
`eefe2d3f0cfa59f65ee76b06e53e8e4ef911e9f6fa169ff8f6140d9e61c11851`.
No message, package/schedule, NTP-node config, network or DNS change. Receipt
consumed; no replay. Committed restoration requires separate review.

Next: separate scoped read-only node/producer and master observation reviews
for genuine scheduled records, three consecutive five-minute collection cycles
and fresh j2 graphs over both HTTPS families. Keep contacts disabled and all
limits/transitions, delivery, OBS-02/OBS-07, persistence, final-observation and
later mandatory separate-host ntpviz gates open.

## Native master commissioning qualified and sealed — October 21, 2026

The guarded installer/restorer and controller passed nine isolated native
Bookworm cases: success, configured/prepared failure, foreign config/link,
preflight drift, worker loss, controller loss and rejected HTTPS health.
Real Munin 2.0.73-1, systemd, Apache/FastCGI and native protocol exercised node
restart, CGI recycling and actual restoration. Existing RRD inodes/history and
Apache identity were preserved. Isolated transport zero/U is not production
success. Native text/unit bytes match the captured production sources.

The [sealed review](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-commissioning-20261021-v1/review.md)
is bound to [its archive SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-commissioning-20261021-v1/sealing.json:1).
It removes the stale cache directive, merges one canonical j2 entry and the
dual-family transport plugin with contacts none, and requires independent HTTPS
before commit. A 600-second current-boot guard restores uncommitted changes;
foreign drift holds recovery. Execution awaits separate exact-hash approval.
No production contact or mutation occurred during this preparation. The exact
accepted config mirror remains unchanged. Scheduled jobs, polling/fresh graphs,
delivered alerts, persistence and longer readiness gates remain open.

## Exact production master baseline imported — October 21, 2026

The approved [baseline outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-baseline-20261021-v1/outcome.md)
completed at 14:15:51 CDT under archive
`82ee08df520c32e3bf17e4c5df5781734198d928f71e1dea0b91c72e11bc76f0`.
Controller/SSH exit 0; capture_complete=true; continuity preserved. Receipt
consumed. All five in-memory streams, including the direct-RRD commissioning
candidate, passed installed parsing as munin without stderr.

The guarded repository-only importer scanned exact decoded bytes privately,
imported atomically and verified readback. Canonical master config now matches
production byte-for-byte at SHA-256
`26404e5fb566bb579b28c759c9f1458d495242bea8086855977cf389478c3fd2`,
including LF, tabs, whitespace, comments and j2-svpi4mf identity. Frozen prior
archives remain unchanged. The lifecycle retains exact synchronization after
every accepted future deployment/restoration; candidates remain separate.

Installed UpdateWorker checks socket availability/writability before selecting
cache transport and otherwise falls back with a warning. GraphOld/CGI set the
cache address without that check. The separate minimal candidate removes the
stale socket directive, using Config's empty-socket default; it is not deployed.
No production config, service, RRD, schedule, package, plugin/update/limits or
message changed/executed; no second host was contacted.

Next: finish guarded native master commissioning/restoration qualification and
seal its deployment. Genuine scheduled producer success, native polling/fresh
graphs/delivery, OBS-02/OBS-07, persistence, longer observation and later mandatory
separate-host ntpviz remain open. Preparation entries below are historical.

## Exact master baseline synchronization and cache candidate prepared — October 21, 2026

The operator designated production as the known-best master configuration and
required the repository-managed service to remain synchronized. The previous
read-only capture did not export raw config bytes; sanitized differences cannot
reconstruct an exact mirror. Its archive and consumed receipt remain unchanged.

A separate hash-pinned read-only baseline export is prepared. It requires the
accepted production hash, exports only that config into private evidence, reads
installed native graph/update source and parses a direct-RRD commissioning
candidate in memory. The repository-only importer verifies the successful scoped
capture, scans exact bytes before atomic import and rejects concurrent edits;
check mode detects drift without target contact. The monitoring-owned lifecycle
requires exact readback/repository agreement after every accepted deployment or
restoration. No background access or automatic production overwrite is added.

The cache resolution candidate removes only the stale socket directive, using
native direct-RRD defaults. The accepted baseline must remain an exact production
mirror until a separately approved deployment succeeds. Native module review,
actual activation/restoration qualification and deployment sealing still follow
the raw-baseline gate. No new live contact or mutation occurred during preparation;
all scheduled-job/polling/graph/delivery and extended observation gates remain open.

## Native master qualification completed; repository node identity corrected — October 21, 2026

The approved [qualification outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-config-qualification-20261021-v1/outcome.md)
completed at 13:53:32 CDT, controller/SSH exit 0 and capture_complete=true under
archive `534deb6cf14917fb6eb413ed98d5dd235ea42b118ae9a779118cf86685dd3704`.
Continuity passed; the receipt is consumed. All four in-memory configurations
passed installed Munin parsing as munin, without stderr. No production write,
plugin/update/limits execution, service action, other-target contact or message.

The operator confirmed production's .170 host identity is correct. The repository
baseline now names j2-svpi4mf; only that substitution changed its bytes. CRLF,
whitespace and comments still differ, so byte-for-byte equality is not claimed.
The frozen approved archive retains its original baseline. Production hash is
unchanged from the morning capture.

The configured rrdcached socket is absent and rrdcached.service is not found.
Installed keyword tables accept the graph-job keys; the CGI entry point does not
directly consume either CGI limit key. Native include ordering/filter/overlay
semantics are identified, but effective contacts/limits and concurrency remain
unaccepted. munin-node cannot reload; Apache supports graceful reload. Actual
activation/CGI refresh and restoration still require separate qualification.

Next: review the dangling cache dependency and finish/qualify native master
installation/restoration before sealing deployment. Preserve all existing graph
identities and real records; commission new contacts as none. Scheduled jobs,
polling/fresh graphs/delivery, OBS-02/OBS-07, persistence, longer observation and
later mandatory separate-host ntpviz remain open. Earlier preparation entries
below are historical.

## Master baseline review and native qualification prepared — October 21, 2026

The user approved master activation/restoration qualification and requested review
of the canonical monitoring-owned `Munin/master/configs/munin.conf`. Its hash
`46c3a709e1a3cb35f166e7edf16af0aaaf1f2ebe4be951b0b6652480ef781728`
differs from the 10:51:32 CDT production capture
`26404e5fb566bb579b28c759c9f1458d495242bea8086855977cf389478c3fd2`.
The repository names the .170 node j1-svpi4mf; the capture names it j2-svpi4mf.
The earlier structural capture does not prove the complete diff. Baseline bytes
and production graph identities are preserved; no new live contact occurred.

The [configuration review](../../homelab-monitoring-observability/Munin/docs/master-config-review.md)
records CGI/cache/concurrency/rate/alert recommendations. A separate read-only
qualification freezes the canonical baseline, preserving commissioning merge,
native parser probe and activation/source capture. New contacts stay `none` in
memory. Native include/inheritance, actual activation/restoration and final
installer qualification remain open until results are reviewed. Next approve
that inspection's exact seal; then finish and seal the master mutation. Node
runtime remains accepted. Scheduled jobs, polling/graphs/delivery and all extended
readiness obligations remain open; no notification approval is implied.

## Classifier correction and guarded Munin startup accepted — October 21, 2026

The approved [correction/start outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-correction-start-20261021-v1/outcome.md)
passed at 13:04:08 CDT under archive
`ffe3ab94cdd8ebdbef782ea47d61077409656018a422c7cb0516e03254dd3ee5`.
Controller/SSH exit 0; node-resumed accepted. Only the classifier was replaced.
All nine installed config/fetch paths passed before/after guarded startup,
including the three required health values. Exact literal listeners and
independent TCP connections passed IPv4/IPv6; NTP continuity and protected
artifacts/package versions passed. Munin-node is enabled/running; no recovery.
Original installer state stays archival; new execution receipt is consumed.
No job, fabricated record, package reinstall, master action or message occurred.

Next: qualify native master merge/parser/activation and restoration, then prepare
its separate sealed acceptance review. Observe genuine scheduled producer
completions independently. Master polling/fresh graphs/delivered alerts,
OBS-02/OBS-07, persistence, longer observation and later mandatory separate-host
ntpviz remain open. Earlier contained-state entries below are historical.

## PPS classifier defect confirmed; correction/start prepared — October 21, 2026

The explicitly approved [read-only inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-ntp-selection-20261021-v1/outcome.md)
ran source-built ntpq as munin. Selected association 54497 remained stable:
*SHM(2), srcadr 127.127.28.2, refid PPS, stratum 0, sel_sys.peer, reach=377,
flash=00 ok. System leap=00/stratum=1 matched a selected local reference. This
matches accepted SHM unit 2/PPS configuration. The deployed hash matches the
classifier requiring o; its pps_selected=0 is a classifier false negative here.
NTP identity/protected files matched before/after; Munin remained disabled,
inactive/dead, no listener/start permit. No plugin run, correction, start, job
or message. No old action was replayed.

The monitoring-owned parser now recognizes selected local SHM(2)/PPS under
normal selected tally and preserves native PPS support. Real captured-output
replay and wrong-refid/unit/network rejection tests pass locally. The separate
[correction/start review](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-correction-start-20261021-v1/review.md)
and [seal](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-correction-start-20261021-v1/sealing.json:1)
are prepared, not executed. Only the classifier is replaced; original guard and
consumed state stay unchanged. All nine installed paths are checked before/after
startup; independent TCP families follow. Caught failure conditionally restores
only authored source and returns to containment using proven permit ownership.
Packages/producer records are preserved. No package reinstall, NTP, network,
DNS, Apache or master action belongs to this stage. Initial installer/native
containment qualification is retained; unchanged containers were not rebuilt.

Next: exact-hash correction/start approval. Node runtime acceptance, real
scheduled records, master polling/graphs/delivery, OBS-02/OBS-07, persistence and
later separate-host ntpviz remain open. See readiness for the current checkpoint.

## Retained Munin health field identified — October 21, 2026

The user explicitly requested retrieval of retained health values before any
correction/start. The [read-only result](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-retained-health-20261021-v1/outcome.md)
matched the failed stage's hostname/boot, protected state and worker-spec digest.
The retained munin-run ntp_health fetch exited 0 without stderr: query_ok=1,
synced=1, pps_selected=0, reach=255, stratum=1, leap=0. **pps_selected** alone
failed the three required healthy-state assertions. No plugin, ntpq query,
correction, service action or start was performed by retrieval.

The classifier accepts only a selected tally beginning with o. Raw selected
association/refid is absent from this derived output, so PPS loss versus a
classification problem remains unproven. Next qualify actual selected association,
refid and source-built output format read-only before a reviewed correction/start.
The node remains unaccepted/contained; accepted producer hooks and remaining
scheduled-record/master/observation gates are unchanged. Private retrieval inputs,
manifest, one-use receipt and raw output are retained; no old action was replayed.

## Producers installed; Munin node failed health acceptance and was contained — October 21, 2026

Both approved v3 bundles executed once, producers first. The
[producer outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-producers-20261021-v3/outcome.md)
passed at 12:02:25 CDT (controller/SSH exit 0): helper and rendered completion
hooks accepted, NTP continuity preserved. No real job, synthetic record, schedule
change or notification. Genuine scheduled retention/reporting completion remains
independently pending; this installation remains accepted.

The [node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-install-20261021-v3/outcome.md)
failed at 12:03:50 CDT (controller/SSH exit 1), after the package/profile installer
returned, during outer installed NTP-health validation. Its generic error does
not identify which expected query_ok/synced/pps_selected line failed. No root
cause is established and independent controller TCP acceptance was not reached.

Reviewed automatic containment ran. The same consumed archive's one-use
read-only inspection completed at 12:05:13 CDT, exit 0: accepted=false,
phase=node-running, recovery=contained, recovery_errors empty, with NTP continuity
passing. The phase is a retained installation checkpoint, not serving acceptance.
Packages, start guard and private state/backups remain; no cleanup, purge, restart,
master change or message followed. Apply and inspect receipts are consumed.

Next: prepare read-only retrieval of retained failed-plugin values/state before
any correction/start/recovery continuation. Do not replay old apply or inspect,
reuse the old 701-package pre-install pin, assume a parser/PPS fault or close
OBS-02/OBS-07. Native master deployment remains held on node acceptance. Keep real
scheduled records, graphs/polling/delivery, persistence and later separate-host
ntpviz visible in [readiness](docs/PRODUCTION-READINESS.md#decision-and-next-action).

## Guarded monitoring stages prepared; master design resolved — October 21, 2026

Local preparation only; no host contact, install, job execution or mail. Separate
[producer](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-producers-20261021-v3/review.md)
and [node](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-install-20261021-v3/review.md)
reviews now bind closed archives, captured host/boot/service/package pins,
private state/backups, one-use transport and conditional recovery. V1/V2 local
drafts are superseded and were never executed. Existing qualified installer and
profile bytes remain unchanged; their container cases were not rerun.

| Prepared v3 archive | SHA-256 | Expires (America/Chicago) |
| --- | --- | --- |
| Genuine producers | 431949a1715cef61c1d7665f62e2418eaec58d48fd472e39451904d00098b3bb | October 22, 2026, 11:54:01 CDT |
| Guarded ARM64 node | 264bcdde46629ae7be7fb4decaaa417661aeab4cacbd816e44d5d2f13026466c | October 22, 2026, 11:54:02 CDT |

Both frozen offline checks pass; execution must start with at least 900 seconds
remaining. No execution receipt exists for either. New focused checks passed
(18 stage/producer and 6 master tests), as did both repositories' full pre-commit,
shell collision policy and working-tree secret scans. Private complete logs are
retained under `munin-local-qualification-20261021-v1`; local results do not
establish target acceptance.

The genuine completion helper renders new retention/reporting hooks without
changing the accepted baseline rule/reporter. Actual cleanup, quiet/actionable
scan, test/failure/lock exclusion, atomic replacement and conditional restoration
have focused offline coverage. Installation creates no success record and runs
no job. Producers must precede node installation under the shared 701-package pin;
each real scheduled completion remains an independent acceptance item.

The [master design](../../homelab-monitoring-observability/Munin/master/ntp-design.md)
selects one canonical IPv4 series and scheduled full-profile checks over both
literal families from explicit .83/::83 binds. The existing five-minute scheduler
collects independent transport fields. Fixed stdin-only Mailrise contacts,
one-message pipe lifecycle, limits/unknown handling, submission-failure state,
activation order and recovery are defined and locally tested. Native parser,
merge/activation/restoration qualification and a sealed master mutation remain;
commissioning interval and exact problem/recovery effects require review.

Repository-wide validation exposed a historical transition test that used the
new accepted mirror as its old pre-protostats input. Its isolated test now
reconstructs that historical input; no privileged historical source or live
configuration was changed. Keep scheduled records, data/graph/delivery acceptance,
OBS-02/OBS-07, persistence, final observation and mandatory later separate-host
ntpviz open in [readiness](docs/PRODUCTION-READINESS.md#decision-and-next-action).

## Node/producer and native-master readiness captured — October 21, 2026

Both approved v2 inspections executed once with exit 0, capture_complete true
and exact before/after continuity: [node](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-readiness-20261021-v2/outcome.md) at 10:51:48 CDT,
[master](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-native-master-readiness-20261021-v2/outcome.md) at 10:51:32 CDT. Their receipts are consumed;
no replay, extra target query, plugin/job invocation, repair or notification.

The ARM64 node has 701 package records; the cached no-recommends plan exactly
matches all 15 reviewed versions with zero upgrades/removals. No Munin account,
unit/listener/config, installer paths or policy-rc.d is present. NTP config,
retention rule and reporter match repository hashes. Both success records remain
missing. Cron is 05:30 America/Chicago; timer/trigger metadata does not prove
actual cleanup success. One capacity sample exceeds approved floors; continued
growth/monitoring remains open. Both directions select the intended static route
sources. No protocol/network-family acceptance is inferred from route lookups.

Native Munin remains 2.0.73-1 with no j2 registration/active contacts in inspected
configuration. Five-minute cron, recent update/limits activity and accepted
Apache vhost bytes are retained. INET6/MultiHomed/address excerpts do not resolve
scheduled dual-family polling for one canonical node. No CGI, client DNS/HTTPS,
node protocol or delivery test ran. Next: finish the guarded node outer bundle,
implement genuine producer writes under separate mutation reviews and resolve
master family/limit/unknown-data/recovery design. OBS-02/OBS-07, scheduled job
completion, client/graph/persistence and later separate-host ntpviz remain open.
Prior failed v1 artifacts remain immutable; v2 capture is not monitoring deployment.

## Munin readiness v1 attempts failed; corrected v2 sealed — October 21, 2026

Both approved read-only v1 archives were submitted once; SSH/controller exited 1
and capture_complete is false. The helper namespace lacked `__file__`, raising
NameError before collect(). Both stdout files are empty; no readiness command
or target mutation ran. Receipts are consumed; frozen v1 code/evidence remain.
The repository fix adds the helper filename to its namespace. An actual stdin
payload regression reproduced the same failure before correction and passes
afterward without running a host command; all 10 focused tests now pass.

Corrected scopes remain unchanged and were sealed without new target contact:

- [Node/producer v2](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-readiness-20261021-v2/review.md): `d5c8ce58578f3e30072b370193a5e75b4c22066fe30765b655caa4805ba94448`.
- [Native-master v2](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-native-master-readiness-20261021-v2/review.md): `fab1cbf3d9eaa999f1002b32d8a513001f3850b5a8485ccad78ce01d6a162e86`.

Expiry: October 22, 2026 at 10:48:08 CDT (node) / 10:48:09 CDT (master), with 270-second execution reserve.
Next: new exact-hash approvals as required for changed artifacts; neither v2
has an execution receipt. No replay, target repair, package/service/network
change or notification occurred. All monitoring acceptance obligations remain
open because no fresh readiness capture completed.

## Separate Munin readiness reviews sealed — October 21, 2026

Prepared two one-target read-only reviews with no target contact:

- [Node/producer](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-readiness-20261021-v1/review.md), archive
  `5dee39accbeb5ba18e216f6723445097548bdf2fc552f5d9d5f70b0336a5b3f6`; j2-svntp1 via ama@10.1.0.51 with established alias 10.1.0.137.
- [Native master](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-native-master-readiness-20261021-v1/review.md), archive
  `9a582600fa5813adea90c7e8f54eafc73dc46f5f4479ec588b27de82c0f0925b`; J1-SVMF via pi@10.1.3.83 with established alias svmf.local.theama.co.

Both expire October 22 at 10:36:07 CDT, with 270-second execution reserve.
The repository-owned run-munin-readiness.py reuses bounded transport and redacted
configuration helpers. Closed inputs include accepted static-network/DNS outcome
hashes, pinned root/host/boot/service, inventory/profile and stage definitions.
The collector has no install, plugin/polling/limits invocation, producer run,
lock acquisition, CGI/DNS/HTTPS request or notification path. Statistics/data
collection is metadata-only; fixed producer hashes/structure and validated
success-record fields preserve the actual evidence gap. No HA fixtures or
container/failover reruns; focused collector safety tests passed locally.
Neither execution receipt exists. Next: independent exact-hash approvals, then
reconcile the two captured outcomes before preparing mutation bundles. Physical
persistence, client refresh, scheduled dual-family polling/metrics/alerts and
later separate-host ntpviz remain explicit acceptance obligations.

## Munin installation/producer/master reviews reconciled — October 21, 2026

The [three-stage handoff](../../homelab-monitoring-observability/Munin/docs/ntp-monitoring-review.md#separate-stage-handoff)
now uses accepted static .83/::83 identity, Munin/svmf DNS and native Apache
verified-HTTPS transport. Removed stale network/DNS/web-discovery prerequisites;
retained exact family/source, protected NTP state and recovery requirements.
Inventory remains selected-not-deployed. Missing job records accept reader fault
behavior only, not maintenance health; node/producer preparation can proceed
independently and final master health requires genuine scheduled completion.
The actual retention producer is the firstaction cleanup in the accepted rule,
not a presumed standalone cleanup script or global logrotate result.

Fresh node/package/access/producer baselines, production outer bundle, actual
success writes, native scheduled dual-family polling design, master limits and
unknown-data/delivery acceptance remain unfinished. Next prepare two separate
read-only readiness reviews: node/producer and native master. No target contact,
code/profile/schedule changes, new fixtures, container reruns or notification.
Existing qualification remains retained. All three definitions remain unsealed;
no new execution hash or deployment authority is claimed by reconciliation.
OBS-02/OBS-07, client/FQDN refresh, physical persistence, observation interval
and mandatory later separate-host ntpviz remain explicit readiness obligations.

## Munin/svmf IPv6 DNS accepted — October 21, 2026

Approved archive `81d6544c533baa2592c9e63c093f2be2f403400309ffc244fb0561840a827e30`
executed once through all five phases, each exit 0; final acceptance at
10:12:30 CDT. .54 was accepted before .53 mutation. Both full Unbound/Pi-hole
restarts changed PIDs on each node. Both names now serve AAAA ::83 and one
canonical IPv6 PTR to svmf. Exact node/direct-loopback/VIP answers, preserved
NTP/local records, public DNS, paired Caddy and verified proxy HTTPS passed.
All retained samples show all four linked VIPs on .53; intervening transitions
or packet loss were not measured. No rollback, forced failover or sync change.
The [outcome](/home/aaron/code/.local-evidence/homelab-dns/current/munin-svmf-dns-deployment-20261021-v1/outcome.md) retains proof,
backups and consumed receipts. Next: reconcile and finish node installation,
job-success and master acceptance reviews against accepted network/DNS state.
Client cache/FQDN SSH, graph freshness, alert delivery, physical persistence,
OBS-02/OBS-07 and later separate-host ntpviz remain open.

## Munin/svmf DNS deployment review prepared — October 21, 2026

Prepared [three-record DNS review](/home/aaron/code/.local-evidence/homelab-dns/current/munin-svmf-dns-deployment-20261021-v1/review.md), archive
`81d6544c533baa2592c9e63c093f2be2f403400309ffc244fb0561840a827e30`, expiring October 22
at 10:06:25 CDT. Both names gain AAAA ::83; one canonical IPv6 PTR targets svmf.
The candidate appends to the accepted NTP DNS zone, preserving all prior bytes;
boot/include/CLI/zone pins are rechecked before mutation. Accepted static-network
and DNS outcomes are hash-bound provenance. Unchanged runtime reuses retained
qualification; no new fixtures or target contact. Next: exact-hash approval,
then serial atomic updates, full Unbound/Pi-hole restarts and paired DNS/Caddy
acceptance. No phase consumed. Client cache/FQDN SSH, graph freshness,
OBS-02/OBS-07 and later separate-host ntpviz remain monitoring obligations.

## svmf static networking accepted — October 21, 2026

Approved archive `935f60fd1dab11fa3a209efb98be40b3657143c2b9148065a8640db0ac160b8e`
executed once and committed at 09:58:00 CDT, controller exit 0. Both independent
SSH families passed static .83/::83, DAD, route/source, native ntp1 .51/::51,
DNS/search and service-continuity gates. Verified Munin HTTPS HTML/CSS/sample
PNG passed both intended literals, including independent terminal checks.
RA/global routing and the original generated ULA remain. Apprise/Mailrise health
passed without a notification. No rollback, protected-service restart or reboot.
The [outcome](/home/aaron/code/.local-evidence/homelab-network/current/svmf-static-network-20261021-v1/outcome.md) retains proof;
backup/state and the consumed receipt remain. Next: separate Munin/svmf DNS
review, then monitoring acceptance. Reboot/renewal persistence, graph freshness,
OBS-02/OBS-07 and later separate-host ntpviz remain open.

## svmf static-network successor prepared — October 21, 2026

Prepared the [successor review](/home/aaron/code/.local-evidence/homelab-network/current/svmf-static-network-20261021-v1/review.md) and sealed archive
`935f60fd1dab11fa3a209efb98be40b3657143c2b9148065a8640db0ac160b8e` for
`svmf-network-static-20261021-v1`, expiring October 22 at 09:48:09 CDT. The spec
binds the accepted NTP DNS outcome, exact ntp1 .51/native ::51 results and retained
October 20 host/profile/HTTPS pins. Execution must revalidate those pins and stop
on drift before profile mutation. Unchanged runtime bytes retain the previously
passed 21 offline/seven native cases; no new fixtures or target contact occurred.
Local archive, source, review and provenance checks are recorded with the bundle.
No successor execution receipt exists. Next: exact-hash approval, then guarded
static .83/::83 acceptance; subsequent Munin/svmf DNS and OBS-02/OBS-07 remain open.

## NTP-only DNS deployed and accepted — October 21, 2026

Executed the approved archive SHA-256
`54224a0beac93bc715a8af42ce39b673a7b14f18ac300e1524f714364f03d545`
through baseline, .54 apply/acceptance, .53 apply and final acceptance. All five
phases returned 0; final gate completed at 09:34:47 CDT. Atomic writes preserved
unrelated bytes, and both full Unbound/Pi-hole restarts passed on each node,
confirmed by retained PID changes. Final local-zone SHA-256 on both nodes is
`cd69e1d0674ed844c4768c355db319d521dd53805df2da38f25ef9cb819480ef`.

Exact ntp1 A/AAAA and both PTRs passed through node/loopback/VIP transports,
along with preserved local and public DNS health. Caddy service and verified
HTTPS 204 passed over both proxy VIPs. All retained paired samples show all four
linked VIPs on .53; no claim is made about unobserved transitions or packet loss.
No rollback, forced failover, Caddy/Keepalived configuration or sync change,
additional fixture or synthetic notification occurred. Backups and consumed
receipts remain; no cleanup or further live probe followed final acceptance.

The [DNS owner outcome](../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#deployment-accepted--october-21-2026)
and private outcome.json/outcome.md retain the exact operation. Next prepare the
svmf static-network successor with refreshed baseline requirements and current
NTP DNS. Named-family checks on svmf remain its preflight, not inferred success
from DNS alone. Later DNS/monitoring obligations and overall host acceptance stay
open in the readiness checklist. No commit or push occurred.

## NTP-only DNS deployment review sealed — October 20, 2026

Prepared private `ntp1-dns-deployment-20261020-v1`, archive SHA-256
`54224a0beac93bc715a8af42ce39b673a7b14f18ac300e1524f714364f03d545`.
It binds the exact two AAAA/PTR additions against retained identical live zones,
current identities/keys, native-expanded inputs, atomic writes, full Unbound and
Pi-hole restarts, serial acceptance and reverse recovery. Historical non-zone
configuration bytes were reused only after matching October 20 captured hashes;
both expanded candidates match prior installed native validation results.

The operator clarifies DNS and Caddy fail over together: PIHOLE_DUALSTACK owns
DNS .55/::55 and Proxy .56/::56. Added brief read-only four-VIP, Caddy HTTPS/service
and public-DNS acceptance, plus a frozen archive/phase wrapper. No Caddy or
Keepalived configuration change or forced failover is included. Existing normal
HA logging/notification hooks remain in place; no synthetic message is planned.

Per operator instruction, no additional fixtures, stand-ins or simulated failover
tests were built. Retained baseline qualification remains historical; new
read-only guards and wrapper passed source/syntax and real archive/index checks.
No target contact, DNS write or service restart occurred. Exact-hash execution
approval is next; the readiness checklist and DNS owner review retain the scope.

## Atomic DNS transaction and recovery locally qualified — October 20, 2026

Updated the DNS-owned production node payload, one-use hash-gated dispatcher and
paired DNS/HA acceptance gate to the operator's atomic-write/two-full-restart
policy. The final revision passed 29 offline contracts, the repository suite and
pre-commit checks, plus all four native two-node fixture scenarios. Native
Unbound 1.17.1/systemd performed apply and reverse restoration; restart failures
recovered and foreign drift remained untouched. Nine retained readbacks show both
service PIDs changed. Final source hashes matched the tested fixture revision.

FTL uses a dnsmasq/restart-command stand-in; Keepalived uses a service sentinel
with explicit fixture VIP movement. Podman exec is the native test transport;
SSH identity/hash/receipt contracts have offline coverage. Physical failover,
real FTL and production ARM64 remain live deployment acceptance gates. No
production contact, DNS write, service restart or Caddy/Keepalived change occurred.

Private evidence is retained under
`homelab-dns/current/ntp1-transaction-qualification-20261020-v1` at workspace
`.local-evidence/`. The [qualification report](../../homelab-dns/Unbound/docs/zone-transaction-qualification.md)
records coverage and limits. Next prepare the sealed NTP-only deployment review
with exact inputs/actions/recovery; a new hash approval is required before live
execution. No production execution bundle was sealed by this qualification.

## DNS atomic replacement and full-restart policy clarified — October 20, 2026

The operator confirms Unbound local-zone synchronization is not implemented;
node synchronization concerns Caddy separately. Removed broad synchronization
and unbound-control reload qualification from this DNS record change's next gate.
The captured Gravity Sync observations remain historical; they do not establish
an Unbound zone writer. No live job/configuration was changed.

The revised contract requires independent atomic local-zone replacement per
node, validation, a full Unbound restart and healthy readback, then a full Pi-hole
DNS restart. Rollback uses atomic restoration and both full restarts. Current
non-VIP owner goes first with a healthy serving peer; cluster-driven failover is
permitted within bounded convergence. Require coherent VIP ownership/healthy pair
and correct answers before progression; do not force Keepalived transitions.

The historical transaction uses atomic rename but pins original VIP ownership
and omits the required full restarts; it cannot be reused unchanged. Next qualify
the corrected production transaction and recovery, then seal a new NTP-only DNS
execution review. Updated DNS policy, guide, owner reviews and readiness checklist;
no target contact, DNS write or restart occurred during this reconciliation.

## DNS control/writer v2 captured; effective isolation pending — October 20, 2026

Both separately approved v2 archives executed once with controller/SSH exit 0,
complete captures and no target mutation. Both receipts are consumed. Host/boot,
DNS service identities, VIP ownership and captured inputs remained stable; .53
retained both VIPs and .54 owned neither. Sanitized unit projections do not prove
unchanged redacted unit bytes. Private outcomes and source reviews remain in each
v2 directory. No reload/restart/sync/control request or DNS query was invoked.

The binary diagnostic identifies v1's failed size predicate: regular root-owned
0755 unbound-control is 1,487,016 bytes, exceeding the one-MiB bound. Plain
Pi-hole restartdns's captured source selects a full service restart. The Unbound
unit's HUP reload differs from the owner's documented unbound-control path,
which remains unexercised. Gravity Sync's no-argument service selects smart sync;
source can push/pull and restart either FTL. Active timers and source defaults
are not evidence of effective one-way authority or safe serial isolation.

Protected reads of sync configuration, versions and root/pi crontabs remain
unavailable; Caddy Lua projections do not establish complete writer scope.
Next prepare the read-only ancestry/selected-settings/scheduler follow-up under
[the DNS prerequisite review](../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#control-qualification-v2-executed--remaining-isolation-gate).
No deployment is accepted; monitoring and later network gates remain open.

## DNS control/writer v1 execution incomplete; v2 prepared — October 20, 2026

Both approved v1 control-qualification archives executed once. SSH and pinned
hostname/boot checks passed; each controller returned 2 with incomplete capture.
No target mutation occurred. The protected `/usr/sbin/unbound-control` read
failed before unit/source/sync collection; the combined type/owner/mode/size
predicate does not identify its specific cause. No final service/VIP stability
check was reached. Both receipts are consumed; preserve partial outcomes.

Corrected the repository runner to retain that unavailable hash plus lstat-only
metadata as a finding and continue independent reads, preserving protections.
The expanded 23-test suite passed, including this rejected-input continuation.
Separate v2 reviews are sealed under the
[DNS prerequisite review](../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#control-qualification-v1-incomplete-corrected-v2-sealed).
No further target contact occurred. New exact-hash approvals are the next gate;
no DNS deployment or control/writer qualification has been accepted.

## DNS control/writer qualification prepared — October 20, 2026

Prepared two separate read-only DNS control/writer qualification archives under
[the DNS prerequisite review](../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#reloadrestart-and-synchronization-qualification-sealed).
Twenty-three offline contracts passed. Each pins its captured boot identity and
established key and freezes source/helper/tests with single-use and expiry checks.
The scope reads reload/restart source, unit definitions, protected sync settings
and scheduler projections, with source/service/VIP stability checks and sensitive
line redaction. No target contact occurred; exact-hash execution approvals remain
pending. Actual controls, synchronization and DNS mutation stay outside this scope.
Unknown writers/redacted or dynamic dependencies remain deployment holds.
The readiness checklist records both approvals/executions as the next action;
later monitoring and observation obligations remain open.

## NTP/DNS readiness executed — October 20, 2026

The three approved archives listed in the sealing entry below executed once;
all captures completed with controller exit 0 and no target mutation. Receipts
are consumed. NTP authenticated IPv4/native-IPv6 identity, saved fixed ULA and
route-source checks passed address publication readiness with stable boot and
time-service identity. This does not close overall production acceptance.

Both DNS nodes' installed Unbound 1.17.1 validated the original configuration
and the exact two-record in-memory NTP candidate. Both VIPs stayed on .53;
.54 owned neither. All 24 queries per node completed, with correct A/IPv4 PTR,
NOERROR/empty AAAA and NXDOMAIN/empty IPv6 PTR. DNS records remain undeployed.

The local j2-svntp1 NTP configuration mirror was missing already-running
protostats settings. Both current family captures report live SHA-256
`354429d3070cda6120364cabb94503a4f86de95fcd16f3b9563032f63e1b8b02`.
Restored the exact matching retained October 15 bytes from
`production-boot-20261015-v2/resume-1-outcome.json` to the repository mirror;
verified the retained archive provenance. No live NTP change occurred.

The [DNS review](../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#executed-readiness-and-remaining-qualification--october-20-2026)
records remaining reload/full-restart and synchronization-writer gaps. The
operator-supplied local-zone guide documents the required reload/full-restart
sequence; it does not qualify the installed implementation. Next prepare that
scoped read-only qualification before sealing serial DNS deployment. Private
outcomes remain in each readiness directory. The
[readiness checklist](docs/PRODUCTION-READINESS.md) retains later OBS obligations.

## Separate NTP/DNS read-only readiness inspections sealed — October 20, 2026

Completed the authorized checkpoint preparation without target contact. The DNS
owner's repository runner freezes the existing NTP bounded-transport helper as
an explicit versioned input; no historical implementation is imported at runtime.
Seventeen offline contracts passed, covering exact candidate scope, include safety,
closed archives, target/member/expiry binding, single-use receipts, planned NTP
families and DNS-node isolation. Established Ed25519 keys are frozen, with the
NTP key verified against its accepted October 20 monitoring archive.

- `ntp1-address-readiness-20261020-v1`: `bd139b4d64ace97d4c73cb0e1f509e76d5d7c3c3d0a15081b2b9a8e6f95ec24e`.
- `ntp1-dns53-readiness-20261020-v1`: `b4ee8a69eb5879dd3fe1de84956b52fea25e36fdd87dfab32cfdef9e1cf51ce6`.
- `ntp1-dns54-readiness-20261020-v1`: `53420d803c3b48a518a1e8f02c0d224a5434a124ab046b0e87167bc95e4cbdd2`.

The NTP stage captures authenticated .51/::51 identity, permanent/DAD address
flags, route/listener data, selected persistent profile settings/hash and stable
time-service identity. Each DNS stage captures only its node's current services,
roles, protected config/fragment and include graph, original/NTP-only in-memory
native validation, forward/reverse node/VIP/loopback queries and bounded
reload/restart/writer projections. Unknown writer or full restart semantics remain
holds, not inferred acceptance. No target staging, mutation, restart, DNS update,
clock query/control, notification or reboot is authorized by these inspections.

The three execution receipts are absent. Exact-hash live execution approvals
are pending because this checkpoint approved sealing rather than previously
unseen bundle hashes. Next: collect/reconcile all three readiness outcomes before
preparing any serial HA DNS deployment. The
[readiness checklist](docs/PRODUCTION-READINESS.md) owns the exact gates and
retains the existing later monitoring/maintenance actions.

## NTP DNS review prepared and native resolver wrapper requalified — October 20, 2026

The DNS owner prepared the
[NTP1 IPv6 prerequisite review](../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md)
and pending source additions for ntp1 AAAA ::51 and canonical IPv6 PTR. It requires
fresh NTP target/DNS-node readiness and a separately approved serial HA deployment
with native validation, full Pi-hole DNS restarts and verified rollback. Pending
Munin/svmf additions must be excluded from the NTP-only delta. Fifteen DNS tests
passed; native DNS checker validation and target baselines remain pending.

Corrected the repository network sealer to ntp1 and exact native .51/::51 answers.
It rejects mapped, wrong-family, empty, extra and unexpected endpoints, including
identically bad baseline/observation lists. Lookup errors now preserve family,
status/output byte bounds or timeout. Twenty-one offline contracts and all seven
isolated native systemd/SSH/NetworkManager 1.42.4 cases passed. Commit and five
recovery outcomes retained their acceptance/hold boundaries and independent
original-family SSH/HTTPS proof. The new missing-AAAA case reproduced successful
mapped fallback and stopped before checkpoint, backup or profile write, then
proved unchanged original networking after restoring only synthetic fixture DNS.

Private qualification is `svmf-resolver-wrapper-qualification-20261020-v1` under
the workspace evidence root. Initial collisions with retained r1 fixture names
were preserved; only the six unstarted cases ran as r2, while missing-aaaa-r1 was
retained. All completed fixture containers were stopped; current source hashes
matched launch inputs. These amd64 synthetic cases are not live ARM64 acceptance.
No production contact, DNS deployment or new network seal occurred. Next: seal
the read-only NTP-address/DNS-node readiness scopes, accept the NTP DNS prerequisite,
then prepare a freshly baselined network successor. The
[readiness checklist](docs/PRODUCTION-READINESS.md) owns that order and ongoing
observation duties; consumed production archives remain unchanged.

## Resolver diagnostic found missing native NTP IPv6 answer — October 20, 2026

Executed approved `svmf-resolver-diagnostic-20261020-v1` once, archive SHA-256
`12b1bb0a770ab96b541049550b7fe7feaaa8c121713c053cdf6aa2bd9ce34b0a`.
Capture completed with no target mutation. Both DNS VIPs returned A 10.1.0.51
for ntp1 and NOERROR with zero AAAA answers. Named ahostsv4 returned .51;
ahostsv6 exited 0 but returned only IPv4-mapped ::ffff:10.1.0.51, not native
::51. This is not native IPv6 resolution acceptance. NSS/resolver files and
NetworkManager identity remained stable; configured DNS VIPs were reachable.
Evidence covers the sampled VIP paths, not each underlying DNS node. The
receipt is consumed; private capture, transport and outcome records are retained.

Next: prepare the DNS-owner ntp1 AAAA/canonical IPv6 PTR prerequisite review,
with target/node readiness and serial HA validation. Correct the repository
wrapper's wrong name and require expected native-family answers, including
mapped-address rejection and family-specific error evidence; qualify its fixtures
before a successor. No DNS or wrapper mutation occurred here. Munin/svmf DNS
remains a later host-dependent change. The
[readiness checklist](docs/PRODUCTION-READINESS.md) owns the ordered next gate.

## Wrong resolver dependency corrected in diagnostic scope — October 20, 2026

The operator confirms ntp2 does not exist. Inspection found the production
network sealer hardcodes `ntp2.local.theama.co`, also used in its synthetic fixture.
The governing plan and DNS repository instead identify `ntp1.local.theama.co`
at 10.1.0.51; the plan specifies ::51, but the inspected zone file lacks its AAAA.
This is repository evidence, not a fresh live DNS finding. The bare getent output
supplied from j2-svntp1 did not test the named lookup on svmf. Existing consumed
archives and their captured outcomes remain unchanged.

Prepared read-only `svmf-resolver-diagnostic-20261020-v1`, archive SHA-256
`12b1bb0a770ab96b541049550b7fe7feaaa8c121713c053cdf6aa2bd9ce34b0a`.
It tests the intended ntp1 name by both getent families, selected NSS/resolver
state and optional four A/AAAA queries to the two DNS VIPs. Ten offline contracts
passed without target contact. Exact-hash execution approval is pending. After
findings, correct the repository sealer and qualify any successor; do not invent
an ntp2 record or relax the dual-stack acceptance requirement. The
[readiness checklist](docs/PRODUCTION-READINESS.md) owns the next gate.

## Retained getent preflight failure identified — October 20, 2026

Executed approved `svmf-preflight-diagnostic-20261020-v1` once, archive SHA-256
`de3a3f8cf44801ca8dbe43a30b6ec05308fb246d16498a26849b36810889637e`.
Capture completed (controller exit 0) without target mutation. Retained v2 state
reports `RuntimeError: bounded command failed: getent` during preflight. The
label identifies neither the address family nor whether the command exited
nonzero or exceeded an output limit; no specific DNS/NSS cause is established.
The profile content hash and all pinned metadata match the baseline, and
NetworkManager identity stayed stable during capture. The worker unit exited
successfully while durable state remained `preflight_failed`; networking is
not accepted. The diagnostic receipt is consumed, and all evidence is retained.

Next: prepare a separately scoped read-only resolver/NSS diagnostic before any
correction or successor deployment. Static-network, DNS and Munin holds remain.
The [readiness checklist](docs/PRODUCTION-READINESS.md) owns the resume point.

## Read-only failed-preflight diagnostic prepared — October 20, 2026

Prepared `svmf-preflight-diagnostic-20261020-v1`, archive SHA-256
`de3a3f8cf44801ca8dbe43a30b6ec05308fb246d16498a26849b36810889637e`.
One pinned IPv4 SSH session is scoped to retained state/specification, profile
hash/metadata and selected service status, with stable host/boot/UUID and manager
identity checks. The source and six offline contracts are in the network
repository; preparation contacted no target. It cannot replay the worker, mutate
networking, restore files or send notifications. Execution was subsequently
approved and completed; its outcome is recorded above. The [readiness checklist](docs/PRODUCTION-READINESS.md) owns this gate.

## Static-network v2 stopped before network mutation — October 20, 2026

Executed approved `svmf-static-network-20261020-v2` once, archive SHA-256
`20e8297328c270b3c623076479ae6feb35f5f855bfc3e49e44c531f99fb8de83`.
All six original-family HTTPS baseline checks passed and pinned SSH staging
succeeded. The detached worker returned `preflight_failed`; controller exit 2.
No checkpoint was armed or network settings changed; staging and transient-unit
execution occurred. No rollback was invoked. The returned status does not expose
the failed predicate, so no specific cause is established.

Private outcome, controller/transport records and target staging are retained.
The receipt is consumed; do not replay. Next: prepare a scoped read-only
worker-state diagnostic, then use its findings for any successor review.
The interruption-only continuation is not used for this terminal failure.
IPAM stays desired/pending; DNS and Munin remain held. The
[readiness checklist](docs/PRODUCTION-READINESS.md) owns the resume point.

## HTTPS static-network successor requalified and sealed — October 20, 2026

The network owner replaced the obsolete port-80 `/munin/` dashboard contract
with verified HTTPS root, stylesheet and the discovered daily PNG. Public trust,
certificate leaf, fixed SNI/hostname/Host and exact three-response proofs are
bound to the accepted Apache deployment. The native guard/settings bytes,
full-file validation, network freshness/reserve and recovery controls are
unchanged. The sealer now requires accepted dashboard provenance explicitly.

Seventeen offline contracts and all six real isolated SSH/systemd/NetworkManager
1.42.4 scenarios passed. Commit accepted both fixed families over HTTPS; all
five recovery paths have fresh original-family SSH/HTTPS evidence. Controller
loss reached `rolled_back`; worker loss and after-write interruption retained
their incomplete durable phases despite native-timeout restoration. Failed
health and foreign drift remained held. No production contact occurred during
requalification; Debian 12 amd64 synthetic fixtures are not live ARM64 acceptance.

Sealed `svmf-static-network-20261020-v2`, archive SHA-256
`20e8297328c270b3c623076479ae6feb35f5f855bfc3e49e44c531f99fb8de83`,
with qualified deployment source SHA-256
`583cf549688dcbf329c75d31c90b338b93f5fa92b0826167a068aef76d2b735f`.
Execution was subsequently approved and stopped at preflight failure, as recorded
above. The consumed HTTP-only v1 is preserved
without replay. Actual target preflight, DAD, route/DNS/application continuity
and independent fixed-family SSH/HTTPS must pass before host acceptance, DNS
publication and Munin deployment. The
[readiness checklist](docs/PRODUCTION-READINESS.md) owns the resume point and
retains later monitoring and maintenance observation.

## Apache IPv6 ACL deployment committed and accepted — October 20, 2026

Executed approved `svmf-apache-acl-20261020-v1` once, archive SHA-256
`23aafda870c8cf1dc9863c48c5402ed8aa8306a06838c5d081f40760e0800941`.
The controller exited 0 with `committed`, final HTTPS verification true and
acceptance true. Target native configuration testing and graceful reload passed;
the root worker revalidated service identity, included configurations and exact
metadata before commit. The accepted vhost hash is
`555551c423e879d6b0ea5706807f5bb7a02c6238293e7509527ecf6d2004091f`,
root:root 0644. The repository mirror matches that hash.

All six final gates passed: root, stylesheet and the known daily PNG returned
verified HTTPS 200 through both original literal families, with expected types
and PNG signature. The prior IPv6 stylesheet/graph 403 responses changed to 200;
IPv4 access remained working. Eighteen GETs covered baseline, candidate and final
readback. No host networking, DNS, firewall, package or notification change was
included. The original root-private backup and durable state remain retained;
restoration was not needed. Its recovery timer's later no-op has not been
observed and is not inferred; the committed phase prevents restoration.

The receipt is consumed. Do not replay or clean up the frozen archive/target
state. This accepts sampled access on current IPv4/generated ULA, not future
static addressing, DNS AAAA, every-client coverage or graph freshness.

Next: update/requalify the network wrapper for verified HTTPS root/CSS/PNG gates,
then seal the successor static-network deployment. Preserve the existing
qualified network rollback controls and mandatory live acceptance. DNS and
Munin stages remain separately gated. The
[readiness checklist](docs/PRODUCTION-READINESS.md) retains OBS-02/OBS-07 and
later observation requirements.

## Apache ACL deployment qualified and sealed — October 20, 2026

The Apache owner added a repository-owned detached controller/worker with
root-private backup/state, atomic metadata-preserving replacement, full native
configuration testing, qualified graceful reload, exact dual-stack proof and
an independent recovery timer. Eight offline contracts passed. Eight native
Apache 2.4.68/FastCGI/SSH/systemd cases passed: commit; missing confirmation;
worker loss; rejected health; failed configtest; failed reload; foreign drift
held; preflight drift rejected. Restoration cases have original byte/mode and
service checks plus independent HTTPS readbacks. A real invalid-directive test
also rejected configtest/reload while retaining dual-stack root serving, then
reloaded the restored valid configuration.

Sealed `svmf-apache-acl-20261020-v1`, archive SHA-256
`23aafda870c8cf1dc9863c48c5402ed8aa8306a06838c5d081f40760e0800941`,
with the identical qualified worker SHA-256
`cd9c1e95c547cf3031adfc596eedc71b40fc5290ab5fbee278b6076b24c5af04`.
The mutation is limited to four LAN ULA /64 additions. Production was not
contacted during this qualification/preparation. Fixtures were Debian 12 amd64
with synthetic TLS/content, not live ARM64, real graph freshness or console
acceptance. Test-only delegate config-root and baseline-readiness corrections
are retained in private evidence; the successful worker bytes remained fixed.

Next: approve the exact sealed Apache bundle, then execute and accept actual
dual-stack HTML/CSS/PNG. Host networking, DNS and Munin activation remain later
separate gates. The [runbook](../../homelab-monitoring-observability/Apache2/docs/acl-deployment.md)
and [readiness checklist](docs/PRODUCTION-READINESS.md) preserve recovery limits,
foreign-drift holds and ongoing observation requirements. No deployment approval
or live acceptance is inferred from local qualification.

## Targeted graph qualification isolates IPv6 asset denial — October 20, 2026

Executed `svmf-graph-qualification-20261020-v1` once under approved archive
SHA-256 `f183d89b85872fe132a921043a7870731c1044cf1948bc5278fae9b4a246dbd8`.
The controller exited 0 after eight verified HTTPS GETs, four per original literal
family. Domain and node HTML returned 200 on both. The same stylesheet and daily
Apache-accesses graph returned IPv4 200 and IPv6 403. IPv4 graph content type and
PNG signature passed; TLS validation passed throughout. Discovery produced the
exact graph path, so another discovery inspection is not required for this sample.

Graph path:
`/munin-cgi/munin-cgi-graph/J1-SVMF/J1-SVMF/apache_accesses-day.png`.
Bodies were not retained; eligible links and response metadata remain private.
IPv4 sampled acceptance passed; IPv6, graph freshness and host networking remain
unaccepted. No Apache configuration/service change, SSH, notification or network
mutation was performed. Normal access logs and graph caches may have been written.
The receipt is consumed; preserve it and the archive without replay.

Next: qualify configuration testing, controlled graceful reload and restoration
for the [minimal Apache IPv6 proposal](../../homelab-monitoring-observability/Apache2/docs/munin-ipv6-access-review.md),
then prepare its separate mutation bundle. The four proposed LAN ULA additions
remain undeployed. Dual-stack HTML/CSS/PNG regression gates must pass before a
corrected host-network bundle, DNS deployment or Munin activation. Graph freshness
and later scheduled monitoring remain tracked in the
[readiness checklist](docs/PRODUCTION-READINESS.md).

## Targeted graph review and IPv6 ACL proposal prepared — October 20, 2026

Prepared `svmf-graph-qualification-20261020-v1`, archive SHA-256
`f183d89b85872fe132a921043a7870731c1044cf1948bc5278fae9b4a246dbd8`.
It starts from the previously observed master-domain page and descends its links
before siblings, at most four HTML reads, one stylesheet and one daily graph
per original literal family. Verified TLS behavior and frozen public trust are
preserved. Seven offline contracts passed. No new production contact occurred;
exact-hash execution approval remains pending.

The Apache owner prepared a [repository-only IPv6 access review](../../homelab-monitoring-observability/Apache2/docs/munin-ipv6-access-review.md).
The candidate adds the operator's LAN ULA /64 to four existing IP lists; all other
vhost bytes remain unchanged against the captured baseline. It is not deployed.
Native configuration testing, reviewed graceful reload and tested restoration
must precede a separate mutation bundle. Root remains the candidate landing
page; this proposal does not rewrite the failing `/munin/` path or claim uniform
CGI authorization. The [readiness checklist](docs/PRODUCTION-READINESS.md) retains
graph/IPv6 access and all later network, DNS and monitoring gates.

## Apache/TLS qualification found route and IPv6 asset failures — October 20, 2026

Executed `svmf-apache-qualification-20261020-v1` once under approved archive
SHA-256 `87ba990d3cdbc21321f8aabfec18ea0e5549eaf985af7c4a81318ae0cc1f8ed2`.
The read-only SSH collection completed: Apache 2.4.68 owns TCP 80/443 listeners;
service identity stayed unchanged, and the enabled Munin vhost on disk matches
the repository candidate exactly. Parsed disk configuration does not prove the
running process loaded identical bytes. Selected rules have no ULA client range.

Twelve HTTPS GETs through the original literal IPv4/ULA destinations verified
TLSv1.3 and certificate identity/trust for `munin.local.theama.co`. The same
wildcard leaf certificate was presented through both families, expiring
January 19, 2027 at 23:59:59 UTC. Root and three discovered HTML pages returned
200 through each family. `/munin/` returned 403 through both. The sampled
stylesheet `/static/style-new.css` returned IPv4 200 and IPv6 403, consistent
with the missing ULA authorization but without a full merging trace.

No daily graph link was found within the three-page discovery allowance; no PNG
was requested. Sampled dashboard acceptance and graph freshness remain open.
No configuration change, service action, private-key export or notification was
performed; requests may have produced ordinary logs and CGI caches. The execution
receipt is consumed; preserve its archive/evidence without replay.

Next: prepare targeted graph-path qualification and a minimal IPv6 Apache access
review. Root `/` is the candidate canonical HTTPS landing page for a successor
network health contract. Accept dual-stack assets and graphs before correcting
and resealing the host-network bundle. No further contact or mutation is implied.
The [readiness checklist](docs/PRODUCTION-READINESS.md) retains OBS-07 and subsequent
network, DNS, monitoring and maintenance-observation gates.

## Dashboard diagnostic found dual-stack HTTPS redirects — October 20, 2026

Executed `svmf-dashboard-inspection-20261020-v1` once under its approved archive
SHA-256 `0a2e5641c7ec181a9d2b10cd79999a86e1f64079d4644e8bb19f0750c8de5bbd`.
Exactly one HTTP GET through each original literal address returned HTTP 301 with
an HTTPS Location for `munin.local.theama.co/munin/`. Both sampled bodies were
nonempty and below the old gate's size limit; no body content was retained.
The responses establish a current HTTP/HTTPS endpoint contract mismatch with
the installation's HTTP 200 requirement. The original installation checker did
not retain its response status, so this does not reconstruct that exact response.

No redirect was followed, HTTPS/TLS or SSH contacted, notification sent or host
configuration changed by this diagnostic. Its receipt is consumed and both
executed archives are preserved. HTTPS trust/reachability, serving-process
ownership, current host-network state and static-address acceptance remain open.

The operator subsequently identified Apache and moved the supplied configuration
into the [repository vhost](../../homelab-monitoring-observability/Apache2/configs/001-munin.theama.co-ssl.conf).
Local inspection found the same
dashboard ServerName and explicit HTTP-to-HTTPS redirect. Selected access rules
contain RFC1918 IPv4 ranges and `::1`, but no ULA client range. Active-vhost
equivalence, effective IPv6 authorization, certificate trust and root versus
`/munin/` routing remain unverified. No Apache files or private keys were changed
or retrieved from the target.

Prepared `svmf-apache-qualification-20261020-v1`, archive SHA-256
`87ba990d3cdbc21321f8aabfec18ea0e5549eaf985af7c4a81318ae0cc1f8ed2`,
with one pinned SSH read-only Apache capture and bounded verified HTTPS
page/stylesheet/daily-graph sampling through each original literal address.
The moved repository vhost is byte-identical to the sealed candidate. Eleven
offline contracts passed; no live execution occurred. Exact-hash approval is
pending. Preserve trust/ACL failures as findings; no automatic Apache changes,
verification bypass, old-bundle replay or host-network acceptance is included.

Next: approve and execute the prepared bounded HTTPS/TLS/dashboard qualification through each
existing literal address with the intended SNI/hostname/Host identity and verified
trust. Do not rely on DNS redirect following for dual-stack proof, bypass TLS
verification, change service redirect policy or replay either consumed archive.
Use the verified findings to define a new host-network bundle. DNS and NTP
monitoring stages remain held. The active resume point is in the
[readiness checklist](docs/PRODUCTION-READINESS.md).

## Authorized static-network controller stopped at HTTP preflight — October 20, 2026

Executed the approved frozen `svmf-static-network-20261020-v1` controller once,
bound to archive SHA-256
`2d2dead17d738275b217bee30b29d4dddff050c2d3683f26b847395ecaa994bb`.
It consumed its exclusive local execution receipt and exited 1 at the initial
IPv4 HTTP dashboard check, before the SSH bootstrap. No SSH transport record was
created. This operation did not stage a worker/backup, create a checkpoint or
attempt host configuration mutation. No rollback or replay was performed.

The retained exception is `HTTP health failed`. The sealed checker uses that
label for non-200, empty or oversized responses, so it does not establish the
actual status, redirect/authentication behavior or current host configuration.
The original archive and execution evidence remain unchanged; a corrected scope
cannot reuse this consumed execution approval.

Prepared repository-owned `probe_dashboard.py` and five offline contracts, plus
the new read-only `svmf-dashboard-inspection-20261020-v1` review. Its exact scope
is one HTTP GET through each original literal address at the same port/path/Host,
with status, body-size/limit flags and selected redacted metadata only. No bodies,
redirect following, credentials, SSH or mutation. It has not contacted the target.
Next: approve/execute that exact diagnostic archive, review its findings, then
prepare any corrected host-network stage. DNS and Munin remain held. See the
[readiness checklist](docs/PRODUCTION-READINESS.md) for the active resume point.

## Production network wrapper qualified and sealed — October 20, 2026

The network-owned production wrapper now implements an exclusive sealed operation,
root-private exact backup, durable state, detached root systemd supervision,
one-device native checkpoint, guarded activation and independent fresh literal
IPv4/IPv6 SSH confirmation. Resolver configuration/results, active profile and
routes, completed DAD, core service identities, Apprise HTTP health and Mailrise
greeting/QUIT are mandatory gates. Confirmation is submitted once. Interrupted
operations have a separate read-only continuation; foreign drift and unproven
recovery hold without backup restoration or replay.

Fifteen offline wrapper contracts and six actual native scenarios passed with the
same sealed deployment/helper/settings bytes: commit, controller loss, worker loss,
failed health, foreign profile drift and interruption after the real profile write.
Five recovery paths have independent peer SSH/network readbacks. Controller loss
completed verified rollback; killed workers retained their interrupted durable
phase despite native restoration. Failed health and foreign drift remained held.
Fixtures use Debian 12 amd64, NetworkManager 1.42.4 and synthetic DHCP/RA/DNS/apps;
they do not establish live ARM64, real application/resolver or console acceptance.

Retained development failures identified a DHCP-only DOMAIN gate, an inspection
path expression and atime being mistaken for profile drift; regression contracts
and the final source matrix cover their corrections. A synthetic SMTP restart
failure required a fixture-only socket-reuse correction. Deployment/helper/settings
bytes were unchanged between the selected final native cases. Exact source/image
hashes, logs and stopped fixture identities are retained privately under
`svmf-wrapper-qualification-20261020-v1`.

Prepared `svmf-static-network-20261020-v1`, archive SHA-256
`2d2dead17d738275b217bee30b29d4dddff050c2d3683f26b847395ecaa994bb`.
The review includes exact original identity/profile pins, live preflight, the
strict candidate dashboard path, recovery and the bounded read-only continuation.
No production contact/change, notification, restart/reboot or DNS/Munin deployment
occurred. The transient supervisor is part of the future reviewed host stage.

Next: approve and execute that exact archive once, then accept live static host
networking before separately approved DNS and Munin stages. Preserve the future
approved renewal/reboot source/configuration observation in OBS-07. Console
availability is confirmed; console restoration remains unexercised. See the
[readiness checklist](docs/PRODUCTION-READINESS.md) and network-owned runbook.

## Static settings finalized; native guarded rollback qualified locally — October 20, 2026

The operator selected fixed ULA alongside RA-provided global IPv6/default routes.
Network-owned settings now specify manual IPv4/gateway, explicit static ULA with
IPv6 auto retained for RA, both observed DNS VIPs/search domain and automatic DNS
disabled. IPAM records the explicit RA gateway source; target acceptance remains
pending. The existing generated ULA is retained for transition consumers.

The actual network-owned checkpoint helper/settings passed six native NM 1.42.4
cases in an isolated Debian 12 amd64 systemd fixture: commit, explicit rollback,
automatic timeout, actual controller-process exit, failed acceptance and failure
after a real saved-profile write. All five rollback outcomes have independent
original-address, route-source, RA-default-route, DNS and peer reachability checks.
The helper/settings bytes were identical across retained successful cases.

Initial fixture failures exposed missing helper/raw-socket capability, escaped
nmcli IPv6 output, an incomplete DHCP baseline and asynchronous rollback
convergence. Their exact evidence is retained; only the affected explicit-rollback
case was repeated after baseline correction. Original checks and strengthened
independent readbacks are separate. Native API success alone was not accepted.
The observer uses a bounded 60-second convergence window. No production target
was contacted or changed; no notification or reboot was performed.

The network owner retains exact source/image hashes, invocation logs and outcomes
under the private static qualification evidence. Completed fixture containers are
stopped and retained. Five offline guard tests cover ownership/confirmation/expiry
and restoration contracts, with pre-commit/CI coverage. Native tests do not accept
ARM64, real host resolver/application/SSH continuity or console recovery.

Next: finish and qualify the production outer backup/durable-state/independent
confirmation/held-recovery path, then seal the exact mutation bundle. The reusable
native helper is deliberately not a standalone deployment entrypoint. DNS and
monitoring stages remain gated on live static-network acceptance.

## Master recovery/controller inspections completed — October 20, 2026

Executed both separately approved read-only archives once:

- `svmf-recovery-inspection-20261020-v1`, SHA-256
  `af8a95fe24f25f130442ccaf66697987eedec56f0e2d03f48188007e7a24b8cc`.
- `svmf-address-conflicts-20261020-v1`, SHA-256
  `c044508bbbcbcbdfddb7084e4615ef88720e3a6458d9bc64ed382f75c27c72ab`.

Both controllers and captures passed. The host retained accepted host/boot/UUID
and NetworkManager identity. Its protected installed nmcli 1.42.4 manual documents
checkpoint, explicit timeout, selected interfaces, command and confirmation;
missing confirmation restores the checkpoint after timeout. Both native-help
excerpts were empty; the manual supplied syntax evidence. No checkpoint or timed
rollback was exercised. Local-console availability remains operator-confirmed.

The controller confirmed target MAC and enabled IPv4 reservation. Across 61
configured and 43 active clients, selected fields matched 10.1.3.83 only to the
master and reported no desired-address conflict. Neither collection exposed the
selected IPv6 fields; the matching IPv4 network exposed no selected IPv6-prefix
fields. This limits coverage rather than proving IPv6 absence or ::83 availability.
DAD and guarded acceptance remain required during a separately approved change.

No networking/profile/DHCP/RA/firewall/DNS/service/container mutation, probe,
notification or reboot occurred. Exact archives, captures and outcomes remain
private and unchanged; both stages are consumed. Next: resolve complete static
settings and qualify guarded activation/rollback, with exact backup and operator
console procedure, before sealing the network mutation. DNS/Munin remain separate.

## Shared svmf inventory corrected; recovery/conflict reviews prepared — October 20, 2026

The operator confirmed 10.1.3.83 is one host: native Munin master plus Apprise API
and Mailrise in Podman containers. Server inventory replaces monitoring and
notification placeholder hosts with svmf in both groups, reached through
svmf.local.theama.co. The nonexistent placeholder FQDNs are not planned hosts.
The shared record owns both functions, all three components and runtime kinds;
container privilege/ownership is not inferred. The operator confirms local-console
access is available; inventory records availability, not an exercised recovery.

Prepared separate read-only host recovery-capability and controller address-conflict
scopes. The host reader captures checkpoint excerpts from native stdout/stderr
and installed manuals without creating a checkpoint. The GET-only controller
reader projects only matching-address owner classes, coverage and relevant typed
prefixes from configured/active clients and networks. Incomplete IPv6 visibility
and passive/static/offline clients never become proof that an address is unused.
Both archives are sealed and unexecuted:

- `svmf-recovery-inspection-20261020-v1`, SHA-256
  `af8a95fe24f25f130442ccaf66697987eedec56f0e2d03f48188007e7a24b8cc`.
- `svmf-address-conflicts-20261020-v1`, SHA-256
  `c044508bbbcbcbdfddb7084e4615ef88720e3a6458d9bc64ed382f75c27c72ab`.

No host/controller contact occurred during preparation; each review needs its
own exact sealed archive approval. Thirty-three focused reader/controller/
coordinator tests, network/NTP full pre-commit, inventory structure/YAML, Markdown,
whitespace and relevant working-tree secret checks passed. Timed rollback and DAD remain later gates.

Next: execute the separately approved read-only reviews, then resolve complete
static settings and qualify guarded activation/recovery before network mutation.
DNS and monitoring deployment stages remain separate.

## Static master readiness inspection completed — October 20, 2026

Executed `svmf-network-readiness-20261020-v1` once under approved archive SHA-256
`2abf2098e4b68452e27e241fc5ed90bf2dfa320100659eea668910ceae24d9df`.
Controller and capture passed; host/boot/UUID, selected settings and NetworkManager
identity were unchanged. No network/service mutation occurred. The exact consumed
archive, capture, derived summary and outcome remain private and immutable.

Both profile methods remain automatic. Runtime gateway/DNS values were captured;
IPv4 NTP route source is the reserved address and IPv6 still selects the generated
ULA. Desired static ::83 is not assigned. Apache, cron, SSH and local munin-node
were active; wildcard web sockets do not accept dual-stack dashboard reachability.
No HTTP, container-health or notification test was performed.

Native device-help returned success with empty captured stdout; the sealed reader
discarded stderr. This does not establish absence of checkpoint support. Recovery
capability, exact backup and independent access remain unqualified. Passive
neighbors do not prove address availability; controller conflict checks remain
separate. The firewall projection retained 24 unresolved expressions and is not
complete policy evidence.

Next: prepare corrected bounded recovery-help/manual and controller conflict
reviews, resolve the complete static settings and qualify guarded recovery before
requesting network mutation. DNS and monitoring stages remain unexecuted. The
readiness register carries these gates; do not replay this inspection.

## Static master read-only readiness inspection sealed — October 20, 2026

Prepared `svmf-network-readiness-20261020-v1`, archive SHA-256
`2abf2098e4b68452e27e241fc5ed90bf2dfa320100659eea668910ceae24d9df`, without target contact.
The network-owned collector reads selected non-secret settings, runtime gateways/
DNS/routes, profile metadata, passive neighbors, listeners, service identities,
native device help and a redacted typed firewall projection. It does not read
profile contents, create a checkpoint, probe addresses, contact the controller,
invoke containers or mutate networking/services. Optional missing tools remain
findings; configured static state, address availability and recovery stay unaccepted.

Seven network-reader tests and fifteen NTP coordinator tests passed. Full
pre-commit and working-tree secret scans passed in network and NTP repositories.
CI/pre-commit cover the reader offline. The archive binds collector/tests, IPAM,
static-network review, helper/controller and the accepted profile-save baseline
with its pinned SSH identity. Execution is single-use, source-checked and expires
24 hours after sealing. No old consumed authorization is reused.

Next: exact-bundle approval and this read-only collection. Then resolve complete
static settings, controller conflict proof and timed recovery before sealing the
host-network mutation. DNS and monitoring deployment remain separate stages.

## Static master addressing selected; monitoring reviews prepared — October 20, 2026

The operator superseded automatic-address preservation with host-static
`10.1.3.83/22` and `fd36:5aa8:6971:1::83/64` for svmf. Network-owned IPAM and
static-network review now record desired state; gateway/DNS/RA and activation
recovery require fresh, separately authorized inspection before sealing.
The prior automatic-profile save stays accepted history, not proof of this change.

The DNS source adds AAAA for munin and svmf and one canonical IPv6 PTR to svmf;
existing A/IPv4 PTR remain. The DNS review requires network acceptance first,
serial HA deployment, native validation, Unbound reload and Pi-hole DNS restart.
No target contact or deployment occurred in this preparation.

Inventory explicitly selects ntp for j2-svntp1. Separate node installation,
job-success recording and master acceptance reviews are prepared with their
prerequisites and rollback boundaries. Both dashboard families, both node
listeners and intended-family scheduled polling are required. These definitions
are not sealed executable bundles; missing producer/outer-runner and installed
master/web evidence remain visible blockers. No notification was sent.

Next: the network-owned read-only readiness inspection, then static network and
DNS acceptance, followed by the separately approved monitoring stages. Track
remaining observations in PRODUCTION-READINESS rather than only private outcomes.

## Master profile save accepted — October 20, 2026

Executed `munin-master-profile-save-20261020-v1` once under approved SHA-256
`27ee8e3d9cf594b62ee89a43790726604ad05f984a152da5b4dcc55593291167`.
The controller and native readback passed. The existing UUID and effective
settings were saved to a root-owned mode-0600 `/etc` profile. Both route sources,
effective-setting fingerprint, NetworkManager PID/invocation/restarts and
host-identity-file metadata stayed unchanged. The root-private runtime-profile
backup is retained; recovery was not needed. No activation, reapply, reload,
renewal or reboot occurred.

Configured ULA policy persistence is accepted. Empirical renewal/reboot source
comparison remains in OBS-07 at the next approved master maintenance window.
Next: assign the qualified profile in inventory and prepare separate node,
job-success producer and master acceptance reviews. No node installation, master
registration, contact configuration or notification was performed.

## Runtime master profile identified; NTP metric and installer candidates qualified — October 20, 2026

Executed the separately approved saved-profile inspections once each:

- `munin-master-persistence-20261020-v1`, SHA-256
  `93be4c7ca8411a03faf449ed8964d1065c8cb10b008e6aee6869c4d1f66e00dc`:
  accepted host/boot preflight and transport status zero, but incomplete capture at the
  restrictive saved-profile path check. Captured NetworkManager 1.42.4; no write.
- Corrected `munin-master-persistence-20261020-v2`, SHA-256
  `630e798841b49cb1c8d1c4a10b87b35fcb2294b264054220520033669c8699bd`:
  complete capture, same active UUID and route sources, installed policy manual
  excerpts. The active keyfile is under `/run/NetworkManager/system-connections`.

The existing runtime-generated setup is not declared broken. Its current
stable-generation defaults and reserved IPv4 are established, but a saved
persistent profile is not. A network-owned same-UUID native profile-save review
is prepared; no connection save, activation, reapply, reload, renewal or reboot
has executed. Policy persistence needs that separately approved operation or
other sufficient proof; empirical confirmation stays at the next approved
master maintenance checkpoint in OBS-07.

The monitoring repository now defines the NTP candidate's exact nine-plugin
selection and execution identities. Baseline plugins and fixed numeric NTP /
filesystem readers use munin. Only fixed statistics-metadata and private
job-success readers use root; no broad ACL, sudo or raw-statistics grant.
Missing job-success producers report evidence=0, not healthy. Their NTP-owned
integration remains in OBS-01/OBS-03/OBS-07.

The actual installer payload passed eleven final-source, isolated systemd
scenarios. These cover both loopback families and protocol fetches, all selected
plugin config/fetches, effective munin query UID, root-private heartbeat access,
partial/staged failures, foreign state, pre-activation drift and resumed/held CLI
recovery. Held recovery exits nonzero; time-service and protected-file continuity
were retained. Earlier failed fixtures and their fixes remain in private evidence.
The final input manifest and results are retained under
munin-production-installer-qualification-20261020-v1. Tests use amd64 dependencies
and the exact Architecture-all Munin packages; native ARM and actual target
acceptance are not inferred. No NTP-node package, plugin, listener, master entry,
contact, network configuration or notification changed in production.

Next: review/approve the profile-save stage, then assign the inventory profile and
prepare separately approved node installation, job-success and master acceptance
stages. Local metric/privilege and installer recovery qualification are complete;
permanent ULA, sustained growth/storage and polling/alert acceptance remain open.

## Master identity and IPv4 reservation inspections completed — October 20, 2026

Executed each approved read-only stage once at 11:14 CDT:

- `munin-master-identity-20261020-v2`, SHA-256
  `6a4171cf69aa045b328a077b38382206ec5f8842a4a0e0c3958d6255dcc9fd19`:
  complete capture, transport status zero, unchanged accepted master host/boot.
- Network-owned `munin-reservation-inspection-20261020-v1`, SHA-256
  `928eafdd43fb1fb31bb0fbb248193abbb1a370e99b38d0c86f8bc2224d59c1a2`:
  complete capture, controller status zero, verified DNS/TLS and fixed GET-only
  access. The legacy reservation response was supported.

The existing reservation has use_fixedip=true and fixed_ip=10.1.3.83 for the
matching master MAC; it agrees with the current IPv4 route source. Both routes
still select eth0 and the previously observed IPv4/ULA sources. The profile has
addr-gen-mode=default and unset stable-id; effective configuration exposes no
generation/stable-id override. Runtime temporary addressing is disabled. Host
secret/machine-ID files are root-owned regular files; only metadata was read.

Current upstream default semantics support stable generation, conditional on
profile/host identity and prefix continuity. The inspections do not verify the
installed manual, saved-profile state, or actual renewal/reboot persistence.
Keep permanent ULA acceptance open in OBS-07. No networking change, polling,
plugin execution or notification occurred. Executed archives/receipts and
private outcomes are retained; both stages are consumed and must not be replayed.

Next: close remaining ULA persistence evidence, then metric/privilege selection
and complete installer recovery qualification before installation preparation.

## Munin ownership decisions and isolated installation qualification — October 20, 2026

The operator chose to preserve current master networking and verify the existing
IPv4 reservation and stable ULA policy. No network mutation is authorized.
svmf.local.theama.co owns alert evaluation and Mailrise delivery; Aaron is the
operator. Problems use `notify.failure@mailrise.xyz` and recovery/status uses
`notify@mailrise.xyz`. This does not authorize sending or establish delivery.

Five fresh network-isolated systemd fixtures passed with the exact
Architecture-all Munin 2.0.76-5 packages: success, partial dpkg failure,
configuration failure, failure after actual startup and foreign-policy edit.
Premature startup/autoconfiguration were blocked; reviewed activation served
load only on loopback. Recovery removed the listener/permit and preserved an
unrelated dummy service. Foreign policy bytes were preserved with recovery held.
The amd64 fixture does not accept ARM64 dependencies or the full future installer.
Complete private results are retained in munin-install-qualification-20261020-v1;
the monitoring repository owns the fixture and qualification document. Completed
containers are stopped and retained. No production contact or notification ran.

Next: separately approved read-only master policy and controller reservation
checks, then metric/privilege selection and complete production-installer recovery
qualification before installation preparation. Keep persistent identity,
polling, alerts and sustained growth/storage obligations open in OBS-02/OBS-07.

## Master route and scheduler qualification completed — October 20, 2026

Executed `munin-master-qualification-20261020-v1` once under approved SHA-256
`a3af2ca6d861caf03719d04480c207f9ef17b7dc7be328c8fa57de7aa2b4bc4a` at
10:40:04 CDT. Complete capture, transport status zero, unchanged accepted master
host/boot and no persistent changes, packets, plugins, polling or notifications.

Both fixed node routes select eth0 with the observed master IPv4/ULA sources.
The active NetworkManager profile uses automatic addressing with no explicit
IPv4/IPv6 addresses; captured addresses are dynamic with finite lifetimes.
No temporary flag appeared, but reservation/stable-generation and persistence
are unproven. Do not infer either permanence or random rotation from these facts.

Cron invokes munin-cron every five minutes and also references a daily limits
job. Scheduler sources contain the expected update/limits/contact references;
bounded logs show recent update/limits activity and no ERROR/FATAL markers.
This supports the active scheduler chain, not j2 polling or alert delivery.
The captured main configuration hash is unchanged and still has no active
contacts, explicit limit overrides or j2 registration.

Next: resolve persistent master IPv4/ULA allowlist identities and alert ownership,
then complete full package-hook/autoconfiguration/first-start/recovery qualification
and metric/privilege selection before installation preparation. OBS-02/OBS-07
retain persistence, alerting, polling and sustained storage/growth obligations.

## Munin package qualification and master follow-up prepared — October 20, 2026

Verified all 15 simulated package archives against exact versioned manifest
entries; recorded the narrowed selection in configs/munin-package-review.json.
Retained control scripts and selected plugin sources privately. Six maintainer
scripts pass syntax checks. The node postinst runs autoconfiguration and executes
its generated shell before service startup; installation must guard both plugin
selection/execution and first start. A function-level private-PATH shim fixture
passed, but does not qualify a full dpkg transaction.

Sixteen isolated config/fetch runs passed for eight candidate plugins. Initial
shell failures were traced to the local extraction missing packaged plugin.sh;
that exact helper was restored and only affected runs repeated. No host plugin
ran. Deferred ntp_states due to its DNS dependency/lookups and kernel NTP plugins
due to legacy version/ntpdc selection. Default df thresholds do not establish the
absolute byte floor or 5 percent inode requirement; custom measurement/settings
and metadata-only access still need explicit qualification.

Prepared `munin-master-qualification-20261020-v1` for fixed local route-source
queries, address/profile stability fields, actual cron structure, scheduler source
markers and redacted activity summaries. No new live contact occurred. Next:
authorize its sealed hash, resolve source/scheduler/alert findings, and qualify
full package-hook/first-start/recovery controls before preparing installation.
OBS-02/OBS-07 remain open in the readiness register and Munin-owned review docs.

## Munin node and native-master inspections completed — October 20, 2026

Executed the separately approved node `munin-dependencies-20261020-v1` and master
`munin-master-inspection-20261020-v1` bundles, SHA-256 values respectively
`80aa4b664d8b0b27c34b078ca957ac6a981fb6179d66be988c0e76e15321d746` and
`717c60903a663a841ad4a4aa1ca2241ff7f311a853851fe19f907b06b3d53538`.
Both complete captures returned transport status zero with empty stderr, stable
boots and unchanged accepted NTP identity on j2. No persistent changes, downloads,
plugin runs, polling or notifications occurred.

Cached Debian Trixie/main node/core candidates are 2.0.76-5. The no-recommends
simulation selects 15 new packages, zero upgrades/removals and no competing time
daemon. Native master J1-SVMF has Munin 2.0.73-1 and a root-owned main configuration;
its captured four node sections do not include j2-svntp1, and captured directives
contain no active contacts or explicit limit overrides. Default/plugin limits
and external notification remain unknown. Master cron has a */5 row; omitted
command bodies mean the effective invocation/alert chain is still unproven.
Master interface IPv4/ULA candidates were captured, not source-route qualified.

Next: qualify package archives/scripts and selected plugin source/privilege,
stable master source addresses/routes and effective cron/limits/contact ownership.
Then prepare separate restricted node installation and master registration/polling
acceptance. Do not infer a master upgrade from the version difference. OBS-02 and
OBS-07 remain open; preserve both consumed reviews and private evidence.

## Munin dependency/profile and master reviews prepared — October 20, 2026

Prepared separate `munin-dependencies-20261020-v1` node and
`munin-master-inspection-20261020-v1` master inspection reviews. The node stage
uses the completed monitoring capture and retained boot/NTP identity; it inspects
cached package candidates/dependencies and simulates only munin-node plus
munin-plugins-core without refresh/download/installation. APT cache-file generation
is disabled. Candidate/simulation errors remain findings, not repair permission.

The operator confirms native Munin on svmf.local.theama.co using
/etc/munin/munin.conf. The master stage uses the previously verified pi SSH key
and endpoint, capturing native configuration structure, limits/contact presence,
scheduling and interface-address candidates. Contact commands and credentials are
omitted. It executes no plugins, polling, limits processing or notifications;
interface addresses do not prove routing/source selection for the node.

The Munin repository now owns a nondeployable dependency/profile review draft:
baseline/storage/time/statistics/job-health measurements, minimal privilege,
absolute-byte and free-inode floors, intended-family access and alert acceptance.
No profile/plugin list, inventory assignment or registration is activated.
Next: approve each separate sealed inspection hash, review its findings, then
select exact packages/plugins/source addresses and prepare node/master deployment
stages. OBS-02/OBS-07 and later polling/alerts remain open. No live contact occurred.

## Monitoring-prerequisites inspection completed — October 20, 2026

Executed `monitoring-inspection-20261020-v1` once under approved SHA-256
`b13f360f8f3056f2f59b5d134e03ef797de2655b36416c30a456eca44e1627c6`.
Transport status zero; complete capture spanning 09:50:32–09:51:32 CDT.
Boot/NTP identity matched; no persistent changes, plugins, messages or master
connections ran.

Over 60.0048 seconds, unique-inode loop/peer/clock growth was 61/262/43 bytes;
protostats was quiet. No inode turnover or shrinkage appeared. Both capacity
floors passed: final 106.302 GiB and 98.414 percent free inodes. Historical dated
file-group sizes support later sizing but do not accept sustained growth or the
storage budget. The bounded scan found needrestart/logrotate references, with no
dedicated space-alert job in that coverage; external/nested monitoring is unknown.

Munin-node and both queried plugin packages are absent. Its unit/configuration
and named executables are absent, no plugins were collected and TCP 4949 has no
listener. Master svmf.local.theama.co was not contacted; source addresses and
polling/alert configuration remain unresolved. The retained logrotate service
result is successful, but rule-specific scheduled execution remains unproven;
OBS-01 and the unobserved cron outcome OBS-03 stay open.

Next: prepare Munin dependency/profile and master-prerequisite reviews, resolving
master source addresses/access, package provenance, selected metrics/privileges
and alert ownership before node installation/polling acceptance. Choose the
representative growth interval and storage budget. OBS-02/OBS-07 remain open;
the readiness register carries these obligations beyond private evidence.

## Monitoring-prerequisites inspection prepared — October 20, 2026

Prepared `monitoring-inspection-20261020-v1` for OBS-02/OBS-07 using the accepted
statistics-retention installation as data/provenance. The reusable statistics
collector now has a separately sealed monitoring mode: two metadata/capacity
samples 60 seconds apart, hardlink-aware deltas, selected Munin settings,
plugin-link metadata, service/listener state and bounded monitoring-job references.
Plugin environment values and raw job command bodies are omitted; no plugin runs.
A successful capture cannot accept sustained growth, alerting or master polling.

The Munin repository remains a scaffold with no accepted NTP profile or host
selection. The operator identifies svmf.local.theama.co as the intended master;
its source addresses and live configuration remain unresolved. The review covers
only j2-svntp1 and requires the retained October 15 boot/NTP identity to match.
A changed identity stops collection. No target/master contact, monitoring change,
notification, commit or push occurred during this preparation.

Next: authorize the sealed node-inspection hash, execute once and review findings.
Keep OBS-01/OBS-03 open: October 16 checkpoints are past but their actual scheduled
outcomes remain unobserved. Then define representative growth sampling, monitoring
integration and separate master/polling acceptance. Required ntpviz stays Phase 3B.

## Checkpoint and saved next action — October 15, 2026

Statistics retention installation and its targeted first run are complete; full
retention and production readiness remain open. The plan and readiness register
carry delayed/ongoing work under OBS-01 through OBS-12, independently of private
operation evidence. Executed bundles and receipts remain private and immutable.

Resume with preparation of a scoped read-only monitoring-prerequisites inspection
for j2-svntp1 (OBS-02/OBS-07): separated statistics growth/capacity samples,
existing space/failure alerting, Munin endpoint/poller requirements and intended
access scope. Inspect the monitoring repository before selecting a poller; prepare
the sealed execution review before any new live access. No monitoring change or
notification is authorized by this checkpoint.

Keep the October 16 logrotate and needrestart checkpoints queued in the readiness
register. Their actual scheduled results remain unobserved. Required ntpviz stays
in Phase 3B after current-node acceptance and before the next installation.

## Deferred monitoring made explicit — October 15, 2026

Added the plan's deferred-observation/ongoing-monitoring register and a linked
current checklist in PRODUCTION-READINESS, with stable OBS-01 through OBS-12 IDs.
They carry scheduled statistics and reporting checks, growth/space/failure alerts,
leap recurrence and physical-host boot checks, Munin, sustained power/thermal
health, final observation, untested RTC power-loss retention, Phase 3B ntpviz and
Webmin workload suitability. The governing statistics section retains detailed
statistics/plotting requirements; the register points to it.

Recorded known checkpoints as retained schedules, marked unknown intervals/owners
explicitly, and required reconciliation before phase closure and a continuing
operations owner after initial acceptance. Corrected the stale readiness leap
row: the timer correction already executed; actual recurrence and physical-host
boot-trigger observations remain open. No live check, reminder, notification or
monitoring deployment occurred during this documentation reconciliation.

## Four-stream statistics retention installed — October 15, 2026

Executed `statistics-retention-20261015-v1` once under approved SHA-256
`98d8af5c532bce91df7519c9e4b88272daf102aebaee2db0f018b25eb71d77af`, starting
at 21:47:37 CDT. Transport status zero; all six installation checks passed.
The target's four disposable retention tests and logrotate debug validation
passed. Installed the root-owned rule/private trigger and completed one targeted
forced run using private state. The live deletion preview was empty; no statistics
were deleted. Recovery was unnecessary.

Boot, supervisor and ntpd identity remained unchanged. All four active writable
associations held, including older root-owned protostats. Equal before/after
sizes within this short transaction do not prove continued growth. Postflight
space/inodes exceeded the approved 10 GiB/5 percent floors; ongoing alerts were
not installed. The existing enabled/waiting logrotate timer reported its next
trigger as October 16 at 00:52:56 CDT. Its first global-state encounter may only
initialize this new entry; scheduled rotation remains unobserved.

Next: prepare scoped scheduled-run/growth acceptance and complete the storage
budget, ongoing space monitoring and maintenance-failure reporting checks.
Installation is accepted; full retention acceptance and production readiness
remain open. Preserve the consumed bundle and evidence; do not repeat execution.

## Four-stream retention deployment prepared — October 15, 2026

Extended the candidate and age/link/base-file tests to protostats after the
completed writer inspection. Added a scoped deployment worker/controller and
success, drift/preview rejection, early failure, conditional recovery, foreign-edit
hold and seal/replay tests. The candidate protects old open protostats hardlinks
and keeps all four streams for at least 30 elapsed days after their last write.

Prepared `statistics-retention-20261015-v1` from the accepted follow-up capture.
Its initial deletion preview is empty. The review covers target-version fixtures,
rule/trigger provisioning, one targeted initial run and subsequent daily cleanup
through the existing scheduler. It proposes 10 GiB/5 percent inode pre/postflight
floors while leaving ongoing alerts and sustained growth sizing unaccepted.
No live contact or installation occurred during preparation.

Next: review and authorize the sealed bundle hash for execution. Scheduled-run
acceptance, continued statistics growth and monitoring/failure reporting remain
separate evidence requirements after installation. Required ntpviz stays Phase 3B.

## Statistics follow-up inspection completed — October 15, 2026

Executed `statistics-followup-20261015-v1` once under approved SHA-256
`22c6bf93d33acf80145d99a6b9fff9f4bf7af4f0188ca1b131e2da167a9c08c0`.
Capture completed at 21:33:24 CDT with transport status zero and unchanged
boot/service identity. No persistent target changes ran.

Both descriptor snapshots identify ntpd PID 836, UID 999, with the same process
start identity and writable descriptors for all four streams. MainPID 814 is the
Python supervisor. Root-owned protostats.20261015 remains open and hardlinked to
protostats; its older date does not make it inactive. The other three active
pairs use the 20261016 suffix. Preserve all active identities regardless of age.

Complete logrotate configuration and its eight included rules contain no
statistics cleanup. The daily cron wrapper skips execution under systemd;
logrotate.timer remains the observed scheduler. Nested scanning found no further
relevant statistics rule/local-script reference. Per-user home jobs, unrelated
script bodies and dynamic jobs remain outside coverage. A disappearing unrelated
descriptor was recorded; ntpd identity and all four descriptors matched twice.

Next: extend and test the four-stream retention candidate and prepare its sealed
deployment review. Storage alert threshold, target-version validation, deletion
preview and successful scheduled cleanup remain deployment acceptance work.
No retention rule is deployed; required ntpviz remains in Phase 3B.

## Statistics follow-up inspection prepared — October 15, 2026

Prepared `statistics-followup-20261015-v1` from the completed initial inspection.
The repository collector now supports a separately sealed follow-up: two bounded
process/descriptor snapshots identify ntpd and any process holding statistics
files, including writable flags and deleted paths. Protostats is recognized in
metadata. Complete logrotate rules and the daily wrapper, nested maintenance
configuration, indirect paths and referenced local-script lines are collected
without executing cleanup or reading statistics contents. Process races, empty
snapshots and incomplete reference coverage remain explicit unknowns.

Offline collector tests passed. No follow-up target contact has occurred.
Next: approve the fresh sealed inspection hash, execute once and review its
findings. Confirm all four streams' writer/active-file handling before extending
and testing the cleanup candidate and preparing the retention deployment review.
The original executed inspection archive and live retention state are unchanged.

## Protostats added to planned retention scope — October 15, 2026

The operator approved including protostats in the same 30-day retention policy
as loopstats, peerstats and clockstats. The governing statistics section and
OPERATIONS now require writer/active-file confirmation before extending the
candidate and tests, followed by a fresh four-stream deployment review.
The existing candidate, accepted inspection bundle and live configuration remain
unchanged. Earlier inspection statements describing the three-stream exclusion
record the scope at that time; this decision supersedes that planned exclusion.

## Statistics read-only inspection completed — October 15, 2026

Executed `statistics-inspection-20261015-v1` under approved SHA-256
`16a4b7e1337d9dda98721d2fe669033d46f5053d69671560cd8a90fac4e7687e`.
Capture completed with transport status zero and unchanged boot/NTP identity:
MainPID 814, the accepted invocation, active/running/enabled and zero restarts.
No cleanup, compression, plot generation or persistent configuration change ran.

The three configured streams have regular active base files hardlinked to their
20261016 dated counterparts (two links each). Statistics directory mode is 0750,
UID 999/GID 985; stream files are 0640 under the same ownership. Older dated files
have one link. The October 16 suffix is consistent with UTC rollover while local
Chicago time is still October 15. The three October 15 files total 434,399 bytes;
this is one retained daily-size sample, not a sustained growth measurement.
The ext4 root filesystem has about 106.30 GiB available and 7,606,078 free inodes.
All captured filenames are recent; none is a 30-day deletion candidate.

Logrotate 3.22.0 (package 3.22.0-1+b2) and GNU findutils 4.10.0-3 are installed.
The enabled/waiting timer uses OnCalendar=daily, RandomizedDelaySec=1h and
Persistent=true. Its captured next trigger is October 16 at 00:52:56 CDT;
this is schedule evidence, not proof of that future execution. No statistics
cleanup rule was found among the scoped relevant maintenance lines. Indirect
scripts, user timers and unexpanded configuration remain coverage limitations.

The MainPID descriptor snapshot contains no matching statistics files. It does
not establish the actual writer's open-file state; identify the NTP writer and
inspect its descriptors before deployment. Root-owned protostats and its dated
hardlink also exist; the three-stream candidate intentionally does not manage
them. Decide their retention separately without silently broadening deletion.
The source-built /usr/local/bin/ntpviz exists; gnuplot is absent on this NTP node.
That does not block the selected separate-host Phase 3B plotting design.

Next: close writer/open-file and relevant maintenance-rule coverage gaps, then
prepare the scoped retention deployment with previewed candidates, target-version
validation, storage/alert thresholds and recovery. The snapshot does not establish
a storage alert threshold or production acceptance. Required dashboard selection,
sizing and deployment remain in Phase 3B after current-server completion.

## Operator-confirmed installed reporter test delivery — October 15, 2026

The operator supplied the delivered Apprise notification for the installed
needrestart reporter's manual test, timestamped October 15, 2026, at 21:16:41 CDT.
The subject identifies j2-svntp1 and the displayed sender is
`j2-svntp1@local.theama.co`. This confirms the manual reporter test reached Apprise
through sendmail, msmtp and Mailrise. The listed kernel, service and session
items are synthetic examples, not observed faults or restart requirements.

The earlier manual invocation lacked RECIPIENT and sent nothing. The scheduled
cron already supplies its configured recipient. This operator-run delivery is
separate from the sealed capture operation; its immutable receipts are unchanged.
No additional notification was sent by the assistant. The first scheduled run
on October 16 at 05:30 America/Chicago and cron-generated failure-mail delivery
remain unobserved; this test does not close those gates.

## Required ntpviz dashboard moved to the between-server stage — October 15, 2026

The operator placed plotting-host selection, dependency/resource assessment and
private ntpviz dashboard deployment after completion of j2-svntp1 and before the
next NTPsec server installation. The plan now defines mandatory Phase 3B and
makes its acceptance an explicit Phase 4 prerequisite. This supersedes the earlier
placement of viewable plots within current-server Phase 3 acceptance; plotting
is still required. Statistics retention remains in the current Phase 3 scope.
Readiness and OPERATIONS now follow that sequence. No live action occurred, and
the prepared read-only statistics inspection bundle remains unchanged.

## Statistics inspection prepared and ntpviz made mandatory — October 15, 2026

The operator requires viewable ntpviz plots and selected a separate always-on
host with a private dashboard. The host and private hostname remain undecided
until requirements are understood. The governing statistics section now owns
this requirement, analysis-host dependencies, storage/sizing measurements,
read-only collection, private publication and browser/refresh acceptance.
Plotting is no longer optional; the previous optional disposition is superseded.

Prepared `statistics-inspection-20261015-v1`, SHA-256
`16a4b7e1337d9dda98721d2fe669033d46f5053d69671560cd8a90fac4e7687e`,
from accepted reporting-activation evidence. It inventories statistics metadata,
active NTP descriptors, relevant maintenance configuration, installed tools,
schedulers and filesystem capacity on j2-svntp1 only. A single snapshot supports
historical daily-size estimates, not a live growth measurement. Indirect jobs and
references may require follow-up; no exhaustive absence claim is made.

Five offline tests passed for metadata/link handling, wrong-target rejection,
collector success/failure, sealed review binding and single-use transport. No
live contact, deletion, plot generation, notification or configuration change
occurred. Next: approve the sealed read-only inspection; use its observations for
retention deployment preparation and plotting-host sizing. The plotting host's
credentials/access/publication and actual 30-day render resource usage still need
separate review before deployment.

## Reporter capture checks and daily schedule accepted — October 15, 2026

Executed `mail-reporting-20261015-v1` under approved SHA-256
`7f4384d1e2ca1d9e796302ac957e22af3dcd2d38362fe78e25a3c65ad7b782ca`.
The runner returned zero and all activation conditions passed. The real bounded
list-only scan through the instrumented reporter produced no notification and
its cron wrapper remained quiet. The synthetic failed scan returned the expected
23 with its failure message captured locally; the held private lock returned 1
with the expected overlap fallback. No immediate test notification was submitted.

The exact staged cron file is now installed at `/etc/cron.d/needrestart_check`,
root:root 0644. Daily reporting is enabled for 05:30 America/Chicago. The next
scheduled occurrence recorded by the worker is October 16, 2026, at 5:30 a.m.
CDT. Cron was already active; no service restart or recovery was needed. The
accepted package baseline, mail assets, NTP identity and protected configuration
passed continuity checks. The installed reporter and production scanner/lock
were not replaced by the capture fixtures.

The first scheduled execution and cron-generated failure-mail delivery remain
unobserved. Prior operator-confirmed synthetic delivery still covers both recipient
routes; it is not evidence of a scheduled reporter run. Next: observe the scheduled
run and its outcome, distinguishing a successful quiet scan from a missed job.
Overall reporting and host production acceptance remain open. The statistics
retention candidate remains undeployed and needs its separate live inspection.

## Statistics retention and ntpviz policy consolidated — October 15, 2026

The operator approved a dedicated governing-plan section for statistics,
30-day retention and all ntpviz analysis requirements. Phase 3 now requires
retention acceptance before extended observation. Optimization entries and
OPERATIONS link to that section instead of repeating collection/plotting policy.

The candidate `ntpstats-retention.logrotate` rotates only a private root-owned
trigger. Its firstaction deletes recognized completed statistics at the first
daily run after at least 30 days without modification. It preserves active-file
inodes, multiple-hardlink files, symlinks, unexpected names and recent files;
missing or indirect active base files block cleanup. Statistics stay uncompressed.
Two disposable-file tests exercised actual local logrotate parsing/execution,
age boundaries and protection/failure cases. These are workstation results,
not evidence of deployed maintenance or target-version compatibility.

Live rule/link/ownership/scheduler inspection, storage budget and alert threshold,
sealed deployment, first-run acceptance and daily observation remain pending.
No target contact or live configuration change occurred. The pending mail-reporting
review is unchanged; this repository work does not execute it.

## Reporter capture and daily cron activation review prepared — October 15, 2026

Prepared `mail-reporting-20261015-v1`, bound to SHA-256
`7f4384d1e2ca1d9e796302ac957e22af3dcd2d38362fe78e25a3c65ad7b782ca`.
The baseline is the accepted 701-package mail installation and operator-confirmed
receipt of both synthetic notifications. No target contact occurred during this
preparation; the reporting cron remains inactive.

The review runs the pinned reporter through its cron wrapper with mail captured
in a private operation directory. Only sendmail references are redirected for the
real list-only scan. A second copy substitutes a synthetic failing scanner to
exercise failure reporting; a held private lock tests overlap handling. These
are instrumented captures, not end-to-end delivery or an actual cron invocation.
The installed reporter, scanner and production lock remain unchanged.

After capture and continuity acceptance, the stage installs the exact staged cron
bytes for daily 05:30 America/Chicago. Approval includes recurring generated
reports to `notify@mailrise.xyz` and cron failure output to
`notify.failure@mailrise.xyz`; it sends no additional immediate test messages.
The first scheduled run and cron-generated failure-mail delivery remain unobserved.
Failed postconditions remove only the unchanged authored cron file; foreign drift
holds for inspection. No NTP restart, package change or cron restart is included.

Eleven offline tests passed, including real shared-reporter fixtures, exclusive
capture, success/failure/overlap handling, atomic activation, rollback/foreign-file
hold, near-schedule rejection, archive/review binding and single-use execution.
Shell syntax, ShellCheck, canonical shfmt and readonly/local collision checks passed.
Next: obtain execution approval for this sealed review, then retain its outcome
and observe the first scheduled run separately. Overall reporting acceptance stays open.

## Mail installation and operator-confirmed delivery accepted — October 15, 2026

Executed `mail-install-20261015-v1` under approved SHA-256
`fd5b63768142e7021cf9b7ea2be7d666678d3691f4f373e9ce18481b580954c4`.
The runner returned zero and accepted installation. Eight pinned packages were
installed; the captured inventory now contains 701 records. The outbound-only
msmtp configuration, root failure alias and shared needrestart reporter passed
acceptance. The optional msmtpd listener remains masked/inactive. Protected
NTP identity and configuration remained unchanged; no recovery was needed.

Both exact previewed messages were submitted once and accepted by SMTP. The
operator subsequently supplied both Apprise notifications at 8:30 p.m., confirming
downstream receipt for the report and failure routes. This operator confirmation
is recorded separately from immutable runner receipts, which correctly retain
`delivery_verified: false` because they cannot observe downstream delivery.

The reporter was not invoked. The cron file remains staged outside `/etc/cron.d`;
no daily reporting schedule was activated. Next: prepare scoped runtime reporter
and cron failure-path acceptance with exact notification previews, then schedule
activation for daily 05:30 America/Chicago. Overall host readiness remains open.

## Mail installation and exact-message review prepared — October 15, 2026

Prepared `mail-install-20261015-v1`, bound to SHA-256
`fd5b63768142e7021cf9b7ea2be7d666678d3691f4f373e9ce18481b580954c4`.
The operator selected transport activation and two previewed delivery tests.
The review installs eight existing hash-verified cached packages, masks the
optional msmtpd listener, activates reviewed msmtp/root-alias configuration,
installs the shared reporter and stages its cron outside /etc/cron.d. The exact
report and failure-type messages, including recipients and bodies, are in the
sealed review. Each submission is recorded before sending and never retried.

Preflight rejects package/NTP drift, existing mail paths or root-user msmtp
configuration overrides. Recovery withdraws only unchanged files authored by
this invocation, retaining package/account/AppArmor state and the listener mask
for inspection. It cannot undo submitted messages. Cron activation and runtime
reporter/delivery acceptance remain pending operator-confirmed downstream receipt
and separate activation approval. System-wide transport activation may also
allow existing system jobs to send mail; the review states that consequence.

Ten focused tests passed, including install/send failure containment, first-send
preservation on second-send failure, foreign-file hold, exclusive writes, NTP
identity rejection, preview binding and single use. A pre-review draft was
superseded to add the root-user override guard; neither draft nor final bundle
was executed. No target contact or notification occurred during preparation.

Next: approve the final sealed installation hash and both exact message previews.
Do not update accepted package inventory until live installation passes.

## Mailrise configuration and recipient semantics verified — October 15, 2026

Executed `mail-route-inspection-20261015-v3` under approved SHA-256
`ee51f90ba5175582db1a72172bd232ab8056fb9fe2dc93509fcf214678e75e1a`.
Capture passed with unchanged containers/boot. The mounted configuration has
notify as its first key with a nonempty destination list. Installed Mailrise
0.0.post1.dev1+g60d485e2a parser confirms both approved addresses select notify;
the .failure suffix sets FAILURE notification type, while the unsuffixed address
uses INFO. No separate notify.failure key is needed.

Configuration mtime predates the current container start. This supports the
read-only configuration/source review, not an in-memory or delivery acceptance
claim. Operator-provided destination remains separately attributed: Mailrise
notify forwards to Apprise config ID apprise. No notification, installation,
configuration change or lifecycle action occurred; receipts/outcome are private.

Next: prepare scoped mail transport installation and needrestart reporting,
using the accepted eight-package dependency simulation. msmtpd must remain
inactive/disabled. Any notification needs exact recipient/content approval and
downstream receipt; cron activation is an explicit outbound-notification stage.

## Corrected isolated route reader prepared — October 15, 2026

Prepared `mail-route-inspection-20261015-v3` using the observed application
package directory from accepted environment inspection. The reader keeps
python3 -I -B and appends only /home/mailrise/.local/lib/python3.14/site-packages.
It does not process .pth files or enable automatic user-site, current-directory
or environment-based imports. Missing directory is an explicit classified error.
Existing secret suppression, container/boot continuity and single-use controls
remain. Twelve focused tests passed, including a real isolated subprocess import
and confirmation that a fixture .pth file was not executed.

No target contact occurred. Historical executed bundles and receipts remain
unchanged. Next: approve the v3 archive hash for read-only route capture; runtime
routing and downstream delivery remain unaccepted. No installation or send is
part of the prepared scope.

## Mailrise environment inspection accepted — October 15, 2026

Executed `mail-environment-inspection-20261015-v1` once under approved SHA-256
`1f42618a46bff731d18ee075d61017834d8fa17be689a71a5fcff4d309b8f680`.
Capture passed; containers and host boot remained unchanged. The isolated Python
3.14.0 reader excluded /home/mailrise/.local/lib/python3.14/site-packages, where
both yaml and mailrise package files exist. The Mailrise launcher shebang and
PID 1 both resolve to /usr/local/bin/python3.14. The retained evidence identifies
a diagnostic search-path mismatch, not a missing application installation.

No configuration read, module import, install, notification or lifecycle change
occurred. Next: prepare a fresh sealed route reader retaining isolation with
only the observed application package directory explicitly added. Live route
and downstream delivery acceptance remain open.

## Mailrise Python environment inspection prepared — October 15, 2026

The operator supplied the host mailrise.conf content: Mailrise route notify
forwards to Apprise configuration ID apprise. Retain this as operator-provided
configuration evidence, not a live mounted-file or delivery check. The two names
are distinct; the earlier statement equating notify with the Apprise config ID
was incorrect. The .failure suffix selects notification type on the Mailrise route.

Prepared `mail-environment-inspection-20261015-v1` for the confirmed relay.
Its stdlib-only reader reports interpreter/prefix/search paths, yaml/mailrise
module-spec locations, launcher paths and interpreter shebang token, PID 1
executable and fixed user-site package existence. It reads no configuration,
process environment or command-line arguments and invokes no application.
Container/boot continuity and single-use execution controls remain enforced.
Eleven focused tests passed. No target contact occurred during preparation.

Next: approve the sealed environment-inspection hash; use observed paths to
resolve the inspection interpreter mismatch. Recipient runtime verification and
downstream notification acceptance remain open.

## Relay v2 identified inspection Python dependency failure — October 15, 2026

Executed `mail-route-inspection-20261015-v2` once under approved SHA-256
`1cdafcfc72e839def1ee63059cd9e163fde767681cb7a70b1d8f5263fd54f606`.
The capture remained incomplete: inner exit 1, stage yaml_import,
ModuleNotFoundError under python3 -I -B. The configuration and router source
were not read. Both containers and host boot remained unchanged. No send,
installation, lifecycle change or retry occurred; receipts are retained privately.

The specific failure is now established, but the application's interpreter or
virtual environment is unknown. This is not evidence of a Mailrise service
fault. Next: prepare scoped read-only discovery of the application's Python
environment before another route capture. Both live recipient checks remain open.

## Corrected read-only relay diagnostic prepared — October 15, 2026

Prepared `mail-route-inspection-20261015-v2` for the same confirmed relay and
rootful containers. The reader now classifies the failing stage, and the outer
collector retains its exit status, command-error flag, output byte counts and
allowlisted error class. Exception messages and raw stderr remain excluded to
avoid exporting YAML values or credentials. Unclassified failures remain open.
Nine focused tests passed, including parser/metadata errors, secret suppression,
container continuity, archive binding and single-use execution.

The v1 executed archive and receipts remain unchanged. No new target contact
occurred. Next: approve the fresh v2 archive hash before execution. Both
recipient semantics and current configuration remain unverified live; no send,
installation or container lifecycle change is included.

## Mail dependencies accepted; relay route capture incomplete — October 15, 2026

Executed both separately approved inspections once. Dependency inspection
`mail-dependency-inspection-20261015-v1` passed: cached msmtp/msmtp-mta 1.8.28-3
hashes match the reviewed packages. No-recommends simulation adds eight packages,
with zero upgrades/removals. NTP identity/boot and zero restarts were unchanged.
msmtpd is not installed on this node; future installation must retain its
intended disabled/inactive state. No packages or mail configuration were changed.

Relay inspection `mail-route-inspection-20261015-v1` was incomplete. Both rootful
containers and the host boot remained unchanged, but the inner configuration
reader failed. The collector retained only a generic error and discarded the
inner status/output, so the cause is unknown. Neither live recipient mapping
nor installed suffix behavior is accepted. No notification or retry occurred.
Private outcome.md files retain the exact approved hashes and observations.

Next: prepare a corrected read-only relay diagnostic retaining safe error
classification and exit status, then obtain approval for its fresh sealed scope.
Installation and exact-content delivery tests remain separate later stages.

## Mail dependency and recipient review prepared — October 15, 2026

The operator confirmed the Apprise API/Mailrise host at 10.1.3.83 and SSH as
`pi@svmf.local.theama.co`. The repository documents rootful Podman ownership;
the new capture checks that deployment and stops if it differs. No relay or
NTP host contact occurred during preparation.

Local Debian ARM64 msmtp/msmtp-mta 1.8.28-3 contents and maintainer scripts were
reviewed. msmtpd is packaged with disabled-by-default handling; its service
helper call is not evidence of a running listener. Target cached candidates,
dependency resolution and existing service state remain to be captured.

Upstream Mailrise parser review corrects the earlier separate-key assumption:
`notify.failure@mailrise.xyz` uses the notify route with failure notification type.
Verify installed parser behavior, current configuration and both recipient
semantics before sending. Config presence does not prove downstream delivery.

Prepared separate package and relay inspection scopes with the bounded,
single-use `run-mail-prerequisites.py` runner. Review exact sealed hashes before
execution. No install, mail configuration, cron activation or send is authorized
by these read-only captures. Private review evidence: mail-relay-review-20261015-v1.

## Timer-only correction accepted — October 15, 2026

Executed the approved `leap-timer-correction-20261015-v1` bundle, SHA-256
`ac40fb8c2fc7a8437900ef98d9e54c52bf1f5c16eb8c30b134ed4f113b976d77`.
All four acceptance checks passed; rollback was not needed. The timer is enabled
and waiting with OnBootSec=15min, OnUnitActiveSec=4w and RandomizedDelaySec=30min.
Its successful scheduled run at 7:18:55 p.m. CDT was preserved, and the next
four-week trigger passed both before and after manager reload. No new fetch
was requested. NTP retained its PID and invocation with zero restarts.

Retained realtime/monotonic evidence estimates the next trigger at November 12,
2026, 6:19:41 p.m. CST; this is not a fresh list-timers observation. Physical Pi
reboot/initial-trigger behavior and four-week soak remain untested. Execution
receipts and outcome are retained in the private operation directory.

Next: review mail relay routes and package dependencies before preparing
installation. Verify both approved recipient routes before any send; exact
recipient/content approval and downstream receipt remain required.

## Timer-only correction deployment review sealed — October 15, 2026

Prepared `leap-timer-correction-20261015-v1`, bound to SHA-256
`ac40fb8c2fc7a8437900ef98d9e54c52bf1f5c16eb8c30b134ed4f113b976d77`.
The transaction guards accepted files and NTP identity, stops the leap timer,
changes only OnActiveSec=15min to OnBootSec=15min, reloads and starts the
still-enabled timer. It preserves the prior successful scheduled run and
requires a four-week next trigger before and after another manager reload.
There is no manual fetch, leap-service start, reboot or mail. Conditional
recovery restores the old enabled timer and therefore its known recurrence
defect; unrelated drift holds recovery rather than overwriting foreign changes.

Thirteen focused transaction/sealing tests passed. Same-version systemd
integration tested the same-unit upgrade and actual transaction worker. The
upgrade preserved prior trigger history; the worker's production four-week
schedule passed both checks. A fixture that left the boot-relative initial
deadline in the future exercised real rollback; shortening only its initial
delay allowed validation of the intended late-boot deployment. Both receipts
are retained. An unexecuted draft that waited for a new initial run was
superseded before review: same-boot systemd retains the prior trigger history.

Validation evidence is in `leap-timer-deployment-validation-20261015-v1`;
the isolated test container is stopped. No production contact occurred.
Next: approve execution of the final sealed timer-only review. Actual Pi
reboot/initial-trigger behavior remains a later live acceptance check.

## Planned boot-relative leap timer restored and tested offline — October 15, 2026

Changed the candidate ntpleapfetch.timer from OnActiveSec=15min to the governing
plan's OnBootSec=15min, retaining OnUnitActiveSec=4w and RandomizedDelaySec=30min.
The live timer remains unchanged. This restores the existing plan rather than
adopting a new calendar cadence.

An isolated, network-disabled Podman container ran systemd
257.13-1~deb13u1, matching the observed target version. The actual production
timer parsed with the 15-minute boot and four-week recurrence values. An
accelerated fixture using harmless oneshot services passed late enablement,
recurrence, reload after initial firing, reload after recurrence, and enabled
startup after container restart. Its OnActiveSec control reproduced the early
reload-triggered run while the corrected OnBootSec timer did not. The accelerated
recurrence measured 20.295899 seconds for a 20-second interval plus jitter.

Tests use 3-second initial, 20-second recurrence and 1-second random delay;
they do not represent a four-week soak or a physical Pi reboot. Sources are
tests/Containerfile.leap-timer and tests/test_leap_timer_systemd.py. Logs and
image/input identities are retained in `leap-timer-validation-20261015-v1`.
The test container is stopped and retained. Next: prepare a scoped timer-only
deployment review, including existing timer-state checks, recovery, and target
acceptance of the initial run and next four-week trigger. No live reload,
restart, fetch, mail or NTP change occurred.

## Timer recurrence diagnostic passed; reload rearming corroborated — October 15, 2026

Executed `leap-recurrence-inspection-20261015-v1` once under SHA-256
`ebe26349c08a4d15f21dd8cf33e5e9bd9a0af7c081b1286769a59be3e588a66e`.
Capture passed at 7:12:55 p.m. CDT. Installed systemd is 257.13-1~deb13u1;
boot and NTP continuity passed. No timer/service change or mail occurred.

The timer retained its original 5:22:04 p.m. activation timestamp, but the
OnActiveSec expiration implies a new base inside the manager reload that
finished at 6:37:51.775876 p.m. CDT: only 2,561 microseconds before reload
completion. This strongly corroborates initial-delay rearming during reload,
matching the reviewed upstream 257.13 coldplug path. The four-week expiration
also remains present; the earlier initial-delay expression wins. The capture
does not prove the cause of every earlier repeat or instrument manager code.

Last trigger remained 6:33:59 p.m.; next captured trigger was 7:18:44 p.m. CDT
on October 15, 2026. Its subsequent completion is not established. Next:
prepare/test a correction preserving initial maintenance and four-week
recurrence across reload/reboot, then obtain separate deployment approval.
Boot-relative initial scheduling is a candidate, not an adopted change.
Mail relay requirements remain selected; both routes require verification
before sending. Evidence and outcome are retained in the diagnostic directory.

## Timer recurrence diagnostic prepared; relay requirements selected — October 15, 2026

Reviewed upstream timer.c for systemd v257.13 against the retained inventory
257.13-1~deb13u1 and the timer observations. Its reload/coldplug path can rebase
OnActiveSec from current monotonic time; the retained initial-delay base maps
near the Webmin continuation. This supports reload rearming as a hypothesis,
not a proven live cause. Prepared `leap-recurrence-inspection-20261015-v1`,
bound to SHA-256
`ebe26349c08a4d15f21dd8cf33e5e9bd9a0af7c081b1286769a59be3e588a66e`.
The read-only stage collects installed documentation, timer timestamps and
bounded manager reload records. Twenty-five focused tests passed. Execution
awaits exact hash approval; no live access or timer change occurred.

The operator selected the shared Mailrise settings: mailrise.local.theama.co
port 8025, sender domain local.theama.co, `notify@mailrise.xyz` for reporting,
`notify.failure@mailrise.xyz` for cron failures, daily 05:30 America/Chicago.
Both routes must be verified before sending. The repository Mailrise example
only establishes notify as an example; live route configuration and restricted
LAN access remain unverified. Review package/dependency and aliases requirements
before installation, and approve exact test content before delivery. Running
the reporter or enabling cron may send mail and is not a read-only check.
Private source provenance and findings are retained in
`timer-relay-review-20261015-v1`. Next: execute the sealed recurrence diagnostic;
verify relay route requirements under the owning component's scoped process.

## Mail/needrestart inspection passed; leap recurrence unresolved — October 15, 2026

Executed `mail-inspection-20261015-v1` once under SHA-256
`a1f3b85e5d711d3eeddc214c7ec46ae149f0afabcbeaf68876791b45d072bf0b`.
Capture passed at approximately 7:04 p.m. CDT. Boot and NTP continuity were
preserved. Cron and needrestart are installed; msmtp/msmtp-mta, msmtprc,
aliases, reporting script and cron entry are absent. Needrestart policy files
are present. No relay settings were available from the absent msmtprc.
Resolving the sendmail path did not establish final-file existence/executability.

Leap-maintenance journal completions at 5:55:25 p.m. and 6:33:59 p.m. CDT
were successful. Timer LastTriggerUSec matches the latter service invocation,
which returned success without replacing the not-yet-due leapfile. The next
captured trigger was 7:18:44 p.m. CDT on October 15, 2026. This closes the
unobserved scheduled-run gap but leaves the short recurrence unexplained:
the effective timer still specifies 15-minute initial delay, four-week service
recurrence and up to 30 minutes random delay. Do not accept the four-week
cadence from configuration alone. Next: inspect timer rearming/reload history
and installed behavior; continue relay/dependency review before mail deployment.
No mail, needrestart invocation, timer/service change or forced fetch occurred.
Receipts and outcome remain in the operation's private evidence directory.

## Mail/needrestart and leap-timer inspection prepared — October 15, 2026

The operator approved preparing the next baseline-app inspection and requested
the leap-maintenance schedule. Prepared `mail-inspection-20261015-v1`, bound to
SHA-256 `a1f3b85e5d711d3eeddc214c7ec46ae149f0afabcbeaf68876791b45d072bf0b`.
The existing runner now has a scoped mail/reporting mode: package inventory,
selected non-secret relay directives, sendmail path, needrestart file metadata,
and leap timer/service timestamps and recent journal records. It sends no mail,
invokes no needrestart check and changes no files, services or timers.
Twenty-three focused tests passed. No target contact occurred; next is approval
of this exact sealed execution bundle.

The timer template specifies OnActiveSec=15min, OnUnitActiveSec=4w and
RandomizedDelaySec=30min. The retained Webmin prerequisite capture reported no
LastTriggerUSec and a next monotonic trigger of 1h 46min 46.675892s.
Mapping that to its retained timer-start journal clock pair gives approximately
5:55:18 p.m. CDT on October 15, 2026. That scheduled instant is in the past;
it does not prove the run occurred. The new inspection will establish the
current next trigger and whether a scheduled run completed.

## Webmin temporary-storage inspection completed — October 15, 2026

Executed `webmin-temp-inspection-20261015-v1` once under the approved archive
SHA-256 `1def076c868841443bf60713a4e674cbfdf6e228aa40d80215e715308e9b7296`.
Transport and capture passed. `/tmp` is tmpfs with 1,990,053,888 bytes available;
the default Webmin temp directory uses 4,096 bytes. `/var/tmp` is on the ext4
root filesystem with 114,147,065,856 bytes available. Both parent temp
directories are root:root mode 1777, without symlinks. `/tmp/.webmin` is
root:root mode 0755; `/var/tmp/.webmin` is absent. No global tempdir or
tempdir_* settings were present. User overrides/environment were not collected.

There is no current byte or inode shortage. The tmpfs limit does not establish
physical RAM headroom under load, and upload/backup workload suitability remains
unassessed. Leave the current setting unchanged unless the intended workload
requires disk-backed storage; any move needs its own review. Boot, NTP and
Webmin identities remained unchanged. Raw receipts and outcome are retained in
the operation directory; no write probe, configuration or service change occurred.

## Webmin temporary-storage inspection prepared — October 15, 2026

The operator approved investigating the reported tmpfs notice. Prepared
`webmin-temp-inspection-20261015-v1` using the existing read-only runner,
bound to SHA-256
`1def076c868841443bf60713a4e674cbfdf6e228aa40d80215e715308e9b7296`.
The bundle pins the accepted Webmin continuation and both service identities.
It collects selected temp settings, directory metadata, mount backing, byte/inode
capacity and aggregate default Webmin temp usage. It excludes temp contents,
write probes and changes. Twenty focused tests passed, including scope, secret
exclusion, failed commands, boot changes, symlink rejection and bundle binding.

No target contact occurred. Next: exact sealed execution approval, then assess
the captured storage facts before proposing any temp-directory change. Existing
dual-stack operator login acceptance stands; storage suitability remains open.

## Webmin operator login accepted; temp-storage notice recorded — October 15, 2026

The operator confirmed successful authenticated `ama` login over IPv4 and IPv6
in response to the approved-management-client acceptance request. This closes
the operator login check; no passwords or cookies were collected. The original
automated receipt remains unchanged and correctly excludes authenticated login.
Client source addresses and controller policy were not independently measured.

The operator also reported Webmin's informational warning that `/tmp/.webmin`
resides on tmpfs. Local inspection of the pinned 2.670 package's
mount/system_info.pl shows this notice is triggered by the default temp directory
being on tmpfs. It is separate from the small-filesystem warning and does not
establish actual space exhaustion, a failed write or an NTP problem. No live
filesystem capacity or current temp-directory settings were collected here.

Next: scoped read-only inspection of temp settings, filesystem backing, capacity
and permissions before deciding whether a dedicated disk-backed location is
needed for expected uploads/backups. `/var/tmp/.webmin` is a candidate only;
its actual backing and available space must be observed. No directory, mount,
Webmin configuration or service change occurred. Overall production gates remain
open; Caddy integration remains a separate future project.

## Webmin continuation and local HTTP acceptance passed — October 15, 2026

Executed `webmin-continuation-20261015-v2` once, bound to SHA-256
`433a8dc440275c118d53aadb7e33ffe01f0202218190425924fedcb9ec30893a`.
The controller completed successfully at 6:37:56 p.m. CDT. Exact installed-file,
inventory and prior failed-state checks passed. The scoped failure reset
succeeded; Webmin started once and passed bounded readiness, both exact TCP
listeners, absent UDP discovery and local IPv4/IPv6 HTTP 200 checks.

The complete confirmed miniserv.conf hash remained unchanged after HTTP probes.
Final Webmin identity was active/running/enabled, PID 4534, invocation
`181ba32f1b984367a8fc07e6a8cdda5a`, zero restarts. Its guard and permit remain
installed. Recovery was not needed. NTP remained active/running/enabled, PID 814,
invocation `a87e92a403eb4f37bac65c4324157f9c`, zero restarts. No package install,
configuration rewrite, NTP/GPSD restart, clock action or reboot occurred.

Reconciled accepted-packages.tsv to the captured 693-record inventory: the six
reviewed Webmin/dependency additions are the only changes from its previous
687-record reference. Package provenance remains in the reviewed assets manifest.
Next: operator `ama` login using existing system authentication from an approved
management client over IPv4 and IPv6. Record success and address family only;
do not collect credentials or cookies. Local endpoint acceptance does not close
authenticated/client access, controller exposure or overall production gates.

## Webmin confirmed-configuration continuation prepared — October 15, 2026

Prepared `webmin-continuation-20261015-v2` from the completed field inspection.
It pins the complete confirmed miniserv.conf, including the three default theme
handlers, and retains the full-file post-start hash check. It also pins the
observed failed/failed state, prior invocation and exit result. After all
installed-file, inventory, guard, socket and NTP checks pass, it resets failure
only for webmin.service and requires inactive/dead, disabled, PID/restarts zero
before creating its permit and starting the service.

The existing bounded readiness, exact listener/HTTP checks and non-serving
recovery remain in force. No package installation or configuration rewrite is
included. Offline tests cover the ordered failure reset, rejection of changed
prior identity and unsuccessful reset containment, alongside existing readiness
and recovery cases. The fresh sibling bundle is sealed; no new target contact
occurred. Next: exact-hash execution approval, then operator login acceptance
only if automated endpoint/configuration acceptance succeeds.

## Webmin configuration additions confirmed exactly — October 15, 2026

Executed `webmin-field-inspection-20261015-v1` once, bound to SHA-256
`59938380b256345988ed439c3b53c91de64da7380af5d6814e2402d7a0a17462`.
The read-only capture completed at 6:32:31 p.m. CDT. All three default error
handlers are present. Removing only their exact lines in memory produces the
original 1063-byte file's SHA-256, matching the retained pre-start hash exactly.
The installed authentic-init.pl and login-lib.pl also match the reviewed package.
The complete byte change is therefore explained by those three additions;
there are no other configuration byte differences from that baseline.

Webmin remains disabled, failed/failed, PID 0, with no permit or port-10000
listeners. NTP remains active/running/enabled with PID 814, the same invocation
and zero restarts. The package audit is clean. No target files, service state,
packages or clocks were changed by the capture.

Next: prepare a continuation pinned to the confirmed complete configuration,
including the three handlers, and explicitly handle the observed failed unit
state. Preserve the full-file hash check and bounded readiness/HTTP/recovery
checks; no broad exception for application-written configuration is needed.
Serving and authenticated-client acceptance remain pending.

## Webmin theme write path identified; confirmation prepared — October 15, 2026

Inspected the checksum-verified Webmin 2.670 package locally. Authentic Theme's
login-lib.pl calls error_40x_handler(), whose implementation adds defaults
`error_handler_401=401.cgi`, `error_handler_403=403.cgi` and
`error_handler_404=404.cgi`, writes miniserv.conf and reloads Webmin when the
403 handler is unset. The three newline-terminated settings total exactly 78
bytes, matching the observed growth and reload. The operator subsequently
reported those exact three values in the current miniserv.conf. This strongly
supports the theme-write explanation; it does not yet exclude other byte changes.

Prepared `webmin-field-inspection-20261015-v1` to capture those three additional
non-secret fields and fingerprints of the two relevant installed theme files.
When each exact default line occurs once, the collector returns only the hash
and size of the current file with those lines removed. Matching the retained
pre-start hash would prove they account for the complete byte change without
exporting secret values or rewriting the target. A mismatch remains unresolved.
Offline tests cover exact removal, preserved unrelated bytes, non-default
handlers and secret exclusion. No new target contact occurred. Next: approve
the sealed confirmation capture before correcting continuation acceptance.

## Webmin configuration-drift inspection completed — October 15, 2026

Executed `webmin-config-inspection-20261015-v1` once, bound to SHA-256
`33fe12c3b3874c71b774e0258f0d34157f3e48296eb6cf5f213ec2d65b2c0e10`.
The read-only capture completed at 6:24:13 p.m. CDT. All 16 retained miniserv
settings match the pre-start inspection, including HTTP bindings, IPv6, subnet
allowlist, `ama`, sudo, session and disabled UDP discovery. The file grew from
1063 to 1141 bytes and its hash changed; ownership and mode remain root:root
0600. The omitted fields and full pre-start contents were not captured, so the
specific rewritten fields remain unknown. Unchanged selected policy does not
establish that every other change is harmless.

The error log records startup, IPv6/PAM availability, a configuration reload at
6:17:37 p.m. and shutdown at 6:17:39 p.m. The journal records process exit status
1 during the recovery stop. Webmin is disabled, MainPID 0, failed/failed, with
no TCP/UDP port-10000 sockets or permit. This refines the earlier non-serving
recovery result; it is not an active service. The journal's startup PAM failure
is consistent with the reviewed miniserv startup self-test; no `ama` login was
submitted by these operations, and authentication acceptance remains pending.

NTP remains active/running/enabled on PID 814 and the same invocation, with zero
restarts; the package audit is clean. Next: inspect remaining non-secret field
names/values and the package's configuration-write paths before correcting the
drift gate. A further continuation must account for the observed failed unit
state. No service, configuration or package changes occurred in this inspection.

## Webmin configuration-drift inspection prepared — October 15, 2026

Prepared `webmin-config-inspection-20261015-v1` against the continuation's
completed non-serving recovery, reusing the tested read-only inspection runner.
It captures selected miniserv settings and the full-file hash, Webmin journal
and error log, unit/permit/socket state, package inventory and implementation
fingerprints while checking NTP continuity. No new target contact occurred.

Compare the selected settings with the retained pre-start inspection. The full
pre-start configuration was not retained, so a complete historical field-level
diff cannot be reconstructed. Unchanged access fields alone would not explain
all full-file drift. The sealed review states that limitation and does not
relax the acceptance gate. Next: exact-hash execution approval for this capture.

## Webmin continuation reached HTTP, then recovered — October 15, 2026

Executed `webmin-continuation-20261015-v1` once, bound to SHA-256
`36b7a172d6e2da6f87dccf3de5fb767b58b49a24a03180a75d3fab2b5452c29e`.
The controller completed at 6:17:40 p.m. CDT with acceptance false. Exact
installed-file/inventory and stopped-state preflight passed. The bounded wait
observed three empty TCP samples before both approved listeners appeared on
the fourth; UDP discovery remained absent. Webmin stayed on PID 4034 with zero
restarts throughout readiness. Both local IPv4 and IPv6 HTTP probes returned 200.

The subsequent full-file miniserv.conf hash check failed with
`configuration drift after start`. The operation did not retain the changed
configuration contents or final hash, so it does not establish which settings
changed or whether the access policy was affected. Do not infer benign startup
normalization or weaken the gate from these HTTP successes alone.

Approved recovery stopped/disabled Webmin, removed this operation's permit and
confirmed no port-10000 TCP/UDP sockets. Installed packages and configuration
were retained. Final NTP identity remained PID 814, invocation
`a87e92a403eb4f37bac65c4324157f9c`, zero restarts, active/running/enabled.
No package installation, configuration rewrite by the controller, retry or
further target contact occurred.

Next: inspect the changed Webmin configuration's non-secret settings and startup
diagnostics read-only, then determine the required correction from that evidence.
Readiness is proven for this attempt; overall serving and authenticated-client
acceptance remain pending. Preserve both executed bundles unchanged.

## Webmin bounded-start continuation prepared — October 15, 2026

Added a 60-second application-readiness wait to the Webmin worker and prepared
`webmin-continuation-20261015-v1` from the accepted startup inspection. Empty or
partial approved TCP listener sets may settle until the deadline. Unexpected
TCP/UDP listeners, service failure, restart count or process/invocation change
fail immediately. Both local HTTP endpoint checks and final service/configuration
identity checks remain required; authenticated `ama` acceptance stays separate.

The continuation checks the inspected installed inventory and exact root-owned
unit, guard, wrappers, configuration and miniserv file identities. It requires
the recovered stopped/disabled state, absent permit and free port before creating
its own permit and enabling/starting Webmin. It does not install packages,
rewrite configuration or change APT repositories. Existing non-serving recovery
stops/disables Webmin and removes only this operation's permit on failure.

Focused offline tests cover delayed/partial readiness, timeout, service/restart/
UDP failure, configuration drift, single-use sealing and recovery. The fresh flat
bundle contains no package payloads or prior archives. No target contact occurred
during preparation. Next: exact-hash execution approval for the continuation;
Webmin serving and client-login acceptance remain pending.

## Webmin startup inspected — October 15, 2026

Executed `webmin-startup-inspection-20261015-v1` once, bound to SHA-256
`77c2e57b06cf05a7016e78976b16053dbb7b097f781d3128a5b27c87a26f387c`.
The read-only capture completed at 6:08:59 p.m. CDT. Webmin is inactive/disabled,
with no port-10000 TCP/UDP listeners and no permit marker. Its HTTP configuration
hash is unchanged, both miniserv implementation fingerprints match the reviewed
candidate, and dpkg audit is clean. NTP boot/process/invocation identity and
zero restarts were preserved throughout the capture.

The generated Webmin unit uses `Type=simple`. Its journal records startup at
6:00:06.423623 p.m. and recovery stopping at 6:00:06.500749 p.m.; monotonic
timestamps put the interval at 77.126 ms. The captured journal reports no
application error; miniserv.error and miniserv.pid are absent. The controller
tested sockets immediately after systemd startup and stopped Webmin before
application readiness was established. This identifies a missing readiness
wait, but does not prove that Webmin would subsequently start successfully.

Next: prepare and test a bounded readiness wait and a separately sealed
continuation from the recovered installation. Retain exact HTTP bindings,
allowlist, `ama` authentication policy and non-serving recovery; fail promptly
on unexpected listeners or service failure. No service change or HTTP/login
probe occurred during this inspection. Serving/client acceptance remains open.

## Webmin startup inspection prepared — October 15, 2026

Prepared `webmin-startup-inspection-20261015-v1` from the completed installation
recovery, using the existing repository inspection runner. It collects bounded
current-boot Webmin journal/error records, unit/socket state, selected HTTP
settings, guard/permit and generated startup files, installed-package state and
miniserv fingerprints. It verifies the retained NTP identity before and after.
The review excludes service changes, HTTP/login probes and unrelated leap-timer
or firewall collection. Missing files remain findings, not invented evidence.

The new flat bundle contains code and selected baseline hashes, with no nested
installation archive or packages. Inspection and installation regression tests
passed locally. No new target contact occurred. Next: obtain execution approval
for the sealed diagnostic hash, then interpret the captured startup evidence
before preparing any corrected continuation. Webmin remains unaccepted.

## Webmin installation recovered to non-serving state — October 15, 2026

Executed approved `webmin-install-20261015-v1` once, bound to SHA-256
`529b8dd24fe07347e70f960a4b2a9a0fcf801d69b0049065874f945a37d4502e`.
The controller completed at 6:00:07 p.m. CDT with acceptance false. Webmin 2.670
and all five pinned dependencies installed successfully; dpkg audit and exact
package checks passed. The first-start guard kept Webmin inactive during package
configuration. HTTP policy and the reviewed repository files were installed.

After the permitted start, systemd reported active/running, but the immediate
TCP port-10000 query returned no sockets. The exact-listener check therefore
failed; this was not an observed wildcard bind. HTTP endpoint and authenticated
login acceptance were not reached. Startup timing is a hypothesis, not a
confirmed cause; no Webmin startup journal was captured by this operation.

Approved recovery stopped and disabled Webmin, removed the permit marker and
confirmed no TCP/UDP port-10000 listeners. Packages and configuration remain
installed. Final timeservice identity was unchanged: PID 814, invocation
`a87e92a403eb4f37bac65c4324157f9c`, zero restarts, active/running/enabled.
Private result, command evidence and outcome are retained in the operation's
own directory. No retry or further target action was performed.

Next: inspect retained Webmin startup diagnostics and current recovered state
under a scoped read-only review before preparing any corrected continuation.
Keep the executed bundle immutable. Authenticated client acceptance and the
first scheduled leap-maintenance observation remain pending.

## Webmin HTTP installation prepared — October 15, 2026

The user revised the approved access protocol from HTTPS to HTTP, retaining the
Default LAN IPv4/ULA allowlist and `ama` system authentication. Recorded the
unencrypted interim policy and separate future Caddy reverse-proxy project in
the governing plan. Earlier HTTPS proposals below are superseded by this choice.

Prepared repository-owned installation and sealing code with pinned Webmin
2.670 and five Debian dependency packages. A persistent systemd condition blocks
package-triggered startup until the exact HTTP policy is configured and checked.
The gate does not depend on an old evidence directory. Offline tests cover
dependency rejection, first-start ordering, HTTP/listener checks, one-use sealing
and recovery to a non-serving state with packages retained. The actual package's
subnet matcher was exercised for allowed/denied IPv4 and IPv6 addresses.

The sealed review separates local installation acceptance from the operator's
authenticated `ama` browser acceptance. No password submission or TLS acceptance
is implied. No live package, service, repository, firewall or clock change
occurred during preparation. Execution awaits the fresh bundle's exact hash
approval; a full ARM64 package installation remains untested offline.

## Webmin provenance and management scope reviewed — October 15, 2026

Reviewed official Webmin stable metadata and package 2.670 locally. Verified
the repository signature with developer fingerprint
`7D1AE915F3DCFADA344A4FCB2D223B918916F2A2`, the ARM64 index checksum and the
architecture-all package checksum. Reviewed setup and package maintainer scripts
without running them. The package starts Webmin during configuration; the next
installation design must constrain the first start, not only later operation.

Signed Debian Trixie metadata and the observed host inventory identify five
additional candidates: libauthen-pam-perl, libio-pty-perl, libnet-ssleay-perl,
perl-openssl-defaults and libsocket6-perl. All five downloaded candidates matched
the signed index; their control archives contain no maintainer scripts.
Installed Perl's matching metadata provides the Digest SHA/MD5 dependencies.
This is an offline candidate assessment, not a target APT resolution result.

The user approved direct HTTPS from `10.1.0.0/22` and matching ULA
`fd36:5aa8:6971:1::/64`, using `ama` with existing system authentication.
Recorded this scope in the plan. Local review evidence is retained separately
under `webmin-provenance-20261015-v1`; no target contact, installation or system
trust-store change occurred. Next: prepare the scoped installation review with
exact dependency checks, first-start restrictions, TLS/login acceptance and
rollback. Overall production acceptance and first scheduled leap-run observation
remain pending.

## Webmin prerequisites inspected — October 15, 2026

Executed approved `webmin-inspection-20261015-v1` once, bound to SHA-256
`f1875d84f25047da6fcc1c03b6cd4dab17deb60cee4cbcc972531e7353ba9918`.
Capture completed at 5:28:25 p.m. CDT on the accepted boot with unchanged
timeservice identity and zero restarts. Webmin package, service and miniserv
configuration are absent; no TCP listener uses port 10000. The arm64 package
audit is clean. Perl, OpenSSL, PAM runtime, unzip and shared-mime-info are
installed; libnet-ssleay-perl, libauthen-pam-perl and libio-pty-perl are absent.
These are observed package facts, not an accepted dependency closure.

The host nftables command succeeded with an empty ruleset. This does not prove
controller firewall policy or External reachability. Only Debian/Raspberry Pi
source filenames were observed; source contents, repository keys and candidate
Webmin package metadata were not collected. Next, review repository/key/package
provenance, exact dependencies and intended management-access scope before
preparing any installation.

The leap timer remains enabled/active/waiting with an empty last-trigger field.
Its journal shows the successful 5:22:03 p.m. manual check and timer activation,
not a scheduled run. First scheduled-run acceptance remains pending. No target
configuration, service, package or clock changes were made by this inspection.

## Webmin prerequisite inspection prepared — October 15, 2026

Prepared `webmin-inspection-20261015-v1` from accepted leap-maintenance
activation. The read-only scope covers installed packages, OS/architecture,
Webmin service and selected bind/TLS/access settings, listeners, routes and
host firewall rules. APT source filenames and hashes are retained without
source contents or credentials. It also captures leap timer trigger/service
timestamps and journal evidence to distinguish scheduled from manual runs.

The standalone flat bundle uses repository-owned code and selected baseline
data. No target contact, package lookup/download, installation, service change
or forced timer run occurred during preparation. Execute only after approval
of the sealed archive hash. Webmin provenance and External access remain
unaccepted; a missing tool or package is a finding, not installation authority.

## Leap-maintenance activation accepted — October 15, 2026

Executed approved `leap-activation-20261015-v1` once, bound to archive SHA-256
`3af217b73e049c71ea462f58e373fe98ea5841a51d82d2f799290a74a6c6eb29`.
Target-side unit validation, forced isolated IANA HTTPS fetch and ordinary
maintenance execution passed. Installed the corrected service with explicit
prefetch units and zero inter-attempt delay. The unchanged timer is enabled,
active and waiting with a finite next trigger. The live leapfile and protected
file identities remained unchanged; timeservice retained its accepted PID and
invocation with zero restarts. No rollback was needed.

The forced download remains in the private operation directory as evidence.
The timer's first scheduled run is still unobserved; its initial 15-minute delay
plus randomized delay differs from the subsequent four-week interval. Overall
production readiness remains open. Continue the remaining Phase 3 application,
hardware, network and final-observation gates; scope Webmin inspection next.

## Leap-maintenance activation prepared — October 15, 2026

Prepared the separate activation workflow from the completed leap inspection.
The candidate corrects both `-e "60 days"` and the retry delay: `-i` is minutes,
so use zero inter-attempt delay under the existing 120-second service timeout.
The operation tests a forced HTTPS download in a private directory, installs the
corrected unit, checks ordinary maintenance and enables the unchanged timer.
It requires NTP continuity and retains conditional rollback to the original unit
and disabled timer. The new review is a flat sibling operation; historical
bundles remain unchanged. Execution awaits approval of its archive SHA-256.

## Leap-maintenance inspection completed — October 15, 2026

Executed approved `leap-inspection-20261015-v1` once. All selected files and
commands were captured on the accepted boot; timeservice retained identical
before/after service state and zero automatic restarts. The utility and both
manuals match the accepted source-release manifest. The leapfile checksum
validates, its bytes match the repository copy, and both file and NTP report
expiry June 28, 2027. The timer remains disabled and inactive.

The installed command has a preparation defect: `-e 60` omits required units.
The installed script/manual require units; GNU date rejects `NOW + 60`.
Corrected the repository unit to pass `-e "60 days"` and added a regression
using the actual date parser. The installed unit remains unchanged. The manual
documents daily leapfile checks without a restart command; preserve that
behavior. Next is a sealed activation review including the unit correction,
target-side validation, before-state/rollback, bounded maintenance execution
and timer acceptance. No download, leapfile update or timer activation occurred.

## Leap-maintenance inspection prepared — October 15, 2026

Prepared `leap-inspection-20261015-v1` from accepted post-reboot client v1 and
boot observation 6. The standalone repository collector reuses the bounded
read-only SSH/file helper and pins selected baseline data without nested
archives. It captures installed leap utility/manuals, service/timer, leapfile,
metadata, current journal and localhost NTP state. It never invokes the fetch
utility or changes a timer. No target contact occurred during preparation.
Next is approval of the sealed inspection, followed by evidence-based activation
preparation. Timer activation remains separately gated.

## Remaining production gates reconciled — October 15, 2026

The [readiness review](docs/PRODUCTION-READINESS.md) separates accepted runtime,
RTC and client checks from remaining Phase 3 host gates and later rollout work.
The immediate next step is a scoped read-only leap-maintenance inspection before
preparing timer activation: the accepted boot baseline keeps the timer disabled.
Webmin, msmtp, munin-node and userspace watchdog are absent from the retained
post-reboot package inventory. Reporting delivery, sustained hardware health,
complete network persistence, final observation and inventory remain open.
Fresh-install entry paths still need completion before workflow reuse on the
primary. DNS SRV deployment is Phase 5; mDNS success does not close it. Optional
tuning and untested power-loss RTC retention are not silently added as warm-boot
failures. No new target contact or live change occurred during this review.

## Post-reboot client/discovery accepted — October 15, 2026

Executed approved `client-postboot-20261015-v1` once, completing at 4:43:25 p.m.
CDT. Both IPv4 and IPv6 passed synchronized stratum-1 PPS client-response checks
and administrative query denial. Native Windows discovery matched the NTP
service, hostname, port 123 and both fixed addresses; three reply packets were
retained. IPv6 address advertisement was proved over IPv4 multicast, not IPv6
multicast transport. The result is bound to accepted boot observation 6 after
convergence. No SSH, service changes, clock adjustments or reboot occurred.

Boot/RTC structural persistence, post-reboot convergence and these final client
checks have passed. Next is reconciliation of the remaining deployment-plan
acceptance gates before declaring overall production readiness. Battery-backed
RTC retention through power loss remains untested.

## Post-reboot client/discovery review prepared — October 15, 2026

Prepared `client-postboot-20261015-v1` from accepted boot observation 6 after
convergence. The client sealer now accepts boot receipts through the repository
boot validator, binds the new boot and unchanged daemon pair to the resumed
handoff, and requires accepted drift/RTC persistence and enabled service state.
The flat package retains the existing dual-stack NTP/query-denial checks and
native Windows discovery method with the previously observed source address.
No live probes or service changes occurred during preparation. Next is execution
approval of this review bound to its sealing.json SHA-256. Final post-reboot
client acceptance and overall production readiness remain pending.

## Boot/RTC structural persistence accepted — October 15, 2026

Post-reboot convergence passed at 4:34:55 p.m. CDT. Observations 5 and 6 met
readiness 392 seconds apart with the same boot and daemon pair and zero automatic
restarts. Latest offset was +0.574 ms and root dispersion 2.342 ms; PPS remained
selected, leap 0, stratum 1, with reach 255 on all five sources. The private
convergence result pins both observation hashes. Next is separately reviewed
final post-reboot client timing/native Windows discovery acceptance. Overall
production readiness and battery-backed power-loss retention remain pending.

Observation 5 at 4:28:23 p.m. CDT passed all timing-readiness checks: PPS
selected, leap 0, stratum 1, offset +0.425 ms, root dispersion 2.623 ms, reach
255 on all five sources and zero automatic restarts. This is the first ready
post-reboot observation. Next is observation 6, no earlier than 4:33:23 p.m.
CDT, to establish the required five-minute separation. Convergence and final
post-reboot client/discovery acceptance remain pending.

Read-only observation 3 at 4:21:27 p.m. CDT remained below timing acceptance.
Offset improved to -0.457 ms and root dispersion to 4.730 ms; PPS remained
selected, leap 0, stratum 1, with reach 255 on all five associations and zero
automatic restarts. Next is observation 4, no earlier than 4:21:57 p.m. CDT.
Convergence and final post-reboot client/discovery acceptance remain pending.

Read-only observation 2 at 4:19:44 p.m. CDT remained below timing acceptance:
PPS selected, leap 0, stratum 1, offset -1.248 ms and root dispersion 6.312 ms.
All five associations had reach 255. Timeservice remained active and enabled
with zero automatic restarts. Next is observation 3, no earlier than 4:20:14 p.m.
CDT; convergence and final post-reboot client/discovery acceptance remain pending.

Executed approved `production-boot-20261015-v2` once. Pre-reboot RTC checks
passed, timeservice was enabled, final learned drift was retained, and one reboot
was submitted. The initial SSH connection closed during reboot; immediate
verification/readback found SSH unavailable. Resume attempt 1 completed structural
handoff on the new boot without repeating reboot or invoking recovery.

The new boot passed RTC identity, UTC policy, fake-clock absence, readback and
kernel RV3028 system-clock initialization checks. Saved drift reuse was proved
from the new protocol frequency event. Timeservice is enabled and active with
zero automatic restarts; daemon/SHM, hardware, configuration and dual-stack
SSH/client structural checks passed. No RTC write or power-loss test occurred.

Observation 1 at 4:10:42 p.m. CDT remained below timing acceptance: PPS selected,
leap 0, stratum 1, offset +38.986 ms and root dispersion 3993.120 ms. Keep the
service running. Next is authorized observation 2, no earlier than 4:11:12 p.m.
CDT, followed by continued convergence monitoring. Two ready observations at
least five minutes apart and final post-reboot client/native Windows discovery
acceptance remain pending. Warm reboot success does not prove battery-backed
power-loss retention or overall production readiness.

## Boot/RTC persistence review prepared — October 15, 2026

Prepared `production-boot-20261015-v2` from acquisition-upgrade observation 3,
accepted RTC commissioning v3 and accepted final client/discovery v2. The flat
bundle pins repository code and selected baseline data without nested archives.
It permits one console-backed warm reboot, preserves learned drift and uses the
installed acquisition-aware startup policy. Read-only RTC checks run before
service changes and after reboot, including the new boot's kernel RV3028
system-clock initialization record. It includes no RTC write or power-off test;
battery-backed power-loss retention remains unproven.

All 863 offline tests passed, including RTC rejection before mutation and
post-reboot failure/recovery paths. Two retained RTC receipt files were tightened
to owner-only permissions; their contents and historical archives are unchanged.
Preparation made no target contact or live changes. Next is approval of this
new review bound to its sealing.json SHA-256, with execution starting before
10:00:25 a.m. CDT on October 16. Console/media recovery must be available.
Convergence and final client/discovery acceptance follow the reboot separately;
overall production readiness remains pending.

## Post-upgrade final client checks accepted — October 15, 2026

Executed the approved `client-native-discovery-20261015-v2` capture once at
3:54:49 p.m. CDT. IPv4 and IPv6 returned synchronized leap-0, stratum-1 PPS
responses and denied administrative queries. Native Windows discovery matched
the NTP service, hostname, port 123 and both fixed addresses; three reply packets
were retained. Both address advertisements were observed over IPv4 multicast;
IPv6 multicast transport is not claimed.

The client result is bound to acquisition-upgrade observation 3 after convergence
acceptance. No service changes, SSH, clock adjustments, restart or reboot occurred.
Next is the separately reviewed boot/RTC persistence stage using the installed
acquisition-aware policy. Overall production readiness remains pending.

## Post-upgrade final client review prepared — October 15, 2026

Prepared `client-native-discovery-20261015-v2` against acquisition-upgrade
observation 3, after convergence acceptance. The flat package pins the existing
dual-stack NTP/query-denial checker and native Windows discovery capture, using
the previously observed workstation source address. It verifies both advertised
addresses through native IPv4 multicast; IPv6 multicast transport is not claimed.
Sealing verified the current code, accepted observation and resumed handoff.
No packets, SSH commands or live changes were made during preparation. Execute
only after approval of the new review bound to its sealing.json SHA-256.

## Acquisition upgrade structural handoff accepted — October 15, 2026

Convergence passed at 3:51:06 p.m. CDT: observations 2 and 3 met readiness
374 seconds apart, with unchanged daemon identities and zero automatic restarts.
Latest offset was +0.037 ms and PPS jitter 0.006 ms; PPS remained selected,
leap 0, stratum 1, with reach 255 on all five sources and eight cookies per
NTS upstream. The operation's convergence result retains both observation hashes.
Next is final client timing/native Windows discovery for this invocation, then
separately approved reboot/RTC persistence validation. Boot enablement is still
disabled; these read-only checks made no service changes.

Observation 2 at 3:44:52 p.m. CDT passed readiness: PPS selected, leap 0,
stratum 1, offset +0.041 ms and PPS jitter 0.051 ms. All five sources retained
reach 255, each NTS upstream had eight cookies, and service PID/restart count
were unchanged. Require another ready observation at least 300 seconds later
before convergence acceptance; final client/discovery acceptance remains pending.

Read-only convergence observation 1 at 3:36:21 p.m. CDT retained PPS selection,
leap 0, stratum 1 and the same service PID with zero restarts. All sources had
reach 255 and all three NTS upstreams had eight cookies. Offset was -0.103 ms;
PPS jitter was 1.489 ms, above the 1 ms readiness limit. Convergence remains
pending; continue at the degraded 30-second observation cadence. No service
change or recovery occurred.

Executed the approved `production-acquisition-20261015-v1` apply once. It returned
pending startup; resume attempt 1 completed pairing, saved-drift protocol proof,
all five associations, dual-stack readbacks and structural client/query-denial
checks. The independent watchdog was cancelled after handoff. Bootstrap recovery
was not needed. Timeservice remains active with zero automatic restarts and boot
enablement disabled; the new runtime and wait recipe passed installed-file checks.

The first handoff measurement selected PPS, leap 0, stratum 1 and passed the
existing readiness predicate. This single sample is not convergence acceptance.
Next: convergence observations at the sealed cadence, followed by final client
timing/native discovery acceptance. Cold-acquisition and reboot/RTC persistence
acceptance remain pending. No reboot, boot enablement, package change or RTC write
occurred during the upgrade. The independent operation directory retains the
apply/resume outcomes and command/transport evidence.

## Acquisition upgrade review sealed — October 15, 2026

Prepared `production-acquisition-20261015-v1` as a new flat sibling package,
using the accepted all-source start, observation 18 and that invocation's
structural dual-stack client proof. The inherited observation window remains
unchanged. The review explicitly leaves final timing/native-discovery acceptance
after the upgrade; it does not reuse an earlier daemon's final client receipt.

The candidate installs the pinned wait recipe, supervisor and pairing helper
through a controlled restart with saved drift and acquisition-aware recovery.
It preserves the NTP configuration and unit contents and does not enable boot
startup, reboot, write the RTC or modify packages. Full offline tests and focused
sealer rejection tests passed. Execution is not authorized by preparation:
approve the new review bound to its sealing.json SHA-256 before target contact.

## Acquisition-aware activation and recovery prepared offline — October 15, 2026

Updated transition and boot controllers to return pending acquisition and resume
the existing startup. Protected progress binds the boot, supervisor and GPSD
invocation. The transition watchdog preserves fresh acquisition beyond its old
600-second cutoff; stale progress and actual faults retain bootstrap recovery.
The 120-second structural and 600-second handoff limits now begin at pairing
success. Boot keeps its console-backed recovery model. Initial apply/reboot still
expires, while initiated acquisition remains resumable afterward.

The controlled-restart sealer can pin/install the wait recipe and both repository
runtime scripts, backing up replacements and preserving drift. Client and later
restart/boot prerequisites can consume a handoff completed during resume. Tests
cover delayed acquisition, stale/foreign records, post-pairing failure, rollback,
handoff and expiry. No target contact or live changes occurred. Next: prepare a
fresh sealed acquisition-upgrade review from accepted prerequisites, then obtain
execution approval before the controlled restart. Reboot acceptance remains later.

## Production PPS acquisition policy prepared offline — October 15, 2026

The operator approved reconciling startup with the documented PPS acquisition
delay. Repository code now supports an explicit production wait policy, retaining
30-second bounded observation windows and the five-match leap-0 pairing test
without a total acquisition deadline. GPSD remains running during acquisition;
ntpd launches with all sources after pairing passes. Protected progress records
distinguish acquisition from failure. Legacy recipes retain bounded behavior.
Offline tests exercise actual matching after 13 minutes and after 30 minutes,
stop/reaping, invalid leap samples, malformed streams, wrong mapping and monitor
failure. No live configuration, service or boot changes were made.

The controller follow-up is recorded above. Neither offline implementation nor
its tests establishes cold-start/reboot acceptance.

## RTC UTC set/readback accepted — October 15, 2026

The approved `rtc-set-readback-20261015-v3` executed once at approximately
2:39:40 p.m. CDT and passed. Installed utility/manual integrity, RV3028 identity,
UTC policy and fresh PPS synchronization were verified. The RTC was set from
system time once using explicit UTC and no adjtime file; readback passed the
reviewed two-second tolerance. NTP remained PPS-selected, leap 00, stratum 1,
with the same timeservice process/invocation and zero automatic restarts.
Boot and protected clock configuration were unchanged; no system-clock step,
service restart or reboot occurred. The private outcome retains timing brackets
and command results. The write/readback gate is accepted, but battery retention
and final reboot persistence remain pending. Reconcile the 30-second pairing
gate with cold-receiver PPS acquisition before cold-start/boot acceptance.

## RTC write held at clock-property preflight — October 15, 2026

The approved `rtc-set-readback-20261015-v2` executed once and held before any
hwclock invocation. The comma-separated timedatectl property filter returned
empty output with exit 0; UTC/synchronization acceptance could not pass.
Utility integrity and RTC identity checks passed, and timeservice was running
with the same process/invocation and zero restarts. No RTC write, service change
or reboot occurred. No ntpq readiness query was reached, so this is not evidence
of synchronization loss. The utility installation remains accepted.

The repository now reuses the unfiltered timedatectl show query already proven
in the RTC inspection. Fourteen focused tests pass, including exact query shape
and rejection of empty output before device access. The executed bundle remains
immutable; a fresh RTC-write review replaces it for separate execution approval.

## RTC utility installation accepted — October 15, 2026

The approved `rtc-utility-install-20261015-v2` executed once and passed.
util-linux-extra 2.41.5-0+deb13u1 is the only package addition; all dependencies
were already satisfied. Package verification, exact hwclock/manual hashes and
dpkg audit passed. Timeservice remained active/running with the same MainPID
and invocation, zero automatic restarts, unchanged boot and protected clock
configuration. No recovery, RTC write, service restart or reboot occurred.

The prior 686-record accepted-packages.tsv exactly matched the captured
pre-install inventory; its mirror now contains the accepted 687 records.
The durable asset table includes the separately pinned RTC package manifest.
Next is separate approval of `rtc-set-readback-20261015-v2`; it rechecks the
installed utility, RV3028 identity and fresh PPS synchronization before writing.
Battery retention and reboot/cold-start acceptance remain pending.

## RTC package and set/readback preparation — October 15, 2026

The approved `rtc-utility-install-20261015-v1` was executed once and failed:
the reused helper's PATH omitted administrative directories, so dpkg could not
find ldconfig/start-stop-daemon. The conditional removal hit the same defect.
Captured package inventories before installation and after failure are identical;
util-linux-extra remains absent. Dependency checks passed. No RTC write,
service-change command or reboot was submitted; no final service readback was
reached. The private stage/evidence remain intact and were not replayed.
The worker now sets an explicit administrative PATH for installation and recovery;
13 focused tests pass, including required-tool resolution. Successor installation
and RTC-write bundles require fresh hashes and separate execution approval.
The plan now explicitly lists util-linux-extra and its versioned dependencies.

The operator authorized verifying package contents/dependencies and preparing
installation followed by RTC set/readback. The exact util-linux-extra ARM64
payload, version 2.41.5-0+deb13u1, was fetched locally and matched the SHA-256 in
the authenticated Debian security index. Both security release signatures were
verified; no target contact or package installation occurred during preparation.
The package contains hwclock and its manual, other util-linux tools, and six
no-rename compatibility diversions in preinst, removed by postrm. No postinst
or service units are supplied. Its dependency constraints were verified from
package control data; current target satisfaction remains a live preflight gate.

The repository now pins the payload and owns separate install and RTC-write
operations, reusing bounded inspection transport. Installation permits no
dependency upgrades and checks other package states and service continuity.
RTC writing requires the verified utility and fresh synchronized PPS, uses
explicit UTC without adjtime changes, and retains readback. Reviews remain
separately approved: accept installation before executing the RTC operation.

## RTC commissioning added to acceptance — October 15, 2026

The approved `rtc-utility-inspection-20261015-v1` executed once. All inspected
hwclock/fake-hwclock executable paths and manual paths were absent, including
resolved `/sbin` aliases. util-linux 2.41.5-0+deb13u1 is installed;
util-linux-extra and fake-hwclock are not. Cached APT policy offers
util-linux-extra 2.41.5-0+deb13u1; payload contents/dependencies still require
verification before a package stage. The util-linux file list identifies
`/usr/share/doc/util-linux/hwclock.txt`, whose contents were not in the approved
capture scope. No packages, clocks or services were changed. Next prepare the
scoped utility provisioning stage, then RTC commissioning; no fake-clock removal
or legacy udev edit is justified. The private outcome preserves missing-component
statuses separately from successful transport/capture completion.

The operator approved resolving hwclock utility/documentation availability.
A separate `rtc-utility-inspection-20261015-v1` review is prepared using the
existing bounded inspection runner's utility-only scope. Offline tests cover
merged `/sbin` aliases, missing files, unexpected destinations and a command set
limited to package queries. Preparation made no target contact; package changes
and RTC writes are outside this review.

The separately approved `rtc-inspection-20261015-v1` executed once at about
1:42:16 p.m. CDT. RV3028 at I2C 0x52 was identified as rtc0; the current-boot
kernel journal records initializing system time from it. RTC and system time
agreed to the displayed second with UTC RTC policy. NTP remained PPS-selected,
leap 0, stratum 1. No target configuration, service or RTC time was changed.
fake-hwclock was not installed and its inspected units were absent; no removal
is justified. hwclock.service was masked, independently of the proven kernel
RTC boot path. The hwclock manual was missing, util-linux-extra was uninstalled,
and a `/sbin/fake-hwclock` read rejected a symlink ancestor. Resolve utility and
documentation availability before preparing an explicit RTC write. Readback
does not establish battery retention, and final commissioning/reboot acceptance
remains pending. The private inspection outcome retains these limitations.

Retained convergence observations 17 and 18 passed readiness 301 seconds apart;
the local observer recorded `convergence_accepted: true`. No additional observer
or target contact was started for RTC preparation. The next gate is the scoped
read-only RTC inspection, followed by separately reviewed commissioning and
boot/persistence validation. The inspection runner now has a tested `seal-rtc`
scope using current repository code and flat accepted start/convergence data.

The operator approved closing the plan gap for setting the onboard RTC and
disabling confirmed fake-hwclock mechanisms, and supplied the Uputronics
Raspbian instructions as reference. Phase 3 now requires target-specific RTC
inspection and commissioning before final boot/persistence acceptance; Phase 8
explicitly includes this evidence in the reproducibility audit. OPERATIONS owns
the inspection, synchronized-time write/readback, fake-clock handling and reboot
sequence. Historical udev edits and package commands are not approved Trixie
changes. No RTC write, fake-clock change or reboot was performed for this update.
Prepare the scoped RTC inspection while leaving the running service unchanged.

## Unchanged all-source start accepted; convergence monitoring — October 15, 2026

Executed the approved `production-start-20261015-v1` once. Structural handoff
completed at 1:13:24 p.m. CDT. The first fresh protocol frequency event matched
the preserved saved drift. Both SHM attachments, all five associations, dual-stack
readbacks and structural client checks passed. The watchdog was cancelled;
bootstrap fallback was not needed. No configuration replacement, daemon-reload,
boot enablement or reboot occurred.

Timeservice is running, with boot enablement still disabled. Subsequent approved
observations selected PPS with zero automatic restarts, but timing readiness was
not yet accepted when this entry was written. A bounded local observer remains
active at the sealed 30/300-second cadence. It stops on error, window expiry,
attempt 60, or two ready observations at least five minutes apart. Settling does
not shut down the service. Its invocation/session and incremental log offsets
are recorded with the independent start bundle. Read its `convergence-result.json`
and retained observations before starting another observer or proposing the next
boot/persistence review. Production acceptance remains pending.

## Unchanged all-source start continuation prepared — October 15, 2026

The operator approved preparing a corrected continuation and explicitly requested
reuse of tested artifact validation. The existing production transition worker
now accepts a start action for the recovered stopped service. It uses the same
preflight, executable reader, drift/protocol proof, transaction watchdog,
structural handoff, observation cadence and bootstrap fallback already exercised
by the transition/restart lifecycle. Only configuration replacement and
systemd daemon-reload are skipped, as they are for controlled restart.

The sealer consumes the successful boot-recovery receipt and selected baseline
and configuration data, using the existing archive/checksum helpers. It does not
import historical code or nest packages. A new sibling start bundle preserves
the installed all-source configuration and drift; it does not change boot
settings, submit a reboot or claim production acceptance. Regression coverage
includes a 2 MiB native binary, changed binary/drift rejection before mutation,
unchanged configuration through startup failure/watchdog recovery, and a sealed
start built from recovered-state data. No target contact occurred during this
preparation. Next execute only the separately approved start bundle, then monitor
convergence before resuming boot/persistence work.

## Bootstrap-only recovery completed — October 15, 2026

Executed the separately approved `production-boot-recovery-20261015-v1` once.
The corrected executable reader accepted the pinned native binaries. Failed-stage
state/specification continuity and installed configuration checks passed before
recovery. The worker confirmed timeservice stopped and disabled, then enabled
and started systemd-timesyncd. Recovery completed on the same boot; no reboot
was submitted. The retained drift checksum matches the stopped-state value.
Configuration, boot files and original failed-stage evidence were preserved.

NTP serving remains stopped. Active timesyncd is a bootstrap recovery result,
not proof that synchronization has completed. Production/boot acceptance remains
pending. Next prepare a separately approved continuation from this recovered,
stopped all-source state. The consumed boot stage requires a running prerequisite
and must not be replayed; neither the old PPS-first wrapper nor an earlier
activation archive is the continuation. No NTP restart, reboot, cleanup or
repository publication occurred in this recovery-only action.

## Boot preparation blocked; recovery-only continuation prepared — October 15, 2026

The operator approved the sealed boot stage and confirmed independent console
recovery. Execution passed same-boot running-state and hardware preflight,
disabled timesyncd, enabled timeservice and stopped the daemons cleanly. No reboot
was submitted. The subsequent native binary guard incorrectly used the 1 MiB
configuration snapshot reader for ntpd. That same mistake blocked the automatic
bootstrap recovery before it could change service state.

Last confirmed state: timeservice stopped and enabled, timesyncd inactive and
disabled; NTP serving stopped. Configuration and learned drift were preserved.
The original sealed stage and all failed execution records remain immutable.
This was an implementation defect, not a hardware or timing failure. Earlier
fixtures omitted native binary entries and therefore missed the reader mismatch.

The correction uses the existing protected 16 MiB executable reader and runs
that guard before any service mutation. A 2 MiB binary regression now traverses
preparation, reboot verification and recovery. The new recovery-only continuation
pins the original failed-state/specification hashes, uses current repository code
and copies selected data into an independent stage. It refuses activation/reboot,
restores timeservice disabled and timesyncd enabled/active, and preserves drift.
It does not claim bootstrap synchronization or restore NTP serving. Execution of
this replacement requires its own approval; no second target action was taken
while preparing the correction.

## Boot persistence preparation — October 15, 2026

The operator approved preparing the separate boot/persistence review after
controlled restart and reconvergence. The new repository worker pins the accepted
restart observation and selected hardware/inspection data in one flat sibling
bundle. Prior archives remain unchanged; no executable is loaded from evidence.

The proposed stage revalidates running identities and boot prerequisites, enables
timeservice, disables bootstrap timesyncd, stops the accepted service cleanly,
retains final drift and protocol cursors, and submits one reboot. Acceptance
requires a new boot, unchanged configuration/kernel/boot files, ordinary daemon
identities, fresh SHM creators and attachments, accepted UART/GPIO PPS/RTC mapping,
saved-drift protocol proof, dual-stack SSH and structural client checks.

Recovery is explicitly console-backed; there is no automatic watchdog across
reboot. Before execution the operator must confirm console/media access that
preserves the primary server and antenna power. Inspected recovery works across
boot IDs and after expiry, restores original service enablement, preserves drift
and configurations, and starts bootstrap timesyncd. This fallback stops serving
NTP and does not itself prove bootstrap synchronization. An uncertain reboot
reply never authorizes a second submission. Timing convergence has no shutdown
deadline; synchronized client/native Windows discovery remains a later gate.

Preparation and offline tests do not authorize target contact. Next execute only
a separately approved boot bundle after console/media recovery confirmation.
The accepted running service remains unchanged during this work.

Sealed `production-boot-20261015-v1` as a 250 KiB flat archive. Eighteen focused
boot tests and repository-wide pre-commit passed, including the existing
transition/hardware lifecycle tests; working-tree secret scanning passed. Begin
the approved reboot before October 16, 2026, 10:00:25 a.m. CDT. The inherited
window closes at 10:15:25 a.m.; recovery remains available afterward. The
30-second receiver-pairing gate remains unchanged, so cold receiver acquisition
is not certified by this review. Execution is still awaiting separate approval
and console/media recovery confirmation.

## Controlled restart and reconvergence passed — October 15, 2026

Executed the approved `production-restart-20261015-v1` once. Same-boot preflight
passed, both daemons acquired new invocations, and the first new protocol record
matched the preserved saved drift. Configuration was unchanged. Both SHM
attachments, all five associations, dual-stack readbacks and structural client
checks passed. Handoff completed at 11:57:29 a.m. CDT and cancelled the transaction
watchdog; bootstrap recovery was not needed.

Continued authorized observations through attempt 18. Readiness passed at
12:06:38 and 12:11:38 p.m. CDT, five minutes apart. The final sample showed PPS
selected, stratum 1, leap 0, +0.019218 ms offset and 0.095188 ms PPS jitter.
All five sources had full reach (377 octal), with eight cookies per NTS source.
Daemon identities matched restart handoff and automatic restarts remained zero.

The local observer completed; the ordinary service remains running with boot
enablement disabled. These results establish controlled restart, saved-drift
reuse and reconvergence, not boot persistence or final production acceptance.
Next prepare the separate boot/persistence review and its recovery path, using
these current running-state records. No reboot, boot enablement, configuration
replacement or cleanup occurred. Further observations can resume at attempt 19
within this restart bundle's window and five-minute cadence. Evidence is in the
independent `production-restart-20261015-v1` directory.

## Controlled restart preparation — October 15, 2026

The operator approved controlled restart followed by boot/persistence validation.
Prepare restart first from the accepted v2 running observation and post-transition
client acceptance. The repository worker now supports a restart action that pins
running identities, stops/starts the unchanged service, preserves the latest
learned drift and checks new daemon invocations plus fresh protocol-frequency
proof. Configuration is never rewritten, including during bootstrap-only recovery.

The flat restart bundle contains current repository implementations and selected
accepted data, not earlier archives or executable evidence. Local tests exercise
successful handoff, changed-identity refusal, new-invocation enforcement, saved
drift preservation and bootstrap-only failure recovery. No target contact occurred
during preparation. Boot enablement/reboot and leap maintenance remain a separate
stage after restart acceptance; keep the current service running meanwhile.

Sealed `production-restart-20261015-v1` for separate execution approval. All 26
focused transition tests, repository pre-commit checks and working-tree secret
scanning passed. Start before October 16, 2026, at 10:05:25 a.m. CDT. The running
service was not contacted or restarted during preparation.

## Post-transition client timing/discovery accepted — October 15, 2026

Executed the approved `client-native-discovery-20261015-v1` capture once,
completing at 11:40:54 a.m. CDT. Both fixed address families returned synchronized
stratum-1 PPS responses and denied external administrative queries. Native
Windows discovery matched the NTP PTR/SRV mapping, port 123, hostname and both
fixed addresses; three response packets were retained. Discovery transported
IPv4 and IPv6 address advertisements over IPv4 multicast, not IPv6 multicast.

All four client checks passed. This accepts post-transition client protocol and
discovery behavior; it does not establish calibrated UTC accuracy, restart/boot
persistence or overall production readiness. No service/configuration changes,
SSH, restart, reboot or cleanup occurred. The private result and outcome are in
the independent client acceptance directory. Next prepare controlled restart and
subsequent boot/persistence validation with recovery defined; preserve the running
all-source service and learned drift meanwhile.

## Post-transition client acceptance preparation — October 15, 2026

The operator approved final client/discovery work after convergence. Extended
the existing client sealer to consume the production transition's confirmed ready
observation, including archive/receipt binding and daemon continuity. Native
Windows discovery and dual-stack NTP/admin-denial checks keep their existing
acceptance contract. The candidate uses v2 observation 10 and a local native
Windows interface readback; it does not reuse the old PPS-first monitor baseline.
The client archive is flat, contains repository-owned code and needs separate
hash-bound execution approval. No target packets or service changes occurred
during preparation; only the workstation interface was read locally.

Prepared the independent `client-native-discovery-20261015-v1` sealed review.
The observed native source is the preferred IPv4 address on Ethernet 3. Focused
acceptance tests, full repository pre-commit checks and working-tree secret
scanning passed. Execution remains unapproved until the operator approves this
new sealed hash; it must start before October 16, 2026, at 10:14:25 a.m. CDT.

## All-source convergence readiness confirmed — October 15, 2026

Continued approved v2 observations through attempt 10. The readiness predicate
passed at 11:24:04 and again at 11:29:04 a.m. CDT, five minutes apart. The latter
sample showed PPS selected, stratum 1, leap 0, -0.006730 ms system offset,
0.061754 ms PPS jitter and 1.0 ms root dispersion. All five sources had full
reach (377 octal); each NTS source retained eight cookies. Daemon identities
matched the original handoff and no service restarts occurred.

The monitoring controller stopped after confirming two ready samples. The NTP
service remains running with boot enablement disabled; stopping this local
observer does not stop the service. Further approved observations resume at
attempt 11, no earlier than 11:34:03 a.m. CDT, within the sealed window. Preserve
the recorded samples and convergence outcome. Readiness is not final production
acceptance: post-transition client timing/native Windows discovery, controlled
restart and boot/persistence requirements still need their applicable evidence.
No configuration, service or timer changes occurred during these observations.

## All-source continuation running — October 15, 2026

Executed the approved `production-transition-20261015-v2` once. The transition
passed same-boot bootstrap preflight, all-source startup, both SHM attachments,
new protocol-frequency proof, dual-stack readbacks and structural client checks.
The initial kernel frequency matched the saved drift exactly. Handoff completed
and cancelled the installation watchdog; bootstrap recovery was not needed.

The first approved observation at 11:14:47 a.m. CDT showed PPS selected, stratum 1,
leap 0, all five sources reachable and eight cookies for each NTS source. The
system offset was -5.634488 ms; the monitoring readiness predicate remained false.
The service was active with no restarts and boot enablement still disabled.
This establishes controlled startup and saved-drift reuse, not final timing,
reboot or production acceptance. The running candidate adds daily protocol
statistics; the prior accepted config mirror remains pending candidate acceptance.

Retain the independent v2 archive, protocol records and observation results.
Next is observation attempt 2 within the existing approved window, no earlier
than 11:15:16 a.m. CDT on October 15. Continue at 30 seconds while degraded and
300 seconds when ready. Do not replay apply or restart the old PPS-first profile.
Boot enablement/reboot testing remains a separately prepared stage after timing
acceptance. Private evidence is in `production-transition-20261015-v2`.

## Protocol-frequency continuation preparation — October 15, 2026

The operator approved correcting the frequency proof and preparing a continuation
from bootstrap recovery. Protocol statistics were not enabled in the accepted
configuration, so the candidate explicitly enables daily protostats while leaving
source/restriction policy unchanged. Keep the accepted config mirror unchanged
until live acceptance. Journal records are diagnostic, not the acceptance source.

The continuation requires stopped NTP/GPSD, active bootstrap, the recovered boot,
restored file hashes and unchanged saved drift. Its frequency check uses only
new protocol bytes after a prestart identity/length/hash capture, verifies the
first system frequency event and startup time, and rejects old/replaced/truncated
or rewritten evidence. The transaction restores three files on bootstrap-only
recovery, preserving learned drift and statistics. All-source initialization,
saved-drift acceptance, reboot behavior and production readiness still require
live evidence. No target contact occurred during this preparation.

Sealed the independent `production-transition-20261015-v2` continuation for
separate execution approval. Focused lifecycle tests, full repository pre-commit
checks and working-tree secret scanning passed. The start window ends October 16,
2026, at 10:05:25 a.m. CDT. The confirmed recovery state remains the latest live
observation; the continuation has not run.

## All-source transition recovered to bootstrap — October 15, 2026

Executed the approved `production-transition-20261015-v1` once. Preflight passed
and the ordinary all-source service reached the structural health gate, but the
saved-frequency journal proof failed. The worker completed bootstrap-only
recovery; the controller's single failure readback confirmed `bootstrap_recovered`.
The original recipe and unit were restored, ntpd/GPSD were stopped, and
systemd-timesyncd was active. The saved drift bytes were unchanged. NTP serving
is stopped; actual bootstrap synchronization and production acceptance are unproven.

Retained journal analysis exposed a verifier assumption: the accepted NTPsec
configuration does not enable system-event logging, yet the checker required a
`freq_set` journal event. Pinned source uses `NLOG_SYSEVENT` for that message,
while daemon defaults enable `NLOG_SYNCMASK`; protocol statistics receive the
event separately. Missing journal evidence does not establish failure to reuse
drift. Do not replay this consumed bundle. Next preparation must correct and test
the proof against the configured evidence destination, using retained evidence
first, then seal a continuation from the bootstrap recovery state. No reboot or
boot enablement occurred. The private outcome and startup journal remain beside
the approved bundle.

## All-source transition preparation — October 15, 2026

The operator approved preparing the reversible all-source transition and selected
bootstrap-only fallback: preserve drift, restore prior files, leave node NTP
serving stopped and start systemd-timesyncd if the new service cannot be accepted.
Added repository-owned transaction/controller code and offline lifecycle tests.
The candidate uses the retained inspection as data, resolves actual GPSD process
identity during preflight and changes only the service recipe and unit.

Pinned source review confirms ordinary NTPsec configuration precedes its normal
privilege drop; early-droproot is not enabled in the accepted build recipe.
Keep the retained NMEA grant unchanged. A later boot gate must prove initial
root-owned segment attachment; no permanent SHM grant helper is introduced.
Tests cover all-source structural startup, saved-frequency proof matching,
missing/foreign observations, interrupted handoff, independent-watchdog recovery,
bootstrap fallback, operator drift rejection and preservation of updated drift.
They simulate host I/O and do not establish live restart or reboot acceptance.

Prepared the independent `production-transition-20261015-v1` sealed review for
separate execution approval. All repository pre-commit checks and the working-tree
secret scan passed. No target contact or mutation occurred during this
preparation. The existing PPS-first trial remains the last observed running
service. Boot enablement, real reboot validation and production acceptance remain
pending after the controlled restart stage.

## Production-transition inspection captured — October 15, 2026

Executed the approved read-only inspection once. SSH and collector exited 0;
the controller exited 1 solely because `id gpsd` found no account with that
name. The collector assumed a name rather than discovering the running process
identity. Preserve `capture_complete: false`; no repeat capture occurred. All
other command results and all 14 file observations are retained privately.

All nine pinned installed hashes matched. The same boot was observed before and
after capture. The service remained running with PPS selected, stratum 1, leap 0
and full reach on all five sources. Learned drift was present. NMEA's existing
segment was root:ntp 0660; its access after boot remains unproven. Service boot
enablement and leap maintenance were disabled; the inactive fault-recovery unit
still referenced monitor-v5. No target mutation, restart, reboot or cleanup occurred.

Use the retained observations for offline production transition/recovery work.
Resolve actual GPSD process UID/GID before configuring access; an absent account
named gpsd does not establish daemon failure. Production/restart acceptance stays
pending. Evidence and the unchanged execution result are in the sibling
`production-inspection-20261015-v1` directory.

## Production-transition inspection prepared — October 15, 2026

Added a repository-owned read-only collector and flat sealer for the next
production transition prerequisite. The baseline is selected data and hashes from
monitor-v5, never executable code imported from historical evidence. The scope
covers configuration/drift identities, SHM access metadata, service/timer and
process state, retained monitor/recovery records and bounded localhost status.

The collector uses SSH stdin without target staging or mutation. Register one
capture locally before connection and retain partial results on failure; no
automatic retry, recovery or cleanup is included. Prepare the sibling
`production-inspection-20261015-v1` review for separate hash-bound execution
approval. The running host has not been contacted during preparation. Review
fresh results before implementing the production transition or assuming that
monitor-v5's NMEA permission grant persists across boot.

## Repository checkpoint: client acceptance and production startup

Repository changes include the bounded client acceptance controller, retained
mDNS diagnostics, paired Windows/WSL discovery and native Windows acceptance,
with offline tests. The plan specifies normal all-source production startup;
the supervisor regression covers repeat starts and cleanup with saved state.
Full repository pre-commit and working-tree secret scanning passed before this
checkpoint; publication validation is recorded separately by Git hooks and CI.
Private captures and sealed operation bundles remain outside Git.

Resume at the production transition preparation described in OPERATIONS.
Fresh continuity collection, durable SHM access across boot and tested recovery
that preserves drift are prerequisites to a sealed live review. Do not replay
historical trials or restart the drift-rejecting PPS-first profile. No live
restart, reboot, production acceptance or deployment is implied by this commit.
The separate fresh-install entry path remains deferred until j2 production
acceptance and before work on the next node.

## Production startup policy clarified — October 14, 2026

The operator approved making normal all-source startup explicit and validating
saved-drift reuse and restart/reboot behavior. The governing plan now separates
the PPS-first monitoring trial from production startup: preferred PPS, selectable
NMEA and three NTS sources are configured together at daemon launch. The existing
ordinary supervisor already provides that launch path; no live profile changed.

Added local regression coverage for ordinary start/stop, repeat start, saved-state
preservation and daemon-failure cleanup. Daemon I/O and receiver readiness are
simulated; these tests do not establish installed ntpd drift reuse or reboot
acceptance. The operations runbook defines the live transition and persistence
checks, including fresh SHM access and recovery that preserves learned drift.

Next: prepare current-state collection and a reversible production transition.
Do not reuse the cold-start recovery profile with saved drift, or assume the
operation-bound NMEA grant survives reboot. A complete tested transition/recovery
bundle still needs sealing and separate execution approval before target contact.
The accepted client evidence remains valid for its capture; overall production
acceptance remains pending. No target contact, restart, reboot or push occurred.

## Client timing and native discovery accepted — October 14, 2026

Executed the approved native-discovery client bundle once. Both fixed address
families returned synchronized stratum-1 PPS responses with leap 0 and matching
nonce/timestamp checks; external administrative queries were denied. Native
Windows received three mDNS replies and verified the target PTR/SRV port 123,
hostname, IPv4 address and fixed IPv6 ULA using the repository matcher. The
retained result has `client_accepted: true` and all four client checks true.

No service/configuration changes, recovery, cleanup or repeat capture occurred.
The WSL multicast discrepancy remains separate from the accepted native discovery
path. IPv6 address advertisement was verified over IPv4 multicast, not IPv6
multicast transport. Calibrated UTC accuracy and overall production acceptance
remain unaccepted. Restart/reboot persistence, Phase 5 unicast DNS deployment and
the other production gates remain pending. Evidence is retained in the sibling
`client-native-discovery-20261014-v1` directory.

## Native Windows discovery client acceptance preparation — October 14, 2026

Prepare fresh IPv4/IPv6 client timing and administrative-query checks followed
by native Windows mDNS discovery, using the same raw-reply parser/matcher that
passed the paired diagnostic. Require completed native queries, exact bytes/order
and the observed bound source. Retain partial results and leave the service
unchanged on failure. The new sibling bundle contains repository code and explicit
inputs, with no historical archives. Execute only after its sealed hash approval;
the successful diagnostic is not relabeled as final client acceptance.

## Paired mDNS capture: Windows matched, WSL empty — October 14, 2026

Executed the approved paired diagnostic once. Identical query bytes/order and
explicit shared source/interface selection were verified. Native Windows received
three replies from the target UDP 5353 endpoint; the existing parser/matcher
accepted the `_ntp._udp.local` PTR, port-123 SRV, host IPv4 and expected fixed IPv6
ULA. WSL received no replies. Both captures completed within their bounds.

The operator also reported both IPv4 and IPv6 advertisements in the browser;
native packet evidence now independently confirms the required address mapping.
This establishes server discovery functionality from native Windows, not a missing
advertisement or parser rejection. It narrows the empty diagnostic to the WSL
delivery path; different ephemeral ports and sequential timing remain differences,
and the capture does not locate a drop or prove a firewall/WSL defect.

No service/configuration changes, retries or recovery occurred. Diagnostic-only
client/production acceptance flags remain false by design. Use native Windows
discovery for the next separately approved client acceptance stage; avoid changing
the working server advertisement solely to satisfy the WSL path. Phase 5 unicast
DNS changes and production persistence gates remain separate. Evidence is in
`mdns-paired-20261014-v1`.

## Paired Windows/WSL mDNS preparation — October 14, 2026

Prepare one sequential native Windows/WSL comparison bound to the observed
shared workstation IPv4 address. Use identical query bytes, multicast TTL,
interface selection and bounded receive windows; retain raw replies and process
both with the existing repository DNS parser/matcher. Native Windows uses bundled
PowerShell/.NET code; no Windows Python installation is required. Preserve the
service and all earlier evidence. The new sibling bundle embeds no old archives
and requires separate hash-bound execution approval.

## Windows/WSL interface comparison — October 14, 2026

Approved local read-only inspection confirmed WSL mirrored networking. Windows
Ethernet 3 (Intel X550, interface index 13) and the retained diagnostic eth0 have
the same MAC, IPv4 address and /22 prefix. Windows selects Ethernet 3 for the
target IPv4 route; Ethernet 3 has an IPv4 multicast route, and the retained WSL
multicast lookup selected eth0. The Default LAN ULA used by the diagnostic is
also present on Ethernet 3. A simple wrong-adapter mismatch is not supported.

Windows Find-NetRoute could not resolve the multicast lookup; the subsequent
read-only collection retained the actual multicast route table instead. That
API rejection is not evidence of a missing multicast route. No network probes,
firewall/route changes or target contact occurred in this comparison.

Browser advertisement versus an empty ephemeral-socket capture remains a
transport/query-method question. Next diagnostic should compare equivalent
queries on native Windows and WSL, or observe packet traversal, without assuming
a server, firewall or WSL defect. Evidence remains in the new sibling directory
`mdns-interface-comparison-20261014-v1`. Client mDNS acceptance stays pending.

## Workstation mDNS diagnostic completed — October 14, 2026

Executed the approved diagnostic once. All four local interface/route commands
completed; IPv4, IPv6 and multicast route selection used eth0. Three mDNS queries
were submitted from the ephemeral socket, but no replies arrived during the
bounded receive windows. No DNS parser rejection occurred because no packets
were received. This does not establish whether queries reached the target or
where replies were lost. No service/configuration changes or retries occurred.

The operator separately reported a browser advertisement at 19:29:10 CDT for
j2-svntp1.local, `_ntp._udp`, port 123 and IPv4 10.1.0.51 via Ethernet 3.
This is operator-provided evidence, not a capture from the diagnostic environment;
it does not establish the browser's IPv6 address mapping. Next: compare browser
and diagnostic interface/transport paths before proposing server or DNS changes.
Client mDNS and production acceptance remain pending. Evidence is retained in
the independent `mdns-diagnostic-20261014-v1` directory.

## Workstation mDNS diagnostic preparation — October 14, 2026

Prepare a separate bounded diagnostic against monitor-v5 identity and retained
ready observation 31. Retain workstation interface/route metadata and raw DNS
replies with source, decoding and original-checker matching details. Reuse the
repository workstation controller with an explicit diagnostic purpose; embed no
historical archives and change no service/configuration. Execute only after
approval of the new sealed hash. Phase 5 Unbound SRV/AAAA/IPv6 PTR work remains
separate; this capture does not query the unicast DNS resolvers.

## Client acceptance v1 held on mDNS — October 14, 2026

Executed the approved workstation capture once. Both fixed address families
returned synchronized stratum-1 PPS responses, with matching nonce/timestamp
checks and denied administrative queries. The mDNS checker did not establish the
required PTR/SRV target and dual-address mapping, so `client_accepted` and
`production_accepted` remain false. Partial IPv4/IPv6 results are retained in
`client-acceptance-20261014-v1/result.json`.

No service or configuration changes, recovery or repeat capture occurred. The
mDNS failure records only the aggregate rejection, not received DNS records;
it cannot distinguish missing advertisement, multicast path limitations or
checker behavior. Next: prepare a bounded discovery diagnostic with retained
reply details and workstation route/interface evidence for separate approval.
Preserve the running monitor-v5 stage and recovery inputs.

## Client acceptance preparation — October 14, 2026

Monitor-v5 observation 31 retained nine ready samples spanning 40 minutes, with
PPS selected, stratum 1, leap 0, and all five sources reachable. Prepare a separate
workstation client timing/mDNS review using the existing protocol checker and a
repository-owned one-shot controller. Bind monitor-v5 identity and observation
digests without embedding historical archives. Partial failures remain evidence;
no service mutation or recovery is part of this capture. Execution requires the
new sealed hash approval. Production acceptance remains pending.

## PPS-first monitor v5 running and ready — October 14, 2026

Executed the approved bundle once against accepted runtime revalidation v5.
Receiver pairing, early ntpd functionality, structural safety and workstation
IPv4/IPv6 responses with administrative queries denied passed. Structural handoff
canceled the installation watchdog; the continuous PPS-first monitor remained
active.

PPS qualified and promotion succeeded at about 963 seconds. All five associations
were created, including NMEA SHM unit 0. NMEA received samples and all three NTS
upstreams became authenticated and reachable. Observation 30 recorded `ready` at
about 1,174 seconds, with PPS selected, stratum 1, leap 0, full PPS reach, offset
-0.240 ms and jitter 0.070 ms. Matching dual-stack readback attempt 1 retained the
`monitoring` receipt. The service remains running with five-minute monitoring;
degradation resumes the faster cadence. No recovery or cleanup was performed.

This establishes startup/promotion success, not final production acceptance.
Sustained timing, final client/mDNS acceptance, warm restart/reboot persistence
and the remaining production gates are pending. Preserve the active stage and
recovery inputs. Further approved observation numbering resumes at 31; the sealed
operation allows at most 60. Evidence is in the independent sibling directory
`service-monitor-20261014-v5`.

## PPS-first monitor v5 preparation — October 14, 2026

Prepare the activation/recovery review against accepted, closed runtime
revalidation v5. Use a new sibling operation directory, never a directory inside
a prior failed run. Pin current repository implementations, including the NTP0
permission grant/restore and promotion diagnostics. The revalidation input uses
the selected flat data store; the original monitor-v4 archive is not carried
forward. Required restoration and receiver provenance remain immutable inputs.

Retain PPS-first isolation, the installation watchdog and fault recovery, with no
timing-quality shutdown deadline. Promotion adds selectable NMEA and all three
NTS sources after PPS qualification. Preparation does not authorize execution;
require separate approval of the sealed hash before target contact.

## Runtime revalidation v5 accepted — October 14, 2026

Executed the approved schema-2 bundle once. Hardware, runtime, continuity,
restoration, idle-worker and source-preservation checks passed. Conditional
readback attempt 1 returned matching `runtime_validated` reports over IPv4 and
IPv6. Diagnostic closure completed with evidence preserved. No activation or
service/configuration mutation occurred; timing and production acceptance remain
pending.

The accepted receipt and closure are retained under
`runtime-revalidation-20261014-v5`. Next: prepare a fresh PPS-first monitor
activation/recovery bundle against this accepted observation, including the
repository NMEA SHM access correction, for separate execution approval.

## Fresh runtime revalidation v5 preparation — October 14, 2026

Prepared read-only revalidation against monitor-v4's exact recovered archive,
matching dual-stack terminal readbacks and completed transient cleanup. Current
repository checkers and maintained data readers validate these inputs offline.
The NMEA permission correction is committed and published as `1f5e610`; its CI
passed. Revalidation does not grant SHM access or activate either daemon.

Monitor-v4's 75,059,200-byte archive contained 67 nested archive instances and
1,768 leaf copies representing 228 distinct contents. The initial limit increase
was replaced with flat, content-addressed inputs. The new sealer verifies the
original archive, selects only the original spec/member manifest and consumed
receiver/restoration data, then stores each distinct byte object once. The
56.7 MB prior-revalidation subtree and obsolete top-level executable copies are
excluded. The selected input store is 10,188,800 bytes. Historical archives remain
unchanged; no deletion occurred.

Schema-2 revalidation uses `monitor-inputs.tar`, separately binding its digest and
the original source archive digest. Legacy provenance archives reconstruct in
bounded memory only for data validation. New operations use current repository
implementations. Existing 64 MiB member/staging limits remain; only the local
sealer may read the original source up to 96 MiB. Tests cover reconstruction,
deduplication, missing/changed/unreferenced objects, cycles and size limits.

No target contact occurred. Execute only after approval of the new sealed
revalidation hash; require matching dual-stack acceptance and diagnostic closure
before preparing the next PPS-first monitor activation for separate approval.

## NMEA permission correction implemented offline — October 14, 2026

Implemented the approved NTP0-only root:ntp 0660 grant with a native SysV IPC
metadata helper and operation-bound write-ahead receipts. Preflight records the
original identity/permissions and built helper provenance. Apply grants access
before GPSD/ntpd start; handoff validates it without relaxing other SHM checks.
Recovery stops consumers before restoring root:root 0600, including interrupted
grant/restore cases. Drift holds recovery. No receiver/sample writes are added.

Promotion now retains bounded configuration replies, actual association lists
and refclock/error journal entries. Offline fixtures cover acknowledged commands
with absent NMEA, permission drift, interruption and real handoff/recovery order.
The native helper passed an isolated network-free IPC test: credential-dropped
late attachment fails before the grant, succeeds afterward, and fails again
after restoration. The same native fixture is wired into CI.

No target contact occurred. Monitor-v4 recovery remains the last accepted target
state; sustained timing and production acceptance remain pending. Next: prepare
fresh revalidation from those recovered records, then a corrected monitor bundle
for separate execution approval. Historical bundles remain unchanged.

## Offline NMEA promotion diagnosis — October 14, 2026

Pinned NTPsec source and retained monitor-v4 metadata identify a permission
mismatch: bootstrap omits NMEA, then promotion tries to attach its root-owned
0600 SHM segment after ntpd has dropped to the dedicated account. A network-free
container reproduction confirmed late attachment is denied, while a preopened
mapping remains usable. A narrowly group-accessible 0660 segment also passed
the isolated permission test.

NTPsec's configuration acknowledgment reports parser success; failed refclock
startup can remove the association without changing that response. Retained
state-machine replay also confirms that waiting longer does not fix an absent
association. Existing promotion fixtures mocked the successful association
list and did not exercise this privilege transition.

This is a source/metadata-supported diagnosis, not a captured target SHM error:
the original target journal errno remains unobserved. No target contact or
production-code change occurred. Proposed next work: implement/test narrowly
scoped NMEA SHM group access, exact metadata continuity and rollback, plus retained
promotion replies/refclock diagnostics, before sealing another live review.
The target remains at monitor-v4's verified recovered baseline.

## Monitor v4 promotion fault and verified recovery — October 14, 2026

Executed the approved PPS-first monitor v4. Preflight, early functionality,
dual-stack management, workstation structural checks and runtime handoff passed.
The installation watchdog was cancelled after handoff. Retained 20 numbered
observations; PPS initialization completed and three fresh qualifying updates
allowed promotion at about 963 seconds. The qualifying PPS sample had stratum 1,
leap 0, offset about -0.194 ms and jitter about 0.165 ms.

All four commands adding selectable NMEA and three NTS sources received
authenticated acknowledgments. The immediate post-promotion sample contained
PPS and three NTS associations but no NMEA association. The startup checker
rejected partial promotion membership and triggered automatic recovery.
Observation 21 then rejected the non-monitoring state; it was not replayed.
Conditional readback attempt 1 matched recovered state through both endpoints;
transient cleanup completed. The retained terminal monitor has 33 samples.

PPS startup qualification passed, but sustained timing and production acceptance
remain false. The evidence establishes the missing association in that snapshot,
not why it was absent. Next: review retained promotion evidence and the immediate
membership check offline before proposing another sealed operation. Preserve
monitor-v4 recovery records as the next continuation source; no repeat activation.

## Fresh runtime revalidation v4 accepted — October 14, 2026

Executed the approved read-only revalidation v4 using maintained repository
checkers and monitor-v3 recovery records. Hardware, runtime, restoration,
continuity, idle workers and preserved-source checks passed. The retained report
matched through both pinned IPv4/IPv6 endpoints; diagnostic closure completed.
This accepts prerequisites only; time-service acceptance remains false. No
service activation, package installation, boot change or reboot occurred.

Next: seal the PPS-first start-and-monitor activation/recovery review against
this receipt for separate execution approval. Preserve the accepted capture,
matching readbacks and closure. Implement the first-install path after j2-svntp1
production acceptance and before rebuilding J1-svntp.

## Standalone artifact migration and retention completion — October 14, 2026

Completed the approved retention sequence: 8,439 duplicate files removed;
4,010 unique files and nine symlinks archived, fully restored and verified before
retiring their old copies. All 328 protected files were reverified. A private
member manifest, recovery-location ledger and verified Git bundle preserve access.
The earlier audit snapshots below describe their original observation times.

Fetched the three missing pinned payloads and verified all 117 assets plus both
source signatures in one explicit cache. No package installation occurred.

New standalone acquisition, restoration, hardware recovery, registry/baseline
and retained-inspection bundles now pin repository implementations. Historical
archives remain data/provenance inputs. Recovery separates the original state
directory from the current executable directory; runtime reconstruction pins its
effective specification and transitive helpers. Historical executable sentinels,
code drift and real constructor tests cover these boundaries.

No target contact or new execution review occurred. Fresh-install automation is
not yet complete: acquisition and monitor still have continuation-only receipt
requirements. Offline clean-directory validation must not be described as a live
fresh installation. Next: implement first-install entry paths using fresh accepted
observations, then prepare fresh revalidation for this host's continuation.

## Runtime artifact migration and private storage audit — October 14, 2026

Revalidation and monitor preparation now bind maintained repository implementations
for archive readers, acquisition/restoration validation and all reconstructed
runtime code. Historical bundles supply digest-checked facts only. The effective
runtime specification pins current helper/checker/supervisor bytes alongside
unchanged baseline data. Monitor rejects code drift from its accepted prerequisite.
The old cutover sealer rejects new trials; executed packages remain unchanged.

Offline validation uses the real retained monitor inputs with a guard rejecting
historical executable imports, plus manifest/identity rejection, code-substitution
and cross-operation code equality tests. Existing real hardware handoff/recovery
fixtures remain in the suite. No target contact or new live review was performed.

The private storage audit found 4,465,500,160 allocated bytes across 254,238 regular
files with no unreadable directories. It identified 21 duplicate NTP package
copies totaling 228,055,040 logical bytes, each recoverable byte-for-byte from the
retained monitor-v3 archive. Current root inputs and unique records remain outside
the deletion candidates. Nothing was deleted. The October 10 cleanup record
confirms an earlier 1,339,399,784-byte, 14,763-file cleanup across 25 paths; all
those paths remain absent. That cleanup deliberately retained executed failures.

Next: review the private deletion manifest separately; prepare fresh revalidation
before another activation review. Execution still needs separate approval.

## Standalone PPS checker and artifact contract — October 14, 2026

Corrected the repository checker to identify the intended GPIO PPS source instead
of requiring a single PPS class globally. The standalone checker accepts explicit
baseline JSON plus its digest and emits bounded inventory and rejection details.
New host, revalidation and monitor artifacts include the maintained checker;
monitor/revalidation bind matching checker bytes. Historical bundles are unchanged.
Handoff stores the PPS observation before recovery and preserves it afterward.

Regression coverage uses the real UART/PPS/RTC checker and immutable receipt
comparison through stopped preflight, active handoff and restoration. An extra
unrelated PPS class passes; missing/duplicate GPIO sources, altered character
identity and accepted mapping drift reject. External filesystem/process I/O is
simulated; the handoff hardware acceptance logic is no longer mocked.

The user extended the contract to all deployment artifacts: repository-owned
code, explicit pinned configuration/baselines and no executable dependency on
private evidence. Removed the workstation-specific evidence path from the monitor
review template. Operations lists remaining legacy executable imports from
historical archives; those have not yet been migrated. Next: replace those imports
with maintained validators and explicit baseline schemas before sealing another
activation. No target contact, service change or new execution bundle occurred.

## Monitor v3 handoff failed; recovery verified — October 14, 2026

Executed the approved [monitor v3 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
once, bound to the digest in its `sealing.json`. Receiver pairing, early ntpd
functionality and workstation IPv4/IPv6 responses with denied administrative
queries passed. Handoff failed with `one GPIO PPS platform and class required`;
continuous-monitor handoff and timing acceptance were not achieved.

Readback attempt 1 matched `observing` through both endpoints. The single approved
operator recovery restored baseline files, UART and clock service. Readback
attempt 2 matched `recovered` through both endpoints, producing the recovered
receipt; transient cleanup completed. The terminal startup record retains eight
bootstrap samples with no promotion. Preserve all executed artifacts and prior
evidence. No activation or handoff was replayed.

The checker requires exactly one bound GPIO PPS platform and one PPS class entry.
Retained results do not identify which count failed or establish its cause.
Next: inspect retained evidence and test the active-runtime PPS enumeration path
offline; prepare any necessary scoped inspection for separate execution approval
before another activation. Final timing/mDNS acceptance remains pending.

## Corrected PPS-first monitor v3 prepared — October 14, 2026

Prepared [monitor v3](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
against accepted runtime revalidation v3, matching readback attempt 1 and
diagnostic closure. The new operation also binds the original restoration and
recovered monitor v2 provenance. Its archive digest is in adjacent `sealing.json`.
Preparation made no target contact and changed no service or configuration.

The stage uses the corrected handoff observation binding and scoped journal-child
validation. Fresh preflight rechecks the recovered predecessor and current state.
The rendered fault unit and durable monitor record point to the new operation;
old stages remain evidence. A 600-second installation watchdog covers one start
and structural handoff. PPS-first monitoring has no timing-quality deadline;
selectable NMEA and three NTS upstreams are added only after PPS qualification.
Workstation dual-stack structural checks, up to 60 numbered observations,
conditional readback, explicit recovery and post-recovery cleanup are included.
Boot enablement, leap-fetch activation and final timing/mDNS acceptance remain
outside this operation.

Offline validation checks the actual sealed archive, prerequisite proof chain,
runtime alias, handoff observation, protected staging and rendered units, alongside
the existing handoff/revalidation regression tests. Preserve all prior evidence.

Next: obtain separate approval for monitor v3's exact digest, start once, verify
structural handoff and monitor at the approved cadence. Do not replay earlier
monitor operations or treat preparation as activation/timing acceptance.

## Runtime revalidation v3 accepted and closed — October 14, 2026

Executed the approved [read-only revalidation v3](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
capture once on j2-svntp1, bound to the archive digest in adjacent `sealing.json`.
All seven checks passed: restoration, predecessor-stage continuity, idle workers,
runtime, hardware, observation continuity and source preservation. The exact
recovered monitor v2 state and original restoration/source chain remained valid.

Readback attempt 1 matched over both pinned endpoints and issued the prerequisite
acceptance receipt. Conditional diagnostic closure completed with the same report
digest and evidence preserved. The successor validator accepted the actual
archive, receipt, readbacks and closure offline. All 312 previously recorded
evidence files remain unchanged.

This operation changed no service, boot configuration, receiver setting or clock.
No monitor activation or timing acceptance is claimed. The baseline service state
remains restored; prerequisites are now available for a replacement activation.

Next: prepare and seal the corrected PPS-first start-and-monitor activation and
recovery review against accepted revalidation v3 for separate execution approval.
Preserve the new observation and all prior executed stages; do not replay start.

## Handoff continuity audit and replacement prerequisite review — October 14, 2026

Audited the reachable old-action paths through sealing, preflight, inherited
handoff/measurement, monitoring, recovery and cleanup. The confirmed handoff
fault compared the current boot with the pre-reboot runtime baseline. Handoff
now compares packages/boot/Python with the operation's protected fresh-preflight
observation, whose digest must match the accepted prerequisite report. Historical
native, file, account, loader and SHM provenance checks remain in force.

The audit also found inconsistent handling of the supervisor's temporary
`journalctl` child: measurement allowed it, but unchanged-state checking counted
it as an extra daemon. Both paths now validate the exact scoped arguments and
root credentials, and still reject unknown children, missing/competing daemons,
wrong credentials and genuine drift. This race was identified offline; it was
not the recorded v2 failure. Retained observations exclude Avahi/timesyncd, so
no stale-PID claim or normalization is warranted for their recovery restarts.

The next prerequisite capture binds recovered monitor v2, matching readback
attempt 2, its recovered receipt and transient cleanup. It verifies that retained
stage/state and absent workers, rechecks the original restoration/source chain,
and preserves exact observation comparisons. Local start guards also require
review/spec bytes to match the archive and an SSH-agent reference before
registering an execution. No target contact occurred during this work.

Initial local sealing rejected the 36,526,080-byte retained monitor archive at
the old 32 MiB input bound, before creating an output stage. Archive inputs and
protected staging now share an explicit 64 MiB bound; ordinary file/report and
capture bounds remain unchanged. Local regression checks cover the protection
path, and sealing validates the complete output archive.

Prepared [read-only revalidation v3](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2);
the bundle digest is in adjacent `sealing.json`. Scope: one bounded capture,
conditional dual-stack readback and diagnostic closure; no service/boot change.
Offline tests exercise real inherited handoff/measurement and recovered-source
capture with simulated host I/O. Prior executed evidence remains unchanged.

Next: separately approve and accept this prerequisite capture. Only then seal
a replacement PPS-first activation review. Timing acceptance remains false.

## Monitor v2 handoff rejected; baseline restored — October 14, 2026

Executed approved bundle
`9b562bfe62d6f56303d28aedc8674f2df88bad7d42c2e591321de9ba8edabdf8`
once. Startup reached `observing`; the bounded receiver-pairing gate and localhost
ntpd check passed. Workstation IPv4/IPv6 structural NTP responses and denied
administrative queries passed. Handoff then rejected `package/boot/Python drift`.
The installation watchdog was not cancelled and monitoring was not handed off.

Readback attempt 1 matched `observing` through both endpoints. Invoked the approved
explicit recovery once; readback attempt 2 matched `recovered` through both
endpoints. Conditional transient cleanup completed. Files/UART and the baseline
clock service were restored; terminal monitor/statistics evidence and prior
stages were preserved. The retained monitor ended in bootstrap with a requested
stop. Time-service/timing acceptance remains false.

Offline inspection found the inherited `Transaction.unchanged` handoff check
compares the current boot ID with the historical runtime baseline. That baseline
boot differs from the accepted fresh revalidation boot, guaranteeing rejection.
Inventory and Python match between those two retained observations; no new
inventory/Python observation was retained at handoff. This is not evidence of a
new target reboot. Earlier wrapper tests covered preflight and recovery but did
not exercise this inherited handoff check against the actual historical baseline.

Next: correct and test handoff continuity against the accepted current-boot
observation, covering the inherited unchanged/measurement path before preparing
another sealed activation review. Do not replay this executed bundle or rewrite
its historical evidence.

## Fresh PPS-first monitor activation prepared — October 14, 2026

Prepared [monitor v2](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
against accepted revalidation v2, matching readback attempt 1 and diagnostic
closure, together with the accepted restoration archive and its receipts. The
new operation preserves the failed monitor v1 and all earlier evidence. No target
contact or service/configuration change occurred during preparation.

The proposed stage installs and starts once under a 600-second installation
watchdog. Structural handoff requires the early receiver/localhost gate,
dual-stack management, daemon safety and workstation IPv4/IPv6 NTP responses with
administrative queries denied. Only successful handoff cancels the watchdog.
PPS-first convergence then continues without a timing-quality shutdown deadline;
qualification promotes selectable NMEA and all three NTS sources. Monitoring uses
30-second intervals, or 300 seconds when ready, with up to 60 numbered captures.

Fault recovery and one explicit recovery restore the baseline. Conditional
readback and post-recovery cleanup preserve evidence. Historical receipt age does
not disable recovery of this operation. Boot enablement, warm restart, leap-fetch
activation and final synchronized client/mDNS acceptance remain pending.

Next: separately approve the sealed monitor v2 archive, start once, verify
structural handoff and monitor at the approved cadence. Neither this preparation
nor prerequisite acceptance establishes live time-service acceptance.

## Hardware/runtime revalidation accepted — October 14, 2026

Executed the approved v2 capture once, bound to bundle SHA-256
`b86035b637bbbf33e1efc73229cae501c2d8c8417c529a9c5aa20bab5fcec2a8`.
All seven prerequisite checks passed: restoration, failed-stage continuity, idle
workers, runtime, hardware, current-state continuity and preserved source state.
Readback attempt 1 returned matching `runtime_validated` reports through both
pinned endpoints. Diagnostic closure completed with all evidence preserved.

The accepted report revalidates UART/PPS/RTC metadata, packages/native/Python
runtime, accounts, loader, networking and protected files against the retained
restored state. Historical acceptance timestamps and executed stages remain
unchanged. No service activation, boot changes or timing trial occurred;
`time_service_accepted` remains false.

Next: prepare a fresh start-and-monitor activation/recovery review bound to this
accepted archive, readback attempt 1 and closure. Preserve PPS-first isolation,
continuous convergence monitoring and the independent installation watchdog.
Execution requires separate approval of that new sealed bundle. Final timing,
workstation IPv4/IPv6 and mDNS acceptance remain pending.

## Revalidation wrapper audit and replacement prepared — October 14, 2026

Audited the current revalidation action offline after the v1 wrapper rejection.
The earlier tests stopped short of the real preflight alias validation. V2 now
uses the acquisition validator's required stage prefix and checks that alias
during sealing; the frozen validator and executed evidence remain unchanged.

The audit also corrected observer-contract weakening, integer stand-ins for boolean checks
and non-integer epochs, missing local review/spec comparison, and SSH-agent absence
consuming a start registration. Timeout and missing-report handling now include
available partial evidence; an unreadable evidence item produces a held report
while preserving readable items. No validation guard was bypassed.

Regression coverage now crosses the real validator, constructor, preflight and
runtime-context interfaces with simulated host I/O. It exercises drift rejection,
one-shot transport loss, dual-stack readback and closure after expiry, and terminal
failure retention. Retained archive validation remains separate from synthetic
fixture results; neither establishes live acceptance.

Prepared the [replacement v2 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
for one read-only capture, conditional readback and diagnostic closure. No target
contact or boot/service change occurred. V1 and all prior executed evidence remain
preserved. Next: separately approve the exact v2 archive, execute once and require
accepted fresh prerequisites before sealing monitor activation.

## Hardware/runtime revalidation held — October 14, 2026

Executed the approved runtime-revalidation v1 capture once. The sealed bundle
SHA-256 was `843bf7326f1776d70ca87401cfa6bd2c9fd2a0f78cba2c58d81a0c4dfa9e9ffa`.
The terminal report returned `validation_held` with
`accepted runtime/identity/boot/input binding required`. Readback attempt 1 matched
through both endpoints; diagnostic closure completed with evidence preserved.
No service activation or prerequisite acceptance resulted.

Offline source inspection identifies a stage-path incompatibility: the revalidation
transaction aliases its `ntp-revalidate-` stage into the acquisition validator,
which requires `ntp-acquire-` plus the operation ID. The capture retained command
and failed-stage evidence, but did not produce a fresh runtime observation.
This rejection does not establish hardware or runtime drift.

Next: correct and regression-test the reused runtime binding offline, including
the actual preflight path, then prepare a new sealed revalidation review for
separate execution approval. Preserve this closed held capture and all prior
stages. Fresh accepted revalidation remains required before monitor activation.

## Hardware/runtime revalidation prepared — October 14, 2026

Prepared the separate [read-only revalidation review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/runtime-revalidation-20261014-v1/review.md`)
for j2-svntp1. It binds the failed monitor archive, its preflight rejection and
missing-state readback, plus accepted restoration provenance. No target contact
occurred during this preparation; prior executed artifacts remain unchanged.

The new shared checker preserves the original hardware state, timestamps and
receipt. It rechecks same-boot identity, protected boot hashes and device mapping,
then runs the accepted runtime/network/native/account/loader checks in private
copies. The capture also verifies inactive/absent workers and preserved source
state. A fresh terminal report, matched dual-stack readbacks and diagnostic
closure are required before a schema-2 activation can be sealed. It does not
repeat boot changes, start services or establish timing acceptance.

The successor recovery path uses those same current-state checks after restoring
files/UART/bootstrap service, independent of historical receipt age. Offline tests
advance beyond that age, prove restoration succeeds for unchanged hardware and
still holds on boot-file drift, and verify immutable provenance, source-lock
release, report consistency, partial-stage rejection and closure boundaries.
Integration against the retained archive validates nested receipts and staged
constructor dependencies. Synthetic fixtures provide no live acceptance.

Next: obtain hash-bound approval for one read-only revalidation capture, conditional
readbacks and diagnostic closure. After acceptance, seal the new start-and-monitor
activation/recovery review. Preserve the failed stage; its cleanup and final
synchronized client/mDNS acceptance remain separate.

## Start-and-monitor preflight stopped — October 14, 2026

Executed the approved start once, bound to the unchanged
[sealed review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2).
The target returned `accepted bound hardware/reboot gate required` during the
nested runtime preflight. Conditional readback returned a missing operation
`state.json`. No installation watchdog, service installation or daemon startup
was reached. Protected staging/runtime-check copies remain; no recovery or cleanup
was attempted without the required state and recovered receipt. Prior evidence
is preserved. Only the first endpoint was read: the controller stops on its error.

The frozen hardware checker requires acceptance within 24 hours. Retained
acceptance was October 13 at 11:41:04 a.m. CDT; its limit ended October 14 at
11:41:04 a.m. CDT, before this start. Preparation incorrectly capped the window
only at restoration expiry. The stale hardware receipt is sufficient to reject
this start; the error does not establish a physical hardware fault or exclude
other prerequisite drift. The sealer now binds that nested expiry too, and the
launcher checks remaining hardware freshness before a new start. Regression
checks and replay against retained inputs verify rejection offline.

Next: prepare fresh hardware/runtime prerequisite validation, without repeating
boot changes, for separate execution approval. Then seal a new activation against
accepted fresh evidence. Do not alter the executed bundle or historical timestamps,
and do not replay this operation. The inherited recovery path also checks hardware
freshness; test recovery after that expiry and define independent current-state
validation before another continuous-operation approval. Continuous monitoring and timing acceptance
remain pending.

## Start-and-monitor stage prepared — October 14, 2026

Prepared the independent [activation/recovery review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
for j2-svntp1, using the accepted restoration archive, receipt, matched readbacks
and closure. Current inputs and a unique operation ID are sealed together.
No target contact or live activation occurred during preparation.

The new stage freshly validates restored prerequisites before installing.
A 600-second installation watchdog remains armed until structural dual-stack
SSH/workstation NTP checks, denied admin queries and live daemon/monitor checks
pass. Handoff then permits continuous PPS-first monitoring without a timing
qualification deadline. Keep one-shot promotion, 30/300-second observations,
fault/operator recovery, bounded evidence and conditional recovered cleanup.
Timeservice and leap-fetch boot activation remain disabled; final synchronized
client/mDNS acceptance is separate. Statistics resource limits are explicit
fault conditions. Prior executed stages and held v6 evidence remain intact.

Offline tests cover the actual restoration receipt API, proof/source drift,
source-lock release, watchdog/handoff races, failure recovery, numbered captures,
structural client responses and bounded durable evidence. Recovery/readback use
sealed inputs after repository drift; new startup requires current input hashes.
The independently approved start window is capped by restoration expiry, with
600 seconds reserved for installation; it does not renew prior execution windows.

Next: obtain hash-bound approval for this stage, start once, complete structural
handoff, then monitor at the agreed intervals. Timing acceptance, warm restart,
boot persistence and source-stage cleanup remain pending.

## Continuous PPS-first monitoring implemented offline — October 14, 2026

The operator superseded a longer qualification deadline with continuous
monitoring, and chose to retain PPS-first isolation after reviewing immediate
five-source startup. The new version-2 policy has no timing-quality shutdown
deadline. Keep the bounded receiver pairing gate and unchanged qualification
criteria; observe every 30 seconds until stable and every 300 seconds afterward.
Promote selectable NMEA and three NTS sources only once. Quality degradation
returns to the faster cadence without stopping the service or repeating promotion.

Implemented an operation-bound private evidence record outside `/run`, a
120-sample rolling history, incremental journal reads, retained rejecting
measurements and terminal stop reasons. Daemon/credential cleanup proceeds
even if final evidence writing or socket closure fails. Offline tests cover
late qualification, incremental initialization, steady/degraded monitoring,
one-shot promotion, protected evidence paths, bounded retention and failure cleanup.
No target contact, new sealed trial or runtime activation occurred.

Next: prepare the separate start-and-monitor activation/recovery contract,
binding the accepted restoration receipt/readbacks and closure. The existing
version-1 diagnostic always restores and is not suitable for this operation.
The new handoff must cancel installation recovery only after structural startup
and access checks, preserve fault/operator recovery, and keep running-but-
unqualified distinct from timing acceptance. Warm restart and source-stage
cleanup remain pending. No deadline extension was adopted.

## Retained PPS policy review — October 14, 2026

Completed the approved offline review in the private
[analysis record](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2).
The executed startup helper matches current source. Frozen-machine replay of
30 retained supervisor snapshots agrees with stored qualification counts,
update tuples and phases. Both terminal readback results match; six statistic
payloads passed hash checks, representing three duplicate current/dated pairs.

PPS selection passed the early gate; frequency initialization completed around
321 seconds. The first qualifying update was recorded at 836.743 seconds.
Peer statistics show 64-second updates and only two quality-passing updates
before shutdown. The last supervisor snapshot retains one qualifying update;
the later peer-statistics row lacks the full supervisor acceptance tuple.
Three passing updates could not fit this observed trajectory before the
900-second deadline. No promotion occurred. Sparse replay does not reconstruct
unretained supervisor ticks or prove future convergence.

Recommend testing a 1080-second bootstrap ceiling while preserving quality
limits, three fresh updates and the early gate. Implementation must prove the
remaining outer observation budget covers promotion, NTS setup and fresh PPS
updates, and retain bounded terminal supervisor diagnostics. No executable
policy changed, new trial was sealed or target contacted.

Next: implement/test that bounded candidate and diagnostic retention offline,
binding successor preparation to the accepted restoration receipt/readbacks
and closure. New live execution remains separately approved; persistent
warm-restart policy, timing acceptance and source-stage cleanup remain pending.

## Restoration continuation accepted — October 14, 2026

Executed the approved [restoration continuation](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
once. All ten restoration checks passed; readback attempt 1 matched over IPv4 and
IPv6, and conditional closure completed. The adjacent acceptance receipt records
restoration only. No time-service activation or timing acceptance is claimed.

The sole mutation was the guarded `reset-failed timeservice.service`; inactive/dead
was confirmed. The old retry timer was already absent/inactive at preflight, so no
timer stop was issued. Its recovery service was failed and remained preserved.
This establishes the observed service state, not the cause of that later failure.
Files, UART, observation, network, native installation, accounts, loader cache,
hardware metadata and retained statistics passed their checks.

The original v6 stage remains historically `recovery_held` and was not rewritten.
Its backups, source records and runtime evidence remain intact. The separate
continuation receipt establishes restored host state; source-stage cleanup remains
unapproved. Next: review the retained PPS qualification samples and startup policy
offline before proposing another trial. Successor preparation must consume this
restoration receipt and matching readback/closure without rewriting v6 history.
Any new live stage requires its own sealed review and execution approval.

## Restoration continuation prepared — October 14, 2026

Replayed the exact frozen runtime checker against the accepted recovery inspection.
It already excludes reboot-related boot-ID/PID differences. Correcting only the
unloaded timeservice failure state makes its observation comparison pass; package,
Python, daemon and unrelated service drift remain rejected. The inspection's raw
differences were findings, not proof that every listed field caused recovery failure.
No historical baseline or executed bundle was edited.

Added a guarded reset after ordinary cutover file restoration: require the exact
unloaded, PID-zero failed timeservice state, reset only that unit, and confirm
inactive/dead before the unchanged runtime checker runs. An already inactive unit
requires no reset. Loaded, running, altered, incomplete or duplicate metadata holds.

Prepared [restoration continuation v1](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
from the accepted inspection, matching readbacks and cleanup, and the immutable v6
archive. Its adjacent sealing receipt supplies the exact approval digest and expiry.
It verifies that files, created directories and UART settings are already restored,
takes the source lock, checks the retry timer/worker, stops only that obsolete timer,
and conditionally clears timeservice failure metadata. It revalidates network,
native/package/Python state, accounts, loader-cache and hardware metadata using a
private copy of the original inputs. Historical acceptance age does not authorize
new installation; the continuation has its own bounded restoration-only window.
Original source state, backups, runtime evidence and accepted stages remain intact.

Offline coverage includes frozen-checker behavior, exact reset/recheck, timer races,
file/UART/new-observation drift, failure after mutation, matching terminal readback
and closure. Preparation made no target contact. Next: separate execution approval
for one continuation, conditional dual-stack readback and evidence-preserving
closure. A held result leaves any timer stop/reset in place and requires review;
never rearm the known-failing recovery or replay the trial. Persistent time service,
PPS qualification and source-stage cleanup remain unaccepted.

## Read-only recovery inspection completed — October 13, 2026

Executed the approved [recovery inspection](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
once. Both endpoints returned the same captured report on readback attempt 2;
attempt 1 was blocked by the local sandbox before connection. Diagnostic closure
completed and preserved all source/inspection evidence. This accepts retrieval
only; v6 remains `recovery_held`, without restoration or source-cleanup acceptance.

The retained journal confirms `PPS qualification deadline`: the startup supervisor
terminated ntpd and timeservice exited with status 1 before promotion. Recovery's
raw continuity comparison differs in the historical boot ID, SSH/NetworkManager
PIDs and timeservice's failed rather than inactive state. The later frozen-checker
replay establishes that only the failed service state caused rejection. Package inventory, Python
metadata and active-daemon observations match. These differences do not establish
a reboot during v6; the compared baseline predates the current boot.

At capture, bootstrap timesyncd and Avahi were active, timeservice was failed with
its unit absent, and `/etc/ntp.conf` was absent. The independent recovery timer was
active/waiting with an empty last-trigger field; its recovery service was inactive.
Do not infer a later timer result from elapsed workstation wall time.

Next: correct/test recovery continuity against the accepted current-boot evidence,
then prepare a bounded restoration continuation with explicit failed-unit handling
and fresh timer-state checks for separate execution approval. Preserve historical
baselines and executed bundles. Resolve restoration before any new timing trial;
PPS qualification policy remains a separate unresolved question.

## Read-only cutover recovery inspection prepared — October 13, 2026

Prepared the [recovery inspection review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
against v6's matching held readback attempt 13 and exact executed bundle. Its
adjacent sealing receipt supplies the digest and inspection-only expiry. No
target/controller contact occurred; the later recovery-timer outcome remains
unknown. V6 evidence and the root-owned source stage remain preserved.

The inspection collects bounded operation/supervisor/recovery journals, original
command and recovery-command records, runtime statistics, service/timer state and
the original baseline/current continuity comparison. It uses the pinned observer
and verifies the original runtime-check inputs. Only expected automatic recovery
state transitions are allowed under the existing read-only source lock; changed
non-recovery fields hold capture. Continuity differences are retained as findings.

Offline tests cover held/recovered transitions, wrong identities, changed source
records, truncated/missing/wrong-boot journals, baseline drift, bounded retrieval,
read-only commands and acceptance without restoration claims. One capture,
conditional dual-stack readback and diagnostic closure are proposed. This does
not authorize recovery, timer cancellation, cleanup of v6 or another trial.
Next: separate execution approval of the inspection's sealed digest.

## PPS-led runtime diagnostic v6 recovery held — October 13, 2026

Executed the approved v6 bundle once. The short serial/PPS gate passed, PPS was
selected, and the corrected journal classifier remained healthy. The required
freq_mode/freq_set/clock_sync sequence was recorded. Thirty diagnostic samples
were retained. The last sample at about 887 seconds reported PPS offset
-0.145 ms and jitter 0.353 ms, but only one qualifying fresh update was counted.
No promotion commands were submitted; NMEA/NTS promotion was not reached.

The subsequent measurement command failed and automatic recovery entered
`recovery_held` with `package/service/Python/process drift`. The retained state
reports the startup-promotion file unavailable. It does not establish the exact
process-exit cause or identify the continuity mismatch. Restoration is not
accepted. The packet observer stopped with zero packets/drops; NTS capture was
not exercised.

Readback 12 straddled a sample update and produced no matching receipt. Readback
13 returned matching held state through IPv4 and IPv6. No explicit recovery retry
or cleanup was attempted after drift detection. The independent timer has not
been confirmed canceled; do not assume the held state is the final timer outcome.
The immutable [v6 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
and all readbacks remain private and preserved.

Next: prepare a scoped read-only inspection of retained operation/supervisor
journals, recovery command records, timer state and the baseline/current
continuity difference for separate approval. Resolve restoration before another
trial. No timing, diagnostic or persistent-service acceptance is claimed.

## PPS-led runtime diagnostic v6 prepared — October 13, 2026

Prepared the [v6 diagnostic review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
offline with the corrected journal classifier. The adjacent sealing receipt
identifies its exact bundle SHA-256. It binds current inputs, accepted receiver
and network evidence, original retained diagnostics, and v5's matching recovered
readback attempt 1 and cleanup. Prior executed bundles and evidence are preserved.

Scope remains one cold-start PPS-led diagnostic, authenticated promotion of
selectable NMEA and three NTS upstreams, bounded packet observation, mandatory
restoration, conditional dual-stack readback/recovery and cleanup. No persistent
service acceptance is included. Live identity and baseline preflight remain
mandatory. No target/controller contact occurred during preparation.

The inherited window is unchanged: start before October 14, 2026,
11:11:04 a.m. CDT; inputs expire at 11:41:04 a.m. CDT. Next: separate execution
approval bound to v6's exact sealed digest. Do not replay v5.

## PPS startup journal classifier corrected offline — October 13, 2026

The pinned NTPsec 1.2.5 source logs successful key-file reading and the number of
keys added at LOG_ERR. The classifier now permits exactly one ordered pair for
the fixed per-start control-key path and one added key, only when PPS startup is
enabled. Both records must match the current daemon identity and boot and fall
within 120 seconds of apply. Key loading stays bound to apply time after NTS
startup telemetry moves to the promotion window.

Replay of v5's complete retained priority-0-to-3 journal fails the original
classifier and passes the correction before and after promotion. With PPS
startup disabled, those same messages remain rejected. Offline regressions cover
missing, duplicate, reordered, late, altered and wrong-origin messages, actual
key-loading errors and integration through the measurement path. These checks
classify telemetry; they do not establish timing or NTS authentication.

No target/controller contact occurred. Executed v5 evidence remains unchanged.
Next: prepare a fresh diagnostic review against the recovered receipt and current
inputs, for separate execution approval. No replacement bundle is sealed yet.

## PPS-led runtime diagnostic v5 recovered — October 13, 2026

Executed the approved v5 bundle once. The short serial/PPS gate passed and the
first startup sample selected PPS. The first diagnostic sample then failed the
journal-health gate on two priority-3 messages: control-key file reading and
one key added. No promotion commands were submitted; selectable NMEA and the
three NTS associations were not added. The trial did not establish settled PPS
timing or NTS packet behavior.

Automatic recovery restored the baseline. Readback attempt 1 returned matching
recovered state over IPv4 and IPv6; conditional cleanup completed. The terminal
receipt records both diagnostic and time-service acceptance as false. Retained
journal/statistics and the rejecting sample remain beside the immutable
[v5 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2).
The 2 MiB observer reported TPACKET_V3, zero packets and zero drops during this
brief bootstrap; that does not qualify capture under NTS traffic.

Next: qualify the startup journal classifier against the pinned daemon's
control-key messages and retained evidence, including rejection tests, before
preparing another separately approved trial. Preserve v5 and do not replay it.

## PPS-led runtime diagnostic v5 prepared — October 13, 2026

Prepared the [fresh v5 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
using the checked-in diagnostic recipe and tested startup/promotion helpers.
The adjacent sealing receipt supplies the bundle digest. Inputs bind accepted
receiver/runtime and network evidence, original retained diagnostics, and v4's
matching terminal readback attempt 11 and cleanup. Prior executed artifacts are
preserved. No target/controller contact occurred during preparation.

The proposed scope is one cold-start PPS-led activation followed by authenticated
promotion of selectable NMEA and the three NTS upstreams, without a daemon restart.
It includes early functionality checks, the 2 MiB observer, bounded observation,
mandatory restoration, conditional dual-stack readback/recovery and cleanup.
No persistent service acceptance or warm-restart policy is included.

Offline sealing rejected the stale fourth capture address: original and latest
terminal measurements both contain the same three upstream addresses. The v5
recipe now uses that exact three-address set. No runtime scope expansion or DNS
query was used to resolve the mismatch; an unexpected address still recovers.

The inherited evidence window is unchanged: start before October 14, 2026,
11:11:04 a.m. CDT and complete within the 11:41:04 a.m. CDT expiry. Fresh target
identity/baseline preflight is still mandatory at execution. Next: obtain
separate approval of v5's exact sealed digest before its one start. Do not replay
an earlier diagnostic or extend the execution window from retained evidence.

## PPS-led cold-start promotion implemented — October 13, 2026

Implemented the approved cold-start policy in the supervisor and diagnostic
recipe. Startup defers NMEA/NTS, requires PPS initialization and distinct fresh
updates, then adds the final selectable sources through authenticated localhost
Mode 6 without restarting ntpd. Commands are submitted once; uncertain or partial
promotion stops both daemons and proceeds through diagnostic recovery. Per-start
keys/configuration are protected and removed after the children stop. The final
selectable-NMEA `ntp.conf` remains unchanged.

A private local build of pinned NTPsec 1.2.5 exposed asymmetric Mode 6 alignment:
4-byte requests, 8-byte authenticated replies. The helper now handles that
asymmetry and rejects invalid MACs without the client's automatic retry. The
isolated rootless network/IPC fixture passed authenticated addition of SHM0 and
three NTS associations, unchanged PPS association/PID, wrong-key and corrupted
response-MAC rejection, and cleanup. No external network or host clock adjustment was available to the
fixture. It does not establish NTS handshakes or timing acceptance on the target.

Recovery preparation now selects the unique receipt-bound terminal readback pair.
The retained v4 evidence passed selection of attempt 11; all previous evidence
remains unchanged. Diagnostic observation is bounded at 1500 seconds/50 samples,
with a 1620-second packet window and the existing independent 1800-second recovery
timer. Timing thresholds remain unchanged. Offline tests cover repeated/stale
samples, initialization sequence, identity, deadlines, partial promotion and
recovery provenance. Private build/test records are under local PPS-startup
qualification storage, outside Git.

The enabled profile is a cold-start diagnostic and rejects an existing drift
file. Persistent warm-restart policy remains a service-cutover prerequisite.
No target/controller contact occurred and no new live review was sealed.
Next: prepare a fresh diagnostic review with current inputs, retained receipt
bindings and the tested startup path for separate execution approval.

## Local buffer qualification and PPS-led policy — October 13, 2026

Implemented a 2 MiB observer-buffer candidate with libpcap/backend metadata and
packet timestamps. Tested the actual collector in a fresh rootless network
namespace using synthetic Ethernet/IP/UDP/NTP frames and Debian libpcap 1.10.5-2
extracted privately, without host package installation. The attempted local source
build lacked flex/lex; its log is preserved. No target/controller contact occurred.

The real x86-64 Linux fixture confirmed TPACKET_V3. Three spaced and three burst
comparisons were run for each address family. The 256 KiB control dropped
30/32/34 packets (IPv4 spaced), 142/90/106 (IPv4 burst), 31/20/32 (IPv6 spaced)
and 142/94/90 (IPv6 burst). The 2 MiB candidate captured every expected packet
in all twelve cases: 2880 packets, zero drops, exact request/response identifiers.
Evidence, package hash, worker logs, source hash and backend metadata remain in
private local-capture storage. This reproduces observer loss locally and validates
the candidate there, not on the Raspberry Pi. Drop rejection remains mandatory.

Prepared the explicit PPS-led startup policy in OPERATIONS. It defers NMEA/NTS
association creation until PPS frequency/timing qualification, then restores the
requested final selectable NMEA and three NTS sources without restarting ntpd.
Distinct PPS updates must advance the acceptance sequence; repeated queries of
one sample cannot. No serial calibration or startup frequency seed is proposed.

The policy is not integrated into the supervisor. Authenticated localhost Mode 6
promotion, exact pinned-version event parsing, partial-promotion recovery and
terminal-readback provenance handling require implementation/testing before a
live bundle can be sealed. The current final ntp.conf is unchanged. No new target
execution review or approval hash was created.

Next: implement/test the prepared startup state machine and protected promotion
path against pinned NTPsec 1.2.5, then prepare a separately reviewed bounded
trial with the tested observer candidate and explicit recovery reserve.

## Retained startup and capture analysis — October 13, 2026

Completed [offline analysis](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `analysis/runtime-v4-20261013/report.md`)
with a private recomputation script and input/source hashes. No target/controller
contact, candidate change or new trial. Pinned public libpcap source was read to
verify the capture-buffer hypothesis.

SHM2 recorded 872 good samples from 872 ticks, with no not-ready, bad or clashing
samples. This establishes ingestion, not pulse-edge jitter. NMEA supplied the
first loop correction (-86.045088 ms), before the network/PPS startup transition.
The direct frequency calculation is reproducible from loopstats: 57.320730 ms
over 359 seconds gives 159.667772 ppm. That startup estimate later declined to
149.503937 ppm; it is not a qualified oscillator calibration. The trial creates
a fresh drift directory, so repeating it repeats cold frequency initialization.
Nearby network/PPS offsets show a common clock displacement; the final PPS peer
jitter is not a standalone measurement of hardware pulse jitter.

The observer retained all 57 requests but 37 responses: Cloudflare 19/19,
System76 Ohio 4/19 and Oregon 14/19. The 20 missing responses agree with its
capture-drop counter while ntpd authenticated all 57. This local capture loss
does not establish network-path loss. The configured 256 KiB buffer can produce
one ring block under libpcap 1.10.5's Linux TPACKET_V3 backend. Buffer handoff is
a plausible cause, but actual backend/ring geometry were not retained.

Next proposed preparation: test a 2 MiB observer buffer with a real local
Linux/libpcap fixture and retain backend/drop metadata; review PPS-led startup
while preserving eventual selectable NMEA. No permanent selection change,
guessed serial calibration, drift seed or relaxed timing limit is approved.
A future observation should distinguish frequency-calibration milestones from
settled timing, retain hard recovery limits, and bind terminal readback attempt
11 without relabeling prior evidence. No new execution bundle was sealed.

## Runtime diagnostic v4 completed and recovered — October 13, 2026

Executed approved archive `80d348c79af00f1ee8c0c2260eed57f50a0553adbfa2fe0e47bb79c56cc37def`
once. The early serial SHM0/PPS SHM2 gate passed. The worker completed 30 samples
within the 900-second observation window, then restored the baseline; recovery
finished about 908 seconds after apply. Matching terminal dual-stack readback
was attempt **11**, not attempt 1. Cleanup completed; all earlier readbacks,
source archives, statistics and backups remain preserved.

The final sample recorded 57 NTS sends and 57 good NTS receives, zero bad NTS
receives and zero system bad-authentication events. All three upstreams passed
the authentication/reach checks. This trial supports the source-policy correction;
it does not establish future availability or time-service acceptance.

PPS remained selected with full reach, but no post-600-second sample passed all
timing checks. The final PPS offset was -30.728319 ms and peer jitter 27.804557 ms,
against the unchanged 5 ms/1 ms limits. Frequency estimation changed from zero
to about 159.668 ppm during startup and ended at 149.504 ppm. Loopstats, peerstats
and clockstats are preserved for offline analysis; no calibration, poll change,
threshold relaxation or automatic retry was performed.

The observer retained 94 packets, reporting 114 received and 20 capture drops,
with zero interface drops and unsupported records. Packet evidence is incomplete;
these are observer counters, not proof of network-path loss. All 328 bounded
journal records were retained. No diagnostic execution/evidence error occurred,
but packet incompleteness withheld diagnostic acceptance. Time service remains
unaccepted independently because timing limits failed and this profile always
recovers.

Next: analyze retained PPS/startup discipline statistics and packet-observer loss
offline before proposing another bounded trial. Any successor must bind terminal
readback attempt 11 and its matching receipt/cleanup, preserving the earlier
nonterminal readbacks rather than renaming or overwriting them.

## Corrected source policy and diagnostic v4 prepared — October 13, 2026

Prepared the [v4 runtime review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
offline against v3's matching recovered receipts and completed cleanup. Its
adjacent sealing receipt binds current inputs and the unchanged execution window.
No target or controller contact occurred during preparation.

The candidate removes only `notrust` from `restrict source`; each of the three
upstreams retains `nts iburst`. Default-deny IPv4/IPv6, Default LAN serving and
localhost administration remain unchanged. Pinned source inspection showed the
legacy MAC gate precedes NTS response processing. Configuration regressions check
the full restriction set and mandatory NTS association options. This correction
is a candidate, not proof that authenticated packets will now be accepted.

The reviewed packet scope contains four addresses: both Cloudflare IPv6 addresses
observed across the original retained evidence and v3, plus the two System76
addresses. Sealing requires that exact evidence-derived union, with at most four
unique public addresses. No runtime DNS lookup broadens capture; a new address
still triggers recovery. Packet limits and all timing/authentication gates are
unchanged. V3's one capture drop remains unexplained; collector behavior is
unchanged and regression tests require either capture-drop counter to prevent
complete evidence. No loss is discarded or reclassified as success.

Next: separately approve v4's one bounded diagnostic activation, mandatory
recovery, conditional dual-stack readback and cleanup. No service acceptance.

## Runtime diagnostic v3 recovered — October 13, 2026

Executed approved archive `9807edc4efbbadffb60d17cfe416cd1ab129529baa603a1df4e5da5b85dc56a3`
once. The early gate passed, including serial SHM0/PPS SHM2 pairing, packet
observer and pre-activation journal cursor. At about 42 seconds, the saved
sample showed Cloudflare at `2606:4700:f1::123`, outside the sealed packet scope.
Automatic recovery completed about 51 seconds after apply. Both endpoints
returned matching recovered state; cleanup completed. No second activation ran.

Pending NTS associations were retained correctly. The bounded journal contains
261 records, including successful NTS-KE for all three providers. The second
sample recorded three NTS sends, zero good/bad NTS receives and three system
bad-authentication events. All upstream associations still had zero reach.
The partial packet report contains an Ohio request/response pair and an Oregon
request, with one reported capture drop. It cannot establish complete traffic,
NTS authentication, or RTT. PPS startup offset was about -33 ms; this short
trial cannot establish settling. Diagnostic and time-service acceptance remain
false. Prior evidence, statistics, terminal journal and backups are preserved.

Offline inspection of the pinned NTPsec 1.2.5 `ntpd/ntp_proto.c`, verified against
its retained source archive, identified a candidate-policy defect: `restrict
source notrust` requires legacy MAC authentication before the NTS response
handler. That rejection path increments the system bad-auth counter without
entering NTS validation, consistent with the saved counters. The effective live
restriction mask was not captured; do not describe NTS cryptographic verification
as failed. No configuration or authentication requirement was changed live.

Next: prepare a corrected source-restriction policy that retains `nts` on every
upstream and the Default LAN/localhost access limits, with offline regression
checks. Review bounded capture-address handling and reported capture loss before
sealing another diagnostic for separate execution approval.

## Runtime diagnostic v2 recovered; v3 prepared — October 13, 2026

Executed the approved v2 archive once. The early receiver/control/counter gate
passed: serial mapped to SHM0 and GPIO PPS to SHM2. Recovery followed about
20 seconds after apply, with matching dual-stack readback and cleanup. Prior
archives and evidence remain private and preserved.

The packet observer retained a matching Cloudflare IPv6 UDP request/response
pair with no reported capture drops. This does not establish ntpd authentication
or acceptance; userspace packet read times cannot establish RTT. The rejecting
sample was not saved, so the exact association that triggered the scope error
is unknown. Early queries contained pending NTS associations without addresses;
the checker incorrectly rejected that state. Terminal journal retrieval exceeded
its output bound before operation filtering. No settling conclusion is possible.

Corrected offline: pending NTS setup has a 60-second grace checked at each
30-second sample; resolved addresses outside the sealed scope still fail closed.
Rejecting measurements are saved before ancillary collection and recovery.
A pre-activation boot-bound cursor scopes journal queries to the new operation.
The new review binds the latest recovered diagnostic and unchanged retained
evidence anchor, without treating the failed diagnostic as accepted.

Next: separately approve the [v3 runtime diagnostic review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2).
Its sealing receipt binds the new hash and window. No second activation occurred.

## Bounded runtime diagnostic prepared — October 13, 2026

Prepared the [runtime diagnostic review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/nts-pps-runtime-20261013-v2/review.md`)
from accepted retained diagnostics and cutover v3 recovery. Its adjacent sealing
receipt binds the archive digest and execution window. Preparation and testing
were offline; no daemon restart, target or controller contact occurred.

The diagnostic reuses the cutover backup/recovery transaction, with automatic
supervisor restart disabled and service acceptance prohibited. A ready eth0
observer precedes activation; the short GPSD/SHM and localhost counter gate
precedes long observation. Capture is limited to UDP 123 and the three observed
upstream addresses, at most 512 packets, with only selected headers saved.
NTS counters, peer interface bindings, addresses/routes and timing measurements
are sampled for at most 900 seconds after apply. Timing success cannot count
until 600 seconds; unchanged service thresholds still apply. These bounds do
not promise convergence. Every outcome restores the baseline, with independent
worker limits and the existing 1800-second recovery timer as fallback.

The supplied `.XFAC.` hypothesis is included in scope. Pinned NTPsec 1.2.5
`ntpd/ntp_peer.c` clears the peer with that refid when its local interface binding
changes; it does not uniquely identify a boot-order failure. The retained trial
had a global IPv6 listener before its successful NTS-KE exchanges. Correlate
`srcadr`, `dstadr`, refid, route/address changes, packet observations and counters
before proposing a networking or restart fix. No standalone restart is approved.

Next: separately approve the sealed diagnostic activation, mandatory recovery,
conditional dual-stack readback and cleanup. Diagnostic acceptance is collection
acceptance only; time-service cutover, client/mDNS and settled timing acceptance
remain pending. Preserve all previous executed bundles and evidence.

## Retained NTS/PPS diagnostics accepted — October 13, 2026

Executed the approved retained-data capture once. Both management endpoints
returned matching terminal evidence; diagnostic acceptance and cleanup completed.
The [private outcome](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/nts-pps-retained-20261013-v1/outcome.json`)
binds the approved bundle and result hashes. All source bytes and captured
artifacts remain preserved. No daemon, configuration, receiver or firewall
change occurred.

Retrieved 287 retrospective journal records, five saved journal probes and six
statistics files: matching current/dated copies of loopstats, peerstats and
clockstats. The two distinct loopstats updates are 308 seconds apart: offset
changed from -83.814356 ms with zero frequency to +45.720453 ms with
148.443029 ppm. This supports startup frequency estimation as a hypothesis;
it does not establish settled PPS performance. Peer statistics include both
SHM0 and SHM2. No refclock mapping, calibration or timing threshold changed.

The journal confirms successful NTS-KE for all three upstreams. Saved probes
still show zero upstream reach, and no retained NTS packet rejection counters
or wire capture locate the cause. Current observations show timeservice absent
and inactive, bootstrap timesyncd active, and `/etc/ntp.conf` absent, consistent
with the earlier recovery. Diagnostic acceptance is not time-service acceptance.

Next: prepare a separately reviewed bounded runtime diagnostic for NTS packet
counters and request/response observation, with an early functionality gate and
explicit startup-settling versus final timing checks. Define recovery and preserve
the current evidence before authorizing any service start or active probe.

## Retained NTS/PPS diagnostic review prepared — October 13, 2026

Prepared the [read-only diagnostic review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
against v3's recovered/cleaned state. The adjacent sealing receipt identifies the
archive digest. Preparation used local retained evidence only; no target or
controller contact, service start or network probe occurred.

System frequency was zero through 246 seconds and 148.443 ppm at the fifth
probe, 334 seconds after apply. The pinned source's 300-second startup frequency
estimation path is consistent with this sequence, without proving that path
was active. The samples do not establish steady-state PPS error. Saved queries
omit NTS packet rejection counters, so the loss/rejection location remains unknown.
The other host's supplied NTP1 snippet does not alter j2's observed NTP0/NTP2
pairing or explicit PPS preference; no refclock configuration changed.

Updated and tested the existing collector for multiple compact-boot journal
probes and bounded recovery-preserved statistics. Tests cover byte preservation,
missing files, unsafe links/names, size/count bounds, command scope, truncation
and source drift. No acceptance, calibration or live-service policy changed.

Next: approve one retained-data capture, conditional dual-stack readback and
cleanup. Evaluate its journal/statistics before defining any active packet or
counter capture. Retain v3 and all previous executed evidence.

## Service cutover v3 recovered — October 13, 2026

Executed the approved v3 bundle once. The short GPSD/SHM gate passed with five
PPS and six serial matches, and localhost ntpd responded. Journal health passed
all five probes, with one minsane advisory and three pairs of bounded NTS
response diagnostics; there were no unexpected error-priority records.

Across roughly 334 seconds from apply, PPS became reachable and selected.
The fifth probe measured +45.720453 ms offset and 38.583872 ms jitter, beyond
the configured limits. All three NTS peers retained cookies but reach stayed
zero. Authenticated NTP packets and three consecutive passing observations were
not accepted. No workstation acceptance was attempted. These samples do not
identify a packet-path fault or explain the startup timing transient.

Used the approved conditional recovery before exhausting the 40-probe budget.
Both management endpoints returned matching recovered state; terminal cleanup
completed. Original files, `/etc/ntp.conf` absence, UART and bootstrap timesyncd
were restored. The private [outcome](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/service-cutover-20261013-v3/outcome.json`)
binds all five probes, recovery, readbacks and cleanup. Preserve all stages,
backups and generated timing statistics. The time service remains unaccepted.

Next prepare a scoped diagnostic review covering retained logs/statistics,
NTS packet counters and UDP request/response behavior, and startup clock
selection/discipline. New probes or service activity require explicit scope;
do not replay v3 or change calibration/thresholds from these observations.

## Service cutover v3 prepared — October 13, 2026

Prepared the [v3 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
with its digest in adjacent `sealing.json`, without target/controller contact.
It binds v2's matching recovered-state receipts and cleanup, accepted network
and receiver/runtime evidence, current inputs and a unique operation ID.
The original execution window remains unchanged; executed evidence is preserved.

The classifier now recognizes the pinned NTPsec read-byte and cookie-count
startup formats within source-defined numeric bounds. At most three of each
are allowed, with matching totals, expected process provenance and the existing
120-second window. The single minsane allowance remains. Unexpected errors,
invalid values, incomplete exchanges, repeated records and excess counts remain
blocked. Cookie telemetry does not replace per-upstream packet acceptance.

Offline tests cover observed success records, source-bound values, malformed
messages, TLS/NTS failures, provenance, timing and recovered-receipt drift.
All seven retained v2 error-priority records pass the revised classification.
The prepared scope covered one cutover, early gate, complete NTS/PPS and
workstation acceptance, backups, timed recovery and conditional cleanup.

## Service cutover v2 recovered — October 13, 2026

Executed the approved v2 bundle once. The short GPSD/SHM pairing gate passed
with five PPS and six serial matches; localhost ntpd responded. The first
probe correctly allowed the expected minsane advisory, but six other
error-priority records blocked journal acceptance: three NTS read-byte counts
and three cookie-count messages. All three upstreams reported seven available
cookies. PPS reach/selection and authenticated NTP packet checks had not passed.
No workstation acceptance or second probe was attempted.

The cumulative journal gate could not clear with waiting. Immediate approved
recovery restored the original files, `/etc/ntp.conf` absence, UART state and
bootstrap timesyncd. Both management endpoints returned matching recovered
state; terminal cleanup completed and all evidence/backups remain retained.
The private [outcome](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/service-cutover-20261013-v2/outcome.json`)
binds the probe, recovery, readbacks and cleanup. The time service is not accepted.

Offline source review verified the pinned NTPsec archive digest and found
`ntpd/nts_client.c` lines 714 and 870 emit these response diagnostics at
`LOG_ERR`; the cookie-count message precedes a successful return. This is
progress beyond the previous IPv6 refusals, without proving authenticated UDP
exchange. Next correct/test the journal classifier against the pinned source,
then prepare a replacement cutover for separate execution approval. Do not
replay v2 or broaden the existing exception during execution.

## Corrected service cutover prepared — October 13, 2026

Prepared the [v2 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
for separate execution approval. Its adjacent sealing receipt identifies the
archive SHA-256. No target or UniFi contact occurred during preparation.
The accepted firewall v2 receipts and matching after-capture evidence are
bound with the retained receiver/runtime inputs, without extending freshness.
All earlier executed archives and evidence remain unchanged.

The candidate explicitly selects `minsane 1` for local-reference availability,
accepting the absence of a multi-source quorum. Tests cover the exact ntpd
startup advisory, duplicate/unexpected/late errors, provenance and boot mismatch,
malformed JSON, network evidence binding, early failure and recovery. Journal
selection now uses a compact boot ID and monotonic apply time; the informational
stderr duplicate is outside the error-priority gate.

The prepared scope was one v2 cutover with the early functionality gate,
three authenticated NTS associations, PPS selection, workstation dual-stack
NTP/mDNS acceptance, backups, 30-minute timed recovery and conditional cleanup.
TCP reachability alone does not establish UDP or authenticated NTS operation.

## Approved deviations and decisions

| Decision | Date | Effect |
| --- | --- | --- |
| HW-001 | 2026-09-16 | Retain working 2018 PoE HAT; replace with PoE+ upon failure; preserve shared antenna power |
| OS-001 | 2026-09-16 | Clean Trixie rebuild before final dual-stack, DNS and UniFi work; one node at a time |
| Rebuild identity | 2026-10-08 | j2-svntp1 intentionally replaces the former j1-svntp1 hostname; historical evidence keeps its original name |
| Source lifecycle | 2026-10-10 | Signed, pinned GPSD/NTPsec source builds; retain combined timeservice supervision; exclude APT application packages |
| Receiver/profile | 2026-10-10 | Uputronics u-blox M8, timeservice=yes and magic_hat=yes; runtime UART 115200 |
| Installation assets | 2026-10-10 | Checked-in verified fetch tool and pinned manifests; large publisher binaries stay out of Git |
| NTP discovery | 2026-10-12 | Require NTPsec mDNS build support, runtime -m and Avahi; keep GPSD serial/PPS delivery through SHM |
| Optimization lifecycle | 2026-10-12 | Review proposals in Phase 3A; place required setup in existing phases; adopt optional tuning only after per-node measurements |

## Accepted milestones and retained observations

### August 10 and September 16: architecture and legacy baseline

Locked independent NTP nodes, permanent ULA suffixes ::50/::51, equal-priority
and equal-weight SRV records, and active/standby DNAT per family. Leap updates
use one four-week systemd schedule. Repository ownership is split across
inventory, DNS, network and monitoring repositories as specified in the plan.
The initial repository/inventory review found no complete NTP deployment assets
or accepted NTP inventory membership; those findings require a fresh review
before related changes.

The protected Debian 11 baseline remains useful recovery evidence, with its
original collector bytes and captures. Its overall acceptance remains false;
byte/hash verification does not close missing commands or coverage gaps.
The later v2 capture established the following historical facts:

- Pi 4 Model B Rev 1.4, revision c03114, approximately 4 GB RAM; Debian 11.11;
  original 64 GB card; firmware snapshot throttled=0x0.
- NTPsec 1.2.1+82-g7abe7fba6 and GPSD ran from /usr/local/sbin under
  timeservice.service. Its oneshot active/exited state did not supervise health;
  masked ntpd.service did not mean no running daemon.
- SHM(1)/PPS was selected with reach 377, system stratum 1 and leap 00.
  Both IP families had UDP 123 listeners. One authorized IPv6 loopback time
  request returned valid NTPv4, stratum 1 and leap 0 on September 16.
  IPv6 ntpq control timed out; external client acceptance remained unproven.
- dhcpcd owned the observed static IPv4 10.1.0.51/22; the planned permanent ULA
  was absent. Resolver contents did not prove DHCP/RA resistance.
- Captured leapfile expiration was June 28, 2027. Authenticity, effective usage
  and reload behavior remained open. No leap download was performed.
- Configuration review retained 420 paths and 148 stable regular-file hashes;
  three resolver mtimes were treated separately as runtime telemetry.
- Webmin, msmtp, munin-node and userspace watchdog were confirmed absent by
  the operator, consistent with sampled package/configuration non-discovery.
  Needrestart was manually installed; reporting/delivery was unaccepted.

Operator physical observations: Uputronics GPS/RTC HAT rev 5.9 (2020), rv3028
RTC, 2018 Raspberry Pi PoE HAT beneath it, and only the 40-pin header between
boards. A GPS Source L1G1A-STD antenna feeds a two-output Uputronics SMA splitter.
The primary j1-svntp supplies antenna power. Exact PPS GPIO, receiver firmware,
connector/wiring details and the primary's own HAT must still be established
before configuration. The September 16 read-only switch observation matched
USW Lite 8 PoE port 3, 1000 Mbps/full duplex, Class 3 and 2.88 W; allocation
and thermal margin were not established.

Physical recovery confirmations included a 128 GB SanDisk Max Endurance spare,
USB reader and previously working micro-HDMI KVM/laptop. Preserve the untouched
original card; confirmations are not a performed recovery test.

### October 8: media, recovery readiness and first boot

Selected the October 6 Raspberry Pi OS Lite arm64 Trixie image and verified
compressed/expanded integrity. Operator reported Imager write and verification
at 100 percent. The immutable first-boot/recovery bundle was approved under
SHA-256 04c6208589d6f4dc602cdb44403276e2ca79bc73725d018432678588c3c1e42c.

Pre-rebuild network evidence showed one source-limited IPv4 NTP redirect to
10.1.0.50:123; no standby DNAT was shown. This did not establish universal
failover or forwarding behavior. Final network policy remains a later stage.

The operator confirmed halt/power removal before the spare-card swap, original
card retention, normal observed fan/power and untouched primary/antenna wiring.
Thirteen first-boot checks accepted j2-svntp1, Debian 13 Trixie, aarch64,
6.18.50+rpt-rpi-v8, ext4 /dev/mmcblk0p2, Ethernet DHCP 10.1.0.137, IPv6 addresses
and RA default, SSH active and no listed failed units. Console and SSH ED25519
matched SHA256:yXiID8RObBoIejVpvr2KesaqIlocbSORyemD5dKrEys.
Wi-Fi was DOWN; disablement was not proven. Physical event times and individual
operator-command statuses were not supplied and are not inferred.

### October 8–10: authentication, resolution and package foundation

Scoped observations established Trixie package/source/key/hook inputs, Python
3.13.5 and its /usr/local module/ABI paths. Isolated signed metadata resolution
completed with dependency/simulation checks; temporary metadata sudo policy
was removed and verified. Later transactions used the operator's persistent
passwordless sudo without another temporary sudoers installation.

Original foundation installation added 44 packages, yielding 677 package
records. Its acceptance-only continuation completed validation and restored
transaction controls/automatic updates. The installed Pi 4 needrestart policy
retained kernel checks and list-only reporting; kernel status 1 indicated the
running/expected 6.18.50+rpt-rpi-v8 kernel matched, not a service/mail acceptance.

The PPS supplement then added pps-tools, yielding 678 records, and disabled
microcode checking as requested. The bc supplement yielded 679 records.
Both passed acceptance/cleanup; automatic-update disposition was restored.
Canonical fresh-foundation inputs now include all 46 additions, including
pps-tools and bc. These supplements are consumed historical operations, not
fresh-node installation specifications.

### October 10: authenticated source candidate accepted

Authenticated GPSD 3.27.5 and NTPsec 1.2.5 archives and signed tags, pinned
commits and compared archive/Git content. Trust provenance and exact source
inputs are retained in the recipe, public keyrings and private source evidence.
Both upstream suites and native DESTDIR staging completed unprivileged. The
acceptance-only continuation accepted the original 159-entry v5 candidate
without rebuilding or installing it. Twelve returned evidence records were
hash-verified; all eight original v5 records remained byte-exact.

| Accepted artifact | SHA-256 |
| --- | --- |
| v5 executed source bundle | fba4e9338a83a240b5f261360e7965ce5feb0000012992ffe02f26b5b46de55d |
| Acceptance-only bundle | 79e29a0018edf34eff2d5ce329be070fa1e6ebe47c78425ad05156fe97f1dd4b |
| Completion receipt | 8bc6f73e8b6f45bf111d1387b77f887e7121044b82c26c3405f34866e314e015 |
| Accepted release | 351d42abb619370bc930e032ba1916dec64f3f84ff93c79f04189f1f86b5bc9e |

Versions/manuals/modules, isolated Python ABI/imports, linkage, SHM/NTS/seccomp,
selected GPSD features/u-blox support, exact packages/PPS header and original
boot/access continuity passed. Claims are consumed. Nothing was installed live;
service, hardware and network acceptance remains pending.

### October 10: reproducibility corrections and consolidation

Durable code/tests now account for protected hard-linked native executables,
transaction phase-specific policy inputs, apt-listchanges' inherited FD above
stdio, and needrestart's packaged dpkg hook/helper. Source preparation retains
installed PPS headers, bc timing, explicit decoder/control-socket settings,
Waf's replacement PYTHONPATH and explicit standalone staging library/module
paths. These lessons stay in maintained code/tests rather than retry runbooks.

Added pinned image/package/source manifests, public verification keyrings,
verified fetching, accepted package/source references, and reusable reporting,
mail, combined-service and leap templates. The three maintained documents are
the architecture, operations recipe and this history. Private current records
index accepted provenance; an explicit cleanup review protects original
observations, executed bundles and recovery inputs. The operator approved
retirement of 55 superseded documents and 25 scoped evidence paths. Cleanup
removed 14,763 generated/unexecuted-workspace files and the unused September
image, totaling 1,339,399,784 bytes. Executed bundles/terminal records, accepted
inputs and the selected October image remain. No target contact occurred.

### October 10: fresh foundation preparation implemented offline

Foundation preparation now uses a checked-in recipe and fresh hash-bound snapshot
and resolution evidence. The approved offline refactor removed historical bundle,
plan, receipt and package-count dependencies. It renders target/key/stage bindings,
calculates exact additions, preserves Multi-Arch identities and handles satisfied
requirements without an APT install call. Tests include preparation in an isolated
repository with no historical evidence, different inventory sizes, partial/zero
additions, dependency/control conflicts, drift and exclusive output.

### October 12: fresh foundation snapshot accepted

Confirmed the foundation refactor was committed and pushed as `5eb1aeb` before
preparing the next action. Architecture, operations and history agree on the
accepted foundation/source candidate and pending live application deployment.
The reusable preflight transport now seals all capture inputs, stages them as
protected root-owned files, collects once, retains terminal evidence and supports
bound readback/cleanup. Offline tests cover success, held results, drift, busy
staging, missing receipts and replay rejection. No new target contact occurred.

The separately approved capture was then attempted. Its terminal readback held
on `/bin` while checking an absent helper; the checker rejected the normal
merged-/usr alias. No snapshot was accepted and no package state changed.
The approved cleanup verified and removed the exclusive staging directory.
Collection was not replayed. The offline correction now validates only the
root-owned `/bin` and `/sbin` aliases with exact canonical destinations, in both
snapshot capture and foundation input checks; unexpected links remain held.

The corrected capture was separately approved and executed once. Terminal
readback and the full snapshot validator passed: 679 package records, 197
protected inputs and eight configuration directories; no active time daemons
and no password-database read. The snapshot SHA-256 is
`a9775dac0803f65edc5344b8b55844bf8d049a61100f374bbb917899fd11e4a6`.
Conditional cleanup verified and removed the root-owned stage. Accepted snapshot,
archive and terminal records remain in the private current evidence directory.
No package, service, policy or user-managed sudo configuration changed.

### October 12: first optimization proposal evaluated

Added Phase 3A and the OPT-001 register to the governing plan, with the
measurement/recovery workflow in OPERATIONS. Reviewed package selection, CPU
isolation, governor/CPU frequency, GPU allocation, UART/Bluetooth/PPS overlays,
competing time services, NetworkManager and PPS verification. Baseline setup
stays in its existing phases. Optional tuning has no demonstrated benefit yet
and was not added to package manifests or persistent host settings.

Pinned-source ntpviz is already in the accepted staged file manifest; optional
plotting dependencies and statistics deployment remain unapproved. Exact PPS
GPIO/edge and current hardware/driver mapping need verification. The proposal
does not establish zero jitter or absolute accuracy. No target contact,
packages, boot configuration, affinity, governor, service or reboot changes
were performed during this documentation evaluation.

### October 12: antenna placement and calibration proposal evaluated

Added OPT-002 to the governing register and the antenna/SHM/fallback workflow
to OPERATIONS. Indoor placement is an unverified scenario, not a new target
observation. The shared antenna makes relocation a common physical change.
Selection thresholds are global: mindist 0.002 is a conditional experiment;
maxdist 1.5 is already the pinned default. No calibration value is adopted.
Receiver time validity and PPS measurements remain required.

The first recommended stage is scoped receiver/SHM/NTP logging and placement
assessment, followed by evidence-based calibration only if a stable bias is
demonstrated. Preserve valid upstream failover, actual SHM mappings and the
source-built `/etc/ntp.conf` path. No receiver access, antenna movement,
logging deployment or live configuration change was performed. Existing
snapshot/mDNS prerequisite and build gates remain pending.

### October 12: serial latency and scheduling proposal evaluated

Added OPT-003 and the corresponding operations workflow. Rejected the
8250/ttyAMA0 explanation and stock GPSD/NTPsec overrides/restarts for this
combined service. Real-time scheduling and IRQ placement remain conditional
experiments, with actual driver, per-thread policy, inheritance and recovery
evidence required. Upstream Linux 6.18 PL011/serial-core and systemd 257 policy
sources were inspected; they do not establish the effective downstream kernel
or live scheduler state.

No target access, package, serial flag, IRQ, scheduler, calibration, IPC or
restart change was performed. The existing
fresh snapshot/mDNS prerequisite and build gates remain unchanged.

### October 12: GPSD HOWTO tuning evaluated

Added applicable HOWTO proposals as OPT-004 and the measurement workflow in
OPERATIONS. Prioritised bounded ntpviz/thermal/link observation, followed by
measured PPS SHM polling and active EEE trials. ARP/network polling, governor,
idle-tick and fan-policy changes remain conditional experiments. Software PTP
is a deferred LAN/client extension requiring a separate architecture decision.
The evaluation uses the requested HOWTO, pinned application documentation and
primary Linux/LinuxPTP sources. No target contact, package, configuration,
network or service change was performed. The fresh snapshot/mDNS prerequisite
and source-build gates remain unchanged.

### October 12: Uputronics M8 tuning evaluated

Added applicable receiver proposals as OPT-005 and the receiver transaction
workflow in OPERATIONS. Stationary navigation and full power where needed
are the first candidates after exact module/firmware/configuration capture.
Constellation choice, NMEA format, interference diagnostics and branch-specific
TP5 delay remain conditional on capability and measurements. Persistence and
cold-start recovery must restore the receiver independently of the SD card.
Reviewed the supplied guide, u-blox UBX-13003221 R28 and pinned GPSD commands.
No receiver contact, live setting, save or reset occurred; existing deployment
gates remain unchanged.

### October 12: applicable system tuning evaluated

Added OPT-006 and the system/network trial procedure in OPERATIONS.
Ethernet coalescing is the main new candidate, with driver-specific controls
and effective readback required. Service activity, swap/memory pressure,
unused audio and panic recovery are conditional housekeeping/reliability
reviews. Existing topology/affinity, thermal and other tuning decisions are
reused. Retained package records identify rpi-swap/zram-generator for fresh
memory-state inspection. Required mDNS and maintenance remain preserved.
No target contact, package, service, boot, swap or recovery policy changed;
the existing deployment gates remain unchanged.

### October 12: Arlington public NTS candidates evaluated

Added OPT-007 and the public-upstream selection procedure in OPERATIONS.
Cloudflare and System76 provider documentation supports the provisional
Cloudflare/Ohio/Oregon shortlist. Local routing/performance, operator diversity
and authenticated associations still need scoped per-node acceptance; no DFW
path or lowest-latency claim is accepted. Unconfirmed community entries were
omitted. Kept valid NTPsec syntax and distinct NTS-KE/NTP network checks, with
normal certificate validation and no insecure fallback. No NTP-node contact,
upstream change or network mutation occurred; deployment gates remain unchanged.

### October 12: revised foundation snapshot v3 prepared

Reconciled OPERATIONS with the pending mDNS prerequisite delta and new
source-build acceptance. Extended offline snapshot sealing to retain and bind
the current installation-assets manifest controller-side, without adding
collector inputs. The regression checks include rejection of a manifest/spec
binding mismatch. All 56 pinned foundation requirements validate offline.

Prepared [v3 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
for j2-svntp1 with operation ID
`foundation-mdns-snapshot-20261012t202254z`. Bundle SHA-256:
`b22386e29521b628a9c6d2a9191909f4b62b3bebfd489653c250b480f7f1e11b`.
The expected hostname/kernel/SSH key comes from the retained accepted capture;
the new operation verifies identity live before collection. Preparation and
validation were offline. No target contact, new capture, metadata refresh or
package action occurred; prior executed evidence is preserved.

### October 12: revised foundation snapshot v3 accepted and cleaned up

Executed the approved v3 bundle once on j2-svntp1. Collection, bound terminal
readback and cleanup each returned matching transport/worker status 0.
The strict host-key and target identity checks passed; the full snapshot
validator accepted 679 package records, 197 protected inputs and eight
configuration directories. No active ntpd/gpsd process was observed and the
password database was not read.

Snapshot SHA-256:
`bb1906d5fa9f62263655654e1fe3c27fe560bbb5577470fad4f9196d72cbb6c6`.
Collected at `2026-10-12T20:30:41Z` against the current recipe/pinned-manifest
binding. [Acceptance](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-preflight-20261012-v3/acceptance.json`)
and [cleanup receipt](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-preflight-20261012-v3/cleanup-result.json`)
are retained with complete controller/transport evidence and the executed
bundle. Cleanup verified and removed only the approved root-owned stage.
No package refresh/install, service/policy/update change, sudoers change or
reboot was performed. Metadata resolution remains unexecuted and requires
its own sealed review and approval.

## Exact resume point

As of the retained October 14 monitor-v5 and native client acceptance results,
the PPS-first trial reached readiness and the client timing/discovery checks
passed. Those observations are not a fresh live status check. Production
startup is now specified as all five sources at daemon launch, preserving
learned drift. Prepare fresh continuity observations and a tested, reversible
transition from the monitor profile before sealing restart/boot validation.
See the production startup policy entry above and OPERATIONS for the checks.
Do not repeat installation or boot hardware changes from the historical resume
point below. Overall production acceptance, restart/reboot persistence and the
remaining per-node gates are pending.

### Historical resume point after runtime discovery

The current recipe requires mDNS support and runtime `-m`; NTPsec retains SHM
because GPSD owns UART/PPS and exports both signals. The revised foundation
snapshot, metadata resolution, seven-package supplement and mDNS-enabled source
build are accepted. The exact accepted foundation contains 686 package records.
Earlier 679-package snapshots/resolutions are execution records only; future
foundation transactions require a fresh accepted snapshot.

The destination inspection supplied the accepted absent pre-state. Native
GPSD/NTPsec installation, terminal readback and payload cleanup now passed:
all 159 release entries are installed with verified hashes/links and ownership.
The result is `copied_not_activated`. Preserve both source workspaces and all
executed privileged code, baseline records, native journal/backups and receipts.
Do not replay the consumed inspection or installation.

V2 runtime discovery, terminal acceptance and observation-stage cleanup passed.
All installed release entries and parent/target continuity were verified.
No matching UART/PPS/RTC device nodes were observed; the serial console is still
requested and GPS UART/PPS/RTC overlays are absent. Runtime ntp/ntpd/gpsd accounts and
groups are absent. Native Python package roots are on the isolated root search
path, and /usr/local/lib is configured, but libgps is absent from the loader cache.
Avahi and systemd-timesyncd are active; application time-service units are absent.

Next prepare host networking, verified UART/PPS/RTC bring-up, runtime accounts and
bounded loader/runtime validation from this accepted report. Review remaining
physical wiring, privilege/access, listener/upstream/configuration and recovery
choices before rendering host configuration and combined-service cutover.
Fixed dual-stack networking precedes service activation under Phase 3. Mail/cron,
leap maintenance, hardware/time/client, DNS/UniFi and reboot acceptance remain
pending. No further target contact, cache refresh, deployment or activation is
authorized by this history entry.

### October 12: revised snapshot-bound metadata resolution sealed

Prepared the [resolution review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-resolution-20261012-v3/review.md`)
offline for j2-svntp1, ama UID 1000, 10.1.0.137 and kernel 6.18.50+rpt-rpi-v8.
Operation ID: `foundation-resolution-20261012-v3`.
Bundle SHA-256:
`d1ce84487410d0dcdcd91457b5865b6cee7fe86f49b948b3c8627d8d956a7922`.
It binds the accepted v3 snapshot
`bb1906d5fa9f62263655654e1fe3c27fe560bbb5577470fad4f9196d72cbb6c6`,
the current recipe, pinned manifest, resolver policy and console-confirmed SSH key.
Collection expires October 13, 2026 at 20:30:41 UTC.

Offline comparison found seven missing pinned requirements:
libavahi-compat-libdnssd-dev, libavahi-compat-libdnssd1, libavahi-client-dev,
libavahi-client3, libavahi-common-dev, libdbus-1-dev and libsystemd-dev.
These are preparation expectations; signed metadata and native simulation must
confirm the complete dependency closure and exact transaction delta.

The execution review covers protected root-owned staging, one isolated signed
APT metadata refresh and combined foundation simulation, conditional terminal
readback, acceptance and verified cleanup. It rechecks the full accepted target
snapshot before and after resolution. Lost transport permits one bound readback;
held, incomplete or changed state requires separately reviewed recovery without
replay. Live APT lists, installed packages, services and update policy are outside
this scope. Prior executed evidence remains preserved. Execution approval is the
next gate; no target contact occurred during preparation.

### October 12: resolution v3 held, cleaned up; corrected v4 prepared

Executed the approved v3 resolution once. Native refresh and simulation returned
zero, with seven proposed additions, and retained package, boot, protected-input
and metadata checks reported unchanged state. Final full-snapshot continuity
failed with `ValueError: unexpected environment override`: the resolver left its
isolated APT_CONFIG in the worker process, so the protected Debconf collector
rejected it. Acceptance remains false; the simulation does not authorize installation.

Collection and bound terminal readback both returned matching transport/worker
status 2. The [held report](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-resolution-20261012-v3/held-resolution.json`)
is retained with signed metadata and complete command output. Conditional
[cleanup](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-resolution-20261012-v3/cleanup-result.json`)
returned transport/worker status 0 and removed the exact disposable workspace
and root-owned stage. No package installation, live APT list refresh, service
change or reboot occurred. The consumed v3 bundle was preserved and not replayed.

Corrected the repository resolver to restore the previous APT_CONFIG, including
its absence, in its finally path. Regression coverage exercises the actual
assignment and failure path with absent and pre-existing values. Protected
collector checks remain intact. Sealed [v4 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
offline against the same still-fresh accepted snapshot, with unique operation ID
`foundation-resolution-20261012-v4`. Bundle SHA-256:
`c2e9918c7fbd00e59b1ed9a4e0d62dc978d797c72ee98e246818667bab30a044`.
Target and scope remain j2-svntp1, one isolated resolution with conditional
readback, acceptance and cleanup. Collection expires October 13, 2026 at
20:30:41 UTC. Separate approval of v4 is the next gate; its execution has not begun.

### October 12: resolution v4 accepted and cleaned up

Executed approved v4 once on j2-svntp1. Collection, terminal readback and cleanup
each returned matching transport/worker status 0. The complete validator accepted
signed releases/indexes, dependency closure, native/Python simulation agreement,
exact pinned delta and full target continuity before and after resolution.
Installed state, live metadata, protected inputs and boot remained unchanged.

Accepted resolution SHA-256:
`3b953c4a742b5a6b0346a67c025ba080b4c84daa6c7ed2f5665c099b61dddf62`.
It binds the accepted v3 snapshot and current pinned asset manifest.
[Acceptance receipt](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-resolution-20261012-v4/acceptance.json`)
and complete signed metadata/query evidence remain private. The simulation
confirmed seven additions and no upgrades or removals: libavahi-client-dev,
libavahi-client3, libavahi-common-dev, libavahi-compat-libdnssd-dev and
libavahi-compat-libdnssd1 at 0.8-16; libdbus-1-dev at 1.16.2-2; and
libsystemd-dev at 257.13-1~deb13u1, all arm64.

[Verified cleanup](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/fresh-foundation-resolution-20261012-v4/cleanup-result.json`)
removed only the bound disposable APT workspace and root-owned code/evidence
stage. No package installation, service/update-policy change or reboot occurred.
Prior executed evidence remains preserved. Next prepare the foundation delta
offline from accepted v4 evidence, fetch and verify exact pinned archives as
separately authorized, and seal installation with acceptance, recovery and cleanup
for separate execution approval. Snapshot freshness ends October 13, 2026 at
20:30:41 UTC; preparation and execution must reject stale evidence or state drift.

### October 12: mDNS prerequisite installation prepared and sealed

Prepared the [installation review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
for j2-svntp1, ama UID 1000, 10.1.0.137, kernel 6.18.50+rpt-rpi-v8.
Operation ID: `mdns-20261012-v1`; exclusive target stage:
`/var/lib/ntp-foundation-mdns-20261012-v1`.
Bundle SHA-256:
`c6629e7ac07c452bf5da006f77706faf6ad211116860b5e81467243c05d94672`.
It binds the accepted v3 snapshot, accepted v4 resolution, current recipe/pinned
manifest, target boot/identity/SSH key and every non-secret execution input.
The install/readback/recovery window ends October 13, 2026 at 20:30:41 UTC.

Fetched only the seven missing archives on the workstation through the checked-in
verified fetcher, checking pinned sizes/hashes against the authenticated accepted
resolution. The [fetch receipt](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/foundation-mdns-install-20261012-v1-assets/fetch-receipt.json`)
and native archive-control inspection remain private. The preparer used no
historical baseline/bundle and contacted no target. It derived the exact expected
inventory of 686 records from the accepted 679-record baseline plus seven
additions. There are no upgrades, removals or newly installed daemon packages.

Archive inspection found ldconfig triggers in libavahi-client3 and
libavahi-compat-libdnssd1, and generated XML catalog maintenance in libdbus-1-dev.
These normal package effects are explicitly covered by the review. The other
four archives have no maintainer scripts/triggers; none declares conffiles.
The rendered worker's 48 offline regressions passed. Bundle/member/provenance
verification and all three generated payloads passed offline validation.

The review covers one root-owned staged installation, local-archive simulation
and protocol checks, full acceptance, temporary-control/update-disposition
cleanup, one conditional terminal readback and bounded configuration recovery.
The executed stage/backups/claims/logs are retained as mutation evidence;
cleanup restores controls rather than deleting that evidence. Prior executed
evidence is preserved. Separate hash-bound execution approval is the next gate.
No packages were installed and no target contact occurred during preparation.
Only after package acceptance may a separately reviewed mDNS-enabled source
build and acceptance proceed; this bundle does not authorize that build.

### October 12: mDNS prerequisite installation accepted; controls restored

Executed the approved seven-package installation once on j2-svntp1 under bundle
SHA-256 `c6629e7ac07c452bf5da006f77706faf6ad211116860b5e81467243c05d94672`.
Transport and worker both returned 0. Hash-verified 395 returned evidence records,
including complete, acceptance and cleanup receipts. Exact inventory, clean dpkg,
protected inputs, hook/protocol completion, effective needrestart policy,
unchanged listchanges seen state and boot/access/network continuity all passed.
Needrestart reported version 3.11, current and expected kernel
6.18.50+rpt-rpi-v8, and kernel status 1.

All seven exact pinned packages are installed. The accepted inventory now contains
686 records, with no upgrades, removals or unrelated additions. Mirrored the
observed terminal inventory byte-for-byte in configs/accepted-packages.tsv;
its SHA-256 is
`009fa317306e75c70b7f4cbbb8a6cc651cafddf689eb1fc32fbb3a6a4997176c`.
[Acceptance receipt](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/foundation-mdns-install-20261012-v1/acceptance.json`)
and complete private evidence are retained. Temporary policies and runtime masks
were restored/removed, original automatic updates restored, and the approved
final needrestart policy retained with microcode checking disabled.

Conditional readback/recovery were unnecessary because complete terminal evidence
and acceptance/cleanup succeeded. The root-owned stage, claim, backups and logs
remain preserved as reviewed mutation evidence. No source build, daemon activation,
hardware/network configuration, notification delivery or reboot occurred.
Next prepare and review a new mDNS-enabled GPSD/NTPsec source build against the
accepted 686-record inventory. The old 679-record snapshot/resolution and consumed
installation approval are execution records, not a current baseline or permission
for further execution.

### October 12: mDNS-enabled source build prepared and sealed

Prepared the [source build review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
offline for j2-svntp1, ama UID 1000, 10.1.0.137 and kernel 6.18.50+rpt-rpi-v8.
Operation ID: `mdns-20261012-v1`; exclusive unprivileged target workspace:
`/home/ama/.ntp-source-build-mdns-20261012-v1`.
Bundle SHA-256:
`daddefa703f2466a46425151c4dca4aba889cc78457c2eebef46269c51dda98d`.
Build/readback approval window ends October 13, 2026 at 20:30:41 UTC.

Used the newly accepted installation specification and observed 686-record
inventory, with Python/ABI evidence from accepted resolution and unchanged
interpreter packages. The specification binds foundation and Python evidence
hashes, exact inventory, installed PPS header, target boot and all build inputs.
Reverified both pinned publisher archives and detached signatures through the
checked-in verified asset tool. Safe unpacking and native option/layout checks
passed; no source execution or target contact occurred during preparation.

Updated source preparation to require a unique operation ID, render stage and
hostname/kernel/SSH bindings, reject stale foundation windows before output and
hash-bind Python evidence. The worker rejects operation-stage and foundation
boot drift. Regression checks cover malformed/ambiguous transport bindings,
expired input with no output and stage/boot drift. Eleven preparer regressions
and the rendered stage's 20 offline regressions passed.

The new recipe retains pinned GPSD 3.27.5 and NTPsec 1.2.5, time-service/magic_hat,
unchanged upstream test coverage, SHM/Python/manual/client staging and two jobs.
Acceptance additionally requires generated HAVE_DNS_SD_H=1 and records NTPsec
mDNS support explicitly. Build inputs preserve the accepted v5 candidate in its
separate stage; no historical candidate is reused or replaced.

Next obtain separate approval for one unprivileged build, both upstream suites,
DESTDIR staging, feature/module/linkage/file acceptance and conditional terminal
readback. Failure and success both preserve the new stage/claim/logs/candidate;
there is no automatic retry or live installation. Destination/collision inspection,
application installation and runtime activation remain later separately reviewed
gates. The plan, operations and current history status agree on this resume point.

### October 12: mDNS-enabled source build accepted

Executed the approved linked build once on j2-svntp1. The supplied digest omitted
its final character; the unchanged linked review and verified complete bundle
SHA-256 `daddefa703f2466a46425151c4dca4aba889cc78457c2eebef46269c51dda98d`
were used and the approval binding was retained privately. Transport and worker
both returned 0. All nine returned evidence records were hash-verified, including
the claim/specification binding, acceptance/complete receipts, native build log
and release manifest.

Both unchanged upstream suites, native DESTDIR staging, manuals/clients/modules,
isolated staged imports, linkage and manifest stability passed. GPSD retained
time-service/magic_hat/SHM and the u-blox driver. NTPsec SHM/NTS/seccomp and
generated HAVE_DNS_SD_H=1 passed; ntpsec_mdns_registration is explicitly true.
The complete 686-record package inventory and boot/SSH/NetworkManager continuity
remained unchanged. No live installation, service activation, package/policy
change, reboot or hardware/receiver/network configuration occurred.

Accepted release SHA-256:
`7ea41e51c571744776c2d4563b0da42eb03ce7a237c45922ddc976ee726390f6`.
The release contains 159 file/link entries and is mirrored byte-for-byte in
configs/accepted-source-release.json. [Acceptance receipt](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/source-build-mdns-20261012-v1/acceptance.json`)
and complete private terminal evidence are retained. The accepted target stage
is `/home/ama/.ntp-source-build-mdns-20261012-v1`; its candidate, claims and logs
remain preserved, along with the earlier v5 evidence. Conditional readback was
unnecessary because complete terminal acceptance evidence was returned.

Next prepare and review a bounded read-only destination/collision inspection for
this accepted manifest and target. Execute it only after separate scope/hash
approval. Then prepare installation with observed pre-state, explicit ownership/
modes, journal, backups, obsolete-file handling, acceptance and recovery for its
own approval. Source-build approval has been consumed; it authorizes no further
target contact or application deployment. Runtime mDNS policy/activation follows
the governed runtime stage.

### October 12: destination/collision inspection prepared and sealed

Prepared the [read-only inspection review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
for j2-svntp1, operation `source-destinations-20261012-v1`, without target contact.
Bundle SHA-256:
`efa5fc69df7f9dce63bbace722c7961a95541e2b5d4e163f34c80d4105c94775`.
Collection expires `2026-10-13T22:05:56+00:00`; readback/cleanup remain available
after expiry.

It binds the accepted 159-entry release
`7ea41e51c571744776c2d4563b0da42eb03ce7a237c45922ddc976ee726390f6`,
build specification
`a3b1eb9a19f01ac504c074afd124c73b6d3e2a540f6a21b9471c04a74bad9679`,
acceptance receipt
`9e077154a1abf40bb8a7363d9d92b45559e7402b291f11498773711b6e6483fe`,
exact 686 package records, accepted boot/Python identity and pinned SSH key.

Extended the existing protected preflight transport with a destination mode
and bounded manifest collector. One capture compares two hash passes, records
absent/identical/different destinations and root-safe parent metadata, and checks
package/boot/Python plus service/process continuity. It executes no installed
application code and changes no package, application, runtime, service or update
policy. Only the new exclusive root-owned observation stage and its records are
written. Conditional terminal readback validates full coverage and saves the
canonical installation pre-state; cleanup verifies terminal/input/file bindings
before removing only this stage. Drift, missing receipts or unknown entries hold
cleanup/replay for a separately reviewed recovery. Prior executed evidence and
accepted candidate workspaces are preserved.

Offline bounds, ancestor rejection, file/link handling, mutation detection,
receipt/hash binding, readback/acceptance and completed/held cleanup regression
checks passed. Plan, operations and history now agree: obtain separate approval
for capture/readback/cleanup, accept the retained observation, then prepare a
new live installation bundle with explicit metadata, backups and rollback.
No inspection execution or live installation has occurred.

### October 12: destination/collision inspection accepted; staging removed

Executed the separately approved [inspection review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
once on j2-svntp1, bound to bundle
`efa5fc69df7f9dce63bbace722c7961a95541e2b5d4e163f34c80d4105c94775`.
Capture, conditional terminal readback and verified cleanup each completed with
matching zero transport/worker status. Full controller-side acceptance passed.

All 159 accepted-release destinations are absent; there are no collisions.
Captured 27 parent records, including missing directories, and verified existing
ancestors are protected root-owned directories. No ntpd/GPSD processes were
active; inspected time-service units were absent/inactive. SSH and NetworkManager
remained active/running. Exact 686 package records, dpkg audit, accepted boot,
Python ABI and service/process state passed continuity checks across both
manifest observation passes.

Accepted inspection SHA-256:
`44efbdb8928b2f6d6182e49936340fbe40797d53421d8ce399010da12c5ddc40`.
Canonical installation pre-state SHA-256:
`d6fa64c51c3a08a112219556700912bed71995b1ef1451ace7d48450e43ca75f`.
Both files and their acceptance receipt, registrations, terminal records and
complete transport logs remain in the private inspection directory. Verified
cleanup removed only `/var/lib/ntp-preflight-source-destinations-20261012-v1`.
Prior executed evidence and accepted source workspaces were preserved. No
application installation, configuration, service change or reboot occurred.

Next prepare and seal the native GPSD/NTPsec installation bundle using the
accepted release and this canonical pre-state. Define explicit metadata,
destination revalidation, root-owned backups/journal, failure readback,
rollback and post-install acceptance before requesting separate execution
approval. Runtime configuration/activation and hardware/network/maintenance
acceptance remain later scoped gates. The consumed inspection must not be
replayed; its acceptance does not authorize installation.

### October 12: native GPSD/NTPsec first installation prepared and sealed

Prepared the [native installation review](/home/aaron/code/.local-evidence/homelab-ntp/current/source-install-20261012-v1/review.md)
for j2-svntp1, operation `source-install-20261012-v1`, entirely offline.
Bundle SHA-256:
`cda87986ec9ab35499356f8dda1258d558a247db755debedbc212059bf752f32`.
Installation window expires `2026-10-13T17:12:58-05:00` (America/Chicago).
It binds the accepted mDNS-enabled 159-entry release, build receipt/specification,
exact 686-package/boot/Python state and accepted absent destination pre-state
`d6fa64c51c3a08a112219556700912bed71995b1ef1451ace7d48450e43ca75f`.

Added a sealed controller and protected first-install wrapper. Verified native
payload is copied from the accepted target staging tree through no-follow,
bounded reads into root-owned staging. Recheck the exact pre-state and target
continuity before invoking the accepted clockmaker installer. Explicit ownership
and modes, parent identities and complete installed hashes/links govern acceptance;
terminal readback rechecks installed state. Existing directories remain intact;
new parents are root:root 0755. Baseline metadata and native journal/backups remain
protected. The prior-file backup set is empty because all destinations are absent.

Conditional recovery verifies every current artifact, parent identity and new
directory contents before removing anything; then restores absent paths and
removes only proved new empty directories. Missing/interrupted journal records,
unrelated data or drift hold recovery for a new review. Exclusive registrations
prevent replay. Conditional cleanup removes only verified temporary payload;
executed privileged code, journals and recovery evidence remain retained.

Offline native-copy/link/mode checks, injected partial failure and recovery,
unknown-data/drift rejection, bounded source reads, replay/expiry rejection,
terminal acceptance and payload-only cleanup regressions passed. Corrected the
source-reader fixture to simulate target UID/GID 1000 independently of the CI
runner account and verify UID/GID 1001 rejection. Production ownership checks
remain unchanged. Resealed the unexecuted bundle because its tests are bound
inputs; the previous hash is superseded. No target
contact, package change, application installation, configuration or activation
occurred. Next obtain separate hash-bound execution approval. Library-cache and
Python/runtime discovery, configuration, services, hardware, networking and
maintenance acceptance remain subsequent reviewed stages.

### October 12: native GPSD/NTPsec installation accepted

Executed the approved bundle once for j2-svntp1:
`cda87986ec9ab35499356f8dda1258d558a247db755debedbc212059bf752f32`.
Installation, conditional terminal readback and payload cleanup each completed
with worker and transport status 0. Controller acceptance verified all 159
installed entries, release hashes/links, root ownership, explicit modes, new
parent metadata and exact package/boot/Python/service/process continuity.
Terminal SHA-256:
`504e2afc82d926f0e02c461c547e3a536527b58a7cb0d2cad82554755fd90b72`.

The installed release remains `copied_not_activated`. No library-cache change,
runtime configuration, service activation or reboot occurred. Recovery was not
needed. Verified temporary payload was removed; root-owned executed code,
baseline, journal/backups and receipts remain at
`/var/lib/ntp-preflight-source-install-20261012-v1`.
Controller execution registrations, full streams/statuses and acceptance remain
in the private [operation directory](/home/aaron/code/.local-evidence/homelab-ntp/current/source-install-20261012-v1).
The plan's separate installation/runtime acceptance boundary remains unchanged.
Next prepare runtime discovery/configuration for its own hash-bound approval.

### October 12: read-only runtime discovery and configuration inputs prepared

Prepared the [runtime discovery review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/runtime-discovery-20261012-v1/review.md`)
for j2-svntp1 entirely offline. Operation `runtime-discovery-20261012-v1` binds
accepted native installation bundle
`cda87986ec9ab35499356f8dda1258d558a247db755debedbc212059bf752f32`,
its acceptance/readback and completed payload cleanup, target identity/key,
current recipes/assets/templates and snapshots of the three governing documents.
Discovery bundle SHA-256:
`7758bddb17f1e69066b262ca060d01297ac997c3e95492f3914cff4e2ee4c76d`.
Capture window expires `2026-10-13T18:31:25-05:00` (America/Chicago).

Added a checked-in fixed read-only runtime recipe, inspector/controller and
13 offline regressions. The capture verifies installed files and accepted parent
identities, enforces target continuity and gathers bounded configuration/device,
account/group, loader and network inputs. It executes only fixed OS read-only
queries, never installed applications or receiver I/O. Root staging, exclusive
capture, conditional terminal readback and verified scoped cleanup reuse the
protected preflight lifecycle. Drift, query failures, missing terminal records
and unknown cleanup entries hold the operation without repairing live state.

Configuration requirements and current combined-service templates are sealed;
no deployable host ntp.conf, accounts, overlays or listener/upstream choices were
invented. Accepted discovery and review of unresolved inputs precede configuration
rendering and separate loader/runtime/configuration/activation approvals.
Local lifecycle/binding/bounds/coverage/replay/drift regressions and repository
pre-commit passed. No target contact occurred; the native installation stage,
journals and all executed evidence remain preserved. Next obtain separate
approval for one discovery capture with conditional readback and cleanup.

### October 12: runtime discovery held; canonical receipt comparison corrected

Executed the approved v1 capture once for j2-svntp1. It held before runtime
queries with `installed release drift`; capture and terminal readback each
returned matching worker/transport status 2. Scoped observation-stage cleanup
completed with status 0. No runtime discovery acceptance was issued. Prior native
installation code/journals, source workspaces and all controller evidence remain
preserved. No configuration, daemon, account, package or network change occurred.

Offline diagnosis found a deterministic schema mismatch: the native journal's
`after` contains only hostname/files, while the inspector's canonical state also
contains release hash, previous hash and obsolete entries. The comparison could
never succeed and does not establish live file drift. Corrected the projection
using the bound release hash, no previous release and no obsolete files; exact
file/link/owner/mode and parent/target continuity checks remain required.
Removed synthetic fixture fields that had concealed the discrepancy and added
an explicit real-receipt-shape regression. The offline suite now has 14 tests.

Prepared a new operation `runtime-discovery-20261012-v2` for separate approval;
do not replay consumed v1. Host configuration remains gated on accepted fresh
discovery and review of unresolved inputs. The three-document architecture
and runtime activation boundary are unchanged. Replacement discovery bundle:
`a19d107c37368c60bb952d191a98d07e882303be07bd371cf4db77a0d04f5df4`.
Capture expires `2026-10-13T18:41:54-05:00`
(America/Chicago).

### October 12: v2 runtime discovery accepted and observation stage removed

Executed approved discovery bundle once for j2-svntp1:
`a19d107c37368c60bb952d191a98d07e882303be07bd371cf4db77a0d04f5df4`.
Capture, conditional terminal readback and scoped cleanup each completed with
worker/transport status 0. Controller acceptance verified report/spec hashes,
all 159 installed entries, parent identities, package/boot/Python/service/process
continuity and the read-only scope. Accepted runtime report SHA-256:
`d60fca2ad170d6318d16cde9d24da102cefdebaa8c6b6b194ec87f8e0586f22d`.

Removed only `/var/lib/ntp-preflight-runtime-discovery-20261012-v2`; native
installation code, baseline/journal/backups and both source workspaces remain
preserved. Raw report, acceptance, registered executions and full streams/statuses
remain in the private [operation directory](/home/aaron/code/.local-evidence/homelab-ntp/current/runtime-discovery-20261012-v2).

No UART/PPS/RTC nodes or matching sysfs entries were observed. Boot lacks the
GPS UART/PPS/RTC overlays and retains the serial-console request. Runtime accounts/groups
are absent. Native Python roots match the isolated root search path; local library
path is configured but libgps is not cached. These are static observations, not
successful daemon/client imports or receiver/clock acceptance. Avahi and bootstrap
systemd-timesyncd are running; application service units are absent. Configuration
readiness remains false. No application/device execution, loader/cache change,
configuration, account, service, network mutation or reboot occurred.

Next prepare reviewed host networking/hardware/account and runtime configuration
inputs with recovery and bounded loader/runtime validation. Further execution and
combined-service activation require separately approved hash-bound stages.

### October 12: host configuration preparation and supplemental input gate

Approved offline preparation of networking, hardware, accounts and runtime
configuration. Accepted v2 discovery remains the starting observation; no new
target contact occurred. It lacks persistent Ethernet properties and installed
overlay capabilities required to prepare guarded changes. Prepared supplemental
operation `host-inputs-20261012-v1` using the existing protected runtime discovery
lifecycle, accepted native receipt and current governing input hashes.

The collector adds bounded Ethernet properties by UUID, registry/profile drift
checks, boot-overlay bytes/hashes, nobody/nogroup and serial/Bluetooth unit
enablement state. Credentials and receiver I/O remain excluded. Offline tests
cover scoped profile queries, malformed registries, missing profile coverage and
profile drift, alongside existing replay/readback/cleanup regressions.

Pinned GPSD source defaults to nobody/dialout; future runtime identities still
require accepted-build/device-access confirmation. Added nowait polling to the
foreground GPSD template. No account, loader/cache, network, boot, application
configuration or service changes were executed. Existing native release modes,
executed evidence and journals remain intact.

Next: separately approve the supplemental read-only capture and confirm the
revision 5.9 HAT's PPS BCM GPIO and RTC. Then seal networking with timed recovery,
hardware changes with console/reboot recovery, and account/loader/runtime
configuration from accepted inputs. No deployable hardware or ntp.conf settings
are inferred from missing devices. Activation remains separately gated.

### October 12: operator-supplied GPS/RTC datasheet evaluated offline

Reviewed Uputronics Raspberry Pi GPS/RTC Expansion Board datasheet, document
revision 2.2 (December 2020), supplied for the reported revision 5.9 M8 HAT.
Pages 1 and 2 specify BCM GPIO18/header pin 12 for PPS and an RV-3028-C7 RTC
at I2C address 0x52; pages 4 and 5 describe the rv3028 overlay and 115200-baud
serial operation. These vendor inputs resolve the preparation question about
PPS GPIO/RTC without claiming observed device operation or board revision.
Recorded them in the architecture and operations documents. Source PDF SHA-256:
`63ef89d93c79a939033ee5e0a7645ae56f5adf66d3f0393d5cbbf8e0755d9004`.
The supplied PDF remains in private local evidence.

No commands embedded in the datasheet were executed. Its older Raspbian paths,
UART example and hwclock/package changes are not the Trixie installation recipe.
The already sealed supplemental capture is unchanged and still awaits separate
approval. Next accept its network/boot inputs, then prepare guarded networking,
explicit GPIO18/rv3028 boot candidates and account/loader/runtime configuration.
No target contact, receiver access, boot edit, reboot or activation occurred.

### October 12: supplemental host-input capture accepted and cleaned

Executed the approved `host-inputs-20261012-v1` bundle once for j2-svntp1:
`2420d0276107b8a10c12da8ffefd3b245611fc0aa8383de5b36fca086f13603a`.
Capture, conditional terminal readback/acceptance and scoped cleanup each
completed with worker/transport status 0. Accepted runtime report SHA-256:
`954736cd1068a48c4178001042dda8efc18f4b41bc1f5b9bac524003fc03279a`.
Verified all 159 native entries and 686 package records plus target/boot/Python,
parent and service continuity. Ethernet registry/properties remained unchanged
across capture. Removed only `/var/lib/ntp-preflight-host-inputs-20261012-v1`;
prior executed evidence, native journals/backups and source workspaces remain.
Full streams, status records, report and acceptance remain in the private
[operation directory](/home/aaron/code/.local-evidence/homelab-ntp/current/host-inputs-20261012-v1).

Observed one eth0 Ethernet profile with autoconnect and automatic IPv4/IPv6
configuration/DNS; no persistent static addresses, gateway or DNS overrides.
nobody/nogroup and dialout exist; ntp/ntpd/gpsd accounts/groups remain absent.
disable-bt, pps-gpio and i2c-rtc overlay files are present, including rv3028
and gpiopin metadata. UART/PPS/RTC nodes remain absent. hciuart is absent;
queried serial-getty units are disabled/inactive. Bootstrap timesyncd and
Avahi remain enabled/running. These observations establish preparation inputs,
not hardware operation, runtime readiness or activation acceptance.

No package, network, boot, account, library cache, receiver or application
configuration was changed. Next prepare fixed dual-stack networking with exact
profile before-state, timed recovery and endpoint acceptance, then hardware
GPIO18/rv3028 bring-up and account/loader/runtime stages. Each live mutation,
reboot and service cutover still requires a separately approved sealed bundle.

### October 13: fixed dual-stack networking prepared offline

Approved preparation of the next networking stage. Added a checked-in desired
network recipe, offline sealer/controller, guarded root transaction and regression
tests using accepted host-inputs as the baseline. Prepared operation
`host-network-20261013-v1` for j2-svntp1, bound to the accepted report, original
Ethernet UUID/MAC/bootstrap endpoint, boot/kernel, native/package/service state
and current architecture/operations/history hashes.

The transaction retains the original DHCP profile, clones a unique candidate,
records its allocated UUID, sets the governed fixed dual-stack addresses/DNS
while retaining IPv6 RA, and disables original autoconnect before switching.
A root timer is armed before profile mutation and restores original settings
at 300 seconds without depending on SSH. Acceptance requires exact profile
settings, DAD/address/route/DNS/source/egress evidence and pinned-key SSH at both
new fixed addresses, with a 45-second reserve before recovery. Durable acceptance
precedes timer cancellation; conditional readback recovers a lost acceptance
response without replaying the mutation. Unrelated drift holds recovery.

Offline tests cover early failures, activation faults, interrupted clone UUID
recording, atomic-write interruption, deadline exhaustion, dual-endpoint/label
requirements, state drift, lost responses, one-shot submission and receipt
recovery. Existing native helper APIs and guarded file checks remain in use.
The three governing documents agree on networking before hardware/account and
runtime configuration. No target contact or live network change occurred.

Next approve the exact [networking review](/home/aaron/code/.local-evidence/homelab-ntp/current/host-network-20261013-v1/review.md)
and bundle hash for one apply, conditional endpoint acceptance/readback,
timed or conditional recovery and transient-unit cleanup. Root before-state,
command streams/status records and receipts remain preserved. Original DHCP
policy restoration does not promise the old lease; console recovery is required
for lost endpoints or a held transaction. No reboot, DNS/controller changes,
hardware bring-up or application cutover is included. Reboot persistence remains
a later separately approved acceptance gate.

### October 13: fixed dual-stack networking accepted

Executed approved `host-network-20261013-v1` once on j2-svntp1. The linked
review and uniquely matching pasted hash prefix identified the full sealed
bundle SHA-256
`460b694931e63748f101832f9a8a59ab934b862f63280eb1d66de3307169dcf5`.
Start, dual-endpoint verification/acceptance and transient cleanup returned
status 0. All ten acceptance checks passed: profile, retained original,
registry, addresses, IPv6 RA, DNS, routes, DNS reachability, HTTPS egress and
continuity. Both fixed addresses passed pinned-key SSH checks.

The host now uses `10.1.0.51/22` and `fd36:5aa8:6971:1::51/64`, retaining
automatic IPv6/RA and the governed DNS VIPs. Durable acceptance was committed
before stopping timed recovery; no recovery was needed. Cleanup removed only
transient-unit activity, retaining the original DHCP profile, root-owned
before-state/journal and all private execution streams and receipts under
`.local-evidence/homelab-ntp/current/host-network-20261013-v1`.

The three governing documents agree on accepted live host networking and the
next hardware/boot and account/loader/runtime preparation gates. No reboot or
application activation occurred. Reboot persistence, hardware/time service,
dual-stack NTP clients and maintenance/reporting acceptance remain pending.

### October 13: hardware/boot and account/runtime stages prepared offline

Approved preparation of separate hardware/boot and account/runtime stages.
Aaron selected account/runtime prerequisites and a rendered service candidate,
leaving final NTP source/access configuration and service cutover for later.
Added checked-in hardware/runtime recipes, an offline sealer/controller and a
protected root worker reusing the existing native/file/network guards. Added
regression coverage to the existing offline test runner.
Synthetic execution receipts now use explicit 0600 modes rather than inheriting
the operator workstation's umask; validate with CI's 022 umask as well. The
production owner-private input checks remain unchanged.

Prepared `host-hardware-20261013-v1` for j2-svntp1, bound to the accepted
networking archive, target boot/kernel, fresh host-input baseline, installed
release and current recipe/manifest/document hashes. Its reviewed scope is two
boot-file edits, one console-ready reboot, new-boot dual-stack management and
PL011/BCM18 PPS/RV3028 metadata acceptance, conditional readback, guarded
restoration and a recovery reboot when needed, plus transient cleanup. The
retained worker supports guarded console readback/recovery without SSH. No
user-space GNSS/PPS/RTC device I/O or clock-service activation is included. Metadata
acceptance does not establish pulse/fix health, RTC accuracy or thermal behavior.

Prepared `host-runtime-20261013-v1`, conditional on that exact hardware bundle's
accepted root specification and current post-reboot boot ID. It creates only a
dedicated NTP system account/group, refreshes the backed-up loader cache without
link changes, preserves GPSD nobody/dialout and every accepted native mode,
validates native/Python execution contexts and renders private service
candidates. It installs no global configuration, activates no service and does
not change bootstrap timesyncd. Unrelated or unrecorded partial mutation holds
recovery; all executed evidence remains retained.

The three governing documents agree on accepted live networking, separately
pending hardware/reboot and conditional runtime-prerequisite execution, and
later GNSS/time-service/client and maintenance gates. Preparation contacted no
target. Next obtain separate execution approval for the exact
[hardware review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
and its `sealing.json` SHA-256, followed by the conditional
[runtime review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
and its own SHA-256. Preserve the primary's antenna-power path and original
Debian 11 card; declare console readiness before reboot submission.

### October 13: hardware acceptance held; boot-file recovery incomplete

Aaron approved the refreshed hardware and conditional runtime bundle hashes,
and confirmed console/media recovery readiness with the original card retained.
The approved hardware start completed with protected backups and candidate boot
files; its one controlled reboot was submitted. IPv4 pinned-key SSH returned,
but all subsequent acceptance probes held on `candidate registry drift`.
Full dual-stack and hardware metadata acceptance were not reached. Conditional
terminal readback completed and reported `reboot_submitted`.

Guarded recovery restored both original boot files and recorded
`recovery_files_restored`. The permitted recovery-reboot attempt was blocked
by the same registry check before reboot submission. Thus the original boot
files are on disk, while the running boot has not been reverted. Recovery
verification and cleanup remain pending; no acceptance receipt was created.
The conditional account/runtime bundle was not started, and no service
activation occurred. Preserve the root stage, before-state, command journal,
all controller/transport records and both sealed bundles unchanged.

Evidence remains in the private `host-hardware-20261013-v1` operation directory,
including `verify-controller.log`, `wait-1.stdout` through `wait-5.stdout`,
`readback-result.json`, `recover-result.json`, and
`recovery-reboot-action-result.json`. The exact registry difference has not
been captured locally; do not assume it is harmless or relax the guard.
Next prepare a separately reviewed read-only capture of the retained command
journal, current network registry/profile identities, boot identity and boot
file state. Use that evidence to review a bounded recovery continuation.
Do not replay consumed controller modes or execute the conditional runtime
stage before accepted hardware and a fresh applicable review.

### October 13: read-only registry inspection prepared offline

Approved preparation of a scoped registry inspection and a subsequent recovery
continuation for separate execution approval. Added the checked-in inspection
controller and offline tests for stable capture, state/member drift, locking,
private files, single-use transport, lost responses, and guarded cleanup.

Prepared `host-registry-inspection-20261013-v1`, bound to the exact executed
hardware archive and `recover-result.json`, target/key, retained input hashes,
and current governing documents. It reads the original operation under a
shared lock, captures exact before/current registry identities and public
profile fields, boot state and the retained command journal. It creates only
a separate protected diagnostic stage. Conditional readback and terminal-bound
cleanup preserve the original stage and all local executed evidence.

No target contact occurred during preparation. Hardware recovery remains
incomplete and runtime/account setup remains unstarted. Next approve the
[inspection review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-registry-inspection-20261013-v1/review.md`)
and its `sealing.json` SHA-256. Recovery continuation cannot be sealed until
the inspection is executed and its findings accepted; do not presume the
registry difference is harmless or bypass the existing guard.

### October 13: registry diagnosis accepted; recovery continuation prepared

Executed the approved `host-registry-inspection-20261013-v1` capture once.
The complete bound diagnostic report was accepted, then conditional cleanup
removed only its new diagnostic root stage. Local evidence and the original
hardware stage remain preserved. No network/profile/boot changes or reboot
were performed by the inspection.

The expected and current registries differed only in the loopback profile's
UUID. Both Ethernet UUID/type pairs were unchanged. The observed loopback
profile identifies `lo`, uses manual 127.0.0.1/8 and ::1/128, has no gateways,
and disables autoconnect. This explains the exact-registry guard failure;
it does not substitute for full post-reboot network/hardware acceptance.
The retained original state remains `recovery_files_restored`.

Prepared `host-recovery-continuation-20261013-v1` offline under the existing
preparation approval. Its separate protected stage binds the accepted report,
cleanup, diagnosed boot and original hardware archive. It invokes the sealed
original worker with a constrained in-memory loopback comparison; it neither
edits the worker nor changes NetworkManager profiles. It requires exact
restored original boot files and retained evidence before one console-ready
recovery reboot, then both pinned management endpoints and original network,
package/native/service continuity before acceptance and transient cleanup.
Regression tests cover loopback field/type/count changes, Ethernet drift,
retained evidence drift, single reboot submission, new-boot/dual-endpoint
acceptance and lost responses.

Recovery remains incomplete; account/runtime setup remains unstarted.
Next approve the [recovery review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-recovery-continuation-20261013-v1/review.md`)
and its `sealing.json` SHA-256. Retain console/media readiness and the original
Debian 11 card. Do not replay the consumed hardware controller modes.

### October 13: recovery reboot accepted and cleanup complete

Executed the approved `host-recovery-continuation-20261013-v1` bundle after
verifying its exact hash and validity window, using Aaron's confirmed
console/media readiness. Preflight matched the diagnosed boot, retained
state/before/journal hashes and restored original boot bytes/owners/modes.
The continuation submitted its one recovery reboot and observed a new boot.

Both pinned IPv4 and IPv6 endpoints passed matching recovery acceptance:
original boot files, fixed addressing, RA, DNS, routes, HTTPS egress and
package/native/service continuity. The constrained loopback comparison passed
without changing any profile or the sealed original worker. Conditional
cleanup completed for the original operation reboot transients. Both root
stages, the byte-exact before-state, command journals, sealed bundles and all
local execution records remain preserved.

The private continuation directory contains `reboot-result.json`,
`acceptance.json`, endpoint proofs and `cleanup-result.json`; the latter
records `phase=accepted` and `transient_units_cleaned=true`. Rollback is now
complete. This accepts recovery to the pre-hardware boot configuration, not
UART/PPS/RTC bring-up or physical timing performance. No account/runtime setup
or clock-service activation occurred.

Next prepare a fresh target baseline and corrected hardware/boot stage that
incorporates the tested loopback comparison, followed by conditional runtime
prerequisites. Obtain separate execution approval for those exact bundles.
Do not reuse consumed hardware/recovery modes or claim hardware acceptance
from the recovery receipt.

### October 13: fresh baseline capture and corrected hardware preparation

Approved offline preparation of a fresh baseline and corrected hardware/boot
stage for separate execution approval. Extended the existing registry
inspector with a post-recovery baseline capture bound to the accepted recovery
archive, receipt, cleanup and current boot. The capture preserves original
root stages and journals, verifies installed native files and parent identities
twice, and records fresh host/configuration/network/device metadata. It performs
no application imports or device I/O and creates only its own protected stage.

Corrected the hardware/reboot registry check to permit only the verified lo
UUID replacement; all non-loopback identities and existing continuity checks
remain binding. The network mutation stage retains strict registry equality.
The hardware preparer now supports schema 2 with a required accepted/cleaned
fresh-baseline input for the CLI. It binds the new boot and observation hashes
separately from historical networking provenance; runtime candidates must bind
the same fresh baseline. Historical artifacts remain unchanged.

Prepared `host-baseline-20261013-v1` offline. Regression coverage includes
recovery provenance/cleanup, changed boot, package/native/configuration drift,
capture stability, constrained loopback replacement, fresh baseline sealing,
and preserved historical boot identity. No target contact occurred during
preparation. The replacement hardware mutation bundle is deliberately not
sealed without the new live observations; runtime/account setup remains
unstarted.

Next approve the [fresh baseline capture](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-baseline-20261013-v1/review.md`)
and its `sealing.json` SHA-256 for one read-only capture with conditional
readback and cleanup. After acceptance, seal the corrected hardware/boot
bundle and obtain its separate execution approval.

### October 13: fresh baseline accepted; corrected hardware review

Executed the approved `host-baseline-20261013-v1` capture once. Acceptance
bound the recovered boot, stable host observations and baseline SHA-256
`8ae795f59e0c2bd39a7ef1a13295b2e991126aa60230c7ea2f348407b2138172`.
Conditional cleanup removed its diagnostic stage after matching the accepted
terminal hash. Original hardware/recovery stages and all local evidence remain
preserved. No device I/O, host configuration change or reboot occurred.

Prepared `host-hardware-20261013-v2` from this accepted, cleaned baseline and
the original accepted networking provenance. Its corrected registry check
permits only the constrained loopback UUID replacement. UART/PPS/RTC bring-up
and account/runtime prerequisites remain unaccepted and unstarted respectively;
clock services remain unactivated.

Next approve the [corrected hardware review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-hardware-20261013-v2/review.md`)
and its `sealing.json` SHA-256 for hardware/boot setup, one controlled reboot,
dual-stack/device-metadata acceptance and conditional recovery/cleanup.
Console/media readiness is required before reboot. Account/runtime execution
requires a separately reviewed bundle bound to this baseline and accepted
hardware. This baseline approval does not authorize either mutation.

### October 13: hardware v2 held; conditional recovery completed

Executed the approved `host-hardware-20261013-v2` bundle once, SHA-256
`2e121c4a4f83b87f3f8c6ee9814462b32205f1466db92867ded6965b9dc7abe5`.
Boot changes and the controlled reboot completed. All six bounded acceptance
probes held at `PL011 driver required`. The serial alias and ttyAMA character
device checks preceding that comparison passed; the actual sysfs driver name
was not included in the terminal error. Hardware failure is not established.
The remaining device-tree, PPS and RTC checks did not complete.

The approved conditional recovery inspected retained state, restored both
original boot files, submitted one recovery reboot and reached `recovered`.
The retained dual-stack network/native continuity checks passed. This recovery
mode uses the reachable pinned endpoint; it does not produce the hardware
acceptance mode's separate IPv4/IPv6 SSH proofs. Cleanup recorded
`transient_units_cleaned=true`. No hardware acceptance receipt was issued.
The protected root stage, before-state, journals and all private execution
records remain preserved in the operation directory. Account/runtime setup
and clock-service activation remain unstarted.

Next prepare a scoped read-only UART/sysfs/driver inspection for separate
execution approval. Establish the observed mapping before changing the recipe
or checker; preserve this executed bundle unchanged. A replacement hardware
stage needs fresh evidence and its own approval. Do not replay consumed modes
or treat recovery as UART/PPS/RTC acceptance.

### October 13: read-only UART/sysfs inspection prepared

Prepared `host-uart-inspection-20261013-v1` offline using the existing registry
inspection controller. Bind the exact hardware v2 bundle, completed recovery
and cleanup state, recovered boot, pinned SSH identity, current worker/tests
and all three governing documents. Preserve the executed hardware bundle and
its root stage unchanged.

One capture reads the serial alias metadata, bounded ttyAMA/ttyS parent driver
chains, device-tree compatible/status/name properties and AMBA driver/device
metadata twice. The inherited capture also records stable retained state,
network profiles/routes and boot files; restored boot bytes must match the
protected originals. It performs no device opens, sysfs writes, module changes,
service changes or reboot. Conditional readback never repeats capture; cleanup
removes only the new protected diagnostic stage after terminal-hash acceptance.
Interrupted captures remain preserved.

Focused offline tests cover parent-driver relationships, absent devices,
path escapes, property/entry bounds, changing metadata, restored-file drift
and recovered-boot/cleanup binding. These checks establish capture behavior,
not a diagnosis of the failed candidate boot. No target contact occurred.

Next approve the [UART/sysfs review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-uart-inspection-20261013-v1/review.md`)
and its `sealing.json` SHA-256 for one read-only capture with conditional
readback and cleanup. Receiver timing, hardware acceptance, account/runtime
setup and clock-service activation remain pending.

### October 13: UART inspection accepted; ancestry correction prepared

Executed the approved `host-uart-inspection-20261013-v1` capture once.
Diagnostic acceptance bound the recovered boot and stable retained state,
original boot files and UART metadata. Conditional cleanup matched the terminal
hash and removed only the new diagnostic stage. Original hardware/recovery
stages and all private execution evidence remain preserved.

The recovered boot reports `uart-pl011` bound to AMBA device
`fe201000.serial`, with `arm,pl011-axi`, `arm,pl011` and `arm,primecell`
compatibility and device-tree status `okay`. No serial0 alias or ttyAMA/ttyS
nodes were observed. This confirms the AMBA driver exists on the recovered
boot; it does not reconstruct the failed candidate boot's tty mapping.

Approved offline correction now follows the selected tty's bounded sysfs
parent chain and requires exactly one PL011 AMBA ancestor with matching
registry identity and device-tree compatibility. It no longer assumes the
driver sits directly under the tty device. The worker records the observed
chain and any UART validation error in protected state before subsequent
checks or recovery. Tests cover intermediate serial layers, wrong/ambiguous
ancestors, registry mismatch, path/property bounds and saved failure evidence.
Executed bundles remain unchanged.

Extended fresh-baseline preparation to bind directly to a hardware stage's
completed recovery verification and cleanup, retaining support for the older
recovery-continuation provenance. Prepared `host-baseline-20261013-v2` for one
read-only capture with conditional readback and cleanup. No target contact
occurred during this preparation; no replacement hardware bundle has been
sealed against stale observations.

Next approve the [fresh baseline review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-baseline-20261013-v2/review.md`)
and its `sealing.json` SHA-256. After capture acceptance and cleanup, seal the
corrected hardware bundle for separate execution approval. Account/runtime
setup and clock-service activation remain pending hardware acceptance.

### October 13: fresh baseline v2 accepted; hardware v3 prepared

Executed the approved `host-baseline-20261013-v2` capture once. Diagnostic
acceptance bound the recovered boot, hardware v2 recovery/cleanup provenance
and stable fresh observations. Baseline SHA-256:
`a7581ff7a3fd21ed6dfbaa96315b924f20eedfe482625e623b0ad845ed0d08c3`.
Conditional cleanup matched the accepted terminal hash and removed only the
new diagnostic stage. Original protected stages and all local evidence remain
preserved. No device I/O, configuration change or reboot occurred.

Prepared `host-hardware-20261013-v3` offline against that accepted, cleaned
baseline. It validates the selected UART through its PL011 AMBA ancestor,
registry identity and device-tree compatibility, and records the observed
mapping in protected state before any hold or recovery. The constrained
loopback comparison and remaining network/native/PPS/RTC checks remain binding.
No hardware execution or account/runtime setup occurred in this step.

Next approve the [hardware v3 review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-hardware-20261013-v3/review.md`)
and its `sealing.json` SHA-256 for hardware/boot setup, one controlled reboot,
dual-stack/device-metadata acceptance and conditional readback/recovery/cleanup.
Console/media recovery readiness is required before reboot. Account/runtime
setup remains separately approved and conditional on hardware acceptance;
clock-service activation remains pending.

### October 13: hardware v3 held; recovery and checker corrections

Executed approved hardware v3 once. Boot edits and the controlled reboot
completed, but bounded acceptance probes held at `UART metadata link escaped
sysfs tree`. Conditional readback preserved the candidate boot identity and
`serial0 -> /dev/ttyAMA0`; its ancestor array was empty. PPS/RTC acceptance
did not complete. The terminal error did not identify the rejected link, so
its exact live target remains unconfirmed.

The approved recovery restored original boot files, submitted one recovery
reboot and passed the retained network/native continuity checks. Cleanup
recorded `phase=recovered` and `transient_units_cleaned=true`. As with v2,
recovery uses a reachable pinned endpoint rather than the hardware acceptance
mode's separate IPv4/IPv6 SSH proofs. Root backups, candidate bytes, state,
journals and all local records remain preserved. Account/runtime setup and
clock-service activation remain unstarted.

Offline review identified two checker defects: all subsystem links were
restricted to `/sys/bus`, excluding tty class links, and partial ancestry was
lost when collection raised an exception. Corrected the bounded traversal to
permit exactly the tty class subsystem and device-tree root where applicable,
while preserving AMBA driver/registry identity checks. Partial ancestry and
the rejected link are now saved before failure. Regression fixtures include
an intermediate serial layer, tty class link, device-tree-root ancestor and
rejected unrelated class with retained evidence. This is an offline correction,
not proof of the precise candidate-boot failure or hardware acceptance.

Prepared `host-baseline-20261013-v3` from v3's completed recovery/cleanup for
one read-only capture with conditional readback and cleanup. No additional
target contact occurred after the approved cleanup. Next approve the
[fresh baseline v3 review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-baseline-20261013-v3/review.md`)
and its `sealing.json` SHA-256. After acceptance, seal the corrected hardware
bundle for separate execution approval; do not replay consumed v3 modes.

### October 13: fresh baseline v3 accepted; hardware v4 prepared

Executed the approved `host-baseline-20261013-v3` capture once. Acceptance
bound hardware v3's recovered boot, completed recovery/cleanup and stable
fresh observations. Baseline SHA-256:
`254c131c0f305911126b395ff72f4250083d81dce98264aa7a2c598e4248c840`.
Conditional cleanup matched the accepted terminal hash and removed only the
diagnostic stage. Earlier protected stages and all local records remain
preserved; no device I/O, configuration change or reboot occurred.

Prepared `host-hardware-20261013-v4` offline against the accepted baseline.
It includes the tested tty-class/device-tree-root traversal correction and
partial ancestry/error retention, while requiring one matching PL011 AMBA
ancestor and retaining the network/native/PPS/RTC checks. No hardware or
account/runtime execution occurred in this step.

Next approve the [hardware v4 review](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-hardware-20261013-v4/review.md`)
and its `sealing.json` SHA-256 for boot setup, one controlled reboot,
dual-stack/device-metadata acceptance and conditional readback/recovery/cleanup.
Console/media readiness is required before reboot. Account/runtime setup and
clock-service activation remain pending hardware acceptance and their own
execution approvals.

### October 13: hardware v4 held at PPS path; candidate retained

Executed approved hardware v4 once. Boot changes and controlled reboot
completed. The corrected UART ancestry check passed: serial0 resolves to
ttyAMA0 through serial-base port/controller layers to the registered PL011
AMBA device with matching device-tree compatibility. Retained network/native
checks passed during the bounded probes. Acceptance then held because
`/sys/class/pps/pps0/device/of_node/compatible` does not exist. PPS/RTC metadata
acceptance and separate IPv4/IPv6 SSH acceptance proofs did not complete.

The approved conditional readback preserved the actual candidate-boot UART
chain and error evidence. Candidate boot configuration remains applied and
unaccepted. No recovery reboot, restoration or cleanup was performed; keep the
live hierarchy available for diagnosis before recovery. Protected originals,
sealed inputs and journals remain intact. Existing hardware recovery modes
remain available under v4's approval. Account/runtime setup and clock-service
activation remain unstarted.

Prepared `host-timing-inspection-20261013-v1` offline using the existing
protected registry-inspection controller. Bind the exact v4 readback state,
candidate boot and candidate boot-file hashes. One capture records bounded
PPS/RTC class ancestry, device/driver/subsystem/device-tree links, bound
pps-gpio platform devices and fixed GPIO controller metadata twice. Only
metadata properties are read: no device opens, PPS assert/clear samples, RTC
clock attributes, sysfs writes, driver binding, service changes or reboot.
Tests cover virtual PPS classes without a device link, platform mappings,
RTC ancestry, excluded sample/clock reads, path/size bounds, candidate drift
and stable capture acceptance. No new target contact occurred during preparation.

Next approve the [candidate PPS/RTC inspection](/home/aaron/code/.local-evidence/homelab-ntp/archives/retention-20261014-v1/historical-evidence.tar.gz) (archive member `current/host-timing-inspection-20261013-v1/review.md`)
and its `sealing.json` SHA-256 for one capture with conditional readback and
cleanup of only the new diagnostic stage. This does not accept hardware or
clean up the retained hardware stage. Use the observed hierarchy to determine
the next correction or execute the already-approved v4 recovery; do not replay
consumed start/reboot/verify/readback modes.

### October 13: candidate PPS/RTC inspection accepted and cleaned

Executed the approved `host-timing-inspection-20261013-v1` capture once.
Diagnostic acceptance bound the unchanged candidate boot, v4 readback state,
candidate boot-file hashes and two matching metadata passes. Conditional
cleanup matched the accepted terminal hash and removed only the diagnostic
stage. Original hardware state, backups, candidate boot and private evidence
remain preserved. No hardware recovery or clock-service activation occurred.

Observed PPS class `pps0` at `/sys/devices/virtual/pps/pps0`, without a device
link or device-tree node. Its name is `pps@12.-1`; the separately bound
pps-gpio platform device is `pps@12`. That platform's device-tree node has
`pps-gpio` compatibility, GPIO controller phandle 7, BCM GPIO18 and flags 0;
`assert-falling-edge` is absent. The referenced controller identifies as
`brcm,bcm2711-gpio`. The checker incorrectly assumed that the virtual class
provided `device/of_node/compatible`.

RTC class `rtc0` links to I2C device `1-0052`, driver `rtc-rv3028`, with
`microcrystal,rv3028` compatibility. No PPS samples, RTC clock attributes or
device data were read. These are accepted diagnostic observations, not proof
of pulse health, RTC accuracy or completed hardware/time-service acceptance.

Next prepare corrected PPS class/platform correlation and an acceptance-only
continuation bound to this candidate and accepted inspection, for separate
execution approval. Preserve original v4 sealed code/state. No repeated boot
change is needed solely to correct the metadata validator. Account/runtime
setup remains conditional on successful full hardware acceptance; v4 recovery
modes remain available under their existing approval.

### October 13: PPS correction and acceptance-only continuation prepared

Prepared `host-hardware-acceptance-20261013-v1` offline, bound to unchanged
hardware v4 and the accepted/cleaned PPS/RTC inspection. Corrected PPS checks
use the registered pps-gpio platform and GPIO controller metadata, correlate
the virtual class source name, and verify its character-device number.
Regression fixtures cover the observed virtual-class hierarchy, ambiguous or
wrong mappings, candidate/source drift, shared-lock exclusion, evidence-only
staging/cleanup, prohibited mutation modes and dual-endpoint acceptance.

The new stage may only stage its own protected evidence, verify the existing
candidate, record a separate acceptance, read back and close its evidence.
It cannot repeat boot edits, reboot, restore files, activate services or open
devices. The original source stage is checked under its existing shared lock
and remains unchanged. Failure preserves diagnostics and candidate state.
The original v4 controller and dependencies were preserved privately and its
remaining recovery payloads verified offline against the original archive.

Next approve the [acceptance-only continuation](/home/aaron/code/.local-evidence/homelab-ntp/current/host-hardware-acceptance-20261013-v1/review.md)
using its exact `sealing.json` hash, for j2-svntp1. No target contact or live
acceptance occurred during preparation. Hardware v4 remains applied and
unaccepted; its authorized recovery remains available. Account/runtime must
be resealed against successful continuation acceptance before execution.

### October 13: hardware acceptance-only continuation accepted and closed

Executed the approved `host-hardware-acceptance-20261013-v1` evidence-only
start once, followed by one verification sequence. Both fixed IPv4/IPv6 SSH
endpoints produced matching candidate-boot and hardware proofs. Acceptance
passed all eight checks: network, native files, boot files, changed boot,
UART, PPS, RTC and unchanged bootstrap clock-service state. The corrected
PPS class/platform correlation passed against the retained candidate.

The separate hardware receipt records successful metadata acceptance.
Conditional cleanup marked its evidence closed while preserving both stages,
original v4 specification/state/backups/journal, and all private execution
records. Terminal replies were complete; separate readback was unnecessary.
No boot writes, reboot, recovery, account/cache mutation, service activation,
PPS samples, RTC clock reads or device opens occurred.

Next prepare and seal account/runtime prerequisites against this accepted
continuation for separate execution approval. The older runtime bundle is
bound to hardware v1 and must not be executed. Dedicated account creation,
loader validation and rendered service candidate remain pending; physical
GNSS/PPS/RTC health and clock-service activation remain later gates.

### October 13: account/runtime v2 prepared against accepted hardware

Prepared `host-runtime-20261013-v2` offline using the checked-in runtime recipe,
current helpers/templates/manifests and all three governing documents. Bound
the exact accepted hardware continuation specification and archive, accepted
baseline v3 and retained network acceptance. Offline checks revalidate the
hardware receipt, both endpoint proofs and closed continuation evidence.
Live execution must still pass the guarded hardware/current-boot, native,
package, service, loader and account preflight before mutation.

Separated historical-input validation from execution freshness checks: an
accepted baseline predating the PPS inspector update remains valid provenance
when its archive, manifest, target and accepted terminal records match.
Current-controller matching remains mandatory for execution. The new runtime
archive includes the hardware acceptance and cleanup records; the worker
also rejects live gate state that differs from the sealed receipt. Regression
tests cover old-launcher provenance, execution rejection of that launcher,
receipt/cleanup drift and live accepted-boot/hardware mismatches.

Scope remains dedicated `ntp:ntp` account creation, protected loader-cache
backup and refresh without library-symlink changes, root and NTP-user native
Python validation, and rendering/validation of a private service candidate.
No global service/config installation, clock-service activation, boot changes,
reboot or receiver/PPS/RTC I/O is authorized by preparation. Conditional
readback, guarded account/cache recovery and operation cleanup are defined
in the new review; prior artifacts remain preserved.

Next approve the [account/runtime v2 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
using its exact `sealing.json` hash. No target contact or runtime mutation
occurred during preparation. Hardware metadata remains accepted; final
NTP configuration, physical timing and service activation remain later gates.

### October 13: account/runtime v2 accepted and cleaned

Executed the approved `host-runtime-20261013-v2` start once. Preflight accepted
the bound hardware continuation and current boot, retained network/native
state, loader inputs and absent NTP names. Created the dedicated `ntp:ntp`
system identity (UID 999, GID 985), with `/nonexistent` home, nologin shell and
no home creation. Backed up the loader cache and refreshed it with `ldconfig
-X`, preserving native files/modes and library symlinks.

Runtime validation passed libgps cache resolution, GPSD/NTPsec version probes,
isolated root GPS/NTP imports, isolated NTP-user imports, UART dialout access
and the private rendered timeservice candidate with target systemd validation.
Both fixed management endpoints produced matching acceptance proofs. All eight
checks passed: network, native, hardware gate, account, loader, Python,
candidate and unchanged bootstrap clock-service state. The separate runtime
receipt records acceptance; conditional operation cleanup completed.

Complete terminal replies made separate readback and recovery unnecessary.
Account and cache changes remain accepted; protected before-state, candidate,
receipts and prior artifacts are preserved. No global service/config copy,
clock-service activation, reboot, GNSS/PPS/RTC sampling or device I/O occurred.

Next prepare final NTP configuration and the GPSD/NTPsec service cutover with
acceptance and recovery for separate execution approval. Physical timing,
NTP client responses and service activation remain pending.

### October 13: acquisition-first profile selected and prepared offline

The user selected all three NTS candidates (Cloudflare, System76 Ohio and
System76 Oregon), Default LAN IPv4/ULA time service and localhost-only
administrative queries. The user also selected separate GPSD acquisition
before rendering final NTP configuration. These are configuration decisions;
no NTS association or client service is activated by preparation.

Prepared the [GPSD acquisition review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
against accepted account/runtime v2, its cleanup receipt and candidate boot.
The adjacent sealing.json binds the exact archive hash and execution window.
The checked-in recipe/controller defines one receiver-read-only GPSD run,
900-second JSON/SHM capture, protected staging, independent timeout and UART
restoration, bounded conditional readback, recovery and transient-unit cleanup.
Original executed stages, all evidence and SHM segments remain preserved.

Next obtain separate execution approval for this acquisition. Then review
actual receiver validity and SHM assignments/ownership before preparing the
final ntp.conf and service-cutover review. No target contact, service start,
receiver I/O or clock change occurred during this preparation.

### October 13: GPSD acquisition captured, restored and cleaned

Executed the approved `gpsd-acquisition-20261013-v1` start once. Readback 18
returned matching terminal evidence through both fixed management endpoints;
prior readbacks reported pending without replaying acquisition. The bounded
window completed in approximately 901 seconds, and both monitoring clients
exited successfully. GPSD stopped; the independent stop handler restored the
saved UART settings. Post-capture runtime, native, hardware, network and
bootstrap continuity passed. Conditional transient-unit cleanup completed;
recovery was unnecessary. Original stages, raw evidence and all SHM segments
remain preserved. NTPsec was not started and bootstrap synchronization remains
unchanged.

The private capture contains 902 TPV reports, all mode 3/status 2, decoded as
NMEA0183 at 115200; 899 NTP0 samples reported leap 0 and precision -1. No NTP1
samples were collected. GPSD reported kernel PPS unavailable for `/dev/serial0`.
The accepted receipt therefore records capture acceptance while keeping
receiver timing and SHM mapping acceptance false. Receiver firmware identity
was not established. Raw receiver coordinates and logs remain outside Git.

Offline inspection of the pinned GPSD source confirms that an explicit PPS
device is supported; the serial-device lookup used by this capture did not
associate the GPIO PPS device. This does not establish whether physical PPS
pulses were absent. Next prepare a corrected acquisition using explicit
`/dev/pps0`, source-reviewed serial/PPS pairing and explicit PPS reporting,
then obtain its separate execution approval. Final NTP configuration and
service cutover remain gated on accepted timing and SHM observations.

### October 13: corrected explicit-PPS acquisition v2 prepared offline

Prepared the [v2 acquisition review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
with `/dev/serial0` and explicit `/dev/pps0`, retaining receiver-read-only mode,
115200, loopback access and the 900-second limit. Added `gpspipe -P` so PPS/TOFF
reports expose device paths, timestamps and SHM unit names. Pinned-source
review confirms serial time propagation to PPS-only devices; one serial input
makes that relationship unambiguous. Unit numbers remain observation-driven.

The new bundle binds accepted runtime and v1 capture/cleanup provenance,
original terminal/restoration evidence and retained SHM inventory. Guards reject
changed segment identities/ownership or attachments and preserve original
executed inputs. Offline tests cover exact device/watch arguments, provenance
drift, timestamp correlation, ambiguous/missing reports, duplicate samples,
independent timeout and UART recovery. GPSD credentials are captured after the
observation window rather than immediately after startup.

Next approve v2 using its adjacent sealing.json hash. No target contact,
receiver I/O, service activation or repeat acquisition occurred during this
preparation. Final configuration/cutover remains gated on accepted PPS and SHM
observations, with timing accuracy and firmware identity assessed separately.

### October 13: explicit-PPS v2 captured, restored and cleaned

Executed the approved `gpsd-acquisition-20261013-v2` start once. The prior
capture/cleanup, retained SHM inventory and runtime gates passed. Readback 19
returned matching terminal evidence on both fixed management endpoints after
approximately 900 seconds. Both monitoring clients exited successfully; GPSD
stopped, saved UART settings were restored, and runtime/native/hardware/network
and bootstrap continuity passed. Conditional cleanup retired transient unit
state while preserving all original evidence and SHM segments. No recovery,
NTPsec activation or bootstrap clock-service change was needed.

PPS/TOFF JSON and independent SHM sampling established `/dev/serial0` on NTP0
and `/dev/pps0` on NTP2, with 897 exact leap-0 timestamp matches per source.
There were 899 serial SHM samples, 898 PPS SHM samples, 901 mode-3 TPV reports
and one mode-2 report. GPSD confirmed kernel PPS use for `/dev/pps0`; its final
UID/GID were 65534/20 (nobody/dialout). The retained root-owned NTP0/NTP2 modes
were 0600/0666. A local hash-bound `pairing-review.json` independently reproduces
the correlation and keeps timing-accuracy acceptance false. Raw coordinates
and logs remain private.

The user correctly challenged starting a full observation before checking
initial functionality. The executed runner checked process/socket readiness
but exposed only pending status until completion; that did not establish PPS
functionality. The plan and operations recipe now require a short, visible
functional gate before any further long observation. The executed runner and
bundle remain unchanged; this requirement must be implemented in a future
reviewed acquisition rather than claimed as part of v2.

Next resolve the remaining receiver firmware and final runtime inputs, then
prepare final NTP configuration and service cutover for separate execution
approval. Rerender the earlier serial-only service candidate with the observed
explicit-PPS profile and unit mapping. Source pairing is established; clock
discipline, timing accuracy and dual-stack client acceptance remain pending.

### October 13: functional gate implemented; remaining input inspection prepared

Implemented the short functional gate in the checked-in acquisition recipe
and runner. Five distinct leap-0 serial/PPS matches on different SHM units
must arrive within 30 seconds with live children before the longer window
continues. Start and pending readback responses expose the durable result.
Failure stops children and retains independent UART restoration; partial held
captures can be read back and cleaned after dual-stack restoration/continuity
acceptance without accepting samples or replaying acquisition. Prior executed
archives remain unchanged. This implementation is tested offline, not on target.

Reviewed accepted v2 evidence offline: NMEA0183/115200 and NTP0/NTP2 pairing
are established, but no receiver firmware response is present. The pinned
NTPsec source resolves leapfile refresh options and reload checks without an
automatic restart; current leap contents/destination/permissions and final
service/Avahi inputs still require inspection.

Prepared `receiver-runtime-inputs-20261013-v1` using the existing protected
acquisition controller and a checked-in bounded inspector/recipe. Its private
review and sealing.json bind the accepted runtime and v2 capture/cleanup,
current inputs and target identity. Scope: one MON-VER query at 115200 with a
10-second/65536-byte bound, read-only runtime file/service metadata, independent
UART restoration, dual-stack acceptance, conditional recovery and cleanup.
The query writes a version request but no receiver settings. GPSD/NTPsec stay
stopped; no long acquisition, leap download or clock-service change is prepared.

Next approve that sealed inspection, review the receiver response and runtime
inputs, then prepare final configuration/cutover for separate execution
approval. No target contact or mutation occurred during this preparation.

### October 13: receiver identity and runtime inputs accepted

Executed the approved `receiver-runtime-inputs-20261013-v1` once. One MON-VER
query and bounded runtime metadata capture completed; the worker recorded
about 0.3 seconds. Both fixed management endpoints returned matching terminal
evidence, restored UART settings and unchanged runtime/network/bootstrap/SHM
continuity. Conditional cleanup completed, preserving all evidence and SHM
segments. No recovery, receiver-setting change, daemon activation or repeat
query was needed.

The checksum-valid response reports ROM CORE 3.01 (107888), hardware 00080000,
FWVER SPG 3.01 and PROTVER 18.00. Its constellation strings describe capabilities,
not enabled settings or a confirmed module variant. A private `inputs-review.json`
binds acceptance, cleanup and the independently decoded response.

The installed ntpleapfetch is root-owned 0755. The root-owned 0644 distribution
leap list has a valid internal checksum and expires June 28, 2027 UTC; no leap
asset was downloaded or deployed. Final NTP/supervisor configuration and service
unit are absent, as are the inspected drift/statistics directories. The NTP
account is UID 999/GID 985. Avahi and bootstrap timesyncd are active, while UDP
123 has no listener. GPSD/NTPsec remain stopped.

Next prepare and seal final explicit-PPS configuration/service cutover using
these observed inputs: select and pin the leap asset, render paths/permissions,
SHM associations, selected NTS upstreams, LAN restrictions and Avahi scope;
include backups, early functionality, timing/client acceptance and recovery.
Execution requires separate approval. No new long acquisition is needed solely
to reproduce the already accepted source pairing.

### October 13: final service cutover prepared offline

The user selected serial NMEA as a selectable source, without assumed
calibration, alongside preferred GPIO PPS and all three NTS upstreams. This
workstation is the approved client-test location. The checked-in candidate
binds observed NTP0/NTP2 ordering, receiver-read-only GPSD, Default LAN access,
localhost-only administrative queries, eth0-only Avahi and the pinned leap asset.

The reproducible supervisor now applies the shared short source-pairing gate
before every ntpd start. The sealed cutover procedure includes byte-exact backups,
120-second apply limit, early ntpd functionality, independent 1800-second
recovery, consecutive convergence checks, dual-endpoint proof and workstation
NTP/mDNS acceptance. Durable acceptance precedes recovery cancellation;
only acceptance enables persistent timeservice and leap maintenance. Recovery
restores files/UART/bootstrap service while preserving all executed evidence;
it cannot reverse clock corrections or survive a reboot.

The current review is `service-cutover-20261013-v1/review.md` under the private
current-evidence directory; its adjacent `sealing.json` binds the archive SHA-256.
No target contact, clock-service activation, receiver change or upstream query
occurred during preparation. Next obtain separate approval of this sealed
cutover, then execute its one start and early functionality gate before the
bounded convergence/client checks. Timing/client acceptance remains pending.

Offline input-binding, startup, client parser, acceptance and recovery tests
passed against the candidate, including an offline seal using the accepted
receiver archive. Exact ntpleapfetch unit/executable validation remains a target
pre-activation requirement because that pinned executable is absent from the
workstation. These checks do not constitute live acceptance.

### October 13: cutover v1 recovered without acceptance

Executed the approved `service-cutover-20261013-v1` once. Protected backups,
installation and target unit validation completed. The early functional gate
matched six serial NTP0 samples and five GPIO PPS NTP2 samples, then ntpd
answered its first localhost query. The independent recovery timer was armed.

The first convergence probe observed selected/reachable PPS, reachable serial,
leap 0 and stratum 1. Daemon credentials, unchanged supervisor and the configured
PPS offset/jitter thresholds passed. The journal-health check was false;
all three NTS associations were still unauthenticated and unreachable at that
probe. This does not establish a persistent NTS failure or its cause. The sealed
journal check covers the entire trial, so further waiting could not clear it.
No long observation, acceptance attempt or workstation NTP/mDNS check followed.

Invoked the approved explicit recovery. The runner restored backed-up files
and UART settings, preserved generated statistics, restarted original Avahi
and bootstrap timesyncd, and passed original runtime/network/hardware continuity.
Both fixed management endpoints returned identical recovered state; the
terminal receipt was recorded and conditional cleanup completed. GPSD/NTPsec
are stopped and the cutover was not accepted. No reboot, receiver-setting
change, leap maintenance fetch or repeat cutover occurred. Recovery does not
undo any clock corrections already made during the trial.

The private `outcome.json` binds the start, probe, recovery, both readbacks,
terminal receipt and cleanup evidence. The executed archive and root-owned
stage, including command/journal output and backups, remain preserved. Current
readback omitted the underlying journal entries, so the failure's cause remains
unverified. Next prepare a scoped read-only retrieval of that retained journal
and command evidence for separate execution approval before correcting or
retrying cutover. Do not relax acceptance or change upstreams without evidence.

### October 13: retained cutover journal inspection prepared offline

Prepared `run-cutover-inspection.py` and offline regression tests for one scoped
read-only retrieval on `j2-svntp1`. The
[private review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
and adjacent `sealing.json` bind the executed cutover archive, recovered/cleaned
state, matching recovery receipts, current inputs, target boot and a unique
operation ID. No target contact occurred during preparation.

The stage reads the original protected source under its existing shared lock,
retrieves before/state/command records and the saved journal-health result,
and runs one retrospective journal query bounded to the trial boot/time window.
It also records `/etc/ntp.conf` metadata and fixed service states. Source files
are limited to 2 MiB each, journal output to 399 complete records/2 MiB, and
retrieved evidence to 8 MiB before encoding. Overflow or incomplete evidence
holds diagnostic acceptance. The worker is bounded to 90 seconds; individual
queries to 20 seconds. Conditional matching dual-endpoint readbacks precede
closure, which preserves all diagnostic and original evidence.

Recovery removed `/etc/ntp.conf` because the pre-trial file was absent. GPSD/NTPsec
remain stopped in the recovered record, with bootstrap synchronization restored.
The journal failure's cause remains unknown. Next obtain separate execution
approval for this inspection; do not retry the cutover or change acceptance
criteria before reviewing its evidence.

### October 13: retained journal trigger retrieved; diagnostic held and cleaned

Executed the approved `cutover-inspection-20261013-v1` capture once. The original
protected specification, recovered/cleaned state and input hashes passed their
initial checks. The saved before/state/command files and journal-health output
were retrieved. The original error-priority query had returned exactly one
entry: `SYNC: Found 5 servers, suggest minsane at least 3`. That nonempty output
made the cutover journal-health criterion false. It does not explain the initial
pending NTS associations or prove persistent NTS failure.

The supplemental retrospective query failed with status 1 because `journalctl`
rejected the hyphenated boot descriptor. This is a collector defect. No repeat
capture was attempted. Current service/configuration metadata and final source
comparison were not reached, so full diagnostic acceptance remains held and
source-preservation verification is incomplete. The saved pre-trial record
confirms `/etc/ntp.conf` was absent; current absence was not independently checked.

Both pinned-key management endpoints returned identical partial reports with
verified evidence digests. The held terminal receipt authorized diagnostic
cleanup, which completed and retained all files. No services, configurations,
receiver settings or clocks were changed. Original cutover and diagnostic
artifacts remain preserved; private `outcome.json` binds the execution results,
readbacks, held receipt and cleanup result.

Next correct/test journal boot-ID handling and prepare a new bounded diagnostic
for separate execution approval. Evaluate the `minsane` recommendation against
the intended source/fallback policy before another cutover; do not suppress the
journal entry or change upstream choices without review. Time-service acceptance
remains pending.

### October 13: corrected diagnostic v2 prepared; minsane policy reviewed

Corrected the journal boot filter to compact hexadecimal while retaining the
canonical UUID for target validation. Added malformed-ID rejection and regression
coverage that exercises the local `journalctl` parser with `--help`, without
opening a journal. Existing bounded capture, drift, held-result and cleanup tests
remain required. The
[v2 review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
and adjacent `sealing.json` bind a new operation/stage to the recovered cutover
state and current inputs. No target contact occurred during preparation; v1's
executed archive, partial report and cleanup evidence remain preserved.

Reviewed the retained pinned NTPsec 1.2.5 source and corroborating upstream docs.
The startup recommendation counts selectable configured associations; selection
separately enforces the survivor threshold. Recommend retaining `minsane=1` for
local-reference availability instead of requiring a network survivor when only
two local GPS associations remain. Both local associations share one receiver;
this choice prioritizes availability over a multi-source quorum. OPERATIONS
records the evidence and the requirements for any future narrow journal exception.
No cutover configuration, acceptance code or target setting changed.

Next obtain separate execution approval for v2's read-only capture, conditional
readbacks and diagnostic closure. Complete the diagnostic before a new cutover
review; the source-policy recommendation is not an executed configuration change.

### October 13: diagnostic v2 accepted and cleaned; NTS transport failures identified

Executed the approved `cutover-inspection-20261013-v2` capture once. Corrected
boot filtering returned 191 records for the bounded trial window. Both pinned-key
management endpoints returned identical complete reports, all evidence digests
verified, and the original source-file comparisons passed. Diagnostic acceptance
and closure completed; all staged and prior evidence remains preserved. Private
`outcome.json` binds the capture, both readbacks, receipt and cleanup result.

The saved journal-health trigger remains the `minsane` startup recommendation.
The wider journal additionally shows each of the three configured NTS-KE
connections attempted over IPv6 on TCP 4460 and refused before TLS negotiation.
No IPv4 attempts are shown in this window. The evidence establishes the initial
transport failures, not the location of the rejection, its persistence, a
certificate problem or provider outage. No new upstream probes were performed.

NTPsec logged successful mDNS registration with Avahi compatibility warnings;
Avahi later logged legacy-unicast response-size warnings. Workstation discovery
and client acceptance remain unproven. Current metadata confirms `/etc/ntp.conf`
is absent, the trial service and leap timer are absent/inactive, and bootstrap
synchronization and Avahi are active/enabled. This matches the recorded recovery;
no target services or configurations changed during inspection.

Next prepare a scoped IPv4/IPv6 NTS transport inspection, accounting for the
intended service context, for separate execution approval. Resolve the connection
refusals before another cutover; retain authentication and upstream choices.
The `minsane` recommendation still requires explicit treatment in the next
cutover review. Diagnostic acceptance is not time-service acceptance.

The operator subsequently reported missing IPv6 address entries in the UniFi
Default LAN-to-External NTP rule. This is a plausible, unverified explanation
for the observed transport failures. Next inspection should establish the actual
rule matches and IPv6 egress source, and distinguish TCP 4460 key exchange from
UDP 123 time traffic. No UniFi inspection or firewall modification was performed
or authorized by this diagnostic execution.

### October 13: scoped UniFi/NTS transport inspection prepared offline

The operator confirms there are no IPv6 permits for UDP 123 or TCP 4460 from
Default LAN to External. This is operator-reported confirmation, not an agent
inspection or a proved rule hit. The retained September 21 controller snapshot
also shows separate IPv4 UDP 123 and TCP 4460 exceptions and a later dual-stack
reject referencing both ports. Those historical facts are not current acceptance.

Prepared `run-nts-transport-inspection.py`, its closed recipe and network helper,
with offline tests for controller identity/TLS failure, credential redaction,
pagination/ordering completeness, bounded public-address probes, NTP-account
privilege drop, refused connections and protected evidence preservation. Reused
the tested diagnostic staging/readback/closure controls. The
[private review](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2)
and adjacent `sealing.json` bind current inputs and the recovered cutover state.
No target, controller or Doppler access occurred during preparation.

Scope: one verified local-controller GET collection, then one protected node
capture with at most 12 TCP 4460 attempts across the three names, both families
and root/NTP accounts. Controller bounds are 40 requests, 400 rows per endpoint,
16 referenced lists, 16 MiB total and 300 seconds. Node commands retain the
90-second worker/20-second command bounds and two-second connect timeouts.
Dual-endpoint readback and diagnostic closure preserve all previous evidence.
No firewall changes, daemon start, TLS/NTS negotiation, UDP probes, receiver or
clock writes are authorized by preparation. Account probes do not recreate the
service sandbox, and an API snapshot cannot establish packet/rule-hit attribution.

Next obtain separate execution approval for this two-target diagnostic. Review
its current source-address and policy evidence before preparing any network-owner
firewall change or another cutover. The diagnostic is not time-service acceptance.

### October 13: UniFi/NTS transport inspection accepted and closed

Executed the approved `nts-transport-inspection-20261013-v1` bundle once against
both named targets. Verified controller collection completed before node start;
13 bounded requests collected current policy, ordering and referenced lists.
Both pinned management readbacks matched; diagnostic cleanup completed with all
original and new evidence preserved. Private `inspection-acceptance.json` and
`outcome.json` beside the review bind the receipts, result hashes and conclusions.

Current Default LAN-to-External ordering has IPv4-only UDP 123 and TCP 4460
exceptions referencing an IPv4 NTP-server list, followed by an enabled dual-stack
reject referencing both ports. There is no applicable IPv6 NTP/NTS exception.
All three upstreams accepted IPv4 TCP 4460 connections under both root and the
NTP account; all six IPv6 attempts returned connection refused. The actual IPv6
socket source was a global address, not the fixed management ULA. Exact addresses,
policy identifiers and per-probe timings remain in private evidence.

These observations support the missing-permit explanation, but do not prove
which component generated each refusal: no packet trace or rule-hit counters
were collected. UDP, TLS/NTS negotiation and the service sandbox were not tested.
The recovered state remains intact: `/etc/ntp.conf` absent, trial service inactive,
and bootstrap timesyncd active. No firewall or service configuration changed;
time service remains unaccepted.

Next prepare a network-owner IPv6 permit correction with source-identity/stability
checks, ordering, return traffic, backups, recovery and bounded transport
acceptance for separate approval. Resolve transport before another cutover;
retain the pending explicit `minsane` policy and narrowly tested journal handling,
NTS authentication, dual-stack client and mDNS acceptance requirements.

### October 13: automated IPv6 permit candidate prepared offline

The operator approved preparation and requested maintainable matching for the
host's changing global IPv6 address. The candidate uses two IPv6-only source-MAC
permits for the observed Ethernet interface, preserving RA/SLAAC and avoiding a
global-address list or recurring credentialed updater. API support is based on
the operator-supplied Ubiquiti Network v10.6.106 OpenAPI specification; the
retained controller reports 11.0.83, so schema and packet behavior remain live gates.
The operator also considered UniFi's IPv6 interface-ID selector and explicitly
chose MAC matching with no host addressing change.

The operator chose automated API execution and confirmed `AUDIT_LOCAL` has full
read/write permissions. The network-owned `UNIFI_ACCESS.md` now records that
capability separately from action authorization; existing diagnostics remain
GET-only. No credential retrieval or controller/node contact occurred in this
preparation.

`homelab-network/Ubiquiti/ntp-ipv6/` owns offline sealing, exact policy creation,
ordering, readback, recovery and tests. It reuses fresh NTP diagnostic bundles
before/after the change and conditionally after recovery. Original rules/lists
stay unchanged; restore only exact operation-owned additions. There is no
independent gateway rollback timer. Interrupted work requires retained intent
inspection and the approved recovery continuation, without resubmitting a create.

Next obtain separate hash-bound execution approval for the private parent review
under `homelab-network/ntp-ipv6-permit-20261013-v1`. It accepts only policy scope
and root/NTP-account dual-stack TCP reachability. UDP exchange, authenticated
NTS, explicit minsane/journal policy and client/mDNS acceptance remain pending
for the service cutover. Prefix rollover itself is not tested by this stage.

### October 13: IPv6 permit v1 held before mutation; v2 prepared

Executed the approved parent bundle once. Its before-diagnostic completed,
matched both management readbacks and recorded cleanup. Fresh controller data
showed the existing IPv6 DNS allow rule now matched MAC addresses instead of
its previously referenced IPv6 address list. That list was no longer referenced
by the collection; this does not establish deletion. All other compared baseline
sections and policy fields matched. This existing DNS change was observed, not
performed or reverted by the NTP operation.

Exact preflight comparison held before the mutation client authenticated or any
firewall write was submitted. No NTP permits were created; no recovery was needed.
The fresh TCP results still showed all six IPv4 connections succeeding and all
six IPv6 connections refused. Original service state and all evidence remain
preserved. The v1 apply registration cannot be replayed.

Prepared v2 offline from v1's accepted and closed before-diagnostic. It retains
the same MAC-bound two-permit scope, current DNS policy, conditional recovery and
TCP acceptance. Fresh child operation IDs and a new archive hash require separate
execution approval. No host address change, UDP/NTS authentication or service
cutover occurred. The next review is
`homelab-network/ntp-ipv6-permit-20261013-v2` under private evidence storage.

### October 13: IPv6 permit v2 policy and TCP acceptance completed

Executed the separately approved v2 parent once. Fresh preflight matched the
reviewed controller baseline, including the operator-confirmed DNS MAC-source
change. Both new IPv6-only NTP permits were created disabled, verified, ordered
before the existing reject, then enabled. Original policies, referenced lists,
return traffic and relative order were preserved. The permits match the observed
Ethernet MAC; no host address, prefix or interface configuration changed.

Before the change, six IPv4 TCP probes succeeded and six IPv6 probes were refused.
Afterward, all twelve connected successfully: all three configured upstreams,
both families, under root and the NTP account. Both diagnostics matched their
dual-endpoint readbacks and completed cleanup; their source state remained
unchanged. V2 recorded `policy_and_tcp_accepted`. The two permits remain enabled;
recovery was unnecessary and was not exercised. All original and new evidence,
including v1's held execution, remains private and preserved.

This accepts firewall policy and bounded TCP connectivity only. It does not prove
UDP delivery, TLS/NTS authentication, service-sandbox behavior, prefix rollover,
clock discipline or client/mDNS acceptance. No clock service was activated.
Private `apply/accepted.json` and `outcome.json` under
`homelab-network/ntp-ipv6-permit-20261013-v2` bind the operation and results.

Next prepare a corrected service-cutover review using the accepted network
receipt and current node inputs. Explicit minsane policy and narrowly tested
journal handling remain required, along with early functionality, authenticated
upstreams, dual-stack workstation NTP/mDNS acceptance and recovery. Separate
execution approval is required; neither accepted firewall transaction nor the
previous cutover may be replayed.
