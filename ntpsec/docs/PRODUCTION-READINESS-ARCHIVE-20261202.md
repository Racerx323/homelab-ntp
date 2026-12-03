# j2-svntp1 production readiness

> **Historical snapshot — not an execution plan or current work queue.**
> Preserved December 2, 2026 during readiness cleanup. Statuses and instructions
> below may be superseded or contradictory. Use [current readiness](PRODUCTION-READINESS.md).
> Original document SHA-256: `294aab5406c29fd0364055575bc434982a9e18525cedf8ddcb81a92b6cbe7f15`.

Current status reconciled **November 30, 2026** from the completed OBS-09
observation, finish checks, verified cleanup and subsequent Phase 3A/3B decisions.
This is retained deployment status, not a fresh target inspection. The [architecture plan](ntp-architecture-deployment-plan-v1.0.md)
defines requirements, [OPERATIONS](OPERATIONS.md) defines reusable procedure,
and [HISTORY](../HISTORY.md) records dated milestones. This document owns the
current action and gate status. Historical handoffs at the end are not a work queue.

## Decision and next action

**J2 Phase 3 accepted by Aaron on November 26, 2026**, including OBS-09 with
[D6/D7 and all retained limitations](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md).
The errors/network criterion is accepted by explicit exceptions, not an
unconditional technical pass. Original failed attempts remain historical evidence.

**Current deployment work: Phase 4 commissioning.** Aaron accepted current J2 tuning and
deferred optional experiments to [future optimizations](FUTURE-OPTIMIZATIONS.md).
J1-SVMF qualification and `ntpviz.local.theama.co` are approved design choices.
The [V4 bounded trial completed and was cleaned up](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v4/outcome.md)
on November 27. The permanent V3 operation subsequently failed and was withdrawn.

**Phase 3B dashboard accepted by Aaron on November 30, 2026**, against the
[closeout assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/closeout-assessment.md)
with its late-boundary and existing limitations. The
[acceptance record](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/acceptance.md)
binds the reviewed assessment. AB-W-005 and AB-W-013 are resolved.

