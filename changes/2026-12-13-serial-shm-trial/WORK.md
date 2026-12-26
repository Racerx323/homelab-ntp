# Work ledger for the j2-svntp1 serial trial

## Current position

December 25, 22:47 CST. [Jetson timing review](#jetson-timing-review)
completed. Keep the operation retired. No new trial authorized.

December 25, 22:14 CST. [W-008B failed during capture](#w-008b-early-recovery).
Automatic restoration returned .51 to zero. Recovery verified and
temporary access retired at 22:21 CST. No corrected day qualified.

## Previous position

December 25 evening. W-008. Aaron approved the [trial correction](#w-008-network-reach).
The earlier capture test bypassed health evaluation. The revised check
passed the tested AC-004 cases and native readback. Daily limits remain open.
No trial authority.

December 25 evening. [W-008 failed acquisition](#w-008-december-25-activation).
Automatic zero restoration and dual-stack responses passed. Independent recovery and retirement passed. [Startup parity](#w-025-production-parity)
stands. W-014 closed. W-023 remains paused.

December 25. [W-018 comparison](#december-25-fallback-decision)
supports a positive [static correction](#static-correction-reassessment) on each host. Both maintenance reboots subsequently passed. W-019
remains deferred. Preserve the failed W-006 and paused W-023.

[W-024](PLAN.md#w-024-rolling-reboot-and-startup-observation) owns the
requested full reboots. Aaron approved both on December 25 with console
attendance, accepting the .50 redirect interruption. The .50 Munin bind
failure recovered after the approved start. Neither event changes the W-018 correction estimate.

### W-008 admission reassessment

Two preflight failures occurred before worker admission. .50 needs
privileged configuration readback and both ntpq outputs use a numeric
NTS cookie count in the type column. Both independent clients passed
and the native rows had PPS, full reach and three authenticated servers.
No mutation occurred. Correct the read and recognize positive numeric
cookie counts together with authenticated reachable associations.
Recheck retained rows, both exact file transitions and controller exit
through restoration. Repeat native admission. The remaining native
uncertainty is actual reacquisition after the bounded service interruption.

## W-008 attended result

December 25 CST. Aaron attended and approved consecutive valid NMEA
RMC seconds plus three authenticated upstreams for this offset check.
The unchanged schedule cannot show UBX fullyResolved. The admission
corrections above passed. Both hosts had the same ntp.conf, service
unit and acquisition gate. Only .50 has the version 3 conditional startup policy.
The .51 direct supervisor stayed in place. No reboot or receiver writes.

The .51 restart with SHM(0) time1 +0.050238 s completed at 14:06:41.
The worker restored the original bytes and restarted at 14:14:59,
well before minute 30. Both starts briefly reported unsynchronized
clocks. No logged step, panic or unexpected restart.
At 14:23:47 both hosts had continuous boots, selected PPS, reach 377
on both sources, leap zero, stratum one, three authenticated servers
and successful independent IPv4 and IPv6 probes. The final file matched
the backup. Five consecutive valid RMC seconds passed again.

Eight distinct SHM(0) peerstats polls before the change had a median
of −52.072 ms. Eight during the correction had a median of −0.550 ms
and ranged from −2.052 to +0.959 ms. After restoration, nine serial polls had a median of −51.149 ms.
These transition samples support the direction and scale only. Exclude
December 25 from settled comparisons. Two complete corrected UTC days,
receiver validity and separate fallback testing remain unproven.
No change to installation defaults. W-023 remains paused.

NTP owns private receipts under shm51-attended-20261225.CkNiHEfb
and the two preceding preflights until W-008 disposition. Retain the
root-only volatile backup under /run/ntp-shm51-attended on .51.
The private receipt includes both consumed scripts verified against
the original input manifest. Do not replay. The offline install
fixture reported parent drift during concurrent tests. The full NTP
suite passed separately with private TMPDIR and unchanged checks.

## Prior receiver and supervision work

December 22. [W-021 returned the evidence comparison](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#december-22-coverage). [W-022 solo receipts and attendance](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-022-solo-delivery-qualification) and [W-021 test reporter loss](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#w-021-live-observer-loss) passed. [Monitoring host worker exit, monitor exit and stall passed with authenticated attendance](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#december-22-prompt-installation-and-fresh-tests). Independent recovery remains open. Preserve the failed trial and retry hold.

December 22, 2026 CST. [R4 cadence and recovery evidence](#w-023-verification-after-restart) reviewed. The launch failure fix passed isolated manager tests. W-023 remains blocked for solo operation.

December 16, 2026. **W-006 failed during convergence. Automatic
restoration completed on December 13.** Both nodes were serving at the December 15 check with
selected PPS and zero serial correction. Neither UTC day contains
qualifying UBX data. The attended final checkpoint was missed.
No midnight action remains. Keep the failed unit and receipts intact.
Do not relaunch or invoke the expired final check.
W-021 found no paired recovery sample. The workstation collector now
retains diagnostics for rejected rounds. Monitoring now holds on observer loss in offline tests.
The historical restart second agrees with the journal. Independent
timing, autonomous health and live coverage remain unproven.
The accepted notification risk leaves these requirements in force.
Future baseline identity and reporting checks passed locally only.
W-021 added offline alert consumption, worker failure reporting and early warnings.
Recovery engineering resumed. Clock qualification remains open.
Future operations can explicitly authorize bounded critical Apprise alerts.
W-006 journals identify both exits. Timely receipt and independent safe
recovery remain unqualified. Monitoring staged the timers without activation.
Only controlled Monitoring tests may supply test evidence.

[Offline reassessment](#reassessment-before-another-operation) complete.
[Timestamp continuity](#offline-continuity-qualification) passed offline.

## Next action

W-008. Review Jetson session latency and the single timeout rule before
a fresh decision. No replay. The December 28 intervention no longer applies.

W-024. [Both reboots passed](#w-024-execution). Both postboot jobs passed.
December 25 review and reminder retirement complete. OBS-05 awaits the
January 22 recurrence. No replay.

## W-008 startup comparison

December 25. Read-only identity and service checks on j2-svntp1 showed
NTPsec 1.2.6 under timeservice, selected PPS, reach 377, stratum one
and leap zero. Installed startup and supervisor files matched the Git
versions at 1f5e610 and 7c84006 respectively. The active configuration
matches the .50 mirror byte for byte. The .51 mirror differs by one
comment. Recover from admitted bytes, including that comment.

Rendered the fleet template with eth0 and observed units 0 and 2.
Its active directives matched both mirrors. The installed and current
startup helpers both rejected a configuration-only correction. The
isolated comparison paired the SHM(0) directive with the matching
promotion command ending in `time1 0.050238`. The PPS-only bootstrap
remained byte-identical and exact zero restoration passed. This tests
rendering only. It does not change the installed command or prove that
the running daemon accepts it.

**Correction after process inspection.** The installed supervisor at
7c84006 loads that helper only when the pps_startup key exists. The
actual JSON lacks the key. The running ntpd uses /etc/ntp.conf directly.
The earlier bootstrap rejection applies only to a helper-enabled path.
The live unit has a 30-second acquisition gate and a 15-second stop
timeout. Neither establishes time to recover full reach and PPS selection.
The 900-second helper budget does not apply here.

The pinned 1.2.6 parser accepts time1 and the SHM driver applies it to
the sample offset. The patch applied with zero fuzz, preserved preferred PPS and reversed byte for byte. No control key is configured. Use the [reviewed
trial delta](PLAN.md#w-008-controlled-nmea-proposal) only in a separately
approved attended restart. Do not introduce control keys, delete drift,
alter the receiver or enable bootstrap for this experiment.

## Paused W-023 handoff

If a consequential unattended operation resumes, revisit W-023. [Manager qualification passed within the disposable boundary](#qualification-disposition). The [receiver-free rehearsal](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#receiver-free-transport-rehearsal) passed in isolation. [R1 stopped during Jetson setup and cleanup passed](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#r1-live-setup-and-retirement). [W-021 R2 path and cleanup qualification passed](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#r2-entry-decision). [R2 authentication failed and scoped cleanup passed](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#r2-live-failure-and-retirement). [R3 passed isolated transport and retirement checks](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#r3-entry-decision). [Live R3 paired preparation and retirement passed](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#r3-live-transport-and-retirement). [Jetson source and status reads passed](#independent-monitoring-access). Qualify restricted principals, full clock bounds and direct client safety during uncertain recovery. Combine with [W-021 detection](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/WORK.md) and
[W-022 delivery](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md) evidence before considering a successor.
Remote collection and clock evidence remain outstanding. No receiver action authorized.

## W-023 pilot acceptance

December 19, 2026 CST. Blocked. [AC-014 origin](../../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md#service-handoffs).
W-006 remains failed. No replay, expired final check or new trial.
Timestamp continuity and joint timing rehearsal passed offline only. Native manager checks passed with a substitute service. Live clock observations are limited to a short interval.
Require independent automatic protection without the operator, workstation,
observer or notification service. Preserve the original restart deadline,
publisher records, attended final check and separate trial approval.
Return observed recovery and final disposition to AC-014, preserving
failed measurements. General fleet migration does not block this decision.

## December 13 launch and handoff

At 18:30:24 UTC the operator's approval was recorded for the W-006 seal below.
Approval `b7b170e1-2951-4621-9d5a-006d3cecf04f` includes automatic restoration.
Redirect to .50 confirmed under `0d201421-bc75-489c-8d4a-11abd9a5edc6`.
Recovery access and monitoring confirmed under `ff865657-8164-451c-adb2-ecd31fc1403b`.
Both hosts passed admission. The sealed stage verified on .51. Launch
returned zero at 18:31:54 UTC. Track invocation
`d09029323ce54fcaa1ab10c2ea5fccb6` on the admitted boot only.
The private sibling `-run` directory holds receipts and observations.
At 18:56 UTC both invocations remained active. Each activation phase
produced 60 joined epochs. Segment 0000 covered 18:51:57–18:54:59
inclusive with 183 consecutive joins and seven passing service checks.
These are convergence data only. The first two workstation receipts
arrived four minutes apart. The second matched .51's copy. See
`segment.log` and `handoff.log`. The operator owns ongoing attendance
and the return to this thread for final verification.

Approval `b05a1784-3107-4119-b913-d01688c0a66b` accepted capability-based
identification for the .51 RAM trial. Approval
`63eca861-ae27-48aa-a372-46eaf51f6d99` records the
[probable M8030 on both boards](PLAN.md#identity-and-authority) and narrows
W-011 to PCB 5.9 storage, save behavior and recovery. An exact part number,
BOM or vendor confirmation is no longer required. This documentation
decision leaves the sealed W-006 operation unchanged.

Approval `3c92959d-3497-4d92-b2df-793c5468115d` updates the
[W-011 direction](PLAN.md#w-011-startup-proposal). Treat .51 BBR as
temporary. Prefer a host-managed RAM profile if the results warrant it.
This approval covers documentation only. The sealed plan still governs
W-006 execution and recovery.

The scope update passed the 41 acquisition tests, retained vector and poll
checks, local link and Markdown checks, whitespace review and secret scan.
The parent workspace verifier could not identify a Git repository.

W-003 has native evidence. Daily coverage remains open. Create RESULT.md at closeout.

## Tasks and findings

The inventory check for approval `eeb2b40e-1eda-4bce-963b-7db3bb00f7f1`
confirmed that both existing GNSS records retained all prior values.
The [schema](../../../homelab-server-configs/inventory/schemas/ntp-gnss.schema.json)
accepted both hosts and rejected missing confidence and a string baud rate.
The first broader run hit sandbox restrictions. Changed-file hooks passed
with the private Ansible wrapper. Local links, lint and secret checks passed.
The parent workspace verifier could not identify a Git repository.
Review board evidence again on replacement.

| ID | Task or finding | Acceptance link | State | Closure requirement and disposition |
| --- | --- | --- | --- | --- |
| W-001 | Review the two historical windows | AC-002 | Resolved | December 13 read-only assessment in this thread supplied the daily summaries in the plan. Missing validity limits their use to candidate selection. |
| W-002 | Reconcile the .50 SSH key warning | AC-001 | Resolved | Original IP check failed. The operator corrected the saved key. Local lookup on December 13 matched the previously verified hostname fingerprint. Recheck identity at admission. |
| W-003 | Identify a timestamped validity signal and qualify interval matching | AC-002 | Resolved | TPV and NMEA lacked explicit UTC resolution. Both native NAV-PVT windows below supplied 60 consecutive resolved epochs with matched TOFF, PPS and SHM. W-006 must independently establish daily coverage and exclusions. |
| W-004 | Verify effective correction on startup | AC-001 | Resolved | [Zero retained](#december-25-fallback-decision). Reopen for an accepted calibration change. |
| W-005 | Prepare and review bounded operation | AC-001–005 | Resolved | Short trial packaged and checked offline. See the review below. W-007 owns any live approval, consumption, recovery and acceptance. Record authority before contact. W-006 requires a separate measurement operation. |
| W-006 | Measure the baseline and decide whether to proceed | AC-002–005 | Blocked | Zero eligible UBX seconds on both days. Reassess before another operation. No candidate. |
| W-007 | Evaluate volatile UBX and verify restoration | AC-003–005 | Deferred | Automatic reversal and current health verified. The timed restored checkpoint is missing. Leave acceptance open. |
| W-008 | Reconcile permanent guidance and result | AC-005 | Open | [Short .51 trial](#w-008-attended-result) completed and zero restored. [First extended acquisition failed](#w-008-december-25-activation). [W-008B failed](#w-008b-early-recovery). Two settled corrected days and explicit UTC resolution remain open. At closeout record each outcome and any unresolved items. If a supported path changes, update OPERATIONS and fleet qualification. A separately accepted permanent correction also needs host inputs, mirror, rebuild verification and history. |
| W-009 | Establish receiver identity and active settings | AC-001 | Resolved | Board record, firmware, protocol and the 13 replies establish the RAM-only baseline. Revalidate at live admission. The probable M8030 identification adds context only. |
| W-010 | Qualify receiver access and reversal | AC-001, AC-005 | Resolved | Offline integration and independent recovery checked below. W-005 owns admission and live service checks. W-007 retains native activation and restoration acceptance. |
| W-011 | Decide whether to configure .51 at startup | AC-002–005 | Open | Deferred under W-019. Require a justified UBX trial, qualifying measurements and verified restoration before changing receiver initialization. If justified, separately qualify idempotent pre-GPSD configuration, UTC validation, SHM pairing and rollback. Otherwise retain current startup. No flash dependency or receiver save. Evaluate .50 independently. |
| W-012 | Reconcile the commissioning inspector with a serving node | AC-001, AC-005 | Resolved | The old recipe permits MON-VER alone and assumes idle devices. Preserve it. The new worker separates service recovery from polling. Recovery passed after the first parser failure. The second readback completed all 13 polls. |
| W-013 | CFG-PRT capture stopped on a second sync sequence | AC-001 | Resolved | Reproduced rejection of the retained 32 bytes. The offline checks below verified split-frame handling, acknowledgement validation and rejection of conflicts. |
| W-014 | Prepare a distinct second readback | AC-001, AC-005 | Resolved | The first transient unit ended failed. Check the fixed name before submission. The sealed scope binds conditional release of the old failed unit, fresh stage, exact inputs, termination and service checks. |
| W-015 | Separate periodic NAV-PVT from command replies | AC-001, AC-005 | Resolved | The poll-only worker rejects unsolicited UBX. Separate offline checks distinguish periodic frames, setter ACK and full rate readback. Live integration remains under W-010. |
| W-016 | Reproduce receiver initialization on a fresh install | AC-001, AC-004, AC-005 | Open | If [W-011](PLAN.md#w-011-startup-proposal) proceeds, update the [fleet installer inputs](../../ntpsec/scripts/prepare-fleet-inputs.py) and [fresh-install procedure](../../ntpsec/docs/FLEET-QUALIFICATION.md). Before adoption, verify a clean .51 rebuild applies the accepted profile before GPSD without manual setup or retained receiver settings. Verify UTC and SHM pairing before ntpd, PPS selection afterward, unchanged .50 defaults and rollback. If W-011 is declined, record that decision and close without installer changes. |
| W-017 | Fresh-install support for accepted serial offset calibration | AC-001, AC-003–005 | Resolved | [Zero retained](#december-25-fallback-decision). Reopen for an accepted calibration change. |
| W-018 | Serial fallback on the current NMEA schedule | OPT-002-04 | Resolved | [Static estimates](#static-correction-reassessment) returned to W-008. No setting changed. |
| W-024 | Startup observation | Maintenance | Resolved | NTP and Monitoring, high. [Separate reboot and calibration evidence](#steady-state-and-startup). Confirm both hosts and master recovery. |
| W-025 | Align .51 startup with fleet policy | Maintenance | Resolved | [Production parity](#w-025-production-parity) and [rebuild qualification](#w-025-local-results) passed. |
| W-019 | UBX benefit assessment | W-006, W-007 | Deferred | NTP P3. Resume only if a documented validity or timing limitation warrants comparing NAV-PVT against NMEA. Require a defined improvement before proposing receiver changes. |

## W-025 startup parity

December 25. Aaron requested consistent startup. Read-only checks
matched the .50 promotion record to the active supervisor. It reported
ordinary startup with drift present. The .51 runtime lacks pps_startup.
Matching ntp.conf files mask a difference when learned drift is absent.
The earlier description of .50 as always starting PPS first was incorrect.

Use the [fleet policy](../../ntpsec/docs/FLEET-QUALIFICATION.md#first-start-commissioning-status)
as the target. Compare the .51 supervisor, helpers, runtime inputs and
fresh-install output with version 3. Reconcile the architecture guide's
[production policy](../../ntpsec/docs/ntp-architecture-deployment-plan-v1.0.md#production-startup-policy)
with the conditional cold-start path. Qualify ordinary startup with valid
drift, PPS first with absent drift, rejection of unsafe drift and recovery
offline. Preserve host-specific SHM mapping and the learned drift file.

Before changing .51, review the interruption and recovery plan with Aaron.
Verify effective startup, preferred PPS, full reach, authenticated upstreams
and dual-stack clients while .50 remains healthy. Require reproducible
rebuild evidence. No live drift deletion, receiver change or offset trial.

## Steady state and startup

December 25 initial review. The [static recalculation](#static-correction-reassessment) supersedes the zero recommendation.
Calculate each host separately. Exclude December 17 (loss of PPS and
incomplete samples) and December 22 (restart and settling) in full.
Use complete UTC days with 1350 serial, selected PPS, clock and loop
records, no clock error rows and no recorded restart. Exclude .50 on
December 18 for six clock errors. Do not discard days for wide offsets.

| December UTC | .50 median / width ms | .51 median / width ms |
| --- | --- | --- |
| 14 | −49.313 / 9.810 | −50.158 / 10.018 |
| 15 | −49.258 / 10.878 | −50.084 / 10.710 |
| 16 | −48.344 / 10.813 | −48.662 / 10.267 |
| 18 | Excluded | −50.256 / 12.203 |
| 19 | −49.369 / 10.684 | −50.588 / 10.775 |
| 20 | −49.630 / 9.712 | −50.849 / 10.478 |
| 21 | −49.063 / 11.565 | −50.350 / 13.831 |
| 23 | −49.841 / 10.081 | −50.464 / 10.183 |
| 24 | −49.480 / 13.165 | −50.544 / 11.173 |

A descriptive correction from the median of daily medians is +49.341 ms
on .50 and +50.350 ms on .51. Every predicted daily median fits ±2 ms.
A constant cannot reduce the P5–P95 width. Seven of eight .50 and seven
of nine .51 days fit 12 ms. The specific December 23–24 pair passes
the median and width screens on .51. December 24 misses on .50. The
longer record still contains excessive widths and excursions on .51.
This is a recommendation, not a new all-days acceptance rule. Clock
rows cannot certify per-epoch UTC validity. Revisit the cause of the
wide days before adopting a permanent correction.

W-024. December 22 protostats show initial SHM(0) selection followed by
a −389.355 ms clock step on .50 and +181.565 ms on .51. First PPS
selection followed ntpd restart by 46.641 and 15.211 seconds respectively.
First selection alone does not establish settling. Keep these events
out of the estimator. Evaluate initial clock safety and PPS recovery
separately on the next boot. No restart is required for calibration.

The December 25 read found both PPS sources selected at reach 377,
stratum one and leap zero. .50 exhausted Munin restarts when its ULA
was unavailable on December 22. .51 Munin was running. Both timers
moved after the reboot. Private w060-ntp-20261225 holds the paired
operating inputs and network readback through maintenance reconciliation.
The enabled IPv4 redirect and matching source NAT target .50.

## Static correction reassessment

December 25, corrected after Aaron identified the conflation of startup
settling and static bias. Under OPT-002-04 the estimator is the negative
median of settled SHM(0) samples with time1 zero. No reboot is required.
Use the eligibility rules above and keep every eligible offset. A fresh
read of both hosts' peerstats verified 1,350 serial samples and 1,350
selected PPS records per included day. Fit December 14–21 first, then
predict December 23 and 24 without refitting.

| Host | Fit correction (ms) | Dec 23 residual / width (ms) | Dec 24 residual / width (ms) | All settled samples | Pooled candidate (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| .50 | +49.1475 | −0.6931 / 10.0814 | −0.3327 / 13.1651 | 10,800 | +0.049279 |
| .51 | +50.1618 | −0.3025 / 10.1834 | −0.3825 / 11.1735 | 12,150 | +0.050238 |

Both held-out median pairs pass ±2 ms. Only .50 on December 24 exceeds
12 ms width. A constant shifts location but leaves width unchanged.
The earlier table weights daily medians, explaining its different estimates.
Use pooled samples for the static estimates. Zero leaves a repeatable bias.
The held-out results are predictions, not observations after adjustment.
W-008 retains UTC validity, actual selection and PPS-loss behavior for
a separately authorized trial. Startup safety belongs to W-024. Keep
installed values until a change is reviewed. W-023 remains paused.

## December 25 fallback decision

Historical recommendation superseded by the [static correction reassessment](#static-correction-reassessment).

W-018 and W-008. Keep zero on j2-svntp1. The December 22 recommendation
was tested against both requested complete UTC days. Signed SHM(0)
offsets use inclusive percentiles in milliseconds.

| December | Count | Min | P5 | Median | P95 | Max | Width |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 23 | 1350 | -69.083 | -55.605 | -50.464 | -45.421 | -42.338 | 10.183 |
| 24 | 1350 | -72.052 | -56.296 | -50.544 | -45.123 | -40.915 | 11.173 |

Adding 50.162 ms predicts medians of −0.302 and −0.382 ms. Both days
pass the ±2 ms median and 12 ms width screens. The worst corrected
excursion would still be −21.890 ms. Selection after correction is
unknown. Both days had 1350 PPS selections, loop and SHM(2) clock rows
each, zero clock error rows and peak absolute loop offsets of 0.102
and 0.070 ms. The [switch gap](../../../homelab-monitoring-observability/changes/2026-12-20-munin-contact-assurance/RESULT.md#december-24-switch-maintenance)
did not interrupt these series. No startup appeared in the reviewed
journal. Neither day resolves December 22 startup selection or proves
per-epoch UTC validity.

The 09:03 CST ntpviz publication showed one and seven day medians of
−50.442 and −50.180 ms with widths 12.005 and 12.375 ms. These rolling
windows differ from UTC days. Munin showed synchronized stratum one,
PPS selected, reach 255 and passing jitter and offset. The [steady-state reassessment](#steady-state-and-startup) supersedes
the earlier use of startup offsets in this decision. Preserve the
default on rebuild. The trial and receiver holds remain independent.

## W-018 serial fallback assessment

December 22 decision for j2-svntp1 only. Aaron wants an additional
selectable source. PPS remains preferred. SHM(0) and PPS share a
receiver. Serial time may help with loss of pulses while valid serial
time continues. It cannot cover loss of both signals.

**Calculation.** Signed SHM(0) offsets in milliseconds from native
peerstats. Use inclusive interpolated percentiles. Preserve extremes.
December 17 had missing records and 32 clockstats rows with nonzero
error counters. Show it separately from the seven complete days.
Each complete day had 1,350 PPS selection records and 1,350 loop and
clock records. Absolute loop offset stayed below 0.15 ms on those days.
The serial source remained an outlier across all 9,450 complete-day
samples. Clockstats are for SHM(2), without per-epoch receiver UTC flags.

| December UTC | Samples | P5 | Median | P95 | Width |
| --- | ---: | ---: | ---: | ---: | ---: |
| 14 | 1,350 | -54.697 | -50.158 | -44.679 | 10.018 |
| 15 | 1,350 | -54.904 | -50.084 | -44.194 | 10.710 |
| 16 | 1,350 | -54.596 | -48.662 | -44.329 | 10.267 |
| 17 | 1,332 | -57.026 | -48.681 | -40.058 | 16.967 |
| 18 | 1,350 | -55.975 | -50.256 | -43.773 | 12.203 |
| 19 | 1,350 | -55.207 | -50.589 | -44.431 | 10.775 |
| 20 | 1,350 | -55.490 | -50.849 | -45.012 | 10.478 |
| 21 | 1,350 | -56.467 | -50.350 | -42.636 | 13.831 |

Zero minus the seven-day median gives a descriptive **+0.050162 s**.
Using December 14–16 alone gives +49.627 ms. Applied arithmetically to
December 18–21, the predicted median is −0.870 ms. This cannot predict
the actual selection tally. December 18 and 21 exceed the existing
12 ms spread screen. A constant cannot narrow the spread. December 15
includes a −128.646 ms observation. Do not select favorable days or
transfer this estimate to UBX.

**Startup and stability.** The December 22 partial day had a −44.721 ms
median from 00:00 to 15:00 UTC and −51.283 ms from 16:40 UTC through
the read. A fixed +50.162 ms predicts +5.441 and −1.121 ms respectively.
The windows straddle a restart and different hours. They do not establish
a cause. At 15:43:08 UTC protostats and the journal show SHM(0) selected
with zero correction and a +181.565 ms clock step. At 15:43:22 PPS
became the system peer with a +45.813 ms offset. Initial clock error
is part of the step. Do not treat the step as serial latency or infer
what clients received. Check startup convergence as well as settled
candidate status if a future correction is authorized.

**Independent checks.** The current svmf ntpviz publication succeeded.
Rolling one-day and seven-day SHM(0) medians were −46.378 and −49.671 ms,
with widths 14.934 and 13.487 ms. These windows include the partial day.
Munin master records were six seconds old with synchronized stratum one,
PPS selected, full reach and passing offset and jitter checks. This
confirms selected-source health at the read. Five-minute polling cannot
resolve the brief startup switch. Use existing monitoring and statistics.
No new monitor is required for calculation.

For a proposal check repeatability, ±2 ms predicted residual, daily
width ≤12 ms, excursions, PPS health and available receiver validity.
These are screening criteria for NMEA. Preserve the original UBX
acceptance rules separately. If evidence supports a change, revisit
W-004 and W-017 for managed configuration, startup checks, recovery and
rebuild before requesting deployment. No current installer change.

NTP retains private December 22 offsetInventory, offsetdays, offset22,
offsetStart, offsetmaster2/3 and offsetcharts through W-018 disposition.
The missing daily event file and unmatched summary filename in initial
inventory checks are not evidence of data loss. Analysis used native
files, the active published CSVs and current RRD updates.

## W-006 early exit

On December 13 UTC, 2,063 seconds joined during convergence from
18:51:57 through 19:26:19. At 19:26:20 the receiver reported iTOW
69,997,999 ms after 69,997,000 ms. The next two values were 69,998,999
and 70,000,000 ms. Raw NAV-PVT UTC advanced by whole seconds with
resolved time and valid 3D fixes. Fractional UTC crossed −500,000 ns.
The exact 1,000 ms predicate in receiver-rates.py rejected the 999 ms
step. The frames alone do not establish fix loss or a missing pulse.

| Event | December 13 UTC | Evidence |
| --- | --- | --- |
| Worker exited 1 | 19:26:23 | Matching system journal invocation, worker traceback and segment 0007 |
| Automatic reversal and restart | 19:26:37 | Both cleanup receipts, original 13 readbacks, terminal restoration and service journal |
| Workstation monitor exited 1 | 19:28:13 | Nine receipts, then serial reach 3 and PPS reach 1 during reacquisition. The user journal identifies the original invocation. |
| Reacquisition deadline | 19:58:37 | No attended final checkpoint or restored.ok. A later check cannot fill this gap. |

At 23:08 UTC December 15 both admitted boots still matched. Current
checks confirmed active NMEA, paired NTP0 and NTP2, selected PPS at
reach 377, leap zero, stratum one, authenticated alternatives and
independent IPv4 and IPv6 replies on both hosts. All five .51 backup
comparisons passed. The failed trial unit remains distinct from the
active time service. No new receiver request, restart or write was needed.

Retain monitor.jsonl and monitor.stderr under the private W-006 run.
The rejoin-20261215-2307 directory holds their checksums, the user journal,
terminal and recovery records, current client observations and the
partial archive. All 608 files matched target digests. Exclude the entire
capture. Neither daily statistics nor graphs can replace the missing
receiver epochs. AC-002 and AC-003 remain unmet. Current health cannot
establish continuous AC-004 or timed AC-005 acceptance.

### Reassessment before another operation

**Disposition on December 15.** Hold W-006. The first readback assumed
a single reply. The parser correction handled interleaved traffic. The
long run assumed integer milliseconds advance exactly once per second.
Short checks missed both boundary conditions. Service recovery worked.
The separate attendance failure allowed the operator to wait two days
for a run that had already stopped.

**Measurement.** Offline replay verified all 608 archive members and
reproduced the rejection after 2,063 joins. With just the previous-iTOW
comparison isolated for diagnosis, 2,066 consecutive seconds through
19:26:22 had valid frames, fresh arrivals, TOFF equal to UTC plus signed
nano, PPS on the corresponding second and both SHM timestamp pairs.
The 999, 1,000 and 1,001 ms steps coincide with fractional rounding.
This does not certify the partial capture or establish absolute UTC.

For each of those seconds the following diagnostic was constant.
Use integer arithmetic. The result is relative to the chosen epoch.
Never hardcode the observed constant as a receiver setting.

```text
(iTOW_ms - 1000 * UTC_epoch_second - floor((nano_ns + 500000) / 1000000)) mod 604800000
```

**Measurement repair reviewed before replay.** In the shared receiver-rates.py join,
require consecutive UTC and compare iTOW progression with the difference
of rounded fractional timestamps across the GPS week boundary. Keep
the independent validity, arrival, source, PPS and SHM checks. Reject
unexplained changes. Do not accept a blanket one-millisecond tolerance.
Record both epochs, fractions and expected and observed steps before
aborting. Verify rounding ties, week rollover and ambiguous time against
the pinned protocol before implementation approval. Preserve the gap and
convergence rules. Do not bridge missing epochs.

To distinguish genuine gaps from rounding, offline mutations of retained
rows exercised missing, duplicate, stale, wrong-unit and conflicting SHM
cases. Existing checks rejected all five. A checksum-correct synthetic
exact 1,000 ms increment inconsistent with the fraction passed the old
comparison and failed the diagnostic. These checks support the proposal.
They do not qualify a replacement implementation.

**Offline test scope.** The existing socket test uses whole seconds.
Exercise the observed fractional transition there and check the shared
comparison at ties, gaps and week rollover. Stop after the retained
capture passes through the long join and contradictory steps still fail.
These checks cannot establish native delivery or operator attendance.

#### Offline continuity qualification

December 15, 2026. The maintained short and long collectors now pass the
previous validated epoch to the shared join. The M8 R28 manual §§9.2–9.6
supports checking UTC separately from iTOW. The observed relationship
above is a trial hypothesis. Exact half-millisecond ties remain unobserved
and stop the join. A future tie or different phase warrants review.

| Offline evidence | Result |
| --- | --- |
| W-006 target archive, all 608 member digests verified | The sealed comparison failed again at 19:26:20 UTC on December 13. Maintained code joined all 2,066 seconds from 18:51:57 through 19:26:22 across eight segments. |
| Short GPSD capture replay with recorded arrivals | Mixed and binary each matched all 60 archived epochs. A checksum-valid one-millisecond change in each stream failed. |
| Segment 0007 with a checksum-valid change in memory | Forcing 1,000 ms when the fractions predicted 999 ms failed. The exclusion retained both epochs and step values. |
| Local checks | 42 acquisition and 7 trial tests passed. Coverage includes signed ties, week rollover, UTC gaps, inconsistent steps and the recorded fractional sequence over sockets. |

Private logs are under `continuity-offline-20261215.BUs6Htqx` alongside
the W-006 run. The workspace verifier could not identify a Git repository
at the parent. The initial private log umask also applied to a public
directory test, making its fixture private. All repository pre-commit
checks passed under the normal 0022 umask with logs kept private.
The working tree secret scan and whitespace checks passed.

Replay used recorded inputs and simulated reads for short
windows. It cannot establish sustained live delivery, midnight coverage,
PPS selection or absolute UTC. Both measurement days remain excluded.
No sealed inputs, receiver profile, startup policy or installer changed.

#### Attendance and supervision

**Attendance.** The target checks receipt freshness every health cycle
with a 420-second expiry. This protects the receiver if the workstation
disappears. The four-minute client loop checks serving health before
submitting a receipt. It exited 110 seconds after the worker during
normal reach buildup. It neither reported the worker result to the
operator nor followed cleanup. It also exits a minute before scheduled
completion. A successful service reply cannot establish capture progress.

#### Proposed minimum controls for attended long runs

1. Keep the target timeout and independent reversal. Never delay recovery
   for alert delivery. Keep the client checks and receipt expiry unchanged.
2. Use a separate observer outside both failure domains. Evaluate the
   [existing monitoring service](../../../homelab-monitoring-observability/uptime-kuma/docs/OPERATIONS.md)
   and its independent heartbeat route. Use a dedicated trial check.
   Do not reuse host availability or the monitoring service's own heartbeat.
   Every minute verify the admitted boots and invocations, live worker and
   monitor, latest accepted receipt and advancing committed segments.
   Allow for the five-minute segment cadence. Flag no progress after seven
   minutes. Report a failed unit immediately on detection.
   Aaron approved 180 seconds from actual worker or workstation monitor
   exit to confirmed operator receipt, including detection and delivery.
   Preserve the original exit time through reversal. A missing observer
   heartbeat must alert independently within three minutes. These are
   proposed targets. No new integration or message has been authorized.
3. Arm before mutation. Prove an operator can receive and acknowledge a
   test alert, including when the workstation goes silent. For sole-operator coverage, verify independent automatic recovery
   to a safe state without Aaron, the workstation, observer or Apprise.
   If human recovery is needed, require staffed backup or defer. Escalate after five minutes
   without acknowledgement. If coverage is unavailable, defer launch.
   Report UTC, phase, last progress, failure, recovery state, deadline
   and next action. Keep raw evidence and secrets private.
4. Keep observing through early exit and scheduled completion. Notify on
   start, entry into each UTC day, failure, cleanup outcome and final
   disposition. Page before scheduled restoration. An abort stays failed
   after service recovery. On restart track the original 32-minute deadline,
   alert immediately on missing cleanup receipts or identity drift and
   escalate unresolved recovery by minute 20. Require the attended final
   check and fresh client receipt within the existing limits. Never replay
   an uncertain action or substitute a late check for timely acceptance.

**Before sealing.** Demonstrate retained replay and negative cases through
both acquisition paths, midnight accounting, abrupt worker exit, monitor
loss, loss of the observer, alert delivery and acknowledgement, failed
cleanup, normal completion and the final receipt exchange. Use offline
checks first. Live delivery and native tests require appropriate authority.
Keep receipt evidence separate from operator acknowledgement. These are
trial controls only. No production startup or fresh-install changes follow.

## W-017 installer assessment

The [fleet template](../../ntpsec/templates/ntp-fleet.conf) omits `time1`.
The [renderer](../../ntpsec/scripts/prepare-fleet-inputs.py) uses observed
SHM pairing and has no host-specific correction input. A clean rebuild
would lose a correction made only on the installed host. W-006 measures
at zero. Retaining zero or finding insufficient evidence requires no
calibration change. W-016 can proceed independently if UBX is adopted.

If W-006 supports a trial, keep the candidate out of installer defaults.
Only after a separately approved trial validates the correction should
the host's NTP inputs carry its signed value in seconds. Bind it to the
measured receiver, firmware, baud rate and message schedule. Reassess
before reuse if any of these change.

Render the correction only on the observed serial TOFF unit. Verify the
effective value after a clean install and restart, including any applicable
PPS startup checks. Confirm unchanged PPS configuration and selection,
healthy fallback and unchanged output for other hosts. Verify rollback
to the previous setting. Reconcile the host mirror, installation guidance
and evidence under W-008.

## Earlier receiver operations

The December 13 convergence failure remains recorded. Automatic recovery
restored service. Neither UTC day qualified and the attended checkpoint
was missed. Preserve the no-replay hold and the private receipts.
The published sections below retain the original approvals, observation
limits and failure details. Use W-025 for startup and W-008 for offset
work. Neither authorizes a receiver change.

## [W-006 offline preparation](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#w-006-offline-preparation)

## [December 13 short trial result](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#december-13-short-trial-result)

## [W-005 short operation review](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#w-005-short-operation-review)

## [W-010 integration](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#w-010-integration)

## [Independent recovery and epoch qualification](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#independent-recovery-and-epoch-qualification)

## [Offline trial qualification](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#offline-trial-qualification)

## [Second readback results](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#second-readback-results)

## [Second readback review](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#second-readback-review)

## [W-013 offline qualification](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#w-013-offline-qualification)

## [December 13 readback attempt](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#december-13-readback-attempt)

## [Readback admission](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#readback-admission)

## [Readback preparation](https://github.com/Racerx323/homelab-ntp/blob/1db51ccfb34330fd8d1e2d1d48dbdeb7f64c3264/changes/2026-12-13-serial-shm-trial/WORK.md#readback-preparation)

## Execution record

For W-009–012, check whether proposed frames contain only poll payloads
and whether existing acquisition checks cover single submission, corrupt
responses, UART drift and exact termios restoration. Reject any setter or
unbounded sequence. These local checks cannot demonstrate native service
recovery. The original GPSD publisher timed out. The Savannah mirror
matched the pinned 3.28 digest.

December 13 decision `9d2eb16e-10f1-4b6a-b615-bf152f03d8d5` approves
the revised sequence. The prior +0.050301 s estimate remains historical.
The December 13 observation digest matched on reread. No new live action
was taken during reevaluation. Checksum-verified GPSD 3.28 source showed
that the NAV-PVT timestamp mask excludes fullyResolved. NTPsec 1.2.6
source resolved the conflicting flag1 descriptions in the driver manual.
The independent raw flag check remains necessary. Revisit both findings
on version changes.

December 13 approval `f0e80a2c-2afc-4caa-b93f-5be36529de51` covers one
five-minute read-only inspection of j2-svntp1, including the existing GPSD
stream, supervisor, startup policy and configuration hashes.

**Consumed once**, December 13, 15:25:52–15:30:52 UTC. Exit 0, empty
stderr, same boot at both endpoints. Both WATCH requests were acknowledged.
Private record at `/home/aaron/code/.local-evidence/serial-shm-51-20261213.z68UZYlL/`.
`inputs.sha256` binds the inspection text and pre-inspection plan.
`observations.jsonl` SHA-256
`db83100ab3b52303418b10aad399fa119aae049508d07c70bf4ae3e51ccd9334`.

GPSD 3.28 reported NMEA0183 at 115200 baud on /dev/serial0. All 3,300
recorded sentences passed checksum. Each second contained GNRMC, GNVTG,
GNGGA, GNGLL, two GNGSA, three GPGSV and two GLGSV on average.
No UBX packets appeared. All 300 RMC reports had status A and all GGA
reports quality 2. TPV reported mode 3, status 2 and ept 0.005 s without
leapseconds. RMC, GGA time of day, TPV, TOFF (NTP0) and PPS (NTP2)
matched for 300 consecutive seconds. GGA used the observation date.
Withholding one RMC epoch in memory flagged only the affected 64-second
test interval. This checks missing evidence handling. Resolved UTC remains
unknown for all five minutes. TOFF clock minus real time had a median of
42.219 ms, a GPSD timestamp difference distinct from peerstats bias.

NTPsec 1.2.6 used /etc/ntp.conf with the baseline hash and directives.
The accepted manifest matched the [December 9 record](../2026-12-09-source-upgrades/WORK.md).
The supervisor matched the manifest. Both it and the optional PPS helper
matched revision `7c840065` by SHA-256. The inspection found no PPS helper
entry in the manifest's files map. The active service arguments and policy
support the direct launch documented in the plan.

December 13 planning checks passed for Markdown, local links and anchors,
whitespace and redacted secret scanning. The workspace verification helper
reported no changed files and did not establish checkout coverage.

Planning source revision `f3cab30f37913ee3686133da7b4940491fbd81c2`.
The previous approval covered the December 11–12 assessment only and was used.
Trial state **not approved**. No execution bundle, attempt or trial receipts.
Keep raw evidence outside Git under a new private operation directory in
`/home/aaron/code/.local-evidence/homelab-ntp/current/`. Record the exact
path, input hashes, approval reference and consumption state here at execution.

## Standing limits

Preserve the plan’s acceptance and recovery requirements. No operational
authority carries forward from a dated record.

## December 22 failure-path review

W-021 and W-023 resumed for engineering and qualification. The existing
interruption tests begin after a receiver write. Before the first intent,
cleanup can restart service without the cleanup receipts needed to launch
independent verification. Test interruption before the first write and
preserve the untouched active-service case. Monitoring also needs a
recovery-first observation. The current collector drops worker liveness
during recovery and the evaluator can miss an early exit between polls.
Use the existing tests to check failed and normal recovery, partial
observations, monitor exit and the seven-minute progress boundary. Keep
journal exit time separate from detection. No receiver action or replay.

### December 22 qualification boundary

Use short-lived, independent test processes for the worker and monitor.
The prior observer-loss exercise stopped its only reporter. It could not
show whether an observed process exit reaches the operator while reports
continue, or whether live heartbeats conceal unchanged segment progress.
Exercise real elapsed time, exact source invocations and the installed
collector and deadline logic with no receiver access. Stop after one
bounded observation per failure. This cannot qualify receiver reversal,
production source transport or workstation loss across a real trial.
Preserve the independent recovery hold.

### Recovery engineering

The pre-write interruption path now restores saved terminal settings
and enters the same restart and independent health check as reversal.
An untouched active service stays up. An unexpected active service with
saved UART state stops cleanup. Local tests covered all three interruption
points. The 12 receiver tests and repository checks passed. Native service
ordering, timed recovery and actual service health remain open. A rebuild
uses the maintained trial script with its existing dependencies. Preserve
the original stage and bind any future stage to newly reviewed sources.

### December 22 native recovery and source review

The interruption suite substitutes systemctl. It cannot show whether
systemd runs the stop hook after a killed worker, starts an independent
verifier or preserves the exit across unit unload. Use one networkless
Debian container per outcome with a disposable service, real stop hooks
and a substitute device and health sample. Check the original deadline,
invocation and outcome after worker failure and timeout. Stop at manager
evidence. This cannot prove UART reversal or live time service health.

The saved .51 IP entry failed strict checking. The presented key matches
both retained NTP bundles and the maintained receiver-client alias.
Strict alias validation verified j2-svntp1. Keep the IP entry unchanged.
Monitoring and NTP must verify all restricted endpoints independently.
Aaron offered j2-svnjn2gbdev as an always-on monitor. Check compatibility
without moving workstation credentials or starting a workload.

#### Qualification disposition

The [native qualification](PLAN.md#w-023-independent-qualification)
used the December 22 fleet receipts. NTP retains the private
`w023-baseline`, `w023-timeout1`, `w23clock-*`, `w23timer2`,
`w23jetson`, `w23source`, `w23worker` and `w23pin51` records until
pilot disposition. Keep failed diagnostics. The first disposable
run wrote success but its enclosing shell exited one. The container
was gone. The baseline admission extension and timeout case recorded
runner and stop results separately, both zero. The first timestamp
reader waited on a literal escape. Closed its five sessions. Bounded
line-based reads completed on all hosts. No live workload started.

| Check | Result and limit |
| --- | --- |
| Native automatic cleanup | Debian systemd 257 accepted the 56-hour baseline properties. Worker exit 7 after service stop triggered cleanup, restart and a separate verifier with successful exit. A three-second worker timeout restarted the service too. Injected health failure produced a failed verifier exit and no health receipt. The original 1,920-second deadline and service and verifier invocations matched. The device and health sample were substitutes. No proof of live PPS, UART or fallback safety. |
| Identity | Pinned administrative SSH verified both NTP peers, svmf, j2-svpi3bmf and the proposed Jetson. No baseline or verifier was running on .51. The source sampler was absent on .51 and the Jetson. svmf lacks the operation SSH configuration. Administrative access cannot qualify forced commands. See [Monitoring](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#w-023-remote-readiness). |
| Clock | Both servers selected PPS with leap zero. Four short SSH exchanges per host showed less than 6 ms of apparent spread across overlapping samples, assuming stable clocks over about 1.2 seconds. All three consumers reported .50. The timer marked packet 553 ignored and accepted 554 at 16:36:26 CST. Neither snapshot proves continuity, the full relative rate bound or skew during admission. Do not substitute these readings for the protected clock policy. |

W-023 remains blocked for solo operation. NTP must verify automatic
safe recovery without external help, including the effect on direct
clients if health cannot be established. Preserve the earlier
proportional containment decision. Do not infer unsafe time from a
missing proof. Reconcile actual service and dual-stack client evidence
before proposing a restriction. W-006 remains failed and held.

### W-023 verification after restart

A rejected verifier launch can leave Monitoring reporting pending until
the restart deadline. NTP owns recording failure at launch. The earlier
manager cases exercise a running verifier only. Use the same isolated
manager to refuse startup and separately fail after health is recorded.
Stop at proof that restart survives both and neither permits acceptance.
These checks cannot establish the time served to clients.

December 22 CST. [R4 and clock disposition](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#r4-sustained-rehearsal)
support the short cadence only. The revised stop hook preserves the first
failure if the verifier launch fails after restart. In four isolated
Debian systemd cases the substitute service restarted without an external
controller. Worker exit 7 allowed successful verification. Worker timeout
with a missing sample retained failure. Manager refusal recorded failure
without verifier intent. Exit 7 after a successful health sample failed
the final exit check. No deadline extension or retry. Include the revised
hook in the next reviewed stage. No change to ordinary installation.

**Independent recovery evidence.** On December 17 UTC, both hosts had
1,088-second gaps in SHM(2) samples. Native statistics show the following
source changes, rounded down to seconds.

| Host | Reference unreachable | Network selected | PPS reselected |
| --- | --- | --- | --- |
| .50 | 15:41:52 | 15:43:10 | 15:51:28 |
| .51 | 15:42:20 | 15:43:56 | 15:51:56 |

Both depended on network sources at once. Neither the cause nor
historical authentication follows from those records. Sparse loop
samples leave gaps over ten minutes. Current checks found .51 active
with its startup gate passed and both servers answering over IPv4 and
IPv6 at stratum one with PPS and leap zero. They cannot reconstruct
client replies during the earlier loss.

**Next check.** NTP owns correlating direct IPv4 and IPv6 client replies
with reference changes and the restart window. Use retained or passive
observations first. Require evidence of safe replies or effective
automatic protection without external intervention before solo use.
A failed verifier alone does not justify withdrawing a healthy server.
No induced loss, receiver action or service restriction approved.
Retain private December 22 r4loss, r4long, r4health, r4dual and w023-r4
receipts through W-023 disposition. Return the result to AC-014.

### Independent monitoring access

NTP owns the Jetson client path. The workstation identity cannot be
copied to it. Current checks bind only the IPv4 source and the monitor
can overwrite a newer lease with an older receipt. Qualify restricted
status and receipt commands, source binding and stale receipt rejection
in the existing suite. Stop at the command and record boundaries.
Use independent native client reads for routing. Only a separately
authorized installation can prove the production keys and privileges.
Monitoring owns interval coverage and source continuity.

December 22. Both [forced status commands](../../ntpsec/docs/OPERATIONS.md#jetson-access-and-independent-recovery-checks)
returned matching host and boot and passed native peer checks via
operator access. This does not exercise delegated sudo or SSH keys.
The Jetson reached both peers over both families with matching nonce,
PPS, leap zero and stratum one. Its default temporary IPv6 source had
7,851 seconds of preferred life. Explicitly binding the existing
non-temporary address worked on both peers. Its advertised lifetime
was about one day, so verify renewal during the operation. No network
settings changed. Retain private jetstatus, w23route, w23jetclient and
w23boundjet records through W-023 disposition.

December 13 UTC receipts distinguish the two operations. The earlier
short trial obtained four PPS replies at 17:53:54 after recovery.
The later failed baseline's ninth and last monitor receipt was at
19:24:11, before restart at 19:26:37. The short trial cannot fill
that gap. Keep the original private restored.json and monitor.jsonl
with their respective runs.

The revised receiver requires separate monitor sources and serializes
bounded updates. Offline checks rejected wrong roles, wrong source,
oversize, older and expired lease submissions. The separate read-only
recovery command produces diagnostics only. No recovery transition
occurred during the native reads. Direct client safety remains open.
Before exposure, qualify the exact restricted principals and recovery
schedule with disposable state. Do not extend the consumed R4 grant.
[Clock and monitoring handoff](../../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/RESULT.md#production-access-and-clock-coverage).

## Portfolio

```json
{
  "schema": 1,
  "project": "serial-shm-trial",
  "owner": "homelab-ntp",
  "status": "in-progress",
  "last_reconciled": "2026-12-25",
  "next_action": "W-008",
  "blocked_by": [
    "W-023 receiver trial remains paused separately."],
  "decisions": [],
  "reviews": []
}
```

## W-024 execution

December 25. Aaron approved the reviewed pair and one Munin start for
the observed bind error plus one after each boot for the same cause.
Private w060-ntp-20261225 holds the reviewed manifest, attempt markers,
bounded observations and exit statuses through operation reconciliation.
Both peers served PPS with reach 377 and responded over both families.
.50 Munin recovered on the assigned addresses. The first master query
had a quoting error. Corrected reads returned synchronized PPS on both
nodes over IPv4 and IPv6. .51 returned after one boot, initially selected
serial time, then an authenticated network peer, then PPS. Keep these
startup samples out of the steady-state comparison.

At 10:33:33 CST .51 showed PPS offset +0.132 ms, peer jitter 0.379 ms,
reach 377, three authenticated peers and no leap warning. PPS selection
began 56.030 seconds after ntpd restart. No step appeared in protostats.
Both clients and both master paths passed again before .50. This is
service recovery. The loop filter still showed startup history.

The .50 SSH check passed at 10:34:25. NTP was still starting. A
client received no eligible response during the startup step. Dual-stack
stratum 1 replies returned by 10:35:37 with about 39 ms between nodes.
Munin returned without manual intervention.

OBS-05. The .50 boot changed the four-week forecast. The postboot
timer settled on December 25 at 11:18:02 CST after the initial step.
Aaron should resume Codex January 22 at 13:00 CST to check the actual
trigger, retained maintenance receipt and next timer. No console or
rerun. If missed, inspect retained evidence promptly and record gaps.
Recalculate on another reboot. The scheduler confirmed the replacement
in both views. Only the unchanged December 31 definition was retired.
Seven remained. Notification retains the verified w060-ntp-20261225
receipt through delivery and retirement.

[Notification W-039](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-25-replacement-alert-gap)
owns missing .50 Munin contacts. The master collected both nodes.
Kuma recorded both outages. Do not equate collection with alerting.

At 10:56 CST .50 passed after a −201.052 ms startup step and first
PPS selection about 43 seconds after ntpd restart. PPS offset was
−1.964 ms with 0.936 ms peer jitter. Both nodes had reach 377, leap 0,
stratum 1, three authenticated peers and matching reviewed inputs.
The master fetched both over both families and independent clients
agreed within 2 ms. Both boot transitions and recoveries met W-024.
No calibration changes. Omit December 25 from full-day comparisons.

The older phase4-maintenance-execution-20261203-v1 outcome was
unavailable at the former readiness link. NTP owns locating the
original before relying on that historical receipt. Current scheduling
uses the December 25 timer readback.

December 25 CST. Both postboot leap jobs exited successfully, .51
at 11:05:05 and .50 at 11:18:03 by start time. The next timers read
January 22 at 11:17:29 and 11:26:14 CST respectively. Both still
served PPS at stratum one with reach 377. The verified 13:00 CST
review follows both forecasts. These starts do not prove recurrence.

## W-025 local results

December 25. Both hosts retained valid drift files and the same serial
and preferred PPS directives. Only .50 included version 3 and upstreams.
The .51 mirror plus those two inputs matched the entire .50 runtime.
All 96 startup, fleet input, acquisition, service cutover and release
tests passed. The new comparison caught a test expectation using an
abbreviated diagnostic. Correcting it confirmed that a correction
alone fails admission. Pairing the exact corrected NMEA command with
the final file preserved the PPS bootstrap and reversed to zero.

The live .51 refresh still needs the matching installed release, SHM
helper build and recovery rehearsal. The comparison did not install
a runtime trial selector. Keep the extended trial approved and idle
until host-local recovery and the paired promotion path are qualified.

## W-025 installed release review

The verified ntp1 hostname matched the installation fingerprint and .51.
The numeric SSH entry initially conflicted. Aaron repaired it. Strict
numeric SSH now matches the hostname and installation fingerprint. All six changed caches reproduced byte for byte from
the installed, pinned sources. Preserve full admission checks. The 159
entries omit the service CLI and PPS helper, although an older PPS file
is present outside the manifest. The existing refresh assumes both were
previously managed. Extend its test with this exact helper layout and a
partial-layout rejection. Verify build and rollback without changing
the daemon, runtime defaults or calibration. A native release comparison
and recovery on the target remain required.

The original input test lacked a helpers map. Absent metadata now grants
no legacy additions. All 144 focused tests and repository checks passed.
The first candidate addressed only the CLI and PPS helper. The native
review below supersedes its incomplete inventory. Fresh builds retain the standard helper list. On .51
verify the older unmanaged PPS file separately and preserve its exact
bytes and mode for recovery. Reconcile caches using the December 9
procedure before native admission. No live manifest change or staging.

The existing activation guard expires at 45 minutes, so it cannot
supervise a two-day offset. Keep its limits intact. W-008 needs a
separate host-local stop and recovery demonstration with observer loss
and the final UTC deadline. The retained December 23 and 24 UTC files
each yielded 1,350 distinct serial and 1,350 PPS samples with maximum
gap 64.001 s. Serial medians were −50.4642 and −50.5442 ms. PPS medians
were −0.0021 and −0.0025 ms. These are uncorrected collection checks
only. Exclude the activation day and do not backfill a missed interval.

## Native startup rehearsal

December 25. Both hosts use matching NTPsec and GPSD source commits,
the same systemd unit and identical ntp.conf contents. The modes are
0640 on .50 and 0644 on .51. Both report NTPsec 1.2.6. Source options, package, kernel and Python
records match. Of 36 file-backed ELF sections only the GNU build ID
and debug line strings differed. The executable code matched. The
older .51 installation tracks three helpers. The December 9 upgrade
retained each host’s inventory. Its unmanaged PPS and pairing files
must be backed up alongside managed files. The .50 manifest tracks
eleven helpers and the native SHM executable. Fresh installation also
has two newer commissioning tools outside this migration.

Aaron approved an unprivileged scratch build only. The [rehearsal](../../ntpsec/tests/native_startup_refresh.py)
checked the accepted .51 identity and six reproducible cache differences.
Only the scratch manifest incorporated the reproduced cache hashes.
The ARM64 refresh built the eleven-helper layout and 168 files.
The compiled SHM helper matched the installed .50 binary byte for byte.
All eleven changed shadow files reversed, including original modes and
absences. The boot, invocation and accepted manifest stayed unchanged.
Scratch retired. NTP keeps the private ntp51-native receipt through W-025.
No installation, daemon interruption, calibration or release adoption.

The disconnected private IPC test recovered interrupted grants and
restored SHM ownership after supervisor failure. This does not qualify
host-local rollback on observer loss. Before deployment, reconcile the
cache predecessor, configuration mode, helper ownership, service profile
and target rollback under a reviewed operation. Keep the 45-minute
startup guard separate from W-008's two-day recovery requirement.

## W-025 production parity

December 25, 16:12–16:23 CST. Aaron attended and approved the sealed
.51 transition with protected recovery. The local 20-minute timer
preceded the stop. The switch preserved the daemon builds and learned
drift and reconciled six reproduced cache records. Both inventories
now contain 168 entries. All eleven helpers, native SHM executable,
service unit and both configurations matched by content and metadata.
Both ntp.conf files and supervisor profiles are root:root 0640.
The prior build ID and debug path differences remain outside this change.

Both active supervisors recorded ordinary startup with valid drift.
Missing and invalid drift were exercised offline. No live drift removal.
The initial unsynchronized kernel report cleared. .51 selected PPS
after NMEA. Reach filled before jitter settled. Three passing samples
at 573, 608 and 645 seconds from admission showed all five sources at
full reach, three NTS peers with cookies and PPS jitter below 1 ms.
Both hosts served PPS stratum 1 over IPv4 and IPv6. No unexpected
restart. Acceptance rechecked inventory and invocation, disarmed the
timer and passed subsequent client checks. No recovery was needed.
Both remain at zero. No reboot or receiver change.

NTP retains the sealed input, consumed controller, observations and
acceptance in private parity.l66nBWub and the target backup through
recovery review. No replay. The active mirrors now test equality
without filling missing keys. The historical direct cutover does
not define a new installation. Use the fleet path.

W-008 remains separate. Prove paired startup and automatic restoration
of zero on lost observation, unsafe state and expiry before starting
the two-day trial. This timer covered only the parity interruption.

## W-008 recovery qualification

The parity timer covered a short file replacement. It cannot detect
a stalled observer during two settled days. Test whether systemd can
keep the offset and paired helper private to one transient unit, then
launch an independent zero-profile check on timeout, health rejection,
observer exit or stall. Use disposable files and units only. Check the
actual bootstrap parser against both views. Stop after the four native
outcomes or a mismatch. This cannot prove real daemon recovery, external
client coverage or alert delivery. Leave both production services alone.

### Native private configuration and recovery result

December 25. Aaron approved a five-minute isolated rehearsal on .51.
[The native test](../../ntpsec/tests/shm_recovery.py) used the verified
installed profile, parser and configuration. The corrected final command
matched the private promotion command and produced the same PPS bootstrap
as zero. The unpaired change and duplicate inputs failed offline.

| Injected condition | Native result | Independent zero check |
| --- | --- | --- |
| Seven-second expiry | timeout | Passed |
| Unsafe result | exit 42 | Passed |
| Observer killed | signal | Passed |
| Heartbeats stopped | watchdog | Passed |

Each test used a different verifier invocation outside the trial mount.
The scratch area and all units retired. Boot and production invocation
were unchanged. PPS retained full reach, ntp.conf remained root:root 0640,
and both hosts passed dual-stack client checks. NTP retains the sealed
inputs, results and cleanup under private shm51-proof-sxsTinjO through
W-008 disposition. No production activation or receiver command.

These tests prove access to the zero files after failure. They cannot
establish daemon restart and reacquisition. For that question use one
attended .51 service cycle at zero, with native automatic start on exit
and a separate bounded fallback. Retain the existing production unit.
Keep the long trial held pending actual recovery, external client and
alert coverage. W-023 receiver changes remain out of scope.

### W-008 reference days and retention

Verified .51 on December 25. The installed retention program matched
[maintenance-success.py](../../ntpsec/scripts/maintenance-success.py).
Daily cleanup selects inactive files older than 29 whole days. Each
series retained 31 dated files including today. Free space was 106 GiB.
Review retained measurement evidence on the first waking morning after
the second full UTC day. Preserve it before rotation. Safety observations
and automatic restoration cannot wait for that review.

| UTC date | Zero serial median (ms) | Predicted median with +50.238 ms | P5–P95 width (ms) | PPS median (ms) | Median PPS jitter (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| December 23 | −50.4642 | −0.2262 | 10.1834 | −0.0021 | 0.0049 |
| December 24 | −50.5442 | −0.3062 | 11.1735 | −0.0025 | 0.0052 |

Each day had 1,350 samples per series, clean 64/64 clock reads,
1,350 PPS selections and zero serial selections. Both PPS tails stayed
within ±0.1 ms. The predictions use the pooled candidate. The earlier
held-out comparison used the training estimate. Neither is a corrected
measurement. Keep the December 25 restart intervals out of both days.
NTP retains the reference archive and summary under private
shmzero-3ybRHWFU through the W-008 comparison.

### W-008 external observations

Aaron approved one in-memory Jetson client check after automatic
review denied transfer of the private client source. The explicitly
bound IPv4 and non-temporary IPv6 sources reached both servers with
matching nonces, PPS, leap zero and stratum one. The stable IPv6
lifetime refreshed, but each advertisement covers about one day.
Check renewal and the exact source throughout. No client installed.

[Monitoring integration](../../../homelab-monitoring-observability/supervision/integrations/ntp/README.md)
names the paused receiver worker and monitor. Its capture record relies
on receiver segments. Use W-008 timing sample progress, authenticated
dual-stack receipts and the actual trial and recovery invocations.
Recheck independent loss detection and incident acknowledgement on the
intended path. A single Jetson observation cannot supply that coverage.
Keep source credentials off the workstation handoff. The operator is
Aaron. Retain observations with the W-008 reference archive.

### W-008 live recovery

December 25, 16:37–16:48 CST. Aaron approved and attended the sealed
[zero-only probe](../../ntpsec/operations/shm-zero-recovery.py). Admission
matched installed files, boot, peer health and clients. The 90-second
fallback armed before the stop. The local exit hook started the original
service with a new invocation. The fallback was cancelled unused.
The startup journal reported initial unsynchronized time. PPS was
selected by 70 seconds. Full reach preceded acceptable jitter.

At 577, 609 and 641 seconds all five sources had full reach, three
authenticated upstreams had cookies, both servers selected PPS and
all four workstation client checks passed per round. Final .51 offset
was +0.0775 ms with 0.3741 ms jitter. Both boot identities held.
No unexpected restart or manual recovery. Verified unchanged installed
bytes and root:root 0640 on ntp.conf. Temporary units and files retired.
NTP retains the approved inputs, invocation, logs and cleanup in private
shmzero-3ybRHWFU through W-008 review. Do not replay.

The zero restart and the four isolated failure branches passed separately.
The first proves real reacquisition. The second proves private profile
removal. Neither tested the full corrected service losing its external
observer. Before exposure, bind independent client freshness to the
watchdog and fixed UTC expiry, qualify the combined recovery and alert
paths, and recheck UTC evidence, peer health and clocks. Confirm attended
activation against that candidate. The short trial UTC exception does
not establish receiver validity for the extended observation.

### W-008 monitoring decision

December 25. Reuse the installed NTPsec statistics for both full UTC
days, ntpviz for trends and Munin for fleet health and notifications.
Keep the raw daily samples for medians, tails, selection and coverage.
No new collector or Netdata enrollment for this measurement.

At 17:05 CST the master had recent successful hourly publications for
both nodes. Both five-minute Munin health records showed PPS, full
reach, synchronized stratum one and passing offset and jitter limits.
The .51 archive captured degraded jitter and reach at the 16:37 restart.
Its PPS selection series stayed at one through the interval despite
observed acquisition from NMEA and a network source. The active health
contacts point to Mailrise. This check did not establish message receipt.
Cloud inventory found the Netdata Parent and neither NTP server.

The live gap is a client losing service between polls. Use the existing
dual-stack client for external replies and native NTP queries for source
and PPS health. Reuse the tested systemd expiry and watchdog for local
restoration, independent of graph publication and notification delivery.
Verify stale client evidence actually triggers restoration and test
the existing alert and acknowledgement path before unattended use.
Check UTC validity separately. Keep the receiver experiment paused.

### W-008 loss of client observations

The prior stall test stopped the observer itself. It did not prove that
a running observer stops feeding the watchdog when a client report ages
out. Use one disposable .51 unit with the existing private configuration
and a single successful, invocation-bound dual-stack observation over SSH.
Withhold further reports. Require timeout through the watchdog before
the runtime limit and verify the original profile independently. Stop
there. Do not alter production or infer that the permanent external
client is installed.

### W-008 client loss result

December 25. Aaron approved the isolated .51 rehearsal. Both clients
on each server returned PPS stratum one. The workstation submitted one
invocation-bound receipt. With the observer still running, repeated
reads of that unchanged receipt did not refresh the watchdog. Systemd
reported watchdog expiry. Independent verification saw the original
profile 20.56 seconds after receipt. The service invocation, boot and
installed files were unchanged. PPS retained full reach and cleanup
passed. This tested the private mount, without restarting production.
NTP retains the native receipt under private shm51-proof-kRGWL4FX.
The superseded offline input shm51-proof-wxAIQ5Ea never ran on target.

The initial GPSD filter returned no rows. Correcting the talker match
returned nine valid consecutive RMC seconds consistent with system UTC,
selected PPS and three full-reach NTS peers, each with eight cookies.
Aaron accepts fresh RMC plus NTS agreement for the extended offset-only
measurement. The receiver's explicit resolution flag remains unknown.
Keep private utc51-8EgJTYOY and utc51-vn4p7r3Y through W-008 disposition.

Next bind the actual independent client's successful checks to fresh
trial receipts. Reject replay and test alert delivery before the
attended activation. The isolated 20-second limit is a test interval.
Do not use the workstation as the two-day sender. Both offsets stay
zero pending activation. Keep the receiver experiment paused.

### W-008 independent client integration

The first receipt came from the workstation. It could not prove a
workstation-independent path. Use .51 to request fresh nonce-bound
Jetson observations over a restricted SSH key. Exercise the actual
client on both families and both servers. In the private mount rehearsal
stop accepting reports after two successes and check watchdog expiry
and independent zero readback. Stop on a mismatch. Do not install a
permanent agent. Verify the existing W-022 test route separately from
incident activation. Require recipient confirmation.

### W-008 native link and alert result

December 25, 17:29–17:30 CST. Aaron approved the sealed native link
rehearsal, cleanup and one transient dispatcher. The [client](../../ntpsec/operations/shm-client.py)
ran twice from .51 through a pinned, source-restricted Jetson forced
command. Both rounds returned all four valid client responses. The
workstation launched the test and supplied no watchdog reports.
Withholding further observations in the private corrected profile
triggered watchdog expiry. A separate verifier read zero 20.74 seconds
after the last good observation. Production invocation and configuration
remained unchanged. PPS stayed selected at full reach. Verified retirement
of the login, disposable key, units and both remote directories.

The [one-shot alert check](../../ntpsec/tests/shm_alert.py) used the
installed W-022 adapter and protected service credential on j2-svpi3bmf.
The API accepted one attempt. Aaron confirmed one Pushover, one Discord
and one email receipt. The dispatcher retired. No incident was armed,
no retry occurred and recipient confirmation is separate from authenticated
incident acknowledgement. The test message was submitted after observing
the watchdog, without an automatic production incident trigger.

NTP retains private shm51-proof-vsVLKSzP and the dispatcher retains
its matching w008-test receipt through W-008 closeout. The first local
hook detected an overlapping plan edit. The isolated repeat passed.
For production use a fresh key, pinned boot and accepted route, verify
the alert trigger and acknowledgement against the approved operation,
then attend activation and recheck RMC, NTS and client health. Never
replay the test bundle. Both installed offsets remain zero.

### W-008 production binding

Aaron approved binding the independent client and automatic response
and proceeding to attended activation. Prior tests stopped short of
automatic alarm generation. Before any interruption, exercise the
actual deadline and dispatch path with a restricted source on .51.
Use W-021 and W-022, one expiry test grant and the existing login
acknowledgement prompt. Do not repeat the separate test sender.
Check boot bindings, a fresh report, silence, one automatic attempt,
recipient receipt and retirement. Do not use a test grant in production.
Prove the corrected mount and interrupted startup return to the enabled
zero unit. No new timing database. Leave the receiver unchanged.

December 25. NTP owns the [combined rehearsal](../../ntpsec/tests/shm_combined.py)
and [report adapter](../../ntpsec/operations/shm-deadline.py). Monitoring
owns the installed deadline evaluator and Notification owns dispatch.
The installed evaluator and adapter matched their sources on .75.
The active route had the three expected destination types. Offline,
the evaluator rejected replay and made only observer loss eligible
after silence. The paired profiles, reversal checks, repository suite
and secret scan passed. The private W008TEST-RuzmRxqH candidate
was unused at offline review. NTP retains it through W-008 review. The live result below supersedes this preparation status.

Both hosts showed zero, preferred PPS, stratum one, full reach,
three NTS peers and root-owned mode 0640 on ntp.conf. The three
statistics series each had 24 files on .50 and 31 on .51, with
over 100 GiB free on both. Recheck at admission. The draft
[settled observation loop](../../ntpsec/operations/shm-settled.py)
requires service continuity, supervisor coverage and a fresh Jetson
result before renewing the watchdog. Its health check accepted the
retained .51 measurement and rejected lost PPS, authentication,
reach and selectable network sources. No live capture has run.

December 25, 17:49–17:52 CST. Aaron approved and attended the sealed
rehearsal. Two Jetson observations reached the timer. The isolated
watchdog expired and verified zero 20.7 seconds after the last client
response. Live PPS remained selected. Observer loss triggered at 75
seconds. One attempt was accepted. Aaron confirmed one delivery each
on Pushover, Discord and email. The personal login proved receipt 58
seconds after the event, 133 seconds after the last observation. The
180-second loss limit held. The 30-second fallback had already fired
at 31 seconds. The alert recorded acknowledgement but the incident
remained held. The operator was given the longer acknowledgement
window without the shorter receipt deadline. Preserve that failure.

The controller exited 1 after an unmatched shell terminator during
timer host cleanup. Independent checks confirmed unchanged boots,
both temporary accounts absent, no test units, grants or scratch left
and the incident database retained. Restored the missing directory
guard and checked both rendered cleanup commands with bash syntax
validation. No replay. NTP retains the consumed W008TEST-RuzmRxqH
bundle and timer receipt through review.

The [solo response policy](../../../homelab-monitoring-observability/supervision/README.md#first-pilot)
sets three minutes for receipt and five for acknowledgement. The
authenticated response met both elapsed time limits. The earlier
escalation still holds this rehearsal. Repeating delivery solely to
beat the fallback would test operator speed. No repeat required for
delivery. The integrated recovery review below covers timely login, denial and replay.

Keep automatic recovery independent
of delivery. Bind acquisition, independent timer health, fixed expiry
and restoration to the production worker. Recheck UTC at admission
and select two complete UTC days after settling. No live correction.

### W-008 integrated recovery qualification

[W-022](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-022-corrected-credential-reader)
recorded a 21-second login response and rejected replay. Keep the
December 25 hold. No further delivery test. The remaining question
is whether the actual service returns to its original mounted files
when the controller exits. A private copy alone could not prove that
the service manager discards its override. Check the same transition
on a disposable service, including watchdog loss and expiry. Stop
there for local proof. NTP owns native service acceptance separately.

December 25. The [runtime helper](../../ntpsec/operations/shm-runtime.py)
restored both original file views and produced a new service invocation
on expiry and watchdog loss. The [isolated check](../../ntpsec/tests/shm_runtime_check.py)
passed on the workstation and on .51 under its unprivileged user manager.
The .51 boot and live service invocation held. Temporary units and source
were retired. NTP retains private w008-native-YOsKonEb through W-008
review. The earlier zero restart remains the evidence for real GPSD,
PPS and NTS reacquisition. Neither check exercised live corrected service.
The installed baseline matched the accepted inventory. The Monitoring
suite and joint handoff checks passed, including wrong-login denial,
late confirmation and replay. Keep the previous escalation recorded.

The [controller](../../ntpsec/operations/shm-control.py) stages a fresh
operation. Its [guard](../../ntpsec/operations/shm-trial.py) checks RMC,
NTS, original files, PPS, timer feedback and Jetson observations.
The guard uses a temporary systemd override on .51. It removes the
override and restarts the baseline locally on exit. Both expiry and lost
watchdog renewals reach that path. The independent timer host checks
its deadline and dispatcher before returning the accepted observation
time. Local checks covered stale replies, failed dispatch, client loss,
UTC gaps, grant parsing and shell syntax. The first live operation must
verify that feedback reaches .51 before the correction is applied.

Next, review a fresh sealed activation and critical event grant with
Aaron. Attend the first restart, require three healthy rounds and verify
the timer host is receiving capture reports. Keep .50 unchanged.
Inspect the restored service and both client families before recording
attendance at recovery. Preserve failed measurements and any hold.
Do not infer two-day coverage from successful restoration.

Historical proposal, [consumed December 25](#w-008-december-25-activation). NTP retained the unused private W008-SyeEe01j proposal through the
decision and W-008 review. The repository checks and private candidate
secret scan passed. No activation or grant installation. For this
candidate only, complete attended qualification before December 26
18:00 CST for the December 27 and 28 UTC days. Return before December
28 18:00 CST for zero restoration and verification. No reminders due
until activation is scheduled. If deferred past admission, choose a
new window and review a new candidate.

## W-008 December 25 activation

Aaron confirmed console coverage for both transitions and authorized
the .51 offset and primary incident dispatch. The controller consumed
the reviewed W008-SyeEe01j activation once. Source, live baseline,
installed supervision files, grant and PPS bootstrap matched. The
temporary view showed +0.050238 s and the installed file stayed at zero.
PPS returned. One upstream dropped from 377 to 376 during acquisition.
Both hosts still returned stratum one and leap zero to independent IPv4
and IPv6 clients at 18:50 CST. Aaron confirmed attendance for early
recovery and requested that the controller run to its own deadline.
No early manual cancellation.
NTP retains the private operation and review-W008-SyeEe01j records
through measurement, recovery and reminder retirement.

At 18:51:30 CST the guard reached its 900-second acquisition limit.
No corrected day qualified. The guard exited with acquisition expired.
The automatic restart removed the override and restored zero. The
installed baseline passed and both families returned synchronized PPS
from both hosts. The .75 observer confirmed alert submission and personal
acknowledgement. Automatic review initially rejected the attendance write.
Aaron explicitly authorized the separate controller marker, recorded once
after independent checks. The verified December 28 check-in was superseded
and retired after matching its receipt. Seven unrelated definitions remain.
Never reuse the grant or start a second capture.

## W-008 recovery and retirement

December 25 at 19:01 CST. PPS jitter fell below 1 ms and the verifier
passed three healthy rounds including independent client checks.
The timer recorded recovery-verified after 122 reports with no hold.
The acknowledged measurement failure remains. Aaron authorized retirement
after recovery. Verified boot continuity, grant, identities, invocation
and baseline, retained the terminal report and ran retirement once.
Readback confirmed both temporary accounts and operation paths gone,
timers stopped, grant removed and incident database retained. Both hosts
answered on IPv4 and IPv6 at stratum one with leap zero. The .51 service
was active at zero with PPS selected and full reach. No installation
default changed. No measurement review or reminder remains for this run.

## W-008 network reach

December 25 CST. AC-004 requires complete PPS reach. The rehearsal
required full histories on every source. Reusing that stricter rule
for a two-day trial made a missed network poll fatal without evidence
of timing loss. The old capture test replaced the health check entirely.
The amended plan keeps the zero rehearsal separate. No installer,
ordinary startup, deadline or recovery mechanism changed.

The [trial check](../../ntpsec/operations/shm-settled.py) now records
partial NTS reach and applies the same criteria in acquisition, capture
and zero verification. The [regression](../../ntpsec/tests/test_shm_trial.py)
accepted 376 and 375 and rejected degraded PPS, lost reach or authentication,
duplicate associations, loss of a selectable network alternative and leap
alarm. The retained native .51 sample at zero had upstream reach 357.
The old check rejected it and the revised check passed. NTP retains
the sample in private renewal-review-8VqFnF6g through W-008 review.
This cannot establish corrected timing or qualify a new run.
Repository pre-commit passed outside the sandbox after a local socket
denial and a Markdown spacing correction.

## W-008B attended offset

December 25 CST. Aaron authorized one new activation, both attended
transitions, Jetson checks, .75 primary incident dispatch and retirement
after recovery and acknowledgement. The previous retired dispatcher
refused further passes after the 19:01:42 final report. The first
failure was at 19:01:44. Its retained database confirmed recovery,
accepted measurement alert, acknowledgement and no hold. Cleared only
that retired failed flag with Aaron's permission. No old grant or timer.

NTP owns W008-3wYikKU2 and fleet-advance-sEIFpdCv privately until review
and retirement. Current checkout inputs, live baseline and supervision
matched. Original and corrected bootstrap matched. Jetson returned four
PPS responses at stratum one and leap zero. The reviewed .51 controller
started once at 19:44. Temporary +0.050238 s only. Two complete UTC days
are December 27 and 28. Preserve loss and expiry recovery. The separate
W-008B reminder verified one occurrence and unchanged private receipt.

At 19:54 CST the controller observed capture after three healthy rounds.
PPS selected at 377. Independent reports advanced from 47 to 48 with
no alarm or hold. The active process saw the correction and the installed
file retained zero. Statistics were writing. The guard, December 28
18:00 CST expiry, both .75 timers, feedback and its limit were active.
Aaron resumes at 17:30 CST or on incident. Daily acceptance remains open.

At 20:07 CST .75 reported capture, 85 reports, no hold and no alarms.
PPS remained selected at 377. Aaron resumes at the verified intervention
or immediately on incident. The reminder requires a manual session.

## W-008B early recovery

December 25 CST. The Webmin migration on .51 reloaded systemd at
22:08:13 and Webmin started at 22:08:21. Two later Jetson probes
completed. At 22:09:09 Jetson accepted SSH from .51. The probe user
manager and session started at 22:09:20. Audio startup failed repeatedly
under the restricted account. At 22:09:25 the client subprocess reached
its 16-second timeout. The session closed at 22:09:28. The local health
check had passed before this probe. No evidence isolates the remaining
delay or proves a Webmin cause. The measurement failed. Neither future
UTC day qualified. Review monitor startup costs and failure classification
before considering a separately authorized operation. Do not retry.

The guard restored zero. Runtime baseline and four Jetson checks passed.
Aaron attended and the sealed controller recorded attendance. The primary
incident was accepted and acknowledged. The independent verifier is
reacquiring full PPS history. The unchanged W-008B reminder for December
28 was retired and seven other IDs remained. Private fleet-advance-sEIFpdCv
w3 receipts belong to NTP through review. See the
[Webmin operation](../../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-25-first-webmin-wildcard-installations).

At 22:20 CST the verifier confirmed three healthy rounds, accepted
attendance and cleared the hold. Retained the private recovery receipt.
Aaron reconfirmed retirement. The sealed command retired the operation
on .51, Jetson and .75. Runtime directories and the grant were absent,
the incident database remained and the time service ran without an
override. Preserve the failure independently of service recovery.

## Jetson timing review

NTP W-008B, December 25, 19:44 to 22:10 CST. The Jetson journal
contained 117 session starts, 117 user manager starts and 585 audio
directory errors. Of 116 matched SSH acceptances and closes, the median
was 1.034 seconds and p95 was 2.090 seconds. Exactly one exceeded 16
seconds, the final 18.130-second session. PAM opened in at most 15 ms.
The later manager startup delay and repeated desktop services warrant
investigation. The audio errors across successful rounds cannot establish
causality. Session close measures session lifetime, not probe completion.
One session lacked a matched interval. Retain fleet-advance-sEIFpdCv
jet-latency1 and w3 receipts through trial disposition.

The [client](../../ntpsec/operations/shm-client.py) has a 4-second
connection limit and a 16-second total limit. [Capture](../../ntpsec/operations/shm-settled.py)
propagates that timeout before publishing the round. One missed client
receipt therefore ended measurement despite local health. This establishes
a missing observation. It does not demonstrate time failure or identify
Webmin as the cause.

Before any new trial, NTP should measure session setup separately from
four client probes on an uncorrected baseline. Reuse the independent
client. Qualify one fresh challenge only for a missing transport reply
within the original 45-second round, 65-second watchdog and supervision
deadlines. Recheck local health, coverage, boot and invocation. Never
renew progress on missing proof. Reject malformed replies, wrong identity,
failed probes, repeated loss or insufficient time. Preserve the loss and
automatic recovery. Review whether the day meets sampling coverage
separately. No retry, policy change or change to the failed days.
