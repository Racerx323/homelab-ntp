# Work ledger for the j2-svntp1 serial trial

## Current position

December 25. The [W-008 attended correction](#w-008-attended-result)
on .51 completed. Both hosts serve PPS with the original zero correction.
Both started with all sources. [W-025](#w-025-startup-parity) tracks the missing .51 cold-start policy. W-014 closed.
No permanent correction, reboot, PPS removal or receiver change.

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

W-025. Bind the .51 helper refresh to the installed release and rehearse recovery after [offline checks](#w-025-local-results). Preserve zero
correction on both hosts. Keep the W-008 calibration decision separate.

W-024. [Both reboots passed](#w-024-execution). Both postboot jobs passed. OBS-05 awaits the January 22 recurrence. No replay.

W-008. [Controlled NMEA proposal](PLAN.md#w-008-controlled-nmea-proposal) passed the brief .51 check. Aaron approved [two settled days](PLAN.md#extended-offset-trial) after startup parity and independent recovery qualification. Keep zero and leave .50 unchanged pending its spread and redirect review. W-023 requires
separate recovery proof and authorization before any trial. The December
25 review and reminder retirement are complete.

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
| W-008 | Reconcile permanent guidance and result | AC-005 | Open | [Short .51 trial](#w-008-attended-result) completed and zero restored. Two settled corrected days and explicit UTC resolution remain open. At closeout record each outcome and any unresolved items. If a supported path changes, update OPERATIONS and fleet qualification. A separately accepted permanent correction also needs host inputs, mirror, rebuild verification and history. |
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
| W-025 | Align .51 startup with fleet policy | Maintenance | Open | NTP P1. [Qualify both drift states](#w-025-startup-parity) and verify installed and rebuilt behavior before closure. |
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

## W-006 offline preparation

Qualify a fresh operation for two UTC days. Check whether the retained
GPSD, SHM and receiver records survive stream segmentation and exact
midnight boundaries. Verify that clock steps, missed observations,
inadequate storage, service drift and late convergence cannot produce
an accepted day. Verify independent cleanup on completion or failure.
The short operation remains consumed. Preparation alone granted no live authority.

December 13 review for `receiver-trial-51-baseline-20261214-v1`
under `/home/aaron/code/.local-evidence/homelab-ntp/current/`.
The sibling `-qualification` directory holds local test output.
The `-run` path holds fresh evidence under the approval above.

| Reviewed input | SHA-256 |
| --- | --- |
| manifest.sha256 | `45a44bb7b92f68f21569102bfaaaa8e067b4d9edb7d63a7b95acb053a40794a7` |
| stage.sha256 | `c43b41516888b60aa441f766d48f7c2e4300f91415ead2ebf2fc65dc3bb3b4b6` |

Verified snapshot files against working sources on
`f3cab30f37913ee3686133da7b4940491fbd81c2`. The new policy binds
the retained protected blocks and installed hashes to fresh dates.
Local key comparison matched. No boot ID carried forward.
The flattened stage passed import, six retained health comparisons,
simulated launch, monitor receipt, replay refusal and systemd unit
syntax checks. The independent recovery entry remains unchanged.

Replayed the retained binary streams through split reads and through
the capture loop with simulated time and health. All 60 joined epochs
matched. Accelerated accounting covered four hours plus 172,800 seconds
with exclusions on both sides of midnight. Checked deadline, space,
clock, receipt and recovery limits. All applicable pre-commit checks
passed, including independent recovery tests. The parent workspace
verifier could not identify a Git repository.

Only live evidence can establish space, actual systemd rendering,
workstation continuity, long-run stream delivery, convergence, eligible
peerstats intervals and recovery. Confirm operator coverage through
early abort or normal restoration. Keep .50 serving and require fresh
redirect and access confirmations. No launch on stale approval.

## December 13 short trial result

The operator approvals below were consumed once. Both hosts passed
admission with 3D fixes, dual-stack listeners, selected PPS at reach 377,
zero serial correction and three authenticated upstreams. The unit ran
from 17:24:15 to 17:45:04 UTC. Its main process exited zero and systemd
reported successful deactivation. All four observation checkpoints and
the final restored checkpoint passed on both address families.

| .51 schedule | UTC epochs inclusive | Joined seconds | Receiver tAcc range | Median TOFF / PPS (ms) |
| --- | --- | ---: | ---: | ---: |
| NAV-PVT plus NMEA | 17:33:27–17:34:26 | 60 | 47–54 ns | −53.194 / −0.0161 |
| NAV-PVT alone | 17:43:34–17:44:33 | 60 | 42–43 ns | −51.301 / +0.0070 |

Independent archive checks verified raw NAV-PVT checksums, all three
validity bits, valid 3D fixes and both SHM timestamp pairs per second.
Each capture contained 63 frames. Only the 60 complete joined seconds
chosen by the worker count. Medians use GPSD real minus clock timestamps.
Receiver tAcc is an estimate. Exclude all startup, transitions and short
observations from daily calibration and absolute accuracy claims.

The seven forward and seven reverse changes passed readback. Cleanup
restored all six NMEA rates before disabling NAV-PVT. Active RMC and
the original sentence mix were observed on both sides of that last change.
All six protected blocks and every port rate matched the baseline.
The final restart at 17:45:04 reached the restored checkpoint by 17:53:36.
Final client verification completed at 17:53:57. Both hosts retained
their boots and original hashes. At 17:54:17 both had selected PPS at
reach 377, leap zero, stratum 1 and two authenticated candidates. The .51
PPS offset was +0.0358 ms with 0.2573 ms jitter during recovery. The
Avahi compatibility warning recurred. Local ntpq was briefly unavailable
around planned restarts. All 42 sampled .50 checks had selected PPS and
reach 377. No forced failover, disconnect or timeout was tested.

Private evidence is in
`/home/aaron/code/.local-evidence/homelab-ntp/current/receiver-trial-51-20261213-v1-run/`.
All 551 files in target.tar matched target.sha256. Archive SHA-256
`1dc125cdc5a4d3f79e44e488f5b39bb043dd9a5dd3f0fa95b2b3846edeceeeda`.
Retain the matching .51 stage. No persistent writes to the receiver,
configuration edits, antenna power changes or 48-hour run occurred.

## W-005 short operation review

At 17:22 UTC the operator approved the sealed short trial
(`b3a56929-ef90-45f4-8848-0b3f8ae31193`), confirmed the .50 redirect
(`9cf2ad60-4ce8-4104-b89c-f03e261197b1`) and attended .51 recovery
(`7c9a4f03-ba52-4b74-84c9-1c0d8761c9c4`). Launch within ten minutes.

The offline review covered one fresh operation for .51. Can the proposed worker
prove the transient cleanup is armed before interrupting service,
reject changed admission inputs, require independent clients at each
stage and distinguish a recovered failure from a successful trial?
Use the retained service observations and local fixtures. Hold on a
failed check. Preparation conferred no live authority or reuse of either readback.

Private review directory
`/home/aaron/code/.local-evidence/homelab-ntp/current/receiver-trial-51-20261213-v1/`.
The SHA-256 of manifest.sha256 is
`e1e3a6ad14ebc9532412d0d0938bb32c2368c762621e27de5e1f6a661582415a`.
The SHA-256 of stage.sha256 is
`d2a6b891d90005f7b71dc082f6bcd75e08c004246fb903fd57905e38ed624c5d`.
Scope and plan bind one launch, the 10.1.3.141 workstation, direct
dual-stack tests, interrupted-service limits, recovery and the fresh
sibling evidence directory ending in -run. The sealed bundle contains
21 reviewed items, including ten target inputs. Verify both manifests
before use. Record new boot IDs at admission. The snapshot binds no
historical boot ID.

Base `f3cab30f` plus the exact working files in the manifest. Reviewed
the assembly against repository sources and private configuration hashes,
the W-010 receiver digest and saved SSH keys. The first temporary layout
had the wrong operation name and was rejected before submission. The
matching layout passed imports, manifest validation, simulated launch,
duplicate refusal and systemd-analyze verification of the generated unit.
Five retained healthy observations passed and the startup observation
failed as expected. The repository-wide offline hooks passed, including
41 acquisition and five trial tests. The snapshot and working tree passed
redacted secret checks. The workspace verifier found no parent checkout
and named no tests. The adjacent -qualification directory holds the
offline hook log and exit status.

Systemd property rendering, admission under installed permissions, both
GPSD schedules, UART release, ACK timing, matched delivery and real
recovery remain native uncertainties. The offline tests substitute service,
network and receiver I/O. A rejected prerequisite holds the operation.
No change to production, persistent configuration or timing acceptance.

## W-010 integration

Can a separate cleanup process reconstruct a pending change after loss
of the worker, regain exclusive access after GPSD starts, and recover
without relying on periodic output? Check this offline with a local
terminal pair, simulated service state and fragmented GPSD streams.
Use the reviewed seven vectors, effective board identity, 60 paired epochs
and original service recovery requirements. Hold on ambiguous state,
deadline, missing evidence or drift. No host contact or live submission.

The [worker](../../ntpsec/scripts/receiver-trial.py) uses an exclusive
terminal, protected write-once intents, full configuration polls and
separate GPSD raw and timing watches. The 13 retained replies remain
the reference. Concatenate MON-VER, CFG-PRT, CFG-RATE, CFG-TP5, CFG-GNSS
and CFG-NMEA in that order, including UBX headers and checksums.
The resulting SHA-256 is
`7ebfa2d9dbcbeb4725181a76d1134ae85282db885783062b09891f199659d03e`.
The seven rate vectors are checked separately.

The [integration tests](../../ntpsec/tests/test_receiver_trial.py) use
local socket pairs for 60 joined epochs and a pseudo-terminal for both
interrupted mixed output and complete suppression. A new Python process
reads the committed records and reverses changes, verifies traffic,
restores terminal settings and restarts the simulated service. The
initial terminal echoed data until the worker explicitly disabled echo.
The fixture first sent traffic during the preceding poll and now also
supplies it for the independent cadence check. Missing inverse ACKs
require fresh readback before recovery can advance. No automatic replay.

The sandbox blocked socket-pair writes. Local tests ran outside it.
Systemd is unavailable as PID 1 here. Unit verification covers syntax
only. The tests substitute service state, protected directory ancestry,
receiver responses and GPSD inputs. Real device release, GPSD delivery,
systemd cleanup and post-restart health remain unverified. W-005 must
provide the launcher and actual pre/post service checks. No operation
was sealed, submitted or approved for live use.

Validation passed on base `f3cab30f` plus working changes. The trial
worker SHA-256 was
`20e5f1dd970804d513d14ee66b24b3303da04e68a85b8076556fddde5761b70c`
and the rate helper SHA-256 was
`4e8de3a17e459f68a7096c97ecbb943d497f29abdb55801be4083845a2dbae67`.
All 41 acquisition and four integration tests passed. Repository-wide
pre-commit passed applicable hooks. Private logs are in
`receiver-readback-51-20261213-v2-offline/w010/suite2.log` beside the
readback run. The generated service properties passed systemd-analyze
verify with an inert main command. Vector, poll, link, Markdown, whitespace
and working-tree secret checks passed. The parent workspace verifier
reported no Git checkout and named no tests.

## Independent recovery and epoch qualification

December 13 offline approval covers part research and local checks only.
W-010 asks whether a fresh recovery process can use retained intent and
new readbacks after interruption, including loss of periodic traffic.
Hold on identity drift, unavailable control or unverified restoration.
W-003 asks whether the proposed one-second join rejects stale, ambiguous
and missing records without treating SHM availability as UTC validity.
R28 pages 375–378 exclude confirmedAvai on protocol 18.00. Use the
validity byte and independent epoch checks. A synthetic pass cannot
establish actual GPSD delivery or enable live execution.

The [revision 2.2 board record](PLAN.md#identity-and-authority) names
HAB-GPSPI+-ASSY in its pin table. The retained 168-byte MON-VER has four
extensions, SPG 3.01, protocol 18.00 and two constellation lists. It
contains neither MOD nor FIS. R28 page 356 treats these as optional.
This cannot establish a bare M8030, a packaged module, or flash presence
or absence. The newer USB-C product description does not identify PCB 5.9.
No matching component record surfaced in the workspace or the supplied
board descriptions. No host query or vendor message was sent.

The [recovery and epoch code](../../ntpsec/scripts/receiver-rates.py)
uses supplied observations. A separate local process read a simulated
interruption after the seventh change and produced seven inverse frames.
Private evidence is in the sibling directory
`receiver-readback-51-20261213-v2-offline/isolation/` beside the run below.
The interrupted process exited 42 as planned and recovery exited zero.
The outer shell reported 1. This reproduced with an explicit exit in
a minimal shell without receiver code. A local rerun using a final status
test in `isolation-checked/` exited zero with an identical trace. Independent review
of the two status files, order, checksums and resulting six-port vectors
passed against all seven retained replies. The test supplied simulated
ACKs, identity and traffic. It did not exercise systemd or real UART I/O.

The tests also cover interrupted reversal, missing control, silent output,
boot and device drift, stale or duplicate epochs, absent PPS, invalid fix,
unresolved time and unsupported confirmation bits. An uncertain inverse
that leaves the old state now stops without replay. W-003 still requires
raw observations, actual arrival timing and independent selection history.

All 41 acquisition tests passed, along with the retained vector comparison,
poll and link checks, Markdown lint, whitespace and repository secret scan.
The parent workspace verifier found no Git checkout and named no tests.

## Offline trial qualification

Approval `4c1fda42-844f-465a-b5d3-9c4e802a7de1` covered identity
review and offline qualification. No host contact or receiver writes.
The operator supplied PXL_20261213_163148172.jpg for .51, SHA-256
`75f1ad3138347c279bdba99735a1ac71ec54f014985d34362014ad1b68c06cd3`.
The Uputronics shield identifies the Raspberry Pi GPS/RAW/RTC assembly.
The PCB revision comes from inventory. Several M8 products share SPG 3.01
per the R28 product table. Leave the shield and shared antenna undisturbed.
The [board datasheet](PLAN.md#identity-and-authority) matched the October
SHA-256 in HISTORY.md. BBR support is documented. Retention duration,
saved contents and flash availability remain unverified.

The [offline checks](../../ntpsec/tests/test_gpsd_acquisition.py) compare
current-port changes against full rate vectors. All seven retained captures
matched the baseline and all fourteen proposed payloads matched PLAN.md.
Tests cover reversal at every prefix, uncertain write outcomes, unrelated
port drift, missing evidence, mixed traffic and corrupt or duplicate frames.
Synthetic NAV-PVT checks exercise framing only. The helper has no device
access. It requires externally verified timing and NMEA evidence. It cannot
restore hardware on process loss. Preserve the sealed readback worker.

All 38 acquisition tests passed. Poll checks, local links, Markdown lint,
whitespace and the repository secret scan passed. The workspace verification
helper could not identify a Git repository at the parent and named no tests.

## Second readback results

Private evidence is in
`/home/aaron/code/.local-evidence/homelab-ntp/current/receiver-readback-51-20261213-v2-run/`.
The SHA-256 of receipts.tar is
`82b8786910258d4a301fa4374eb2a6e78f735fe28a235c847997a9ffbfd51da1`.
Retain the matching .51 stage under
`/var/lib/ntp-fleet/receiver-readback-51-20261213-v2`.

The previous unit had no processes, cgroup or pending job. Its path,
capture exit 1 and recovery exit 0 matched the first attempt. After
retaining status and journal, we cleared only that failed state and
verified the name was free. All four staged hashes matched. The second
unit ran once from 16:20:22 to 16:20:24 UTC and deactivated successfully.
The worker completed capture and recovery. Offline verification with the
sealed parser matched all 13 ordered intents, captures and checksum-validated
replies. CFG-PRT contained a 28-byte response and a complete
10-byte ACK. No receiver setting, antenna power, routing or time1 changed.

MON-VER matched October exactly on ROM CORE 3.01 (107888), hardware
00080000, SPG 3.01 and protocol 18.00. UART1 reported 115200 baud,
mode 0x08c0 and protocol masks 0x0007 in and 0x0003 out. CFG-RATE
returned 1000 ms, one cycle and time reference 1. NAV-PVT was disabled
and all six queried NMEA rates were one per cycle on UART1. The protected
archive includes every port rate, TP5, GNSS and NMEA configuration.
The NAV-PVT receipt is a CFG-MSG rate reply. It contains no UTC flags.

Recovery verified the admitted device and saved termios and restarted
timeservice at 16:20:24 UTC. Ten consecutive active RMC epochs from
16:21:22 through 16:21:31 confirmed 1 Hz delivery. Exclude startup and
network selection at 16:20:50 from timing estimates. PPS was selected
by 16:21:41. The .50 check at 16:23:23 showed selected PPS at reach 377.

The startup gate matched five samples each on NTP0 and NTP2. At 16:29:13
PPS reached 377, 8 minutes 49 seconds after restart. At 16:29:27 both
boots and all eight file hashes matched admission. Both nodes had three
authenticated reachable NTS peers with two candidates and replied to
independent IPv4 and IPv6 queries with stratum 1, leap zero and PPS.
The .51 service showed zero automatic restarts and the familiar Avahi
compatibility warning. Its PPS offset was −0.1381 ms and jitter 1.7871 ms
at full reach. These are recovery observations only. The startup gate
does not establish settled precision or qualify the future UBX trial.

Offline review matched the proposed rate changes and inverses to the seven
captured CFG-MSG vectors and UBX-13003221 R28. The workspace verification
helper reported no Git repository at the parent and named no tests.
Local checks covered the poll frames, document links, Markdown, whitespace
and a redacted secret scan of the change directory.

## Second readback review

Preparation approval `ec40ba60-44c1-44e2-aaf2-733a9f312a98`.
The operator approved `receiver-readback-51-20261213-v2`, conditional cleanup
and confirmed the .50 redirect at admission (16:18 UTC, approval
`10232b6b-9ffe-4624-b5a4-a2adbe067311`). Both hosts passed preflight at
16:18 UTC with selected PPS, reach 377 and dual-stack client replies.
The private review directory is
`/home/aaron/code/.local-evidence/homelab-ntp/current/receiver-readback-51-20261213-v2/`.
SHA-256 of manifest.sha256 is
`6fb0f0ff186f86575aa0986200ac70c54146e9ff5a7ff5d62d04564e9e184ece`.

All twelve entries verified. Nine repository inputs matched the working
tree, including the W-013 worker. All 35 focused tests passed. The sealed
parser accepted the original MON-VER and held the incomplete CFG-PRT until
the synthetic ACK suffix was appended offline. The private snapshot passed
secret scanning. No host contact occurred during preparation. Native ACK
timing and responses beyond CFG-PRT were unknown at sealing.

The original fixed-name unit ended failed. If still loaded, scope.txt
permits clearing only its verified failed state after retaining evidence
and checking prior recovery. Hold on mismatch or activity. Start within
ten minutes of maintenance approval and redirect confirmation. The approved
operation must use the four staged hashes and the sealed plan and runbook.

## W-013 offline qualification

The original worker rejected a second sync marker before validating the
first frame. The [updated parser](../../ntpsec/scripts/receiver-readback.py)
validates individual frames and waits for incomplete input within the
existing limits. Worker SHA-256
`6de2473bbc5a6a986253d898ea695c191f4b42466d108bc4732a37e0bc73ba6a`.

The original receipts archive matched its recorded digest. A local
pseudo-terminal replay of the 32 bytes timed out without accepting an
incomplete exchange. Appending six synthetic bytes after a 70 ms pause
completed a matching ACK and yielded only the validated 28-byte reply.
The suffix is test data. The original receiver's trailing frame remains
unconfirmed. A 50 ms quiet interval handles a separate read after a full
reply. Native ACK timing is unknown. No operation was repeated.

All 35 focused tests and applicable repository hooks passed. The workspace
verifier could not identify a Git checkout. Direct checks covered the
untracked worker and change record.

## December 13 readback attempt

The operator confirmed the .50 redirect in
`5df02f49-1c5d-49d3-8c03-cdd9488bedb1`. Both admitted boots and
configuration hashes matched at 15:58 UTC. Both hosts selected PPS and
passed independent dual-stack checks.

The four staged hashes matched. The worker ran once under
`/var/lib/ntp-fleet/receiver-readback-51-20261213-hyjjhrys` on .51.
The private admission directory contains receipts.tar, SHA-256
`06ee79abacce170abfae5e3293ce4b4fb619f82620e74279c2376c61d409c9b9`.
Capture exited 1 at 15:58:50 UTC. MON-VER matched ROM CORE 3.01 (107888),
hardware 00080000, SPG 3.01 and protocol 18.00. The module variant and
storage remain unknown.

The worker rejected CFG-PRT as ambiguous before validating the first frame.
Offline inspection of its 32 bytes found a checksum-valid 28-byte CFG-PRT
response for UART1 at 115200, mode 0x08c0, input mask 0x0007, output mask
0x0003, then only the four bytes b5 62 05 01. That prefix cannot establish
an acknowledged command or a second port response. Retain the port result
as partial evidence. The other eleven requests never ran. No configuration
setter, SAVE, reset or power change occurred.

ExecStopPost exited zero after restoring termios and starting the service
at 15:58:51 UTC. The pairing gate matched six NTP0 and five NTP2 samples.
The first service check showed authenticated network fallback. Ten active
RMC epochs were consecutive at 1 Hz. The .50 peer retained selected PPS
and served both address families during recovery.

By 16:00:40 UTC .51 selected PPS. At 16:07:23 PPS reach was 377.
At 16:07:36 the service was active with no automatic restarts, three
authenticated reachable upstreams and two network candidates. Configuration
and release hashes matched admission. Both hosts returned stratum 1, leap
zero and PPS to independent IPv4 and IPv6 queries. The journal included
the Avahi compatibility warning. Initial .51 PPS jitter at full reach
was 1.307 ms. It fell to 0.1977 ms at 16:08:38 with offset −0.0936 ms
and reach 377. These recovery samples do not establish settled precision.

## Readback admission

Approval `766c79dd-bc50-45b0-b293-b4cc6acae307` covers one .51
maintenance readback and recovery. Consumed once at 15:58:49 UTC. No retry authorized.
At 15:54:59–15:55:02 UTC both nodes had selected PPS, reach 377, three
authenticated upstreams and matching accepted manifests. The workstation
received synchronized stratum-1 PPS replies over both families from each
node. These direct probes bypass the redirect. The [plan](PLAN.md#service-interruption-and-recovery)
requires confirmation of the serving redirect before interruption.

Private admission record at
`/home/aaron/code/.local-evidence/receiver-51-admission-20261213.hYJJhRYS/admission.txt`,
SHA-256 `1c9b26c6796f769aacea0c7f7610f3208e43bdd2c48574a0f16b87f08534798c`.
The record binds the reviewed inputs, client checks and admission evidence.
The volatile trial remains separately governed.

## Readback preparation

The [worker](../../ntpsec/scripts/receiver-readback.py) uses the
[installed-service procedure](../../ntpsec/docs/OPERATIONS.md#receiver-readback-on-j2-svntp1).
All 13 request lengths, poll selectors and checksums passed independent
inspection. The focused suite passed 34 tests and a local pseudo-terminal
returned a framed CFG-RATE reply amid NMEA. The initial all-files run
encountered denied loopback sockets and a directory-mode assertion under
the private logging umask. The next run completed the tests but detected
the concurrent runbook edit. All applicable pre-commit hooks passed on
the stable rerun. The generated service properties passed systemd-analyze
verification as a local unit. Transient launch, real receiver responses
and service recovery remain untested. The workspace verifier could not
identify this checkout. Preparation preceded host contact.

Private review snapshot at
`/home/aaron/code/.local-evidence/receiver-readback-51-review-20261213.I0dLyRO7/`.
The SHA-256 of inputs.sha256 is
`4332dceeda3afbbe92a49a2794168ea8a36ac7310dfd7fce84df60fcd0722c44`.
The snapshot binds the four worker files, tests, runbook and plan at the
working tree based on f3cab30f. The worker frames matched the plan in order.
This snapshot records local preparation. A live approval manifest still
needs the operation ID, target admission and timing described above.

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
  "next_action": "W-025",
  "blocked_by": ["W-023 solo trial needs independent recovery and production coverage. W-018 review complete."],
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