**Next action:** close the first-start commissioning and owner-handoff gaps from
[the whole-procedure reassessment](PHASE4-PROPOSAL.md#whole-commissioning-reassessment--december-2)
before another successor (P4-W-031). The accepted peer already has the required
drift/leap/statistics configuration. Its commissioning first established PPS-led
operation and learned drift, then transitioned to ordinary all-source startup.
The replacement generator copied the final startup profile without binding that
first-start transition. Foundation V9 passed after corrections, but the complete
fresh-host procedure remains unproved. Preserve the accepted baseline; do not
reinstall it or present successful components as complete fleet commissioning.

P4-W-030's bounded drift/protocol-statistics capture supplies a missing input to
that decision; it is not the entire remedy. Reuse existing owner implementations,
make cold-start versus learned-drift handling explicit, and reconcile recovery
proof plus remaining monitoring/maintenance handoffs before sealing. Preserve
all-source production startup, precision limits and host-specific learned drift.
No target action, new startup policy, longer trial or retry is authorized.

The December 2 continuation is consumed. Controller failure restoration stopped
NTPsec/GPSD and synchronized bootstrap at 12:48:22 CST; Webmin/Munin stayed healthy.
Native timer readback was within 0.596509 seconds after reload, but health-timeout
restoration disarmed it before expiry. The current recovery proof depends on
successful convergence; independent expiry remains unproved (P4-W-029). Assess
that dependency before sealing, without weakening production acceptance.
Verified exports preceded owned upload/client staging retirement. Protected
release/recovery dependencies remain. No intended activation, client acceptance,
stability or reboot occurred. No operation is running. Kuma14/3 remain paused;
peer/antenna/network policy unchanged. This reassessment made no target contact.

The [V2 network operation completed](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-ipv6-permit-20261202-v2/outcome.md)
December 2 at 12:00:23 CST and is consumed. Both replacement-MAC IPv6 permits
remain installed. Both settled root/ntp dual-stack TCP rounds passed with exact
controller/identity continuity. This resolves bounded TCP reachability, not
authenticated NTS, UDP exchanges or clockmaker recovery/activation. NTPsec remained
inactive/disabled. V1's failed immediate observation remains preserved.

[Recovery deadline qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-recovery-deadline-20261202-v1/outcome.md)
passed locally. December 2 target systemd 257 admission and post-reload readback
now establish the fixed deadline on the target. Controller-triggered bootstrap-first
restoration also passed. The independent timer's actual expiry/restoration remains
a distinct required check; do not promote the controller recovery result to it.

The [authorized read-only verification/export](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-v3-network-export-20261202-v1/outcome.md)
completed December 2. Existing permits cover only the serving peer MAC; six IPv4
TCP/4460 connects passed and six IPv6 connects were refused across root/ntp.
The complete V3 export matched both inventories. Raw monotonic journal evidence
places recovery about 1803 seconds late, aligned with 2700 seconds after reload.
The fleet template's minsane 1 remains unchanged. No deployment target mutation,
staging retirement or new seal occurred. Last target readback at December 2
10:54 CST retained synchronized bootstrap, healthy Webmin/Munin and inactive,
disabled NTPsec with unchanged installed V3 hashes; local corrections are not installed.
[V3 is consumed, partial](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261201-v3/outcome.md).
The one-helper update, 164 unchanged payloads, native apply preflight and
configuration application passed. Proof activation exhausted its health allowance;
restoration stopped/disabled timeservice but failed at `reset-failed` before
restarting bootstrap. The recovery timer is no longer armed; its service failed.
The timer chronology is reconciled; target recovery acceptance remains open.
Aaron separately approved starting bootstrap time. It synchronized December 2
at 09:14:43 CST; the post-WSL-crash check at 10:15:40 confirmed the same boot and
healthy synchronized bootstrap, Webmin and Munin. The start was not replayed.
NTPsec remains inactive/disabled. No intended activation, client acceptance,
stability or reboot occurred; recovery proof did not pass. Protected records and
registered staging remain, EEPROM inhibition is retained and Kuma14/3 remain paused.
[V2 remains consumed](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261201-v2/outcome.md):
its CLI update and native journal selector passed, then apply preflight stopped
at the socket predicate. Configuration, activation, recovery proof, stability and
reboot did not start. Its corrected CLI remains installed in fail-forward hold;
protected release/backups/controller and verified export remain. Owned upload
and client staging were retired. Bootstrap, Webmin and Munin were healthy at
closeout, with EEPROM inhibition retained. Preserve completed source build,
installation/pairing and all consumed receipts; no operation is running.
[V9 completed December 1](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v9/outcome.md)
and remains consumed. Webmin, generic Munin and bootstrap time passed; protected
copies and EEPROM inhibition remain retained, and Kuma 14/3 remain paused.
Munin master dashboard registration remains separate owner work (P4-W-025),
along with later NTP integrations and the 48-hour production observation.

[Historical V3 was consumed and contained](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v3/outcome.md). Its signed Socket6 installation/import and installer-owned scan passed; dashboard use triggered two OOM kills at the inherited small-host cap. At V3 closeout Webmin was stopped/disabled/guarded; owned V3 staging/cache cleanup verified, packages/configuration and protected backups retained. Aaron limits Webmin caps to hosts with at most 1 GiB RAM; larger hosts use the uncapped policy. The proposed continuation retains fail-forward containment and a fresh four-hour allowance, three hours forward and one reserved for recovery. Kuma14/3 remain paused; no clockmaker, peer, antenna, NAT or monitoring-maintenance change is included.

Aaron reports the December 1 Raspberry Pi OS Lite 64-bit image written and
verified on the replacement card. Read-only inspection of Windows G: confirmed
its boot-partition release and first-boot configuration. Aaron approved actual
hostname `j2-svntp` and installation of the existing public key through KVM before
remote login. Login is `ama`; first boot uses DHCP and Aaron supplies the address.
Imager version and full-image digest remain unrecorded; native OS and provisioning
are admission checks. Preserve legacy `j1-svntp` on its intact recovery card.

Two attended four-hour windows, 30-minute post-convergence stability and a separate 48-hour observation are approved. Window 1 began December 1 at 10:17 a.m. CST; Window 2 began December 1 at 7:00:20 p.m. CST. Foundation continuation V9 has completed; Window 2 stopped at apply preflight and is consumed. Legacy shutdown and replacement-card boot have occurred; do not replay them.

The [V3 handover completed November 30](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-handover-20261130-v3/outcome.md)
and is consumed. Aaron confirmed J2 on DC PASS, J1 on DC BLOCK and unused port
capped, with approximately one minute interruption. Three fresh PPS/dual-stack
sets passed before the paired NAT change to .51. Controlled Volumio translation
and reverse reply passed. The full 15-minute capture observed two successful
10.1.3.1 exchanges through J2, with no drops or observed bypass. Final API/native
policy, protected hashes and all host boot identities passed. At that handover closeout J1 was running
and Kuma active; December 1 commissioning supersedes those states. Live rollback was not exercised; existing limitations remain.

The [baseline inspection](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-nat-baseline-20261130-v1/outcome.md)
remains consumed/partial: gateway export passed; the original collector counted
35 pairs and stopped before ordering reads. The later focused follow-up supplied
the missing inputs; the completed correction resolves P4-W-009. Preserve these
consumed records without replay.

The [reply-source observation completed](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-reply-source-20261130-v1/outcome.md)
on November 30 at 12:56:07 p.m. CST. It establishes same-LAN return traffic
bypassing reverse translation for Volumio. The operation is consumed, with no
staging/cleanup or NAT change. The proposal includes UDP-only refinement,
removal of client 10.1.3.1 from the server exemption, exact-state rollback and
subsequent paired handover, now completed above. IPv6 redirection and other accepted limitations remain unchanged.

[V2 stopped at admission](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-path-inspection-20261130-v2/outcome.md):
J1 has no tcpdump. No setup, capture or controlled query occurred; no cleanup is
needed. V2 is consumed. J1's direct eth0 route to Volumio supports but does not
prove the return-path hypothesis. P4-W-008 preserves this earlier measurement gap, subsequently resolved by the
reply-source observation above.

The [consumed capture](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-path-inspection-20261130-v1/outcome.md)
proves forward translation for ordinary Volumio traffic, not reply delivery.
The planned query never ran. P4-W-008 records the combined procedure reassessment;
no NAT change, repeat capture or new query is authorized by this preparation.

The [combined transfer operation stopped at admission](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-network-20261130-v1/outcome.md)
and remains consumed. Its supplied flow view lacks translation details; zero
received packets do not establish a NAT fault. No cable/policy/service change or
shutdown occurred. Do not replay it. IPv6 redirection and separate master
persistence remain open.

[V2 inspection completed November 30](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-readiness-20261130-v2/outcome.md)
with all three captures consumed. J1 ama key/sudo access worked; J1 is Debian11
on microSD with IPv4 only and legacy active/exited timeservice. J2 PPS health and
J1-SVMF fixed-source dual-stack NTP responses passed. These results establish
current inputs, not power continuity or rebuild acceptance. No target mutation
or further execution is authorized. Preserve V1's wrong-account failure.
The separate AB-W-022 persistence check remains due at Aaron's next approved
J1-SVMF maintenance reboot.

The original November 28 17:28:35–November 29 17:28:35 CST interval passed all
24 genuine calendar pairs. Maximum render duration was 21.732 seconds and
recorded peak memory 234.64 MiB. No observation replay occurred.

November 30 closeout checks passed protected hashes/boot continuity, existing
services, five native Munin limit states, current retention, paired DNS/VIP
answers and all 55 current HTML/PNG objects over trusted ordinary-name IPv4/IPv6.
Aaron confirmed current browser reports and plots. These boundary checks are
late; they are not backdated to the November 29 endpoint. A stale commissioning
plot-list check returned 404 for an obsolete peer image; current pages do not
link it, and all current references passed. No target repair occurred.

Under Aaron's two-hour closeout continuation, unique receipts were exported and
verified before owned staging/build copies were removed. Permanent service/key/
timers remain active. Compact protected publication/contact recovery records and
helpers remain on both hosts, alongside separate DNS and boot backups; ownership,
exact retained paths and retirement conditions are in the assessment. No private
key was exported. No build, manual render, restart or test notification occurred.

Aaron accepted reboot-persistence deferral to the next separately approved
J1-SVMF maintenance reboot, when he will verify timer startup and a genuine
scheduled pair (AB-W-022). Contact activation is not downstream-delivery proof.
All prior J2 limitations remain unchanged. Final dashboard acceptance is recorded;
reboot persistence remains deferred, not technically demonstrated.

[V5 remains consumed and verified withdrawn](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261127-v5/outcome.md).
Native resource admission/collection and earlier renders passed; the first genuine
scheduled render failed during accounting. No DNS/contact activation or 24-hour
acceptance occurred. Existing service/configuration continuity passed withdrawal.
This reassessment used local sources and retained evidence only. All accepted J2
limitations, permanent-key policy and separate persistence decision are unchanged.

The [AB-W-019/020 qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-publication-sequence-20261127-v1/outcome.md)
uses the same named publication block for preflight, exclusive parent claim,
publication and reverse restoration. Its file-operation checks do not claim
native account creation or target acceptance. Supervision uses the configured
GPSD/ntpd processes under timeservice.service, not a standalone GPSD unit.
[V4 remains failed, withdrawn and consumed](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261127-v4/outcome.md).
Its controller omitted the publication-record parent and introduced an invalid
gpsd.service requirement. The new procedure forbids assembling substitute loops
or service predicates at execution; use the named sealed blocks and existing
helpers. Local file tests do not establish account creation on a target, native
capacity, DNS/contact activation or permanent acceptance. V5 native admission passed; its later failure remains historical. Permanent acceptance was recorded November 30. AB-W-018's timer qualification and all J2 limitations remain.
[V3 failed after restoration rehearsal and was withdrawn](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261127-v3/outcome.md).
The genuine 16:00/16:03 CST pair passed; rejection and backward/forward restoration
reproduced exact pages and plots over both families. Starting only the render
timer then triggered an immediate 16:23:57 invocation. Its collection correctly
rejected the older spool under the unchanged 600-second freshness limit. The
runbook's assumption that timer resumption waits for the next hourly pair failed.
No manual refresh, retry, DNS/contact change or acceptance-window start occurred.

Verified exports preceded key withdrawal/authentication denial, reverse file
restoration and owned account/unit/tree/staging cleanup on both hosts. Protected
J2/contact/site hashes, container identities, TCP listeners and existing-service/
dual-stack Munin checks passed. V3 is consumed; no further execution is authorized.
Preserve its successful native build, release access, two renders and restoration
evidence. The master boot backup and eight existing dependencies are untouched.

[V2 failed release acceptance and was withdrawn](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261127-v2/outcome.md).
All-host admission, the corrected contact baseline and one native build passed.
The controller preserved the build's private directory mode when changing release
ownership to root. V3 has now passed the corrected native release/version check
(AB-W-016). Preserve V2's successful build and consumed failure evidence.

Verified exports preceded reverse file restoration and removal of owned accounts,
trees and staging from both hosts. Protected J2/contact/site hashes, co-resident
container identities and dual-stack Munin checks passed after withdrawal. No key,
render, timer start, Apache site activation, Munin selection, contact activation
or DNS mutation occurred. V2 is consumed; no retry is authorized. Preserve its
successful native build and the earlier consumed failures.

The approved permanent policies remain unchanged: a non-expiring restricted key,
ordinary scheduled contact transitions, coordinated DNS publication and 24 genuine
hourly acceptance cycles. No synthetic sends, package changes, reboot or NTP
changes are included. Reboot persistence still requires a separately authorized
check or explicit bounded deferral.

The [accepted paired DNS capture](/home/aaron/code/.local-evidence/homelab-dns/current/ntpviz-zone-baseline-20261127-v1/outcome.md)
verified identical zones without the retired Kuma Webmin alias or ntpviz. The
owner candidate adds only the two ntpviz records and recovery preserves the
retired alias's absence. Both inspection captures are consumed. Current boot,
configuration, service and resource facts are revalidated at deployment admission.
Exact file publication/restoration and locked contact config/helper/marker
binding are locally qualified. V3 admitted the paired baseline but never reached
the DNS write gate. Any successor must revalidate current admission and write gates.
Do not replay V4 or the consumed inspections. Permanent-service acceptance is
recorded under AB-W-013; prior preparation checkpoints below are historical.

Native build and actual pre-workload resource checks passed. The benchmark and
single scheduled refresh completed in 16.393/16.606 seconds, peaking at
239.0/227.1 MiB. Both generations passed private dual-stack HTML/PNG checks;
last-good restoration reproduced each exact page. Source permissions, protected
J2 hashes and existing-service health passed. Verified export preceded site/key
withdrawal, authentication denial and removal of owned files/accounts/units.
Exactly two renders ran; no package change, reboot or recurring timer occurred.
The eight original dependencies remain. Existing J2 acceptance is unchanged.

Actual input spans were 30.701/30.745 days, not proof of gap-free history or event
burst capacity. Per-file prefixes remain non-atomic and assume append-only
writers. Two runs support an hourly-cadence proposal, not indefinite acceptance.
SSH connection-close entries remain unexplained without observed service-health
failure. TCP listeners/original Apache sites matched; changed UDP endpoints were
recorded separately. Private access used explicit name resolution; permanent
DNS/browser, retention and monitoring acceptance remain open. Apache stays with
[its owning component](../../../homelab-monitoring-observability/Apache2/README.md).

The [accepted master memory correction](/home/aaron/code/.local-evidence/homelab-server-configs/current/svmf-memory-boot-20261127-v1/outcome.md)
and protected boot backup remain separate; V4 did not touch that backup. AB-W-010
is resolved. Earlier consumed failures remain preserved, including
[V3](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v3/outcome.md).
AB-W-003 is complete; AB-W-006 remains a later fleet-trial decision.

**OBS-05 accepted and closed November 27.** Aaron
[accepted the genuine four-week recurrence evidence](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/acceptance.md):
November 26 17:54:07 CST successful no-change maintenance, unchanged valid
leapfile and subsequent trigger observed. The inspection remains consumed.
Ordinary recurrence follow-up continues; no forced run or repair is authorized.
Phase 3B preparation is independent.

### Accepted deployment evidence

See the [finish outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/finish-outcome.md)
and [assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/closeout-assessment.json).

The November 24–26 master-hosted window completed all 577 slots across node,
master and both fixed-source clients. All samples were on time; native timing,
client responses and protected continuity passed. Maximum absolute PPS offset
was 0.040046 ms and jitter 0.019977 ms. All 275 monitored RRDs remained fresh,
with configured limits OK. Three distinct SSH resets had no observed collection
or NTP-response failure; their cause remains unestablished.

Workstation finish checks passed November 26 at 16:08:06–16:08:18 CST; Aaron
confirmed authenticated IPv4/IPv6 Webmin access within the required window.
Verified export and credential/unit/gateway/root cleanup completed at 16:12:04
CST. The operation is consumed and no longer running. Aaron has accepted the completed observation with D6/D7;
OBS-02/D1–D5 and other accepted limitations are unchanged.

The OBS-05 capture completed within its approved window at November 27
08:33:42 CST. Its actual next-trigger observation is December 24 at 17:59:59 CST,
with review by December 25 at that time if unchanged. This is a schedule snapshot,
not an automatic inspection or approval for another run.

### Earlier OBS-09 attempt — superseded

**Previous OBS-09 attempt stopped incomplete.** The November 9 runner
stopped at **12:38:48 p.m. CST**, after six recorded slots, on `client source
changed`. The failing slot retained valid PPS/stratum-1/leap-0 responses on both
families; node/master boot identities and protected hashes matched entry.
See the [terminal record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1-run/terminal.json)
and [error](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1-run/observe-error.json).
No completion record exists. Do not replay this consumed operation.

On November 24 Aaron reported rebooting the operator workstation and selected
**J1-SVMF**, the existing Munin master, to host the next observation and independent
client probes. The retained captures establish IPv6 source change, not its exact
mechanism or temporal relation to that reboot. Do not claim an NTP outage.

## Accepted basis and deferred work

**OBS-02 acceptance:** accepted with Aaron's D1–D5 dispositions as a
qualified planning baseline and conditional storage budget. The
[acceptance record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs02-acceptance-20261024-v1/outcome.md)
binds the unchanged review and proposed reserve scenario. No further information
or approval is needed for those dispositions. Late cadence/gaps, unmeasured
protostats bursts, unmeasured reserve sufficiency, composed failure coverage and
native inode-alert rounding remain explicit limitations.

Aaron approved the prior preparation scope, the full OBS-09 contract and both
bounded limitations: reported USW-Pro-48-POE/600 W/PoE+ plus ordinary-load hardware
health without measured per-port reserve; workstation IPv4/IPv6 Webmin acceptance
without proof of external/controller filtering. He owns master persistence at
the next relevant approved maintenance. These do not establish the missing facts.
OBS-05 recurrence evidence was accepted by Aaron on November 27; the
next observed trigger and +24-hour review point are recorded above. OBS-02/D1–D5 remain unchanged.

Aaron [approved the one-test reset-timing exception](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-timing-disposition-20261030-v1/acceptance.md) on October 30.
The J2 Phase 3 watchdog recovery prerequisite is satisfied with that exception.
Independent reset timing remains unproved; hardware attribution remains
inconclusive under the original contract. No repeat panic is required solely for
the missed measurement. This approval does not change fleet requirements or
itself permit another live action or accept a second host. Final J2 Phase 3
acceptance was separately granted November 26.

**OBS-05:** the November 27 inspection correlates the November 26 17:54:07 CST
timer trigger, service invocation and successful native journal result. The
unchanged boot and four-week interval distinguish it from initial postboot work.
The earlier November 26 17:45:57 estimate is historical. Aaron accepted the
evidence November 27; the gate is closed. Ordinary recurrence review continues.

**Fleet sequencing:** per Aaron, select
and deploy the second host only after J2-SVNTP1's production deployment is
accepted. The reusable [fleet procedure](FLEET-QUALIFICATION.md) now separates
trial from external acceptance/persistence, arms independent systemd recovery,
and supports partial-install and completed-service restoration. These controls
are qualified locally; actual timer expiry, native recovery and reboot acceptance
remain live gates for the later trial. No second-host selection or target action
is authorized by this repository work. OBS-02/D1–D5 remain unchanged.

## Work ledger

Change-record mapping: architecture plan = requirements;
FINAL-OBSERVATION-CONTRACT = acceptance; OBS09-OBSERVATION-REVIEW = procedure;
this checklist = work ledger; HISTORY and private outcomes = results.

| Work item | State | Closure condition |
| --- | --- | --- |
| W-OBS09-01: stale running status | Resolved | November 9 terminal failure reconciled November 24; raw records preserved |
| W-OBS09-02: workstation-dependent observation | Resolved | Master-hosted run completed; finish boundary and verified cleanup accepted November 26 |
| W-OBS09-04: current access/source inputs | Resolved | Accepted v2 inspection establishes routes/binds and absence of an outbound key in inspected directories; actual scoped authentication belongs to deployment admission |
| W-OBS09-03: final window | Resolved | November 24–26 window, boundaries and retained D6/D7 accepted by Aaron November 26 |
| W-OBS05-01: genuine leap recurrence | Resolved | Aaron accepted the November 27 evidence; OBS-05 closed. Ordinary recurrence remains Aaron’s responsibility, with the observed next trigger/review point above. No forced run or new execution authorized. |

## Phase 3 gate reconciliation

| Gate | Retained evidence and disposition | Remaining work |
| --- | --- | --- |
| NTP/GPSD runtime | All-source startup, saved-drift controlled restart, acquisition-aware startup and new-boot structural handoff accepted | Preserve the accepted runtime while closing other gates |
| Timing and clients | October 27 availability recovered within about 99 seconds; +5-minute precision failed. October 28 all 31 scheduled timing samples, dual-stack boundary clients and one Windows discovery capture passed | Preserve the original precision failures; October 29 recovery subsequently passed the separate availability, convergence and 30-minute stability gates. OBS-09 accepted November 26 with D6/D7; preserve original failures and all retained limitations |
| RTC | Commissioning v3 and boot v2 prove RV3028 identity, UTC policy, synchronized set/readback, fake-clock absence and kernel boot initialization | Battery-backed power-loss retention remains explicitly untested; the plan distinguishes it from warm reboot acceptance |
| Leap maintenance | Timer-only correction executed and passed; prior successful scheduled run preserved and four-week next trigger checked across reload | October 28 observation confirms the successful initial postboot invocation and recurrence schedule (OBS-06); November 27 inspection observes successful four-week recurrence (OBS-05), accepted by Aaron that day |
| Webmin | v2 local HTTP/configuration checks and operator ama login over IPv4/IPv6 passed; temp-storage inspection found no current space shortage | Assess storage needs before large uploads/backups; controller exposure remains unverified |
| Mail and needrestart | Genuine reporting/master consumption accepted October 22; controlled cron-originated failure route and downstream receipt accepted October 24 | Preserve recurring reporting and bounded OBS-04 acceptance; no replay or claim of all scanner failures/provider delivery |
| Statistics retention | Genuine rule-specific success/master consumption accepted; completed t0/+6h/+24h/+48h study accepted October 24 as qualified OBS-02 planning baseline and conditional budget under D1–D5 | Preserve accepted limitations, ordinary retention and collected health; no replacement sampling or actual storage-fault test required by this reconciliation. Global logrotate-unit verdict remains unaccepted; plotting is Phase 3B |
| Munin | Expanded profile/graphs, genuine producers, corrected timing readers, canonical source attribution, committed contacts, exact delivered tests and bounded native mail recovery accepted October 22 | Preserve accepted collection and the [coverage/persistence dispositions](PRODUCTION-OBSERVATION-CONTRACT.md#coverage-and-persistence-reconciliation) and the accepted November 24–26 [final observation](FINAL-OBSERVATION-CONTRACT.md). No consumed stage may be replayed |
| Hardware watchdog | October 29 controlled panic: boot/network, usable NTP, convergence, 30-minute stability and reconciliation passed; panic independently confirmed, no manual intervention | J2 prerequisite accepted October 30 by one-test timing exception; exact reset timing and hardware attribution remain unproved. Preserve PID 1 ownership and fleet requirements |
| Network persistence | October 28 boundary reads confirm fixed addresses, static IPv4 and RA IPv6 default routes, intended resolver/profile and automatic-DNS suppression, unchanged across the interval | Preserve these dated current-boot observations; broader client/controller coverage and master persistence remain limited; accepted OBS-09 establishes continuity only across its completed interval |
| PoE, fan and thermal health | Earlier operator observations establish normal fan/power and original PoE HAT; boot success does not establish sustained health | Reported switch/PoE facts and ordinary-load checks accepted as bounded entry evidence; measured per-port reserve remains unproved. OBS-08/09 ordinary-load health accepted November 26; no stress or measured reserve claim |
| OS/media/access | October 27 v5 completed 22 upgrades with clean audit, protected-file/initramfs checks and unchanged kernel; original recovery card retained | OBS-09 admission/final inventory and workstation access completed within accepted scope; refresh changed facts for future operations, without treating dated captures as current inspections |
| Final observation and inventory | November 24–26 OBS-09 completed and accepted November 26 by Aaron with D6/D7; all 577 slots, boundaries, export and cleanup verified | Preserve accepted exceptions and earlier limitations; OBS-05 accepted November 27; ordinary recurrence review continues |

The [October 30 reconciliation](PHASE3-PREREQUISITE-RECONCILIATION.md) distinguishes
mandatory pre-window work, explicit pending decisions and later-phase obligations.
The J2 watchdog prerequisite is satisfied by the approved timing exception;
OBS-05’s October 30 phase-gate deferral is satisfied by Aaron’s November 27 acceptance. RTC battery retention remains
Phase 8. The final-observation contract and master-hosted execution are approved; the November 24–26 interval completed and Aaron accepted it with D6/D7.

The October 20 Munin-absence inspection is historical and superseded by the
accepted deployment/observations above. Earlier userspace-watchdog absence did
not establish absence of hardware protection; October 26 PID 1 ownership and
October 27 active-watchdog captures supersede that handoff.
The relevant retained operations are `production-boot-20261015-v2`,
`rtc-set-readback-20261015-v3`, and `client-postboot-20261015-v1`.

## Monitoring and deferred observation register

This is the current checklist for the plan's
[deferred observation and ongoing monitoring register](ntp-architecture-deployment-plan-v1.0.md#deferred-observation-and-ongoing-monitoring).
All current rows concern j2-svntp1 unless noted. Repeat applicable checks for the
next node; j2 evidence does not accept another host. These are retained observations,
not new live checks. Recorded times are checkpoints, not automatic reminders or
proof of completion. Owner assignment and recurring monitoring implementation
remain pending wherever not established below.

| ID | Current status | Follow-up or dependency | Evidence required to close or hand over |
| --- | --- | --- | --- |
| OBS-01 | Initial genuine retention completion/provenance and master evidence/age consumption accepted October 22; four-stream monitoring remains active | Preserve recurring retention evidence and failure visibility; continued statistics/storage observation remains OBS-02 | Actual rule-specific success and collected monitoring evidence accepted within bounded captures; continuing operation is not inferred |
| OBS-02 | Accepted October 24 as a qualified planning growth baseline and conditional budget under D1–D5; limitations retained | Preserve late/gap/burst qualifications, additional 10 GiB/386,433-inode planning reserves, composed coverage and native precision disposition; no further sampling scheduled | [Acceptance record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs02-acceptance-20261024-v1/outcome.md); unchanged review/contract and original captures |
| OBS-03 | Initial genuine reporter completion/cron correlation and master evidence/age consumption accepted October 22 | Preserve recurring reporter evidence, quiet success, locks and failure-mail handling; controlled cron failure delivery accepted under OBS-04; preserve its limits | Actual producer completion and collected monitoring evidence accepted within bounded captures; recurrence/delivery remain separate |
| OBS-04 | Accepted October 24 for one controlled argument-failure route: genuine cron ancestry/journal, expected failure and one marker release, plus operator-confirmed AppriseAPP receipt | Preserve ordinary reporting and consumed evidence; no replay. Full diagnostics, scanner crashes, fanout reliability and exact SMTP disposition remain outside this proof | [Reviewed outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs04-cron-failure-delivery-test-20261024-v2/outcome.md); authored entry withdrawn and running service identities unchanged |
| OBS-05 | Accepted and closed by Aaron November 27: genuine successful four-week recurrence | November 26 17:54:07 CST successful no-change run; next observed trigger December 24 17:59:59 CST, review within 24 hours if unchanged | [Acceptance](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/acceptance.md): correlated timer/journal/invocation, unchanged valid leapfile/configuration/boot and active subsequent timer. Ordinary follow-up continues; no future-success guarantee |
| OBS-06 | Initial physical-host invocation/schedule observed October 28: October 27 13:25:27 service exit 0, native no-replacement-needed journal, unchanged valid leapfile and active four-week timer | Preserve this bounded acceptance; four-week recurrence accepted under OBS-05 November 27 | [Observation outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/post-update-observation-20261028-v1/outcome.md); no forced job, new download or reboot |
| OBS-07 | Expanded collection/graphs, source attribution, corrected timing/maintenance, contacts and bounded native mail recovery accepted October 22 | Use the [coverage/persistence matrix](PRODUCTION-OBSERVATION-CONTRACT.md#coverage-and-persistence-reconciliation); preserve the explicit source policy and compare after the next separately approved master maintenance event | Current-boot node network policy, representative clients/access, source persistence or approved disposition, and sustained operation remain separate from accepted short captures |
| OBS-08 | Ordinary-load thermal/undervoltage and recorded fan/control evidence accepted November 26 with retained telemetry/power limits | Continue ordinary health review; measured port reserve and absent RPM remain unproved | 577 samples, 42.842–47.712 C, no throttle flags; watchdog prerequisite remains satisfied with its prior exception |
| OBS-09 | November 24–26 window completed; Aaron accepted November 26 with D6/D7 and retained limitations | Ordinary weekly/post-maintenance review; investigate relevant recurrence under applicable authority, no replay | All 577 slots per stream, finish boundaries, verified export and cleanup; [acceptance record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md) |
| OBS-10 | RTC set/readback and warm-boot initialization accepted; power-loss retention untested | Separate operator decision and approved recoverable power-loss window | Battery-retention result or explicit untested disposition; never infer it from the accepted warm reboot |
| OBS-11 | Permanent dashboard accepted November 30 with retained late-boundary limitations | Before next-server installation: satisfied | Reboot persistence remains deferred to Aaron at next separately approved master maintenance (AB-W-022) |
| OBS-12 | Webmin idle temp capacity inspected; large upload/backup suitability unassessed | Before enabling/using large workloads | Workload-specific disk/RAM assessment; retain current configuration until a separate change is reviewed |

Update this table after every relevant operation, including a quiet or failed
observation. Reference the exact operation/result in HISTORY; keep raw evidence
private. A new delayed obligation needs a row here and, if it changes requirements,
a corresponding plan entry. Before phase closure, account for every open row;
carry continuing checks into an identified operations procedure instead of dropping
them when installation is complete.

## Phase 3A/3B work ledger

Role mapping: the architecture plan owns requirements; the
[Phase 3A/3B proposal](PHASE3AB-PROPOSAL.md) owns this proposed scope and AB-AC
criteria; this table owns current tasks; OPERATIONS owns procedure and HISTORY
owns milestones. OBS-05 is a separate scheduled obligation, not this workstream’s
next preparation step.

| ID | State | Finding and closure condition |
| --- | --- | --- |
| AB-W-001 | Resolved | Repository-only plan review completed November 26; concrete proposal preserves J2 acceptance, ownership and later rollout gates. No live qualification implied. |
| AB-W-002 | Resolved | November 26: Aaron accepts current tuning; optional work retained in [future optimizations](FUTURE-OPTIMIZATIONS.md). J1-SVMF qualification and ntpviz.local.theama.co approved; capacity/deployment not accepted. |
| AB-W-003 | Resolved | [Input reconciliation](FLEET-INPUT-RECONCILIATION.md): accepted config recovered with matching hash; supervisor difference is AST-equivalent validator extraction; other compared inputs match. J2-specific values remain explicit. No runtime edits or second-host acceptance. AB-AC-01. |
| AB-W-004 | Resolved | Both bounded native captures completed November 26; [assessed outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-readiness-20261126-v1/outcome.md). Platform, dependencies, resource snapshots, routes and access-policy inputs established; no plotting capacity or deployment acceptance. |
| AB-W-005 | Resolved | Native V4 trial and permanent deployment/24-hour closeout completed. Aaron accepted the dashboard November 30 with retained limitations (AB-W-013); reboot persistence remains explicitly deferred under AB-W-022. AB-AC-02–06. |
| AB-W-007 | Resolved | Spool access regression: retained root:root 0640 protostats is unreadable to the former ntp identity. Candidate local root owner plus ntp supplementary group, empty capabilities and read-only source mount preserves source permissions and the unprivileged SSH reader. November 27 local native DAC/read-only-mount tests pass for mixed-owner reads, denied source writes/reader access and failed-refresh preservation; focused hardlink rejection passes; actual systemd confinement remains successor admission. The later approved successor exposed omitted active-alias compatibility, tracked under AB-W-008; these local access results alone do not establish target readiness. AB-AC-04/06. |
| AB-W-008 | Resolved | [Combined input reassessment](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-input-contract-20261127-v1/outcome.md): mixed-owner reads plus verified active aliases, pinned directory/dated identity, append/rotation/truncation/path boundaries locally qualified with 15 focused tests and native combined fixture. Retain both design failures and snapshot limitations. Native admission/capacity remain AB-W-005; no seal or target action in this correction. AB-AC-04/06. |
| AB-W-009 | Resolved | V2 imposed a 60-second wait on blocking systemd-run despite the 45-minute build bound. Question: can submission complete independently and preserve evidence on failure without shortening compilation? Repository build-launch.py now uses no-block/remain-after-exit, exclusive receipts and file-backed output. Seventeen focused tests and native local user-systemd success/exit-7/timeout/cleanup checks pass. Runbook requires retained native completion and release verification before dependent work; source/target differences remain explicit. [Qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-build-control-20261127-v1/outcome.md). V3 subsequently passed native nonblocking launch and retained completion on master; its separate resource failure is AB-W-010. AB-AC-06. |
| AB-W-010 | Resolved | Approved master boot correction completed November 27 with one reboot; root/system.slice memory controller and both native DynamicUser resource-admission probes passed. Protected boot backup retained; owned staging/probes cleaned. Kernel/root/firmware, co-resident services and dual-stack Munin checks passed; operator access confirmed. This closes resource prerequisite only; workload capacity remains AB-W-005. No trial replay or new execution authorized. |
| AB-W-006 | Resolved | Approved 30-minute convergence/45-minute activation recovery implemented and locally qualified under P4-W-003; native J1 trial remains P4-W-004. |
| AB-W-011 | Resolved | Aaron approved permanent P1–P6 and repository-only implementation November 27: hourly cadence; count/size retention and 2 GiB combined budget; independent alert thresholds; 24-hour acceptance. Aaron selected a permanent non-expiring restricted key without scheduled renewal; preserve revocation and access restrictions. Policy decision recorded from V4; repository implementation authorized, live deployment remains separately authorized. |
| AB-W-012 | Resolved | Following policy approval, replace trial-only expiry/start counters with recurring per-run continuity, bounded pruning/budget handling, status and credential lifecycle; qualify installer/recovery using current sources and retained native facts. Recurring code, permanent units, status reader and owner DNS/IPAM candidates are being qualified. Existing Munin contact hashes must be rebound atomically with its exact helper/config delta; no consumed installer reuse. Full NTP offline suite passed outside the sandbox; its earlier sandbox /home ownership rejection is retained as an environment failure. [Local qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-implementation-20261127-v1/outcome.md) passed forty focused pipeline/lifecycle/monitoring tests, native unit syntax, Munin scaffold and repository pre-commit. Exact file publication/restoration and locked contact-set rollback now pass local tests. The coordinated draft binds their inputs; the paired DNS baseline is now reconciled (AB-W-014); the coordinated native runbook and exact owner inputs are now sealed in ntpviz-permanent-20261127-v1. Local qualification and the concrete digest-bound execution review complete preparation; no live acceptance is implied. AB-AC-03/04/06. |
| AB-W-013 | Resolved | Aaron approved final dashboard acceptance November 30 against the digest-bound closeout assessment: 24 original scheduled pairs, native checks and verified cleanup. Late November 30 boundary checks do not establish the exact November 29 endpoint; all existing limitations remain accepted. Reboot persistence remains deferred to Aaron under AB-W-022. Prior failures are preserved. AB-AC-02–06. |
| AB-W-014 | Resolved | Aaron corrected the retired Kuma Webmin alias assumption. The November 27 approved paired inspection verified identical zones without that alias or ntpviz, 32 NXDOMAIN answers, native validation, healthy sampled services and coherent four-VIP ownership. Both captures are consumed. The DNS draft now uses observed bytes and adds only the two ntpviz records; publication/recovery preserve the retired alias's absence. Live deployment revalidation remains mandatory. |
| AB-W-015 | Resolved | V1 admission found the sealed contact marker used an archive digest for `worker_sha256`; live bytes match the accepted canonical worker specification. Bind observed bytes, distinguish archive/specification provenance and qualify the comparison before a successor. No target mutation or DNS contact occurred; V1 is consumed. V2 now binds the observed marker, distinguishes specification/archive identity, and passes retained-byte rejection/publication/restoration qualification plus nine focused tests. Current executable snapshots are unchanged; V2 is sealed, unexecuted and requires fresh approval. Live acceptance remains AB-W-013. AB-AC-04/06. |
| AB-W-016 | Resolved | V2 controller preserved build-directory mode 0700 while changing release ownership to root; unprivileged version verification failed with EACCES before key generation. Define explicit readable directory/file/native-extension modes, qualify access as the service account and root ownership/no group-other writes, then seal a successor. One native build passed; verified withdrawal and existing-service continuity completed. No render/timer/site/contact/DNS mutation occurred. Exact native publication commands now set root:root directories 0755/files 0644. Four local tests using the retained 17-file release reproduced denial and proved unprivileged reads, denied writes, exact ownership/modes and preserved bytes. V3 native ARM version/access acceptance passed with all 17 release file digests unchanged and denied service-account writes. V3 then withdrew that release after the separate scheduling failure; successful native access evidence remains valid. Broader acceptance remains AB-W-013. AB-AC-02/06. |
| AB-W-017 | Resolved | V3 controller measurements required an unnecessary explicit HTML start tag and used an implicit Munin host list. Retained root HTML doctype/body and explicit native host config/fetch resolved these measurement predicates without repeating publication, render or restart. Private dual-stack checks and existing CPU/transport plugin responses passed. Withdrawal also required interpreting the native SSH advertised-method list and empty unit-list return code; retained observations resolved these without repeated mutation. Preserve failed measurement checks; the distinct timer/freshness workload failure is AB-W-018. AB-AC-03/05. |
| AB-W-018 | Resolved | V3's immediate resume rejected stale input and remains consumed. Local native timer qualification passed stale rejection, exact restore, one fresh prime, resume and two calendar pairs. It did not reproduce the target's immediate trigger. The proposed runbook now supports immediate activation with a verified fresh spool; retains the 600-second cutoff and counts only genuine hourly cycles. November 28 resumed calendar pairs and restoration passed; November 30 acceptance closes the operational gap. Original V3 failure remains preserved. AB-AC-02/04/06. |
| AB-W-019 | Resolved | Whole-procedure local qualification now includes the exact runbook publication block, exclusive claim/partial-failure behavior and retained timeservice supervision; AB-W-020 closes the V4 command-assembly gap. Earlier local component qualification was insufficient and V4 remains preserved. Named sealed blocks replace improvised publication loops and service predicates. DNS/contact/browser and 24-hour native acceptance passed under AB-W-013; V5 is now consumed and withdrawn; AB-W-021 records the new native failure. AB-AC-02–06. |
| AB-W-020 | Resolved | Exact named publication block tested with both hosts' full manifest rows: preflight, exclusive private parent, publish and reverse restoration. Original missing-parent denial reproduced; partial claim cannot replay and restoration rejects foreign drift. Shared supervision predicate accepts retained GPSD/ntpd cgroups under timeservice and rejects missing/wrong-owner processes. V5 subsequently passed native bootstrap and exact file publication on both hosts. V4 remains consumed/withdrawn; later acceptance remains AB-W-013. AB-AC-02–06. |
| AB-W-021 | Resolved | Complete bounded accounting and actual pipeline/restoration/prune transitions qualified; exhausted scans preserve last-good and partial child evidence. Retained native timer definitions pass; DNS/contact owner paths and complete closeout predicates qualified together. Native resume, activation and 24-hour acceptance passed under AB-W-013 on the November 28 operation, accepted November 30. No new seal or live authority. AB-AC-02/04/06. |
| AB-W-022 | Deferred | Aaron approved November 30: verify permanent ntpviz timer startup and a genuine scheduled node/master pair at the next separately approved J1-SVMF maintenance reboot. Owner: Aaron; due at that maintenance event, not silently closed by installed enablement. Follow-up stays in this readiness ledger. No reboot authorized now. AB-AC-06. |

[Reusable pipeline and runbook](../ntpviz/README.md) define the finite trial.
The local checks establish implementation behavior, not J1-SVMF capacity or live
acceptance. Both task workspaces (`ntpviz-qualification-20261126` and
`ntpviz-native-20261126`) are retired after retained-artifact verification.

## Phase 4 work ledger

The [Phase 4 proposal](PHASE4-PROPOSAL.md) owns scope and P4-AC criteria;
this table owns work status. Architecture requirements, reusable OPERATIONS and
FLEET-QUALIFICATION, and historical results retain their existing roles.

| ID | State | Action and closure condition |
| --- | --- | --- |
| P4-W-024 | In progress | Window 2 consumed at native apply preflight: journalctl on systemd 257 rejected the hyphenated boot ID supplied by the shared owner helper. Native build/upstream checks, 165-file install, 60 PPS/61 TOFF pairing, account creation and configuration preview passed. No configuration publication, activation, recovery proof, stability or reboot. Foundation remains healthy; verified export and inactive staging retirement passed; protected release/recovery and its exact executable dependency remain. This is an execution-command qualification gap, not a receiver/build failure. The owner now validates and serializes UUIDs as compact hexadecimal for journalctl only; stored continuity IDs are unchanged. The retained failure selector is covered, offsets are rejected, 31 lifecycle tests pass, and the actual local systemd 255 parser reproduces the old rejection and accepts the corrected shared helper. Target systemd 257 and remaining native command/result predicates still require qualification; no target contact or replay occurred. Resume only unapplied phases under a bound continuation, without replaying build/install. Client acceptance, timer recovery, stability and persistence remain unproved. P4-AC-02–06. Continuation V2 now binds the corrected controller and a two-file installed CLI update (P4-W-026), preserving the original release, with fresh apply/proof/intended journals, exact original input hashes, native checks before effects, original timer deadlines, client/stability/reboot gates and scoped cleanup. Existing local qualification is reused by exact source digest; no new fixture framework or native acceptance claim. V2 now passed the native journal selector and installed release checks, then stopped on socket-type admission (P4-W-027). No apply/activation/recovery/stability/reboot occurred. Count both failures toward the same objective; whole remaining-procedure reassessment is required before another successor. |
| P4-W-025 | Open | Munin node installation and 29-plugin fixed-source acceptance do not register j2-svntp on the master dashboard. The monitoring owner must bind the actual existing master entry or exact candidate/restoration, then verify ordinary collection and generated dashboard/graphs. Do not overwrite an old j1-svntp entry or manufacture history. Generic host registration can precede NTP; NTP-specific readers follow activation. No master configuration change is included in Window 2. P4-AC-05. |
| P4-W-026 | Resolved | December 1 continuation V2 installed and read back the corrected clockmaker.py and clockmaker-service.py. The native receipt lists exactly those two replacements; 163 other payloads and the original manifest/build provenance are unchanged. Subsequent service preflight verified the full updated installed release. New release/service bindings and protected update backups/receipt remain, with verified off-node export. This establishes installed/controller parity for V2; the later socket-state validation defect is P4-W-027, not concealed as service acceptance. |
| P4-W-027 | Resolved | V3 installed the one-helper correction with 164 unchanged payloads; native corrected unit parsing, apply preflight and configuration application passed. Earlier local qualification and consumed failures remain preserved. Remaining activation/recovery defects are tracked under P4-W-028/029; no full lifecycle acceptance is claimed. |
| P4-W-028 | Resolved | December 2 settled network permits passed; the clockmaker continuation subsequently admitted bounded startup journal telemetry and measured three IPv6 NTS peers with cookies and full reachability. Precision still failed; P4-W-030 owns convergence. No minsane change or error suppression was needed. |
| P4-W-029 | In progress | Target systemd 257 deadline admission/post-reload readback passed (+0.596509 seconds). Controller-triggered failure restoration restarted synchronized bootstrap and stopped NTPsec/GPSD successfully. The timer was disarmed before expiry, so independent expiry/restoration remains unproved. Verified export and owned upload/client retirement completed; protected release/recovery dependencies remain. The ordinary activation proof requires precision before awaiting_acceptance; health-timeout restoration preempts timer expiry. Disposition that dependency after startup evidence, before another seal; controller recovery is not expiry proof. |
| P4-W-030 | In progress | Retained assessment complete: 59 measurements, zero combined offset passes, frequency 0 → 138.929 → 100.801 ppm. Similar NTP1 startup transient is documented, but runtime drift/protostats were not exported. Next prepare bounded read-only drift/statistics capture; distinguish first-start learning from saved-frequency reuse before another activation. Preserve limits and all-source policy; no drift seed, retry or duration change authorized. |
| P4-W-031 | In progress | Whole commissioning reassessment maps accepted peer chronology and foundation failures to current owners in PHASE4-PROPOSAL. Configuration directives were present; the missing contract is first-start commissioning before ordinary saved-drift production startup, with retained runtime evidence and independent recovery. Corrected stale candidate comments without changing directives. Before closure, bind that owner lifecycle and remaining master/maintenance handoffs, qualify the actual path, and identify native proof still required. No new framework, pilot-state dependency or replay. |
| P4-W-001 | Resolved | November 30 V2 J1/J2/master inspection completed; all roles consumed, stable boot per capture, no mutation. J1 ama access works; IPv4-only Debian11 legacy layout recorded. J2 PPS and fixed-source dual-stack clients pass. Missing receiver/unit details remain rebuild inputs under P4-W-004; physical/NAT gaps remain P4-W-002/004. P4-AC-01–03. |
| P4-W-002 | Resolved | November 30 V3 antenna/J2 handover completed. J1 rev6.4 now on DC BLOCK, J2 rev5.9 on DC PASS, unused port capped; operator reports about one minute interruption. Three fresh PPS/dual-stack sets, paired NAT retarget to .51, Volumio correlation and two ordinary appliance exchanges passed. Exact cable times unavailable; live reversal not exercised. J1 remains running. New 128 GB card, retained Debian 11 card and KVM recovery remain inputs to P4-W-004/010. P4-AC-01/04. |
| P4-W-003 | Resolved | Shared 1800-second convergence ceiling and 2700-second activation recovery; configuration-only recovery retains 1800 seconds. Timer uses the recorded deadline, not a fresh duration. Local boundaries, abandoned-trial recovery and commit margin pass; native J1 acceptance remains unproved. P4-AC-03/04. |
| P4-W-004 | In progress | December 1 replacement key, OS, fixed dual-stack networking and time synchronization admitted. Native nmcli list-field error occurred before clone; corrected supported list fields, then exact clone/activation/readback passed. Remaining procedure reassessment retains kernel/EEPROM hook inspection, protected boot backup, actual memory admission, package source/start controls and foundation acceptance before core. A fixture does not establish these target predicates.  Window 1 admission now in progress under approved fail-forward amendment. Controller prelude failures are retained: checker invoked as main instead of module (no probe), Windows storage enumeration timeout (no writes), publisher loader policy refusal, then UNC working-directory stderr at volume read (no receipt or writes). Whole remaining card transition was reviewed: explicit native Windows cwd/process-only policy, exact serial and all four input/card digests before publication; immutable helper still verifies both files and saves off-card originals. Continue only after that read-only invocation check; never replay a publication receipt. New-host/foundation/core native uncertainties remain as reviewed.  December 1: Aaron approved foundation-first order. Bind all fleet application baseline commands/configuration/acceptance/recovery before core installation; activate NTP-dependent checks afterward.  December 1 preparation adds native input rendering and bounded clockmaker pairing observation, plus fleet boot-pair publication and native commissioning procedure. Full offline suite and local Windows publication/restoration qualification pass; that preparation was subsequently completed and sealed in the December 1 coordinated review. Scratch `/home/aaron/code/.local-workspaces/phase4-commissioning-20261201` was content-verified into the preparation record and removed.  December 1: Aaron reports Raspberry Pi OS Lite 64-bit release 2026-12-01 written and verified to the replacement card, superseding the earlier not-imaged report. Imager version/full-image digest remain unrecorded. Boot-partition inspection establishes lowercase j2-svntp/ama without a public key; Aaron approved KVM key installation before remote login. Owner command bindings are now sealed in the approved coordinated review. J1 shutdown/rebuild review prepared November 30 using completed .51 handover. Bind exact image/provisioning record, authenticated artifacts, fresh host/configuration/service profiles and fleet-owned commissioning/reboot inputs before executable sealing. Existing foundation application tasks are not a generic J1 installer. Keep old card intact, NAT/antenna on J2, and use clockmaker with fresh current-run records. Aaron approved 30-minute stability and 48-hour J1 observation; two four-hour attended windows approved, calendar starts unset; native recovery/reboot unproved. P4-AC-02–06. **Current position:** V9 foundation technical acceptance and cleanup passed December 1; next is Window 2 receiver/clockmaker/recovery/stability preparation. Do not repeat completed Window 1 work. |
| P4-W-014 | Resolved | Whole-procedure reassessment after cache-path omission and inherited-terminal mail stall is locally qualified. Shared archive binding, bounded explicit-EOF check, absent/foreign policy resume and remaining Webmin/resource/scan contracts pass 37 tests; retained native Webmin files pass apply/verify. Exact remaining Munin command exposed P4-W-016. Remaining transitions and target uncertainty are recorded in the existing execution status. Bind one continuation without package/prepare replay; native foundation acceptance and temporary-control readback remain open. **December 1 closure:** V9 completed the remaining owner transitions: canonical browser/native Webmin acceptance, signed Munin install and dual-stack master acceptance, export and temporary-control restoration. Controller discrepancies remain in its outcome; no native replay occurred. |
| P4-W-015 | Resolved | Locally corrected the Munin dpkg wait/output boundary: no package kill deadline, independent child session, direct private logs from launch, durable launch/terminal status and no recovery mutation while outcome is uncertain. Success, failure, interruption, retained output and replay rejection pass; diagnostics retain their 120-second bound. Seven installer tests and full scaffold pass. Native M installation remains unexecuted and requires the new binding/approval. |
| P4-W-016 | Resolved | Retained M command requested four listeners, contradicting the existing two-listener contract. Local exact-argument check reproduces rejection; the future candidate selects the fixed .50/IPv6 addresses only, retaining poller restrictions. Preserve the original sealed command; bind the corrected arguments in the continuation. Native listener and independent polling acceptance remain required. |
| P4-W-017 | Resolved | V3 installed the signed libsocket6-perl prerequisite; native Socket6 import, fixed IPv4/IPv6 listeners and both-family logins passed. The separate authenticated-dashboard OOM failure is P4-W-018; overall foundation acceptance remains open. |
| P4-W-018 | Resolved | V3 authenticated dashboard exceeded the inherited small-host Webmin cap and restarted twice. Aaron limits Webmin memory caps to hosts with at most 1 GiB RAM. Shared owner publication/startup/acceptance now select by current RAM facts; local checks do not prove dashboard capacity. Whole-procedure reassessment retained prior cache/stdin/setup/dependency failures and identified startup-only acceptance plus inherited host policy as the remaining common assumption gap. V4 binds shared RAM selection and a separate finish phase; it rejects login-only confirmation, service-generation changes and native failures without replaying completed packages or scan. Post-browser admission is locally corrected: managed settings replace pristine-file assumptions, safe root:bin metadata is preserved, and unrelated cache entries are untouched. Thirteen owner tests and nine setup scenarios pass; remaining continuation transitions still require qualification. Remaining live questions are current admission, actual dashboard behavior and the untouched Munin package/plugin/master path. Close with a bound correction, full authenticated console over both families and no new OOM/restart events, then remaining Munin acceptance. Prior attempts remain consumed; do not replay completed packages or scan. **December 1 closure:** V9 native uncapped startup, full canonical-hostname dashboard/refresh and independent fixed-family HTTP passed under the corrected P4-W-022 contract. Same process/activation, zero restarts/OOM, and remaining Munin acceptance passed. This closes the small-host-cap defect without claiming separate authenticated family sessions. |
| P4-W-019 | Resolved | Whole-procedure preparation corrected post-browser pristine-state assumptions, Munin absolute-filename instructions and duplicate recovery selection. V5 binds current owner sources, managed-key/metadata admission, actual backup/readback and drift rejection, current-operation boot continuity and a mechanical browser-to-Munin gate. Local configuration/resource/browser/setup, Munin selection/output/recovery and source-bound protocol checks pass; all 111 sealed members and prior recovery references verify. The reusable generator now also normalizes direct-cache absolute filenames after manifest digest verification; five preparation/selection and seven installer tests pass. The correction was bound in V6 with 118 verified members; V6 was subsequently consumed at the separate reset/start failure tracked under P4-W-020. V5 remains unchanged. Closure is preparation only: actual dashboard, signed closure/plugin execution and native containment remain live checks under P4-W-018/012. This row records preparation qualification, not current execution status; V4 and V6 remain consumed. |
| P4-W-020 | Resolved | V6 failed on unconditional reset-failed before configuration/startup. Whole-procedure correction now lives in server-configs foundation/ansible/correct-webmin.yaml; reviews supply inputs and freeze owner code instead of adding startup logic. Fresh configure and continuations share Webmin/ansible/start.yaml: reload, record native stopped state/counters, conditional reset before permit, no ignored reset error. Observed old resource limits are distinct from desired policy. Root-owned recovery/readback and configure/accept containment remain. Local task wiring and real Ansible predicate checks, existing browser receipt and Munin selection/recovery tests pass; these do not prove native startup. NTP-COMMISSIONING.md maps remaining browser/Munin handoffs and exact evidence limits. No new simulated host or transaction framework. Native startup/full dashboard and Munin/master acceptance remain unproved; bind the owner path before requesting live execution. V6 inputs, backup/export and prior failures remain unchanged. **December 1 closure:** V9 exercised the shared owner configure/start/browser/Munin sequence successfully on the target. Protected export, final service continuity and cleanup passed; prior V6 failure remains preserved. |
| P4-W-021 | Resolved | V7 passed the [owner provenance/integrity verifier](../../../homelab-server-configs/foundation/scripts/verify-assembly.py) before and after sealing: 104 manifest members, exact source digests and archive, qualification/ledger records and retained recovery references. The browser gate and fixed-source streamed probe are now owner files, not operation-only programs; embedded probe module bytes match current owners. Review command blocks invoke bound files/native commands with declared parameters. Frozen regressions and syntax checks passed; one scanner match is a verified public-keyring digest, not a credential. This closes assembly preparation only, not live acceptance. V7 was subsequently executed and contained at browser acceptance; P4-W-022 records the session/transport contract correction. P4-W-020/018/012 retain native obligations. |
| P4-W-022 | Resolved | Owner browser-accept now requires the exact canonical URL, full dashboard and normal-refresh confirmation, then independently runs check-direct-transport.py on the management controller before native health/boot/PID checks. The helper verifies current family DNS results, pins curl to each configured address with the hostname preserved, disables proxies/config/redirect following, bounds each command and retains peer/status/redirect/failure evidence without credentials or bodies. The receipt gate requires matching hostname and both successful transport observations; no per-family authenticated-session claim is made. [Local qualification](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-webmin-browser-contract-20261201-v1/qualification.json) passes real loopback IPv4/IPv6 curl, denied redirect/DNS, receipt rejection and five actual Ansible decision cases with explicit native-result substitutions; imported-task syntax passes with the owner temp wrapper. Target DNS/routes and fresh canonical login remain native admission/acceptance obligations. Bind current owner files and qualify assembly before execution; V7 criteria/results remain unchanged. V8 assembles the owner correction/finish/gate with updated expected publication hashes, controller admission commands and V7 recovery references. Ten frozen regressions and three phase syntax checks pass; native acceptance remains open. V8 subsequently stopped before target contact on the independent DNS prerequisite; P4-W-023 tracks that missing input.  V9 was [sealed before execution](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-foundation-continuation-20261201-v9/review.md) after the DNS prerequisite passed. All owner bytes are unchanged; local inventory pins the identical key within this bundle, operation paths are renewed, and DNS/recovery records are digest-bound. Current-path syntax and owner provenance/complete-archive verification pass; previous local regression evidence is retained, not reported as new native proof. Fresh browser/transport/continuity and Munin acceptance remain open. **December 1 closure:** V9 completed current DNS/fixed-family transport, fresh canonical full-dashboard/refresh confirmation and native same-generation health, followed by successful Munin acceptance. V7 criteria and consumed V8 remain preserved. Operation consumed; no per-family authenticated-session claim. |
| P4-W-023 | Resolved | [Approved DNS operation completed](/home/aaron/code/.local-evidence/homelab-dns/current/phase4-ntp-aaaa-20261201-v1/outcome.md) December 1: exact additive primary AAAA/PTR published on .54 then .53; full Unbound and Pi-hole DNS restarts, fresh operation boot continuity, paired local/public resolver and linked DNS/Proxy VIP/service checks passed. Ordinary workstation A/AAAA/PTR and getent both families passed without overrides/repeats. One intermediate dig failure converged within the approved gate; exact query/cause remain unestablished and retained. Operation consumed, no rollback exercised; protected per-node backups remain. DNS prerequisite closure does not accept Webmin/foundation, replay V8 or unpause Kuma. |
| P4-W-005 | Resolved | Independent client no longer uses server Debian 13/aarch64 admission. It requires the named Linux host and the bound checker, observed source addresses, nonce and fresh results. Local contract tests pass; actual dual-stack/mDNS reachability remains an inspection input. P4-AC-03. |
| P4-W-006 | Deferred | Codebase Memory was stale because this parent-workspace session did not own the repository watch; refreshed November 30 and verified source coverage. Installed 0.12.1 supports only session-root watches despite auto_watch/watcher_enabled being true. Aaron chose stable CBM plus explicit refreshes until a supporting release. At the next CBM update, qualify multi-repository watch ownership before enabling it; agent maintains freshness meanwhile. |
| P4-W-007 | Open | Network-owner Phase 6 follow-up: Aaron confirms IPv6 redirection is absent and required before project closeout. Prepare and separately authorize IPv6 source/target policy, server exemptions, recovery and real redirected-client verification. Immediate J1 IPv4 handover remains separate. Aaron dispositions 10.1.3.1 as a client: retain redirect membership, remove the server-list exception in the reviewed network correction, and verify effective upstream denial plus J1/J2 upstream continuity. IPv4 exemption removal and observed redirected traffic passed under P4-W-009; IPv6 implementation remains pending. |

| P4-W-008 | Resolved | Reassessed transfer measurement failures together: UI lacked translated tuples; broad capture admitted repeated appliance traffic; client Python invocation was not ready. V1 proves ordinary forward DNAT; reply path remains unresolved and no controlled query ran. V2 stages/verifies the complete query before capture, narrows to Volumio and adds J1 route/packet evidence. Local setup/cleanup and collision checks pass; retained 128-record predicate selects six Volumio records, excludes 122 appliance records; three probe cases pass. V2 consumed after native admission found J1 tcpdump unavailable; no setup/capture/query or cleanup. Direct J1-to-Volumio route observed, but no reply evidence. Volumio inspection consumed: login-path tcpdump missing, sudo requires password; no capture/query/install. Reply-source query now locally qualified with four contract cases and a real alternate-loopback-sender test; exact direct-SSH/compile readiness and gateway coordination reviewed. Observation completed with matching reply from J1 actual address and gateway UNREPLIED state; same-LAN asymmetric return established for Volumio. No privileged Volumio operation or staging. Operator passwordless-sudo update is retained separately. Measurement closure is met; network repair remains P4-W-009, with no live repair authority. P4-AC-06. |

| P4-W-009 | Resolved | November 30 J1-first correction completed against the captured persistent baseline: exact SNAT companion, UDP-only existing redirect and removal of client 10.1.3.1 from server exemption. Two Volumio nonce/reply-source/conntrack checks and 48 ordinary client exchanges across 15 minutes passed; zero observed bypass, KoD or kernel drops. Final API/native semantics and J1 health passed. Original all-zone baseline failure is preserved. Comparison sequencing deviation is recorded: probe1 launched before generated comments/hash-seed differences were reconciled; protected semantics were subsequently verified before further mutations. Live rollback was not exercised. Consumed operation; no replay. Later J2 handover remains P4-W-002/004; IPv6 P4-W-007 remains separate. P4-AC-06. |

| P4-W-010 | In progress | Shutdown/rebuild draft binds exact J1 host/NTP monitor IDs, endpoint/type and prior-state capture; sequential pause with independent reload/readback before shutdown; partial-pause cancellation restoration; prior-state resume and fresh successful heartbeats after rebuild/fallback. Aaron reports host ID 14 (Host: j1-svntp) and NTP ID 3, both UP; exact endpoint/type, polling interval and active/paused readback remain admission inputs. Window 1 started December 1 at 10:17 a.m. CST; Aaron approved fail-forward on schedule expiry and maintenance review at j2-svntp production acceptance. Window 2 starts when ready; retain three-hour forward cutoffs and four-hour attended bounds, safety containment and hourly checkpoints. Both monitor endpoints/types and intervals are recorded; Aaron confirmed sequential pause/readback for #14/#3 before the accepted old-host shutdown command. J2 and unrelated monitoring remain active; restore only the original two states at the approved acceptance/recovery checkpoint. P4-AC-05. |

| P4-W-011 | Resolved | Existing network publication helper qualified for the exact two-address handover and repaired-baseline inverse. Both forward/inverse response-loss states, no replay, protected drift, exact/late deadline and partial evidence pass; 18 tests pass with local and complete retained inputs. Pre-commit/CI coverage added. V3 native paired handover and readbacks completed November 30 under P4-W-002; conditional live rollback was not exercised. The operation is consumed. P4-AC-01/06. |
| P4-W-012 | In progress | Foundation-first owner binding identified real fresh-host gaps: current foundation tasks assume existing vendor/kernel/watchdog state, and Munin's installer requires active NTP and an obsolete five-plugin selection while the canonical profile now has 29 generic plugins. Bind a pre-NTP baseline and later NTP integration without replaying pilot installers. Owner installation/configuration/verification/recovery matrix is in foundation/docs/NTP-COMMISSIONING.md. Task scratch `/home/aaron/code/.local-workspaces/phase4-package-qualification-20261201` was owned by this preparation and removed after verified package/key/script and test-input export; the immutable package cache is retained. The new owner renderer separates all 29 generic readers from the four NTP readers and handles package wildcard instances; two selection tests and the full scaffold pass. The existing installer now has an explicit ntp-foundation path protecting bootstrap time service. Native isolated systemd success and configured-failure cases pass, including dual-stack protocol and policy restoration/containment; both test containers were removed. The signed Webmin 2.680 candidate and native allow-list parser are bound locally. Eight localhost cases also qualify the actual fresh vendor-policy predicates. Final source review also found that boot-pair restore needed an ownership check; the helper now rejects bytes outside the saved/candidate pair before any restoration. Final qualification scratch `/home/aaron/code/.local-workspaces/phase4-final-qualification-20261201` was removed after verified receipt/input export; the sealed archive matches all 53 selected owner source files. The coordinated review now binds exact signed runtime dependency resolution, source publication, foundation phases, the Munin spec producer/apply/recovery path and native activation/recovery commands. Local qualification is complete for this scope; real fresh-image package/receiver/service results remain admission and acceptance checks. Later NTP-dependent integration is explicitly separate from core qualification. This does not establish ARM target plugin fitness or fleet acceptance. P4-AC-02–06. **December 1 baseline acceptance:** V9 installed the signed 15-package closure through the owner entrypoint and passed all 29 generic plugins on both fixed-source master paths. Foundation baseline is accepted; later NTP-dependent integration remains open with core work under P4-W-004. |
| P4-W-013 | Resolved | December 1: Aaron cancelled Caddy onboarding and the webmin-ntp alias; approved direct HTTP at ntp.local.theama.co:10000 for replacement j2-svntp as a host-specific exception. Bind the owner direct-listener profile, trusted-LAN access restrictions, existing-name resolution, authenticated browser checks and configuration restoration. The owner now selects j2-svntp-lan-http explicitly; existing loopback remains the default. Eight managed-key tests pass, including the real candidate and verify CLI; the actual 2.680 allow-list parser passes allowed/denied address cases locally; native listener enforcement and browser/denial checks remain unproved. No Caddy/proxy DNS change or target contact. P4-AC-02/06. **December 1 closure:** V9 passed the selected direct-LAN profile startup, canonical full-dashboard/refresh and independent IPv4/IPv6 transport/native continuity checks. No Caddy onboarding occurred. Local denial coverage is not promoted to a new live denied-client test. |

## Separate rollout and reproducibility work

- **Phase 3A:** current J2 tuning accepted; optional experiments deferred to
  [future optimizations](FUTURE-OPTIMIZATIONS.md). AB-W-003 reusable-input
  reconciliation is complete; do not copy J2-specific hardware/address values.
- **Phase 3B:** permanent dashboard accepted November 30 with retained
  limitations. Master reboot persistence is separately deferred under AB-W-022.
- **Phase 4:** the [readiness/rebuild proposal](PHASE4-PROPOSAL.md) is prepared.
  Native second-host build, recovery and reboot acceptance remain unproved.
  Shared antenna power and interim DNAT continuity must precede primary outage.
- **Phase 5:** remaining primary/SRV DNS requirements stay separate; accepted
  standby A/AAAA/PTR deployment does not close the whole phase.
- **Phases 6–8:** remaining network policy, both-node inventory, end-to-end
  acceptance and final observation follow their governing plan requirements.

No live operation is authorized by this preparation. Each target/owner scope
requires its applicable execution approval; accepted earlier operations cannot
be replayed.

## Historical handoff notes — superseded

The retained narrative below describes earlier preparation and execution states.
Its “next”, “pending”, “current” and “unexecuted” statements apply to those stages,
not to today's queue. Use only the current action and registers above for status.
Later accepted outcomes supersede earlier holds; failed and consumed operations
remain preserved and must not be replayed. Do not append new handoffs here.

The [October 28 observation outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/post-update-observation-20261028-v1/outcome.md)
accepts 31 on-time samples over the scheduled 30-minute window, both client
families at start/end, and one Windows-native discovery capture. Maximum absolute
selected offset/jitter were 0.096152/0.036947 ms. Boot, service identity, protected
configuration and watchdog ownership/policy remained unchanged; no new
error-priority record appeared. The known WSL discovery limitation is recorded
with Aaron's Windows-stack amendment. OBS-06 initial invocation/schedule is now
observed successfully; OBS-05 four-week recurrence remains open.

**OBS-09 stopped; the 48-hour window is incomplete.** The November 9 runner
stopped at **12:38:48 p.m. CST**, after six recorded slots, on `client source
changed`. The failing slot retained valid PPS/stratum-1/leap-0 responses on both
families; node/master boot identities and protected hashes matched entry.
See the [terminal record](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1-run/terminal.json)
and [error](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-observation-20261109-v1-run/observe-error.json).
No completion record exists. Do not replay this consumed operation.

On November 24 Aaron reported rebooting the operator workstation and selected
**J1-SVMF**, the existing Munin master, to host the next observation and independent
client probes. The retained captures establish IPv6 source change, not its exact
mechanism or temporal relation to that reboot. Do not claim an NTP outage.

The November 24 readiness v1 inspection failed during helper import on J1-SVMF
before any collector output; j2 was not contacted. This was a wrapper defect,
not a target readiness finding. The [failed outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-controller-readiness-20261124-v1-run/outcome.md)
is retained. The correction sets module filenames and qualifies the actual
payload locally; v2 keeps the same targets, expiry and read-only effects.

The [v2 readiness inspection completed](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-controller-readiness-20261124-v2-run/outcome.md)
on November 24 at 2:50:15 p.m. CST. Both targets completed all scoped reads with
stable admitted identities. J1-SVMF binds fixed sources `10.1.3.83` and
`fd36:5aa8:6971:1::83`; routes to j2 use `eth0` on both families. Native
systemd/tools and local Munin cache metadata are available. Use
`/usr/sbin/runuser`, not the absent `/usr/bin/runuser`.

No outbound key was found in the inspected master root/pi SSH directories;
the node's inspected authorized-key file contains the workstation key only.
This is not evidence of keys elsewhere or proof of onward authentication.
The node host-key fingerprint matches pinned trust. No credentials, policies,
services or observation schedules were changed.

The [October 29 recovery outcome](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261029-v1/outcome.md)
retains all original verdicts: boot/network 50.643 seconds; usable native and
both-family NTP 119.119 seconds; convergence 882.997 seconds; stability 1801.631
seconds, all 31 samples passing. Maximum sample gap was 61.895 seconds and stable
maximum absolute PPS offset/jitter were 0.083960/0.126770 ms. Final configuration,
native executables, watchdog policy, network and client-denial checks passed.
These are retained observations, not a new live health check.

Aaron witnessed SysRq-triggered panic text and reported no manual intervention.
His approximately five-second reset interval remains an untimed visual estimate;
the acceptance addendum does not rewrite it or the consumed operation. Earlier
pending-acceptance language in historical outcomes records their original status.
OBS-02/D1–D5, bounded OBS-04, observed OBS-06 and final production gates remain.

The [v2 addendum](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-panic-recovery-20261028-v2/acceptance-contract-addendum.md)
records Aaron's acceptance of the observed 41.5-second boot/network return.
Early NTP availability remains unproved because client probes were suppressed
by failed precision. The old five-minute precision failures remain historical
results; they do not establish an availability outage. The new convergence
budget and stability interval were not observed. Reset attribution is still
inconclusive. Retain the original outcome, operator hold and missing-evidence
limits. No new panic or live observation is authorized. Preserve OBS-02/D1–D5,
bounded OBS-04, observed OBS-06 and final Phase 3 requirements.

The [v5 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v5/outcome.md)
records all 22 approved upgrades completed at 12:51:57 CDT on October 27, clean
dpkg/exact inventory, unchanged protected files and verified generated initramfs.
The ALSA override passed native verification; its old errors are absent after the
single reboot. The new boot is `7b4ab07a-e87f-4237-8755-d84d9f6471a9` on the unchanged
6.18.50+rpt-rpi-v8 kernel. Package maintenance and ALSA correction are accepted
within this scope; broader recovery/Phase 3 acceptance remains limited below.

Both fixed-address clients returned PPS/stratum-1/leap-0 within about 99 seconds.
At +5 minutes, selected offset/jitter failed the configured 5 ms/1 ms limits
(15.1021 ms / 18.0712 ms). At +30 minutes, 13:25:56 CDT, both passed
(-2.0126 ms / 0.0630 ms), with services and watchdog healthy in the captures.
The original five-minute precision check failed; precision now has the separate
accepted convergence budget. Continuous timing stability remains unestablished. Aaron confirmed transport CRITICAL/OK, both-field timing CRITICAL
and later jitter-only CRITICAL, followed by timing OK reported at 13:20 CDT.
The October 27 timer listing alone did not establish success. The October 28
observation subsequently confirmed the 13:25:27 service result, native no-op
journal, valid retained leapfile and recurrence schedule, satisfying OBS-06.

**Maintenance controls:** owned inherited EEPROM inhibition and all four APT masks
were removed after initial post-boot checks. Original APT timers are active/enabled;
normal EEPROM policy resumes for later boots. No firmware flash was performed.
All consumed stages/backups and complete evidence remain. The controller receipt
records a procedural deviation: approved read-only preflight preceded receipt
creation after an incorrect local manifest-count check; complete verification
passed before mutation. Earlier unexecuted and controls-held wording is historical.
No stage may be replayed. OBS-02/D1–D5 and bounded OBS-04 remain unchanged.

The [v3 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v3/outcome.md)
records a consumed attempt held before containment: `/usr/sbin/ss` was absent,
so baseline health exited 127. No package update, controls, ALSA publication,
reboot or retry occurred. Its stage, frozen archive and partial logs remain intact;
v4 verifies it as retained data and creates a different stage. Do not replay v3.
V3 verified v2 cleanup, original timers, unchanged boot/kernel, protected inputs,
backup and the exact native 22-upgrade simulation. Its dual-stack client probes
passed; its full baseline health was incomplete. Earlier unexecuted wording is
historical. The [native runbook](MAINTENANCE-NATIVE-RUNBOOK.md) retains the gates.

The approved [v2 attempt](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v2/outcome.md)
verified the independent 13-file backup, passed both preflights, native package
simulation and ALSA parsing, then stopped before package intent. The query returned
`Conditions=[unprintable]`; the guard could not establish the EEPROM condition.
This is not proof that the inhibit was absent. Cleanup reported owned controls
removed, with successful reload and APT timer starts; final unit/path/health state
was not independently captured. No packages installed, ALSA override, reboot or
retry occurred. The root-owned stage/backups remain; the consumed runner rejects
that existing root and must not be replayed. All 130 exported evidence files were
hash-verified. Earlier v2 sealed/unexecuted wording is historical.

The approved [v1 update attempt](/home/aaron/code/.local-evidence/homelab-ntp/current/base-os-update-20261027-v1/outcome.md)
stopped during its read-only preflight on October 27. It incorrectly required
standalone gpsd.service to be active; the sealed baseline already records it as
not-found/inactive. This is a runner qualification defect, not proof of GPSD failure.
The receipt is consumed. No package-stage connection, backup export, package change,
EEPROM/APT control installation, ALSA override, reboot or retry occurred. Partial
collector data was not exported; the traceback alone does not establish current
complete health. Earlier sealed/unexecuted wording is historical.

The [earlier procedure](MAINTENANCE-UPDATE-EXECUTION.md) remains the record of the
consumed pre-reboot scope. The consolidated plan replaces that mandatory split;
the [recovery contract](EEPROM-MAINTENANCE-CONTAINMENT.md) retains the firmware and
backup boundaries. Generated artifacts and native logs must pass reviewed criteria
before the proposed same-scope reboot.
Old-card address 10.1.0.51 and hostname j1-svntp1 remain exclusive-replacement facts.
OBS-02/D1–D5 and bounded OBS-04 unchanged; base OS/ALSA maintenance accepted
within v5 scope, delayed precision recovery retained, panic/OBS-09 held.
Any future executable panic stage must retain one panic with unchanged PID 1
ownership, independent reset attribution and bounded attended recovery. Apply the
revised separate boot/network, availability, convergence and stability contract;
the former combined 300-second precision gate and 45-minute cap are not the
current acceptance design. Qualify observer changes before sealing. Fresh
operator conditions, durable receipts and final operator acceptance remain
required. No notification or broad discovery is added.

The [debugger snapshot](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-debugger-inputs-20261026-v1/outcome.md)
passed October 26 at 13:35:55 CDT. Configured debugger transport is resolved for
that snapshot; fresh preflight remains required. Existing volatile journals and
empty pstore cannot be assumed to preserve the reset. Do not enable persistence
or replay consumed inspections. The [pilot contract](../../../homelab-server-configs/watchdog/docs/PILOT-RECOVERY-CONTRACT.md)
links the new design. Earlier executable panic attempts are consumed; no panic review is currently awaiting execution.

The October 26 [accepted ownership capture](/home/aaron/code/.local-evidence/homelab-ntp/current/watchdog-ownership-20261026-v1/outcome.md)
found PID 1/systemd holding watchdog0 with matching 1min/2min effective/vendor
settings. Preserve that owner. The historical daemon install, load thresholds,
15-second timeout and sendmail symlink were reference inputs only.

Trigger implementation and local guard qualification are complete. Native
attribution, service availability and precision/stability remain separate gates.
No trigger, reset, target contact or final observation is approved by preparation.
The prior inspection receipt remains consumed. The j2-specific operator confirmation
is now recorded separately from historical svmf console access.

The [Phase 3 reconciliation](PHASE3-PREREQUISITE-RECONCILIATION.md) records
requirements and remaining decisions. Duration, five-minute cadence, detailed tolerances,
completeness, gap/reset rules and handoff are approved. OBS-09 has not started;
no blanket prerequisite deferral is approved. The approved inspection is consumed;
further target contact requires its own scoped review and approval.

OBS-04's controlled cron-originated route is accepted after
the approved one-use test and Aaron's matching AppriseAPP receipt at 18:43 CDT
on October 24. The [reviewed outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs04-cron-failure-delivery-test-20261024-v2/outcome.md)
binds the execution archive, cron ancestry/journal, expected failure status,
single marker release and operator receipt.

The authored test entry was removed at 18:44:16 CDT; terminal observation at
18:44:17 confirmed absence and unchanged running cron/NTP/Munin identities.
No retry occurred; the one-use receipt is consumed and private stage evidence
is retained. Exact SMTP response/mailer exit were not captured; downstream
receipt establishes this delivered route. Full diagnostic delivery, scanner
crashes, all provider fanout and sustained reliability remain unproved. See the
[procedure](OBS04-CRON-FAILURE.md) for the bounded acceptance and historical design.
Qualified OBS-02/D1–D5, other baseline gates and final observation remain
unchanged. This checkpoint authorizes no extra target contact, reboot, cleanup,
notification or final-window start.

The approved +48h node/master stages executed once on October 24 within their
validity windows, node first. Their bounded closing snapshots are accepted:

1. [Node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-48h-node-20261023-v1/outcome.md):
   captured **16:28:46.479 CDT**, 48h 20m 18.313s after original t0 and
   20m 18.313s late against +48h. Protected files and NTP identity match t0;
   within-capture continuity, four active streams with writable ntpd descriptors,
   storage floors, exact 33-plugin selection and fresh genuine maintenance
   records pass. Changed Munin invocation is consistent with expected overnight
   restarts and remained active/stable within capture.
2. [Master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-48h-master-20261023-v1/outcome.md):
   captured **16:30:42.149 CDT**, with exact reviewed node proof/runtime binding
   and stable protected continuity. Selected RRDs are fresh; nine native graph
   configurations decode and thresholded states are `ok`. Existing completed
   cycles began at 16:15:02, 16:20:01 and 16:25:01; these are not three new cycles
   after the closing node sample. Contact/submission status is unchanged.

The endpoint-observed window is 174,018.313 seconds. Growth from t0 is 878,135
logical bytes and 921,600 allocated bytes, with six new daily stream inodes.
Since the +24h sample, growth is 428,320 logical bytes and 454,656 allocated
bytes, with three new daily stream inodes. No endpoint removal/shrinkage is
observed; unseen transient activity remains unexcluded.

The agreed formula, applied conditionally to endpoint-observed rates, gives
**29,073,408 block-rounded bytes (27.727 MiB) and 256 inodes** for 31 days.
Additional statistics capacity is subtracted from current availability without
assuming future cleanup. This statistics-only scenario leaves about 106.267 GiB
available and preserves the 10 GiB/5% floors before any selected allowance for
other consumers. Aaron subsequently adopted an additional 10 GiB and 386,433
inodes (5% of total) as other-consumer planning reserves under D3. The accepted
conditional scenario leaves about 96.267 GiB and 93.399% of inodes available.
Reserve sufficiency remains unmeasured; doubling observed growth does not
establish an unseen event-burst bound or an unconditional filesystem budget.

Original t0 remains October 22 at 16:08:28.166 CDT. Every planned follow-up was
late; no punctual cadence or lateness tolerance is retroactively accepted.
Quiet event-driven protostats and bounded descriptor-scan races remain recorded.
All t0/+6h/+24h/+48h execution receipts are consumed and frozen archives remain
unchanged. No target mutation, forced collection, plugin/job/limits invocation,
notification or retry occurred. The conditional assessment is bound by hash in
the master outcome; its arithmetic inputs are bound to retained captures.

The approved +24h node/master stages executed once on October 23, node first.
Their bounded daily snapshots are accepted with lateness:

1. [Node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-24h-node-20261023-v1/outcome.md):
   captured **16:52:11.963 CDT**, 24h 43m 43.797s after t0 and 43m 43.797s late
   against +24h. Protected files and NTP identity match t0; Munin invocation
   matches the morning sample. Within-capture continuity, four active streams
   with writable ntpd descriptors, storage floors, exact 33-plugin selection
   and valid fresh maintenance records pass.
2. [Master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-24h-master-20261023-v1/outcome.md):
   captured **16:54:18.646 CDT**, with exact reviewed node proof/runtime-context
   binding and stable protected continuity. Selected RRDs are present and fresh;
   nine graph configurations decode and thresholded native states are `ok`.
   Existing completed cycles began at 16:40:01, 16:45:01 and 16:50:02; these are
   not three cycles after the node sample. Contact/submission status is unchanged.

Endpoint comparisons record 449,815 logical bytes and 466,944 allocated bytes
of growth from t0, including three new daily stream inodes. Since the morning
sample, growth is 128,141 logical bytes and 126,976 allocated bytes, with no
additional observed inodes. Neither interval shows endpoint removal/shrinkage.
These are endpoint-observed sums; unseen transient file activity is not
excluded, and no complete gross-growth or storage budget is accepted. Quiet
event-driven protostats and the bounded descriptor-scan race remain recorded.

Punctual +6h and +24h coverage remain unaccepted; no lateness tolerance is
invented. T0 and the +48h deadline are unchanged. No target mutation, forced
collection, plugin/job/limits invocation, notification or retry occurred. All
executed archives and the exact master-bound node outcomes remain preserved.

Both approved +6h stages executed once on October 23 and their complete late
snapshots are accepted as bounded observations:

1. [Node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-6h-node-20261022-v1/outcome.md):
   captured **09:51:32.482 CDT**, 17h 43m 04.316s after t0 and 11h 43m 04.316s
   late against +6h. NTP service/writer and protected file identities are
   unchanged; within-capture continuity, active streams, writable descriptors,
   storage floors, exact 33-plugin selection and fresh genuine job records pass.
   Endpoint comparison records 321,674 logical bytes and 339,968 allocated
   bytes of growth, three new daily stream inodes, and no observed endpoint
   removal/shrinkage. These are endpoint observations; unseen transient file
   activity is not excluded and no complete gross-growth budget is accepted.
2. [Master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-6h-master-20261022-v1/outcome.md):
   captured **09:55:27.919 CDT** with exact reviewed late-node proof binding and
   stable protected continuity. Selected RRDs are present and fresh; nine graph
   configurations decode and thresholded native states are `ok`. Existing
   completed cycles began at 09:40:01, 09:45:01 and 09:50:02; these are not three
   cycles after the node checkpoint. Contact/submission status is unchanged.

Aaron confirms expected overnight Munin restarts. The
[operator disposition](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-6h-node-20261022-v1/restart-disposition.md)
explains the changed Munin-node invocation since t0; the service was active and
stable within this capture. No additional restart diagnostic is required for
that expected change. This addendum preserves the node outcome bytes already
bound into the master runtime proof.

The intended +6h time was missed. No lateness tolerance is invented: punctual
+6h coverage remains unaccepted, while these late snapshots provide useful
observations. Keep the original t0 and +24h/+48h deadlines. No target mutation,
forced collection, plugin/job/limits invocation, notification or retry occurred.

Approved t0 v2 node and master inspections completed once and their reviewed
baselines are accepted:

1. [Node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-t0-node-20261022-v2/outcome.md):
   t0 is **October 22, 2026, at 16:08:28.166 CDT** (21:08:28.166 UTC), epoch
   1792703308.1661916. All four active streams have matching writable ntpd
   descriptors; exact 33-plugin selection, storage floors and protected
   continuity pass. A transient process descriptor race is retained; relevant
   writer identities match across both scans. Event-driven protostats remains
   quiet with its active inode held writable.
2. [Master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-growth-t0-master-20261022-v2/outcome.md):
   exact node context and protected continuity pass. All selected RRD files are
   present; nine selected graph configurations decode and thresholded native
   states are `ok`. Three completed scheduled cycles predate t0 and count only
   as baseline context. Committed contacts and successful submission status
   remain unchanged; this observation establishes no new delivery.

The selected [contract](PRODUCTION-OBSERVATION-CONTRACT.md) remains 48 hours at
t0/+6h/+24h/+48h, with 31 days at twice peak daily-equivalent gross growth plus
active-file allowance and unchanged 10 GiB/5% floors. Remaining checkpoints:

| Checkpoint | Due/sample time in America/Chicago |
| --- | --- |
| +6h (late snapshots) | October 23, 2026, 09:51:32 node / 09:55:27 master; intended time was October 22 at 22:08:28 |
| +24h (late snapshots) | October 23, 2026, 16:52:11 node / 16:54:18 master; intended time was 16:08:28 |
| +48h (late closing snapshots) | October 24, 2026, 16:28:46 node / 16:30:42 master; intended time was 16:08:28 |

T0 and the bounded late snapshots are accepted. Aaron accepted the qualified
growth baseline and conditional storage budget under D1–D5 on October 24;
punctual +6h/+24h/+48h coverage and a measured gross-growth upper bound are not
claimed. Later samples require fresh reviews and execution approvals. T0, +6h, +24h and +48h receipts are consumed; original
frozen archives remain unchanged. Failed node t0 v1 and unexecuted master t0 v1
remain preserved. The separate OBS-09 duration and detailed criteria
are approved in its dedicated contract.

Coverage reconciliation preserves accepted expanded metrics, canonical IPv4
source attribution, dual-family transport/dashboard evidence and delivered
contacts. October 28–29 node network evidence and the accepted watchdog exception
supersede earlier missing-evidence handoffs. Representative client/access coverage,
master persistence disposition, hardware/power and final inventory remain explicit.
The separately agreed OBS-09 48-hour window does not alter OBS-02; its detailed
criteria are approved. OBS-05 has its bounded phase-gate deferral. Phase 3B
ntpviz and Phase 8 remain separate. The bounded mail follow-up below stays accepted.

The approved [mail observation](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-contact-mail-observation-20261022-v1/outcome.md)
completed once at 15:07:04 CDT on October 22. Protected boot/services/files and
committed config/helper/gate/marker continuity passed; effective includes are
empty. Status is valid, unchanged during capture and successful, with last
attempt at 14:50:15. The status schema has no message identity, so exact writer
attribution is not accepted from timestamp correlation alone. No suppression
record exists; this optional-file absence is not a failure.

Native transport mail sample is 1 at 15:05:13, matching RRD lastupdate; native
limits state is `ok`. Genuine completed cycles began at 14:50:02, 14:55:01 and
15:00:01. The RRD retains the earlier zero, fractional recovery interval and
later one-valued intervals. These five-minute AVERAGE values are consolidated,
not individual raw fetches. Native current-state/collection acceptance is
bounded to this capture and does not establish long-term reliability.

Operator Mailrise/Apprise excerpts establish partial delivery during the initial
failure: Discord and Mailgun reported success while Pushover ALL_DEVICES had a
connection error, yielding API 424 and the retained SMTP 450 result. Later
requests reported all three services successful with HTTP 200. The underlying
Pushover connection cause and exact later per-message mapping remain unproven.
No notification retry, forced collection/evaluation, status reset, HTTP request,
container/provider inspection or mutation occurred. Contacts remain enabled;
the observation receipt is consumed and must not be replayed.

[Activation v3](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-contacts-activate-20261022-v3/outcome.md)
executed once, committed and reconciled the repository. All twelve verified
pre/post HTTPS checks passed. Gated notifications are now enabled for the eight
explicit j2 NTP graphs and J1-SVMF transport; global/j2 defaults remain none.
The proof-preserving successor passed sixteen native contact cases and 28 limits
cases with all seven pinned native module hashes. The diagnostic and rejected
activation v2 remain consumed; do not replay them or the accepted successor.

The approved [problem v2](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-contacts-problem-20261022-v2/outcome.md)
was attempted once. SMTP returned `450 failed to send notification` and genuine
failure status was recorded. Aaron supplied the exact downstream Apprise problem
notification, confirming delivery despite submission failure. Both facts remain
recorded; the failed result was not rewritten or retried.

After that exact operator confirmation, the approved
[recovery v2](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-contacts-recovery-20261022-v2/outcome.md)
was submitted once successfully and recorded genuine success status. Aaron also
supplied its exact downstream notification. Both confirmations bind the sealed
message, archive and consumed receipt. All three execution stages are consumed.

Aaron additionally supplied an automatic `Munin CRITICAL: J1-SVMF/ntp_transport_j2`
notification identifying critical field `mail`, followed by the automatic
`Munin OK: J1-SVMF/ntp_transport_j2` notification with no warning, critical or
unknown fields. Both downstream receipts are operator-confirmed. This establishes
an observed automatic CRITICAL-to-OK notification sequence. The separate
read-only observation above now accepts fresh native mail/current limits state
and the retained consolidated failure/recovery history.
The [contact procedure](../../../homelab-monitoring-observability/Munin/docs/ntp-contact-reviews.md)
keeps SMTP status, downstream confirmation and genuine scheduled use distinct.
The timing-reader correction committed
and reconciled at 11:35:57 CDT on October 22; master acceptance passed at 11:54:45.
Consumed operations:
[node reader correction + companion master checks](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-timing-20261022-v2/review.md)
/ [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-timing-20261022-v2/sealing.json:1),
then the [read-only master acceptance](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-timing-master-acceptance-20261022-v1/review.md)
/ [SHA-256](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-timing-master-acceptance-20261022-v1/sealing.json:1).
Both receipts are consumed; do not replay them. The
[node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-timing-20261022-v2/outcome.md)
accepts all 33 plugins across both complete post-change protocol families and
twelve HTTPS continuity requests. The
[master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-timing-master-acceptance-20261022-v1/outcome.md)
accepts the genuine 11:40/11:45/11:50 CDT cycles, twelve fresh GAUGE RRDs with
three finite post-commit samples each, and ten verified dual-stack HTTPS
resources including both day graphs. Both new timing flags are 1; historical
pre-creation unknowns are preserved. Protected continuity and empty effective
includes passed.
That reader rollout did not install contacts. The separately accepted contact
activation and controlled delivery outcomes are recorded in the current checkpoint.

Guarded qualification passes 17 real native systemd cases, including eight
reader-specific success/recovery, worker/controller-loss, preflight and foreign
file/link/settings cases. Scope checks reject nine broadened/missing-prerequisite
variants. Repeated recovery after restoration does not restart the node again.
The master capture uses the accepted node commit epoch as a separately hashed
runtime context; older collection cannot satisfy it, and later read-only
successors do not require replaying the node change. The
[deployment procedure](../../../homelab-monitoring-observability/Munin/docs/ntp-timing-deployment.md)
records guard, acceptance, reset and restoration boundaries. Unexecuted node v1
was superseded during preparation; use v2 only.

The reader now evaluates inclusive ±5 ms offset and 0–1 ms jitter before native
rounding, exposing `selected_offset_ok`/`selected_jitter_ok` as 1/0/U in
`ntp_health` with critical `1:1`. Existing timing values/names/seconds units remain;
the incorrect native seconds critical directives are removed in production.
This adds two health RRD fields, with the same 33 plugins and graph identities.
The generic metrics remain collected. Contact scope is explicitly eight NTP
limit graphs plus master transport; global and host defaults are `contacts none`,
and the helper accepts only those graph origins.

The [native correction qualification](../../../homelab-monitoring-observability/Munin/docs/ntp-limits-qualification.md)
passes 28 cases using the real 2.0.73 engine with matched module bytes in the
pinned network-disabled image. Correct boundaries, unknown flags, transition
suppression, per-message pipes and actual candidate inheritance passed. Generic
and unrelated-host/unselected-master graphs invoked no contact. SMTP/status
functions were not called. The guarded reader deployment passed complete
dual-stack probes of all 33 plugins and twelve HTTPS continuity requests.
Fresh-field scheduled collection and serving passed the separate master capture.
Contact activation and exact-message delivery remain separately approved stages.

The separately approved [master maintenance outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-maintenance-observation-20261022-v1/outcome.md)
accepted all four maintenance RRDs at 10:28:57 CDT on October 22. Both evidence
fields are 1; both fresh numeric age series agree with the genuine completion
epochs. Each field has six finite 300-second samples. Native scheduled cycles
at 10:10/10:15/10:20 CDT and all ten dual-stack verified HTTPS requests passed,
including both maintenance day PNGs. Protected continuity, empty effective
includes and the four native module hashes passed. Contacts remain disabled.
This receipt is consumed; no replay. No job, parser, update, limits, contact or
service action was invoked. Master maintenance consumption is now accepted
within this bounded capture; corrected alert behavior and delivery remain open.
Retain client coverage, source persistence, sustained four-stream growth/storage
budget and final observation.

Both approved October 22 inspections completed with controller/SSH exit 0 and
unchanged protected continuity. The
[master source outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-canonical-source-20261022-v1/outcome.md)
accepts canonical IPv4 source `10.1.3.83` to `10.1.0.51:4949`: actual sockets,
munin-update ownership, munin-cron/pinned-cron ancestry and native events match
the 09:55 and 10:00 CDT cycles. Transport-plugin sockets were separately
identified. The 360-scan passive capture invoked no collection or probe.

The [producer outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-producer-followup-20261022-v1/outcome.md)
accepts both valid/fresh real rule-specific records at 09:55 CDT: retention
completed October 22 at 00:45:58 CDT and reporting at 05:30:03 CDT. Reporting
matches root cron; retention completion correlates with timer/unit events.
Filtered logrotate events omit verdict labels, so global unit success is not
claimed. The actual protected rule-specific record is independent evidence.
The exact 33-plugin selection passed. Both receipts are consumed; no replay.
No job/message, configuration change or service action was performed.

The approved expanded observations completed with controller/SSH exit 0 and
unchanged protected continuity. The
[node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-expanded-node-observation-20261021-v1/outcome.md)
accepts the exact 33 enabled links, but both genuine success records remain
absent at 19:13:59 CDT on October 21. The
[master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-expanded-master-observation-20261021-v1/outcome.md)
accepts genuine expanded cycles at 19:00/19:05/19:10 CDT, all 56 j2 graphs plus
master transport, 280 fresh RRDs with no missing fields and all 120 verified
dual-stack HTTPS responses. df/df_inode each contain six recent fields. Only
the two missing maintenance ages and disabled mail status are unknown.
These are bounded collection/freshness/serving conclusions, not producer,
source-attribution, limits/delivery or final-observation acceptance. The
[observation procedure](/home/aaron/code/homelab-monitoring-observability/Munin/docs/ntp-expanded-observation.md)
retains scope and reset rules.

All three approved v2 generic expansion stages are committed, accepted and
repository-reconciled: master compatibility, node expansion and master
finalization. The node now selects 29 generic package plugins plus four NTP
readers. Both source-bound warm passes covered all 33 in 7.92/8.06 seconds after
the genuine 305-second interval; NTP health and existing HTTPS continuity passed.
Finalization also passed both expanded protocol families before/after. The later expanded observation above separately accepts scheduled cycles and
graph freshness/serving. Contacts remain
disabled; genuine maintenance records, canonical collector source attribution,
limits/transitions, delivered alerts and all other gates stay open.

The [deployment outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-expanded-20261021-v2/outcome.md)
and [procedure](/home/aaron/code/homelab-monitoring-observability/Munin/docs/ntp-generic-deployment.md)
record all three consumed approvals. Compatibility v1's failed single-link
preflight remains historical; v2 verified and preserved its commissioning proof.
No consumed bundle may replay. Preserve NTP/GPS, ordinary plugin/RRD state and
retained historical proofs; no cleanup or alert activation is implied.

The operator confirmed the main-config stanza move was intentional for human
readability; operational directives were unchanged. Preserve that repository
layout. Production retains its accepted byte hash, so byte-for-byte equality
is not claimed. This is a documented presentation difference, not an unexplained
functional defect or a blocker for these observations. Any future live layout
synchronization belongs to a separately reviewed configuration deployment.

Nine final native Munin/systemd update/recovery cases pass, including
real independent timers, worker/controller loss and preservation of foreign
file/link/proof drift. Master source publication needs no daemon restart. The node
stage pins effective unit/drop-ins/startup permit and includes genuine per-source
diskstats seeding, a 305-second interval, warm IPv4/IPv6 protocol and independent
HTTPS acceptance before commit. Guarded recovery is 600 seconds; no consumed
installer/qualification can replay. The
[v2 native qualification outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-qualification-20261021-v2/outcome.md)
is accepted within its native-workload scope: controller/SSH exit 0, complete
334.20-second capture, all 71 pinned files and both service identities unchanged.
All 33 proposed plugins ran; both NFS counter sets are present and no capability
omission is needed. Individual native config/fetch took 13.14 seconds; three
complete concurrent workloads took 15.50/15.33/15.33 seconds after a genuine
305-second wait, within the existing 25-second budget. All generic warm fields
were numeric; the two genuine maintenance-job ages remain unknown.

Diskstats native state/readback passed as munin mode 0600, with 51 numeric
fields for loop0/mmcblk0/zram0 and four overview families. Temperature, CPU
frequency, both interfaces and NFS worked without new root privileges. Wi-Fi
speed metadata remains unavailable as munin; retain traffic/error counters
without root escalation or radio changes. Only ntp_statistics/jobs retain root.
The isolated qualification stage/state remains retained and must not be copied
into production. Both v1/v2 receipts are consumed; no replay.

Expanded settings and exact old-or-expanded/final-expanded transport candidates
are bound in the
[candidate manifest](../../../homelab-monitoring-observability/Munin/node/profiles/ntp/generic-expansion.candidate-manifest.json).
Offline tests reject partial/superset selections and validate native captured
warm frames, including self-referencing interface CDEFs. The
[coordinated deployment draft](../../../homelab-monitoring-observability/Munin/docs/ntp-generic-deployment.md)
defines exact old/expanded master compatibility, node continuation, restoration
baselines and genuine per-source diskstats warm-up before commit. Native target
qualification bypassed systemd-property simulation: production daemon
confinement, source-bound dual-family polling and scheduled expanded RRD/graph
freshness were subsequently accepted through the guarded v2 stages and expanded
observation. Canonical collector source attribution remains a separate gate. The
[comparison and qualification requirements](../../../homelab-monitoring-observability/Munin/docs/ntp-generic-comparison.md)
map 33 reference graph groups to 29 generic package plugin instances (24 additions),
retaining all four NTP readers. The
[candidate](../../../homelab-monitoring-observability/Munin/node/profiles/ntp/generic-parity.candidate.json)
is retained as definition/provenance; the canonical expanded profile is deployed.

Both approved inventories passed October 21 at 16:30 CDT with controller/SSH
exit 0, complete capture and unchanged continuity:
[node outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-node-inventory-20261021-v1/outcome.md)
and [master outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-generic-master-inventory-20261021-v1/outcome.md).
All four verified index requests passed. Both families and native RRD overview
names agree on the 33 reference groups. The 33 unmatched child filenames were
resolved offline to diskstats device-field series; no reference group was dropped.
At that earlier inventory, the target enabled five generic plus four NTP plugins. Those inventories
ran no plugin/sensor commands or installs and made no service change or reference
node connection; the later v2 qualification ran only the isolated native profile.

All proposed package template names exist in the target's core 2.0.76-5 pool.
V2 confirmed installed source/helper hashes, dependencies, NFS and sensor reads,
native identities/output/state and workload runtime. Keep target interfaces and
device discovery rather than copying reference sda, and preserve radio policy.
Guarded update/recovery passed nine native cases and all three v2 stages
committed/reconciled. Final master transport now requires exactly 33 plugins.
The subsequent expanded observation accepts three scheduled cycles, fresh RRDs
and all selected dual-stack graphs. Original installers and these receipts are
consumed; no replay.

Retain the other acceptance gates. Observe genuine retention/reporting completion after the next scheduled
runs: captured retention timer October 22 at 00:45:39 CDT, configured reporter
October 22 at 05:30 CDT. Allow completion time; do not infer success from the
schedule. A later separately approved read-only capture must inspect each real
record and matching provenance. No job invocation or fabricated record.

The earlier initial-selection [node/producer observation](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-observation-20261021-v1/outcome.md)
and [master observation](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-observation-20261021-v1/outcome.md)
completed October 21 at 16:00 CDT with controller/SSH exit 0, complete captures
and unchanged continuity. Both receipts are consumed; no replay. Both genuine
maintenance records remain absent, with evidence fields 0 and ages unknown.

Native cron/log evidence accepts the three consecutive cycles at 15:45, 15:50
and 15:55 CDT. Both transport fields remain 1; corresponding RRD samples and all
71 last-update timestamps are current. All 40 verified HTTPS checks passed,
including the 16 j2 day graphs and master transport graph over both families.
Sampled NTP health/timing, storage floors and active statistics ages pass; this
is bounded collection/serving acceptance, not longer observation. Maintenance-age
plots have no successful-job values; master mail remains unknown.

Also prepare scoped qualification of actual canonical TCP source attribution
and native limits/contact transitions, then exact-message delivery reviews.
This earlier observation did not activate contacts; see the current checkpoint.
Client refresh/coverage, OBS-02 sustained growth and
budget, persistence, final observation and later mandatory separate-host ntpviz
remain open. The [observation procedure](../../../homelab-monitoring-observability/Munin/docs/ntp-observation.md)
retains evidence/reset rules; a complete capture alone is not overall readiness.

The approved [master commissioning outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-master-commissioning-20261021-v1/outcome.md)
passed October 21 at 15:34:46 CDT. Controller and apply/commit SSH stages exited
0; prepared then committed, recovery timer disarmed, no recovery errors.
Installed CLI and served config/fetch accepted IPv4=1/IPv6=1/mail=U. Only the
master config, transport plugin/settings/link and private operation state were
authored. Munin-node restarted and verified native CGI workers refreshed;
protected Apache/cron/network/package checks passed. All six verified HTTPS
HTML/CSS/existing-PNG requests passed before and after over .83 and ::83.
Existing-graph continuity does not accept new j2 freshness.

The stale cache directive is removed; native direct-RRD defaults are active.
The exact accepted config was privately scanned and atomically synchronized to
the canonical repository mirror at SHA-256
`eefe2d3f0cfa59f65ee76b06e53e8e4ef911e9f6fa169ff8f6140d9e61c11851`.
Receipt consumed; no replay. The [lifecycle](../../../homelab-monitoring-observability/Munin/master/configuration-lifecycle.md)
requires matching readback after later changes/restoration. No new contacts,
messages, packages, schedules, NTP-node configuration, network or DNS changes.
Keep genuine scheduled records, polling/fresh graphs/delivery, OBS-02/OBS-07
and all longer readiness gates open; missing records remain faults.

The approved [classifier correction/start outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-correction-start-20261021-v1/outcome.md)
passed October 21 at 13:04:08 CDT: controller/SSH exit 0, node-resumed accepted,
all nine installed paths before/after startup, exact literal listeners and
independent IPv4/IPv6 TCP checks. Munin-node is enabled/running; NTP continuity
and protected-file/package checks passed. Only the classifier changed; no
package reinstall, job, synthetic record, master activation or message.
The execution receipt is consumed; no replay. Master polling/graphs/delivery
and ongoing readiness gates below remain open.

The [approved read-only selection inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-ntp-selection-20261021-v1/outcome.md)
confirmed the defect: selected association 54497 is *SHM(2), refid PPS and
srcadr 127.127.28.2, matching the accepted unit-2 configuration. Selection was
stable; system leap=00/stratum=1, selected reach=377 and flash=00 ok. The old
classifier required o, producing a false negative. The local fix recognizes
this selected SHM source and retains native PPS support, with negative-identity
coverage and replay of actual output. This sample does not close longer timing,
physical PPS or monitoring acceptance.

During that earlier selection inspection, hashes and time-service identity
matched; Munin stayed disabled/inactive with no listener/permit. The [original node stage](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-install-20261021-v3/outcome.md)
and its inspection remain consumed. The continuation has separate state and
backs up only the classifier; its permit proof supports ownership-safe recovery.
It checks the exact 15 installed node package versions and records current full
inventory, without reusing the obsolete 701-package pre-install pin.

The [producer stage](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-producers-20261021-v3/outcome.md)
passed installation at 12:02:25 CDT. Helper and real completion hooks are installed;
no job or notification ran, and no success timestamp was fabricated. Accept each
actual scheduled retention/reporting completion independently later. Producer
installation remains accepted after node containment. The old 701-package
pre-install pin is historical; do not reuse it for a new installation.

The [native master design](../../../homelab-monitoring-observability/Munin/master/ntp-design.md)
now selects one canonical IPv4 series and a master-local plugin that fully fetches
all nine plugins over both source-bound families during the existing five-minute
schedule. Limits, unknown-data handling, fixed Mailrise contacts and recovery are
defined. Native parser/merge/activation commissioning is accepted as recorded
above. Scheduled observations and separately previewed sends retain their own gates.
Actual scheduled producer records, master collection/graphs, delivery, OBS-02/
OBS-07, longer final observation and later mandatory separate-host ntpviz remain
open. No local test substitutes for these observations.

Both approved v2 read-only captures completed once with exit 0 and exact
continuity pins: [node/producer](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-node-producer-readiness-20261021-v2/outcome.md) at 10:51:48 CDT and
[native master](/home/aaron/code/.local-evidence/homelab-ntp/current/munin-native-master-readiness-20261021-v2/outcome.md) at 10:51:32 CDT on October 21.
Readiness receipts are consumed. The separately approved producer/node execution
and containment inspection above supersede the original pre-install sample.

The pre-install readiness sample recorded 701 package records, ARM64, no Munin
account/unit/listener/config or policy-rc.d. Cached simulation matches all 15
reviewed package versions with zero upgrades/removals; protected NTP config,
retention rule and reporter match repository sources. Both success records are
absent in that sample. Cron is 05:30 America/Chicago; enabled/waiting logrotate timer metadata
does not prove rule-specific success. One storage sample passes the 10 GiB and
5 percent inode floors. Node/master route lookups select .51/::51 and .83/::83.

The native master remains Munin 2.0.73-1 with no j2 registration or active contacts
in inspected configuration. Five-minute cron and bounded recent limits/update
activity are present; no sampled ERROR/FATAL marker. Apache's vhost matches the
accepted ACL bytes. Installed INET6/MultiHomed/address excerpts do not establish
scheduled polling over both required families. Client DNS/CGI/HTTPS/polling were
excluded; no new graph/client/delivery acceptance is claimed. Keep missing job
records faulted until real producer completion. OBS-02/OBS-07 and remaining
client/graph/persistence/ntpviz obligations stay open. Failed v1 evidence remains
preserved and consumed; its bootstrap correction is locally regression-tested.

The [Munin/svmf DNS outcome](/home/aaron/code/.local-evidence/homelab-dns/current/munin-svmf-dns-deployment-20261021-v1/outcome.md)
records all five phases passing October 21 at 10:12:30 CDT under archive
`81d6544c533baa2592c9e63c093f2be2f403400309ffc244fb0561840a827e30`. Both names now have AAAA
::83 with one canonical IPv6 PTR to svmf. Exact node/loopback/VIP DNS answers,
preserved NTP/local records, public DNS and paired Caddy HTTPS passed; all four
linked VIPs were on .53 in retained samples. Both full DNS restarts passed on
each node. Receipts are consumed; backups remain. No rollback, extra live probe
or notification test occurred.

Static .83/::83 networking committed at 09:58:00 CDT; independent literal SSH
and verified Munin HTML/CSS/sample PNG passed both families after commit.
Client cache/FQDN SSH refresh, all-client coverage, graph freshness, intended-
family scheduled polling, delivered problem/recovery alerts and physical
reboot/renewal persistence remain open. Preserve OBS-02/OBS-07 and mandatory
later separate-host ntpviz.

The [DNS deployment outcome](../../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#deployment-accepted--october-21-2026)
records .54-first/.53-second atomic writes, full Unbound/Pi-hole restarts and
passed paired gates. All four linked DNS/Proxy VIPs were on .53 in retained
samples; Caddy service and verified HTTPS 204 passed over both proxy VIP families.
No forced failover or downtime-duration claim is made. Private backups and
receipts remain; execution phases are consumed. No Caddy/Keepalived configuration
or synchronization change, extra fixture or test notification occurred.

The operator confirms no Unbound local-zone synchronization is implemented;
Caddy replication is separate. Broad sync/config/crontab and reload-path
qualification are no longer prerequisites for this record update. Prior captures
remain historical evidence, not proof of zone replication. Both v2 captures
completed without target mutation and are consumed; do not replay them.

Update one node at a time, current non-VIP owner first, while the peer is healthy
and serving. Cluster-driven failover during restarts is permitted. Require
coherent ownership of all four linked DNS/Proxy VIPs, a healthy pair and exact node/VIP answers under
the reviewed convergence window before progressing. Do not force failover or
change Keepalived/Caddy. The successor now replaces pinned-role acceptance with paired coherent HA gates,
retains durable backups/state and performs both required full restarts. Live
preflight stopped on no input drift; the approved DNS review has now executed
and passed. Future network preflight must independently enforce its own inputs.

All three approved readiness inspections executed once with complete captures,
controller exit 0 and no target mutation. Their receipts are consumed.
The three private reviews are under `.local-evidence/` at the workspace root:

| Target stage | Review directory | Archive SHA-256 |
| --- | --- | --- |
| NTP IPv4/native-IPv6 identity and address | `homelab-ntp/current/ntp1-address-readiness-20261020-v1` | `bd139b4d64ace97d4c73cb0e1f509e76d5d7c3c3d0a15081b2b9a8e6f95ec24e` |
| DNS .53 baseline and candidate validation | `homelab-dns/current/ntp1-dns53-readiness-20261020-v1` | `b4ee8a69eb5879dd3fe1de84956b52fea25e36fdd87dfab32cfdef9e1cf51ce6` |
| DNS .54 baseline and candidate validation | `homelab-dns/current/ntp1-dns54-readiness-20261020-v1` | `53420d803c3b48a518a1e8f02c0d224a5434a124ab046b0e87167bc95e4cbdd2` |

NTP address publication readiness passed through authenticated literal IPv4
and native IPv6 SSH, stable boot/time-service identity, a saved fixed ::51 ULA
and intended route sources. This does not close overall time/production acceptance.
The local NTP configuration mirror now matches the current captured live hash;
its missing protostats settings were restored from matching retained bytes,
without changing the target.

Both DNS nodes' installed Unbound 1.17.1 validated the original configuration
and the in-memory candidate containing only the two NTP additions. Both VIPs
remained on .53; .54 owned neither. All 24 queries per node completed:
A and IPv4 PTR were correct, AAAA returned NOERROR/zero answers and IPv6 PTR
returned NXDOMAIN/zero answers. Query success does not mean record presence.

The NTP-only DNS deployment executed and passed on both nodes. Broader Phase 5
DNS/SRV work and pending Munin/svmf records remain separate. The guide and repository policy now require both full restarts;
the operator's clarification supersedes the earlier sync/reload-path follow-up.

The repository candidate adds only ntp1 AAAA ::51 and its canonical IPv6 PTR;
both remain pending. Do not copy the whole source file containing pending
Munin/svmf records into this NTP-only stage. No consumed readiness approval
permits another target capture, DNS changes, reloads, restarts or network activation.

The network wrapper now seals `ntp1.local.theama.co`, requires the exact native
.51/::51 endpoints, rejects mapped IPv4 as IPv6 proof and labels lookup failures
by family/status/bounds or timeout. Twenty-one offline wrapper contracts and all
seven native systemd/SSH/NetworkManager 1.42.4 cases passed with unchanged current
candidate bytes. The five recovery paths retained exact backups and independent
original-family SSH/HTTPS proof; incomplete and held durable states were not
accepted. The added missing-AAAA case reproduced successful ahostsv6 mapped
fallback and failed before checkpoint, backup or profile write. Fifteen DNS
repository tests passed; both DNS nodes subsequently passed native validation above.

Qualification is retained under
`.local-evidence/homelab-network/current/svmf-resolver-wrapper-qualification-20261020-v1/`
at the workspace root. No production contact occurred during this preparation or
requalification. No new network deployment is sealed. First accept separately
approved NTP DNS prerequisites, then refresh baseline requirements and prepare a
successor network deployment. Munin/svmf DNS remains a later change requiring
accepted static host networking. Existing monitoring/maintenance obligations stay
open in OBS-02/OBS-07.

Approved `svmf-resolver-diagnostic-20261020-v1` executed once, archive SHA-256
`12b1bb0a770ab96b541049550b7fe7feaaa8c121713c053cdf6aa2bd9ce34b0a`.
Capture completed without target mutation. Both DNS VIPs returned the expected A
10.1.0.51 and NOERROR/zero-answer AAAA for ntp1. Named ahostsv4 returned .51;
ahostsv6 exited 0 but supplied only mapped IPv4 `::ffff:10.1.0.51`, not native
::51. Nonempty ahostsv6 output is insufficient acceptance. NSS/resolver files
and NetworkManager identity remained stable; both configured DNS VIPs responded.
These VIP queries do not inspect each physical DNS node or prove a full zone.
The diagnostic receipt is consumed; private outcomes and transport data remain.

The operator confirms ntp2 does not exist. The production sealer incorrectly
pinned that fixture name instead of the plan's ntp1. Current VIP evidence now
confirms the missing native AAAA prerequisite for the intended name. Do not
create ntp2 or weaken dual-stack requirements. NTP DNS is a prerequisite to the
network successor; Munin/svmf AAAA/PTR publication remains a separate later change
requiring accepted static host networking. All deployment holds remain in force.

Approved `svmf-preflight-diagnostic-20261020-v1` executed once, archive SHA-256
`de3a3f8cf44801ca8dbe43a30b6ec05308fb246d16498a26849b36810889637e`.
Capture completed without target mutation. Retained v2 state identifies
`RuntimeError: bounded command failed: getent` in preflight. The generic label
covers nonzero exit or output-limit failure, and does not identify the address
family. A DNS outage or specific resolver defect is not established. Profile
content and all pinned metadata still match the baseline; NetworkManager identity
was stable during capture. The worker's service exit status was successful,
but its durable transaction failed; it is not deployment acceptance. Both
operation receipts are consumed. The subsequent approved resolver capture is
recorded above; the historical wrong-name failure family/status remains unknown.

The approved archive SHA-256
`20e8297328c270b3c623076479ae6feb35f5f855bfc3e49e44c531f99fb8de83`
executed once and returned `preflight_failed` (controller exit 2). All six
original-family HTTPS baseline responses passed; pinned SSH staging succeeded.
The worker stopped before checkpoint arming or network-settings mutation. Remote
staging and transient-unit execution occurred. The returned status omits the
failed predicate. The later diagnostic identified the getent failure above;
its underlying cause remains unknown. No rollback was invoked.
Preserve private receipts, transport logs and target staging. Both v1 and v2 are
consumed and cannot replay. The review's interruption-only inspection allowance
is not treated as authorization for this terminal-failure diagnostic.

Seventeen offline contracts and six native fixture scenarios remain qualification,
not production acceptance. Actual target preflight, DAD, routing, resolver/apps
and fixed-family SSH/HTTPS acceptance remain mandatory. IPAM stays desired/pending;
DNS publication and NTP monitoring remain held on accepted host networking.

Approved `svmf-apache-acl-20261020-v1` executed once under archive SHA-256
`23aafda870c8cf1dc9863c48c5402ed8aa8306a06838c5d081f40760e0800941`.
It committed the four LAN ULA /64 additions after native full configuration
testing and graceful reload. Final independent checks returned verified HTTPS
200 with expected HTML/CSS/PNG types and PNG signature over both original literal
families. The accepted target hash is
`555551c423e879d6b0ea5706807f5bb7a02c6238293e7509527ecf6d2004091f`;
root:root 0644 metadata and Apache parent/service identity were preserved.
The private original backup/state are retained. Restoration was not needed.
The independent guard's later no-op has not been observed; a committed state
prevents it from restoring. The execution receipt is consumed.

The Apache-owned [review](../../../homelab-monitoring-observability/Apache2/docs/munin-ipv6-access-review.md)
and [runbook](../../../homelab-monitoring-observability/Apache2/docs/acl-deployment.md)
retain eight offline/eight native transaction cases, actual syntax rejection and
recovery limits. Live sampled access is accepted on the current IPv4/generated
ULA, not the future static ULA or DNS AAAA records. Graph freshness, every-client
coverage and scheduled monitoring remain open in OBS-02/OBS-07.

Before that change, approved `svmf-apache-qualification-20261020-v1` ran once, archive SHA-256
`87ba990d3cdbc21321f8aabfec18ea0e5549eaf985af7c4a81318ae0cc1f8ed2`.
One pinned SSH capture completed; Apache owns the inspected TCP 80/443 listeners,
and its service identity stayed unchanged. Twelve HTTPS GETs used the original
literal destinations with dashboard SNI/hostname/Host identity. TLSv1.3 and
certificate verification passed over both families. The presented wildcard
certificate expires January 19, 2027 at 23:59:59 UTC.

Root and three discovered HTML pages returned 200 on both families. `/munin/`
returned 403 on both; `/static/style-new.css` returned IPv4 200 and IPv6 403.
No daily graph link was discovered within the approved three-page traversal,
so no graph request occurred and graph/freshness acceptance remains open.
Do not infer universal IPv6 denial: the root and sampled HTML worked over IPv6.
No configuration change, restart, private-key retrieval or notification occurred;
normal request logging and CGI caches may have been written. This receipt and
both earlier operation receipts are consumed; do not replay them.

The subsequent approved `svmf-graph-qualification-20261020-v1`, archive SHA-256
`f183d89b85872fe132a921043a7870731c1044cf1948bc5278fae9b4a246dbd8`,
made eight verified HTTPS GETs, four per original family. Domain and node HTML
returned 200 on both. `/static/style-new.css` and the discovered daily graph
`/munin-cgi/munin-cgi-graph/J1-SVMF/J1-SVMF/apache_accesses-day.png` returned
IPv4 200 and IPv6 403. The IPv4 response was `image/png` with a valid PNG
signature. TLS validation passed on all requests. No configuration or service
change occurred; normal request logging/CGI cache writes remain possible.

The operator identifies Apache as the dashboard server and moved the supplied
configuration into the [repository vhost](../../../homelab-monitoring-observability/Apache2/configs/001-munin.theama.co-ssl.conf).
At capture its bytes matched the sealed candidate and enabled vhost on disk.
The repository now contains the four ULA ACL additions accepted by the deployment.
Its `ServerName` is
`munin.local.theama.co`; its port-80 vhost explicitly redirects to HTTPS, matching
the diagnostic. The captured `Require ip` rules listed RFC1918 IPv4 ranges and
`::1`, with no ULA client range. The observed IPv6 stylesheet denial is consistent
with that gap; exact authorization merging was not traced. Parsed disk files do
not prove which bytes the running daemon loaded. Keep private-key contents out
of inspection and preserve verified TLS in all successor checks.

The HTTPS successor wrapper is locally requalified: 17 offline contracts and six
real SSH/systemd/NetworkManager 1.42.4 fixture scenarios passed with its sealed
deployment/helper/settings bytes. Five recovery paths have independent original-
family SSH and three-asset HTTPS readbacks; interrupted/held states were not
silently accepted. Worker loss retained `awaiting_confirmation`, interruption
after write retained `write_intent`, and failed health/foreign drift retained
`recovery_held` despite independently restored networking. This is
Debian 12 amd64 local qualification, not live ARM64 or console acceptance.
The [execution review](../../../homelab-network/Ubiquiti/svmf-static-network-review.md#qualified-guard-and-production-execution-gates)
and [runbook](../../../homelab-network/Ubiquiti/svmf-network-deployment.md) preserve
exact pins, durable backup/state, detached supervision, independent dual-stack SSH,
actual resolver/application gates and converged recovery. Current live acceptance
is still open. Console access is available but restoration is unexercised; retain
the later approved renewal/reboot comparison in OBS-07.

Controller data confirms the existing IPv4 reservation and reports no conflict
in selected fields across 61 configured and 43 active client records. Neither
collection exposed selected IPv6 fields, and the matching network exposed none
of the selected IPv6-prefix fields. This does not prove ::83 is unused or that
IPv6 is absent. Require future authorized DAD and guarded acceptance; do not
broaden inspection scope or silently waive this visibility limit.

Inventory represents svmf as the shared native Munin master and Podman Apprise
API/Mailrise host; placeholders are removed. The earlier network-readiness capture
establishes live gateway/DNS and the persistent automatic profile. No backup,
checkpoint or activation occurred. The partial firewall projection, affected
consumers, dashboard/container health and dual-stack access still need evidence.
Accept the separately reviewed network change and dual-stack DNS before Munin.

The operator now requires host-static
`10.1.3.83/22` and `fd36:5aa8:6971:1::83/64`; the earlier automatic-address
preservation decision is superseded. The [IPAM allocation](../../../homelab-network/ipam/README.md)
and [network review](../../../homelab-network/Ubiquiti/svmf-static-network-review.md)
record the finalized desired settings; live acceptance is still pending. Retained
RA/global routing is explicit, with no pinned link-local gateway.

The inventory now explicitly selects `ntp` for `j2-svntp1`. Separate prepared
reviews cover [node installation](../../../homelab-monitoring-observability/Munin/docs/ntp-node-installation-review.md),
[job-success recording](monitoring-job-success-review.md) and
[master/dashboard acceptance](../../../homelab-monitoring-observability/Munin/docs/ntp-master-acceptance-review.md).
These are held definitions, not sealed executable bundles. The dashboard must
respond over both address families; node TCP 4949 listeners, master source
identities and scheduled polling also require explicit dual-stack acceptance.
The DNS source adds both AAAA records and the canonical IPv6 PTR; deployment
requires the [DNS owner review](../../../homelab-dns/Unbound/docs/munin-host-record-review.md).
The definitions themselves made no contact; the separately approved readiness
inspection has now completed.

The approved `munin-master-profile-save-20261020-v1` passed earlier with unchanged
UUID, effective settings, route sources and NetworkManager identity. It saved the
then-automatic profile, not the newly selected static addresses. Its accepted
result remains historical evidence; do not replay it or treat it as static-address
acceptance. Future maintenance observation must compare the accepted static
profile after migration. The existing IPv4 reservation is verified.

`munin-master-identity-20261020-v2` and network-owned
`munin-reservation-inspection-20261020-v1` both executed once at 11:14 CDT on
October 20 with complete captures and no persistent mutation. The controller
confirmed use_fixedip=true and fixed_ip=10.1.3.83 for the matching master MAC.
Both bundles are consumed; do not replay them. Master-identity v1 was superseded
without execution.

The last captured master profile uses automatic IPv4/IPv6 addressing with no explicit
addresses. No temporary flag appeared. The follow-up found addr-gen-mode=default,
no effective generation/stable-id override, unset stable-id, use_tempaddr=0, and
root-owned regular secret_key/machine-id files inspected only for metadata.
Installed 1.42.4 documentation now supports the stable-privacy default tied to
profile and host identity. The subsequent accepted save establishes saved-policy
persistence; renewal/reboot behavior has not been exercised. Preserve that
distinction; the new static-address design still needs its own sealed execution
approval and live acceptance. No active
contacts or j2 registration appear in captured master
configuration. The operator assigned alert evaluation/delivery to the master,
Aaron as operator, problems to `notify.failure@mailrise.xyz` and recovery/status
to `notify@mailrise.xyz`. Contact configuration and delivery still need acceptance;
each delivery test requires exact-message approval.

The [package/plugin qualification](../../../homelab-monitoring-observability/Munin/docs/ntp-package-qualification.md)
records 15 verified cached archives, six syntax checks and 16 isolated plugin runs.
The earlier five package-control scenarios passed. The reusable production
installer payload now also passed eleven isolated scenarios, including real
dual-stack startup/protocol, all nine selected plugin config/fetches,
unprivileged query identity, root-private record access, staged failures, foreign
state preservation, pre-activation drift and resumed/held CLI recovery. These
qualify the actual payload in an amd64 environment using Architecture-all Munin
archives, not ARM64 dependencies or live target acceptance. The selected
metric/privilege candidate is locally qualified and selected in inventory; no
approved installation bundle exists yet. OBS-02/OBS-07 remain open for sustained growth/storage, alerts,
empirical source persistence and intended-family polling. OBS-01/OBS-03 retain
their rule-specific schedule/reporter evidence gaps. Required ntpviz remains Phase 3B.

The NTP runtime, controlled restart, warm reboot/RTC initialization, convergence
and post-reboot client/discovery checks have passed. **Overall host production
acceptance is still open.** Phase 3 steps 6–7 require the remaining baseline
applications, hardware checks, observation interval and inventory closure.

Mail installation `mail-install-20261015-v1` passed under its approved bundle.
Eight pinned packages were installed; the accepted inventory has 701 records.
The msmtp transport and root failure alias are active; msmtpd remains masked and
inactive. Both exact synthetic messages were submitted once, and the operator
confirmed downstream Apprise receipt for report and failure routes at 8:30 p.m.
The reporter capture checks and daily schedule activation passed under
`mail-reporting-20261015-v1`. The real list-only scan was quiet and produced no
message; synthetic scan failure and lock contention produced the expected captured
failure handling. No immediate test message was sent. The exact cron file is now
active for daily 05:30 America/Chicago; the first scheduled occurrence is October
16, 2026, at 5:30 a.m. CDT. Package/NTP/protected-file continuity passed.
The operator subsequently confirmed the installed reporter's manual test delivery
to Apprise at 21:16:41 CDT on October 15. Its sample kernel/services/session items
are synthetic, not live findings. First scheduled execution and cron-generated
failure-mail delivery remain unobserved; overall reporting acceptance stays open.

The timer-only correction `leap-timer-correction-20261015-v1` executed and passed
on October 15, 2026. It restores the plan's OnBootSec=15min while retaining
OnUnitActiveSec=4w and RandomizedDelaySec=30min. The enabled/waiting timer's next
trigger remained four weeks out after manager reload. The successful scheduled
run at 7:18:55 p.m. CDT was preserved; no new fetch was requested. NTP retained
its PID and invocation with zero restarts, and the live leapfile was preserved.
The next trigger is estimated at November 12, 2026, 6:19:41 p.m. CST from retained
realtime/monotonic evidence; this is not a fresh list-timers observation.
Four-week soak and physical Pi reboot/initial-trigger acceptance remain pending.
No mail installation or notification occurred.

Webmin 2.670 and its five dependencies are installed. Continuation v2 passed:
Webmin is active/running/enabled, both exact TCP listeners and local IPv4/IPv6
HTTP 200 checks passed, UDP discovery is absent, and the confirmed full-file
configuration hash remained unchanged after probes. The three theme-handler
additions were previously proven to explain the entire configuration change.
The failure reset succeeded; the guard/permit remain installed. NTP identity
and zero restarts were preserved. That Webmin-stage inventory had 693 records; mail installation increased it to 701.
The operator subsequently confirmed authenticated ama login over IPv4 and IPv6.
Read-only temp-storage inspection passed: `/tmp` has about 1.85 GiB available,
Webmin temp usage is 4 KiB, and `/var/tmp` is ext4 with about 106.3 GiB available.
No current byte/inode shortage was found; settings remain unchanged. Suitability
for large uploads/backups and physical RAM headroom under load remain unassessed.
The approved policy remains HTTP on the Default LAN IPv4/ULA pair with `ama`;
Caddy integration is deferred. Operator-attested authenticated login passed. Controller
firewall policy and External exposure remain unverified. Observe scheduled leap
maintenance during final observation; do not infer a result from elapsed time.
