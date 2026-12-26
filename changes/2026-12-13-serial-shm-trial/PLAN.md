# Evaluate UBX before serial calibration on j2-svntp1

## Current decision

December 25. Use the [controlled NMEA proposal](#w-008-controlled-nmea-proposal).
Both installed offsets stay zero pending qualification. Earlier UBX
criteria apply to their own experiment.

## Prior decision

December 22. [W-018](WORK.md#w-018-serial-fallback-assessment) owns
passive NMEA fallback assessment under OPT-002-04. Keep zero correction
and the current message schedule. W-019 defers the UBX comparison below.
W-023 applies to the paused unattended experiment only. No passive
calculation depends on it. Preserve the failed operation and live holds.

## Original objective and scope

Determine whether one NAV-PVT report per second on .51 supplies usable UTC
validity and reliable timing at **time1 0**. Measure jitter, bias and PPS
health before deciding on calibration. Keep .50 serving production. Preserve
115200 baud, PPS, navigation settings, antenna power, NTP configuration,
polling, source selection and routing. Absolute UTC accuracy requires an
independent reference with quantified uncertainty.

## Baseline and unknowns

The December 13 assessment found .51 running GPSD at 115200 baud and NTPsec
with [the host's refclock directives](../../ntpsec/configs/j2-svntp1-ntp.conf).
The live /etc/ntp.conf differed from the mirror in its header comment.
Its SHA-256 was `354429d3070cda6120364cabb94503a4f86de95fcd16f3b9563032f63e1b8b02`.
Unit 0 had no correction. Unit 2 was preferred. Recheck the effective values
and identify associations afresh after every activation.

Each UTC day had 1,350 samples per unit at 64-second intervals. Values are
median [P5, P95] in ms from /var/log/ntpstats/peerstats.20261211 and
peerstats.20261212, with matching clockstats and loopstats.

| UTC day in 2026 | SHM(0) NMEA | SHM(2) PPS |
| --- | --- | --- |
| Dec 11 | −50.301 [−54.606, −44.681] | −0.00046 [−0.02542, +0.02070] |
| Dec 12 | −49.480 [−54.207, −43.879] | +0.00097 [−0.02861, +0.05878] |

December 11 gives `0 s − (−0.050300521 s) = +0.050300521 s`. Rounded to
six decimals, this historical estimate predicts +0.821 ms on December 12.
Retire it for UBX because a new message schedule changes serial latency.
Hourly medians shifted about 10 ms. Two serial excursions near 05:19 and
05:21 UTC on December 12 lack corresponding fix records.

PPS status 961a and successful SHM reads establish selection and delivery.
The receiver must also know which UTC second each pulse marks. A pulse,
satellite count or position fix alone cannot establish that. Neither day
has timestamped receiver validity in the reviewed evidence. Exclude both
days from the formal comparison. See [OPT-002-04](../../ntpsec/docs/FUTURE-OPTIMIZATIONS.md#opt-002-indoor-antenna-placement-and-shm-calibration).

## Receiver evidence and limits

The [October 13 MON-VER record](../../ntpsec/HISTORY.md#october-13-receiver-identity-and-runtime-inputs-accepted)
reports ROM CORE 3.01 (107888), hardware 00080000, SPG 3.01 and protocol
18.00. The [inventory](../../../homelab-server-configs/inventory/prod/hosts/j2-svntp1.yaml)
identifies PCB 5.9 and the M8 family. The [second readback](WORK.md#second-readback-results)
confirmed that firmware and the active UART1 schedule. The exact u-blox
part number remains unknown. The [December inspection](WORK.md)
found 300 consecutive matching NMEA and GPSD epochs without explicit UTC
resolution. The historical NMEA days provide descriptive context only.
A lower UBX jitter figure alone cannot establish a causal improvement.

Use the [pinned releases](../../ntpsec/configs/source-build-recipe.json).
Decode checksum-valid raw NAV-PVT frames from the existing GPSD stream.
Require validDate, validTime and fullyResolved together (payload byte 11,
low three bits set), a consistent UTC epoch and fresh delivery. Record tAcc,
fix transitions and raw flags. R28 page 378 excludes protocol 18.00 from
confirmedAvai support. Do not interpret flags2 as confirmation. TIMEGPS, if present, has
separate week, time-of-week and leap validity. Neither TIMEGPS nor TIMELS
is required in the first schedule.

For offline qualification, group one complete checksum-verified NAV-PVT
frame, one NTP0 TOFF and one NTP2 PPS report by nominal UTC second and
device. Require a valid GNSS fix and consecutive UTC seconds. Preserve
signed nano and tAcc. Exclude leap seconds and ambiguous half seconds.

For the 1 Hz trial, compare the forward iTOW step modulo 604,800,000 ms
with 1,000 ms plus the change in signed nano rounded independently at
each epoch to the nearest millisecond. Require agreement and a step of
999, 1,000 or 1,001 ms. Reject exact half-millisecond ties. Report both
epochs and the expected and observed steps on a mismatch. Restart the
comparison after an excluded gap. Keep the existing abort rules.

The M8 receiver specification R28 §§9.2–9.3 describes clock corrections
and limits on iTOW use. The rounding check is a conservative trial rule
based on [retained observations](WORK.md#offline-continuity-qualification).
It checks relative consistency. The manual gives no tie rule.

The proposed freshness check
requires all arrivals in the second beginning at the local PPS timestamp,
with GPSD timestamps preceding or equal to receipt. Validate these bounds
against real delivery before accepting data. A gap breaks continuity.
Retain excluded buckets and restart the sequence after a gap. Only pass
settled and selected evidence from independent service observations.
The epoch check cannot establish PPS selection or absolute UTC accuracy.

GPSD 3.28 checks date and time in its NAV-PVT timestamp branch
(drivers/driver_ubx.c line 3105). The mask in include/driver_ubx.h lines
264–268 omits fullyResolved. Check that bit separately. GPSD 3.28 publishes SHM samples using a handshake (gpsd/ntpshmwrite.c).
The valid field establishes sample availability. Verify UTC resolution from
receiver data independently. NTPsec 1.2.6 ntpd/refclock_shm.c lines 221–227
and 529–544 separate the age check from the optional difference limit.
With flag1 clear the control routine disables the latter. Setting flag1
enables time2 with a four-hour fallback. Leave both options untouched.
The observed mapping is serial NTP0 and GPIO PPS NTP2.

## Host-specific startup decision

On December 13, .51 ran /usr/local/libexec/timeservice.py with
/etc/ntpsec-timeservice.json. The supervisor matched revision `7c840065`.
In that revision, `ntpsec/scripts/timeservice.py` lines 78–86 run the GPSD
pairing check and load the optional PPS helper only with a `pps_startup`
key. The policy read returned no policy value and the running ntpd used
`-c /etc/ntp.conf`. The installed helper also matched that revision, but its
exact-command check does not govern this observed direct launch.

Keep this launch path intact. Recheck the active policy before the trial.
Any later calibration must qualify its own configuration and recovery path.

## Receiver readback and recovery on .51

### Identity and authority

Use `hardware.gnss` in the [j2-svntp](../../../homelab-server-configs/inventory/prod/hosts/j2-svntp.yaml)
and [j2-svntp1](../../../homelab-server-configs/inventory/prod/hosts/j2-svntp1.yaml)
records for board revisions, chipset confidence, storage and documented
defaults. Follow the [inventory evidence rules](../../../homelab-server-configs/inventory/README.md#host-facts).
The probable chipset identification cannot establish storage capability.

The [shield photograph and readback](WORK.md#offline-trial-qualification)
identify the Uputronics assembly and firmware family on .51. For PCB 5.9 use
the [revision 2.2 datasheet](../../ntpsec/docs/REFERENCE-LIBRARY.md) (`Uputronics Raspberry Pi GPS RTC Board Datasheet-ntp1.pdf`),
pages 1–2. Its pin table identifies HAB-GPSPI+-ASSY. It documents
supercapacitor backup, battery-backed RAM (BBR)
and no EEPROM. Flash is unverified. Treat backup retention as finite.
Use current RAM only (M8 manual R28 §§3.1–3.3). Exclude save, load,
clear and reset.

For this .51 RAM-only trial, the operator accepted the observed board,
firmware, protocol and affected configuration as the receiver identity
under [OPT-005](../../ntpsec/docs/FUTURE-OPTIMIZATIONS.md#opt-005-uputronics-u-blox-m8-receiver-tuning).
At admission match PCB 5.9 inventory, ROM CORE 3.01 (107888), hardware
00080000, SPG 3.01, protocol 18.00, UART1 at 115200 and all protected
blocks and rate vectors against the [second readback](WORK.md#second-readback-results).
Hold on mismatch. Assume BBR can lose its contents. The
[retailer listing](https://thepihut.com/products/raspberry-pi-gps-hat)
advertises flash on version 6.3. It does not establish what PCB 5.9
contains. The revision 2.2 datasheet specifies 115200 baud, consistent
with the readback. Behavior after backup depletion remains untested.

The completed readback ended with the original service restored. It
required a maintenance window because GPSD owns the UART and runs with
`-b`. The [commissioning recipe](../../ntpsec/configs/receiver-runtime-inputs.json)
allows only one version request. Its [inspector](../../ntpsec/scripts/inspect-receiver-runtime.py)
and [controller](../../ntpsec/scripts/run-gpsd-acquisition.py) assume idle
devices. Preserve those limits. Reuse their identity, checksum, idle and
restoration checks in a separately qualified production path. Never replay
the October bundle or issue simultaneous UART requests through a second reader.

### Completed single-pass poll set

The consumed readback used these frames once each. Values are hexadecimal
UBX frames including checksums. No payload carries a configuration value.
The empty CFG-PRT poll selects the current port. CFG-MSG requests contain
only the target message class and ID. The TP5 selector requests pulse 0.
Verify that mapping before treating it as the connected pulse.

| Order | Poll | Frame | Required readback |
| --- | --- | --- | --- |
| 1 | MON-VER | `b5620a0400000e34` | Software, hardware and extensions including firmware and protocol |
| 2 | CFG-PRT | `b562060000000618` | Current port ID, mode, baud and both protocol masks |
| 3 | CFG-RATE | `b562060800000e30` | Measurement period, navigation cycles and reference |
| 4 | CFG-TP5 | `b562063101000038e5` | Index 0, both pulse settings, flags and delays |
| 5 | CFG-GNSS | `b562063e000044d2` | Enabled systems and channel allocation |
| 6 | CFG-NMEA | `b562061700001d5d` | NMEA version, filters and format |
| 7 | CFG-MSG NAV-PVT | `b562060102000107113a` | Existing UBX rate |
| 8 | CFG-MSG GGA | `b56206010200f000f911` | Fix data rate |
| 9 | CFG-MSG GLL | `b56206010200f001fa12` | Position rate |
| 10 | CFG-MSG GSA | `b56206010200f002fb13` | Satellite selection rate |
| 11 | CFG-MSG GSV | `b56206010200f003fc14` | Satellite view rate |
| 12 | CFG-MSG RMC | `b56206010200f004fd15` | Date and navigation rate |
| 13 | CFG-MSG VTG | `b56206010200f005fe16` | Course and speed rate |

Use one request at a time, once per row, with the intent recorded before
each write. Stop after MON-VER on identity conflict or an unsupported
protocol. Check the device response against the M8 manual linked from
[OPT-005](../../ntpsec/docs/FUTURE-OPTIMIZATIONS.md#opt-005-uputronics-u-blox-m8-receiver-tuning).
Require matching class, ID, payload length, selectors and checksum. Preserve
complete response bytes, including other port rates, in private storage.
Interpret rates in navigation cycles. A multipart GSV burst may span several
sentences. Compare the observed cadence with the configured navigation rate.

Limit MON-VER to 10 seconds and each following poll to 3 seconds, with
65,536 received bytes per poll including interleaved traffic. Bound the
whole query phase to 46 seconds by monotonic clock. Allow one checksum-valid
ACK for the requested class and ID alongside exactly one data response.
After a complete reply, allow 50 ms of UART quiet within the original
deadline to catch a separately delivered frame. A partial frame waits for
completion within that deadline. A short write, NAK,
ambiguous response, unexpected layout, timeout or byte limit ends polling.
Retain the completed rows and mark subsequent rows unattempted. Never send
a setter, SAVE, reset, port switch or fallback baud probe.

### Service interruption and recovery

1. Before stopping anything, bind one start, exact inputs and deadlines
   to approval. Confirm .50 serves the redirect, an independent client
   reaches both hosts on both families, .51 is healthy and management
   access survives service loss. Verify pinned SSH identity and hostname,
   capture the admission boot ID and compare the service, configuration
   hashes, zero correction, SHM mapping and device identity with the ledger.
   Preserve DC PASS power. Hold on drift, degraded peer or competing work.
2. Arm and verify host-local cleanup independent of SSH before stopping
   timeservice.service. Bound the worker to 120 seconds from launch including
   stop and inspection. Record the active service state before the stop.
   Require the original daemons gone, port 2947 idle and no UART/PPS owner.
   Save exact termios before selecting raw 115200. Match the open character
   device to the admitted device. Keep the PPS device closed.
3. On success, failure, timeout or disconnect, terminate the worker before
   recovery. Check the same boot and device and exclude competing owners.
   Restore and compare saved termios if touched. If interrupted before
   UART changes, skip that restore. Start the original service once if
   stopped. If already active, verify it. Hold on uncertain identity,
   ownership or restoration and use operator access. Never repeat a poll.
4. Allow up to 32 minutes for reacquisition, following the existing
   [maintenance checks](../../ntpsec/docs/OPERATIONS.md#after-maintenance).
   Verify service and unchanged configuration hashes, NMEA cadence, NTP0
   and NTP2 pairing, preferred PPS selected, reach 377, leap 0, stratum 1,
   healthy NTS alternatives and independent dual-stack replies. Check .50
   continuity. Report poll and recovery outcomes separately. Escalate a
   missed deadline with .50 serving. Preserve all private failure receipts.

Readback recovery restores the host UART and service. For the subsequent
volatile trial, derive inverse message-rate writes from actual readbacks
and verify every touched field before approval. Retain UBX command input,
baud and pulse settings. If periodic output disappears, use the verified
control channel to restore the original NMEA rates first, confirm traffic,
then restore the former NAV-PVT rate and compare all affected blocks.
If that channel is unavailable, stop for attended recovery. Never rely on
an SD-card restore, receiver reset or shared antenna power interruption.

### Proposed UART1 trial and reversal

These are proposed three-byte CFG-MSG payloads for the current port only.
They require separate qualification and approval. See the
M8 manual R28 sections 3.1 and 32.10.18 linked from
[OPT-005](../../ntpsec/docs/FUTURE-OPTIMIZATIONS.md#opt-005-uputronics-u-blox-m8-receiver-tuning).
Recheck UART1 and all saved blocks before
any write. Hold on drift. One navigation cycle currently equals one second.

| Message | Measured rate | Trial payload (hex) | Restore payload (hex) |
| --- | ---: | --- | --- |
| NAV-PVT | 0 | 01 07 01 | 01 07 00 |
| GGA | 1 | F0 00 00 | F0 00 01 |
| GLL | 1 | F0 01 00 | F0 01 01 |
| GSA | 1 | F0 02 00 | F0 02 01 |
| GSV | 1 | F0 03 00 | F0 03 01 |
| RMC | 1 | F0 04 00 | F0 04 01 |
| VTG | 1 | F0 05 00 | F0 05 01 |

Enable NAV-PVT alone first. Verify fresh resolved epochs at 1 Hz and
continued command access before suppressing the six messages. After each
change verify the ACK and poll the full rate vector against the expected
state, including untouched ports. Stop on disagreement or missing evidence.
Use the [offline transition checks](../../ntpsec/scripts/receiver-rates.py)
in table order and reverse order for recovery. Separate the setter ACK
from the subsequent poll. Both commands share a class and ID. Require
the expected full reply even when an ACK arrives. On uncertain delivery
stop advancing and read all seven vectors. Accept only the last confirmed
or intended state, then recover from the observed state without replay.
Hold on drift or unavailable control and escalate to the operator.
Independent recovery must start from protected admission and the last
recorded intent after the original process stops. Require exclusive
control and compare boot, serial device, identity and protected blocks.
Record each inverse before transmission. After a lost inverse ACK,
reconcile through fresh polls. If the inverse did not take effect,
hold for attended recovery. Never automatically resend it. Confirm
NMEA traffic before and after disabling NAV-PVT.
Restore changed NMEA rates first, verify active RMC and the original
sentence mix, then restore NAV-PVT to zero. Compare all saved blocks.
Keep the UART protocol masks intact throughout. Qualify independent
receiver restoration before execution. The readback cleanup restores
host termios and service only.

### Short trial operation

Operation `receiver-trial-51-20261213-v1` covers one attended .51 trial and
restoration. Use the [workstation checks](../../ntpsec/scripts/receiver-client.py)
and [target entry point](../../ntpsec/scripts/receiver-operation.py) from
the sealed review directory in [WORK.md](WORK.md#w-005-short-operation-review).
The operator must approve that digest, confirm the IPv4 redirect to .50
and confirm recovery access. Launch within ten minutes of confirmation.
Keep the independent workstation at 10.1.3.141 connected on both families.
Keep .50 read-only, .51 on DC PASS and time1 zero.

1. Verify the outer manifest, then verify the stage list against the
   sealed sources. Use the sealed SSH keys and exact hostnames. Record
   current boots, hashes, addresses, service health and management access.
   Check available storage, existing jobs and the redirect. Stop on drift.
   Stage only the inner list and stage.sha256 as root in a fresh 0700
   directory under /var/lib/ntp-fleet named for the operation. Verify
   hashes there before invoking Python. Preserve existing directories.
2. From the snapshot run `python3 -IB ntpsec/scripts/receiver-client.py admit`.
   Capture stdout as a private receipt and stderr as observations. On
   success supply that receipt on standard input to the root entry
   `/usr/bin/python3 -IB ./receiver-operation.py launch STAGE_DIGEST`
   in the target stage. Substitute the sealed SHA-256 of stage.sha256.
   Launch once. Submission alone establishes no receiver outcome.
3. Observe the transient unit, worker log and stage markers every 10 seconds.
   Check .50 at least once a minute during interruptions. Stop the matching
   running trial unit on a failed check or loss of the serving peer, after
   checking boot and invocation. Preserve ExecStopPost. Never restart or
   resubmit the worker. A failed SSH session requires state reconciliation.
4. For each new .ready marker run the same workstation check with that
   label in place of admit. In order use mixed-before, mixed-after,
   binary-before and binary-after. Pass each fresh successful result
   once to the same target entry with client in place of launch.
   Require the matching .ok. The worker waits at most 90 seconds for
   each receipt, which must be at most 45 seconds old. Withhold a receipt
   on uncertainty. Local cleanup runs independently of SSH on worker exit.
5. Inspect the journal, worker and cleanup outcomes separately. Require
   both passed.json records for trial success. After cleanup, require
   receiver-restored.json, service-started.json and the new independent
   local-health.json for the original restart before invoking final
   in place of launch once. While final runs, complete the restored
   checkpoint through a second session. Require restored.ok, the original
   vectors and terminal settings, active NMEA, paired SHM, full PPS reach,
   authenticated alternatives, original hashes and all four client replies.
   If the worker stopped the service before the first rate command,
   restore any saved terminal settings and require the same restart and
   independent health receipts. An untouched active service needs no
   restart. An active service with a saved UART snapshot requires
   investigation. Never infer measurement success from cleanup.
   A failed trial can still have verified recovery. If cleanup cannot
   establish safe state, keep .50 serving and escalate to the operator.
6. Retain the stage, timed command results, checks, journal and partial
   evidence privately. Verify the archive against the stage by content.
   Do not start measurement days, persist settings or clear receipts.

### Short trial integration limits

The [trial components](../../ntpsec/scripts/receiver-trial.py) cover the
short operation only. The operation binds the protected stage, admitted
boot and UART, six-block digest, service checks and independent cleanup
command to the reviewed inputs. Verify the
transient unit properties before any stop. Preserve the original termios
across both service interruptions and the final restoration.

Proposed limits are 150 seconds per activation UART phase, 210 seconds
for receiver recovery, 65,536 bytes per exchange, 10 seconds for MON-VER
and 3 seconds for each other request. Recheck all 13 blocks before and
after a change. Record the intended transition durably before writing.
Require same-boot cleanup in a fresh process on success, failure or timeout.
Allow 4,500 seconds for the worker and 360 seconds for cleanup. Keep
the 32-minute reacquisition deadline per restart. Verify restored service
separately after cleanup exits. Never reuse the short unit for two days.

After each activation, verify service before and after a 90-second maximum
observation. Bound each stream to 4 MiB and the combined read count to
32,768. Require 60 consecutive valid epochs with both SHM timestamp pairs
matched for each second. Keep raw frame delivery, timing reports and SHM
samples private. Reject missing or conflicting evidence. Recovery must
preserve partial captures and hold for operator intervention on uncertain
control or identity. These checks do not qualify a settled measurement day.

### W-006 two-day operation

The short operation is consumed. Review `receiver-trial-51-baseline-20261214-v1`
independently. Keep time1 zero and .51 on DC PASS. Leave .50 serving
and read-only. Require approval for three planned .51 interruptions,
continuous monitoring and automatic reversal. Confirm the IPv4 redirect
to .50, recovery access, workstation availability and operator coverage.
Launch within ten minutes of fresh confirmations. Do not start without
someone available to investigate an early exit and verify restoration.

| UTC | Limit |
| --- | --- |
| December 13, 2026, 18:00 to before 19:15 | Launch once as soon as approved. Leave at least 45 minutes for activation. |
| December 13 by 20:00 | Begin verified continuous capture after both activation stages. Exclude at least four stable hours before midnight. |
| December 14 and 15 | Measure each complete UTC day separately. Stop counting at December 16 00:00 exclusive. |
| December 16 from 00:00 | Allow three seconds for final delivery, finish checks and immediately restore. Never extend a day or slide the dates. |

Use the new snapshot and stage digest throughout. Follow steps 1–4 of the
[short operation](#short-trial-operation) for fresh admission, supervised
activation and both 60-second checks. Require 4 GiB free on .51 and
the workstation for private evidence. The new transient unit is
`ntp-receiver-baseline.service`. Never invoke the consumed package.
Record both fresh boot IDs and the new invocation. Stop on discontinuity.
If admission expires or convergence is late, hold for new dates and review.

After `binary-after.ok` and `baseline/started.json`, immediately run
`python3 -IB ntpsec/scripts/receiver-client.py monitor` from the new
snapshot on 10.1.3.141. Keep this process awake independently of the
operator session. Retain private timed output, errors and exit status.
It checks both boots, configuration hashes, associations and all four
client endpoints every four minutes until the last minute. Each receipt
must arrive within 45 seconds. A failed check requires prompt intervention.
Reconcile host, boot and invocation before stopping only the matching unit.
If contact fails, .51 checks receipt age locally and aborts above 420 seconds.
Arrange operator handoff through the final checkpoint even on early exit.

The [collector](../../ntpsec/scripts/receiver-baseline.py) retains raw
GPSD and SHM data, arrivals, epoch decisions and service checks in private
five-minute segments. Limit stream data to 2 MiB and 12,000 reads per
segment, at most 662 segments. Abort below 1 GiB free at a segment check.
Check .51 service identity, selected PPS, NTS and fallback every 30 seconds
with a 50-second gap limit. Record load and temperature. Abort on clock
discontinuity above 0.5 seconds, invalid fix, conflicting data or stream
failure. Require complete convergence. Exclude isolated missing epochs
during measurement and abort at five consecutive misses. Retain partial
data on failure. A completion marker alone cannot establish AC-002.

The host checks the independent ExecStopPost before activation. Bound
activation by 20:00 UTC and collection stalls by a 60-second process
alarm. The independent systemd ceiling is 56 hours from launch. Worker
exit on completion, failure or timeout triggers the same protected reversal
with a 360-second stop timeout. Reboot or loss of power requires operator
reconciliation. Follow steps 5–6 above for evidence and final verification
on the new stage. Allow 32 minutes from each restart for reacquisition.
Require separate worker, cleanup, restored service and client outcomes.
For future stages follow the [host verification procedure](../../ntpsec/docs/OPERATIONS.md#receiver-trial-recovery).
Keep the current trial blocked pending independent protection and supervision.

After recovery verify the private archive by digest. Read .51 daily
`/var/log/ntpstats/{peerstats,loopstats,clockstats}.YYYYMMDD` for
20261214 and 20261215, matching journals and existing J1-SVMF ntpviz
peer offset, jitter and local views. Preserve originals. Check actual
SHM(0)/SHM(2) identifiers. Include only intervals bracketed by healthy
checks with continuous matched epochs and corroborating selection.
Exclude affected poll intervals on both series for every gap or uncertain
transition. Report coverage and counts before applying AC-002 through
AC-005. No correction, SAVE, reboot or automatic retry.

## Approach

1. **Identify .51.** Apply the [RAM-only identity checks](#identity-and-authority).
   The current daemon uses -b. A WATCH subscription cannot configure the receiver.
   Verify a supported exclusive access method before sending anything.
2. **Prepare restoration.** Capture the complete affected port protocol masks,
   active message rates, navigation rate, pulse settings and original receiver
   profile. Confirm current RAM and UART1 as the only targets. Verify a protected
   backup, exact reverse commands, readback and recovery if output disappears.
   Keep antenna power on because .51 feeds both receivers through DC PASS.
   Stop if recovery depends on cycling shared antenna power.
3. **Run a short, separately approved trial.** Enable NAV-PVT at 1 Hz
   alongside NMEA. Verify fresh resolved frames, command access and the
   service checks in step 4 before suppressing the six reviewed sentences.
   Verify the new schedule, port readback and service again. Restore the
   original profile and verify AC-005 even on success. Exclude transitions.
   No SAVE, reset or persistent storage writes.
4. **Verify service at each stage.** Confirm GPSD decoding, raw UTC flags and independent
   [SHM pairing](../../ntpsec/scripts/gpsd-pairing.py) with at least 60 matches
   per source. Recheck actual associations, effective time1, PPS selection,
   NTS and dual-stack clients. Stop if either source disappears or moves.
5. **Observe two zero-correction days.** Only after the short trial and
   restoration pass, obtain live approval for the measurement run. Repeat
   admission, activation and service checks at time1 zero. After at least four hours of stable
   service, compare consecutive midnight-to-midnight UTC days. Bind dates,
   convergence and recovery deadlines before execution. Follow the
   [statistics procedure](../../ntpsec/docs/ntp-architecture-deployment-plan-v1.0.md#ntpviz-analysis-and-measurement).
   Match receiver, TOFF and PPS by device and second. Exclude startup, source
   changes, PPS gaps, fix loss, stale or conflicting records and intervals
   missing any required epoch. Retain exclusions with durations. Report counts,
   coverage, signed median, P5–P95, jitter, hourly clusters, frequency, wander,
   load and temperature. Convert peerstats seconds to ms once. Use ntpq in ms
   and matched ntpviz views for context.
6. **Decide on calibration.** Keep zero if both daily medians are within ±2 ms.
   For persistent same-sign bias outside that range, compute a provisional
   correction in seconds as zero minus day one's signed median. Check day two
   independently. Investigate variable latency or stale samples before proposing
   a correction. Any later trial needs matched UBX baseline and corrected days.
7. **Restore and review.** Restore the original receiver profile after the
   observations, including after success. Review the
   [W-011 startup proposal](#w-011-startup-proposal) separately.

### W-011 startup proposal

After W-006 and verified restoration, compare both qualified days with
the historical serial results, accounting for their missing validity data.
Proceed only if the benefit is repeatable and PPS and fallback health
meet AC-004. Otherwise retain the original startup policy and receiver
profile. Adoption requires separate review and approval.

For .51 keep the approved UART1 message rates in host configuration.
Require neither a receiver save nor proof that flash is absent. At each
service start, before GPSD opens the UART, acquire exclusive access at
115200 baud. Verify identity, protected blocks and current rates. Leave
an exact match untouched. From the verified original profile, apply only
the required volatile changes in the [reviewed order](#proposed-uart1-trial-and-reversal).
Verify readback, restore terminal settings and release the port.
Stop on unknown state or silence. Never guess a 9600-baud fallback.

Start GPSD with `-b`. Before starting ntpd require fresh, resolved
NAV-PVT UTC and a valid fix, matched TOFF/NTP0 and PPS/NTP2 timestamps
and the existing startup checks. Verify PPS selection and NTS after
ntpd starts. Qualify retained and lost settings, repeated starts without
redundant writes, interrupted changes and rollback. Bound waits and hold
ntpd on failed checks. Restore the original rates and supervisor policy
from verified state and repeat AC-005. Preserve antenna power.

Evaluate .50 separately using its own measurements and documented flash
capability. Do not inherit .51's profile. Any save or power-loss test
requires separate approval, storage and mask verification, readback and
a recovery plan. Reassess on board, firmware, message or supervisor changes.

## Acceptance criteria

The following thresholds remain proposals for the execution review.

| ID | Required observation and verification |
| --- | --- |
| AC-001 | Local checks and [RAM-only receiver identity checks](#identity-and-authority) pass. Verify pinned host identities, admission boot IDs, installed versions, profile, protected backup, independent recovery and restore access. Confirm .50 carries production and both nodes pass [service checks](../../ntpsec/docs/OPERATIONS.md) over IPv4 and IPv6 before mutation. |
| AC-002 | Each UBX day has at least 23 usable hours, every UTC hour represented and resolved receiver time with selected PPS throughout included intervals. |
| AC-003 | Report the zero-setting decision. Propose calibration only if both days support it, the predicted day-two residual is within ±2 ms, each P5–P95 width is ≤12 ms and clusters or excursions do not dominate. Otherwise retain zero or report insufficient evidence. |
| AC-004 | During settled service retain PPS selection with reach 377, leap 0 and stratum 1. Require daily absolute PPS median ≤0.01 ms, P5 and P95 within ±0.1 ms and median PPS jitter ≤0.01 ms. Verify listeners, independent synchronized dual-stack replies, three authenticated reachable NTS peers and at least one selectable network alternative. Inspect journals and any natural failover and recovery. Record unobserved transitions as untested. |
| AC-005 | Read back original receiver settings, NMEA cadence, UART, SHM pairing, unchanged configuration hashes and zero correction. Verify service health on restoration and preserve receipts. |

## Recovery and stop conditions

Before activation verify a protected copy of the actual installed configuration,
startup inputs and applicable manifest, including ownership and modes. Bind
the restore procedure, convergence timeout and recovery access to that version.
Stop on identity or boot discontinuity and reconcile before any further action.
On activation failure, loss of service, unexpected source change, loss of
fallback readiness, invalid measurements or missed deadline, preserve evidence
and restore .51 when safe. Use the qualified reverse procedure, reactivate
the original service and verify AC-005. Keep .50 serving and escalate failed
restoration to the operator. Never replay an uncertain attempt.

## Execution boundary

The operator approved UBX-first evaluation. The prior passive inspection
was consumed. Bind any new receiver queries, service interruption, volatile
writes, observation, stop conditions and restoration to the reviewed inputs
and live approval before execution. Persistent adoption, calibration,
.50 changes and forced outages remain separate decisions.
Track preparation and authority in [WORK.md](WORK.md).

## W-021 client observations

For future authorized checkpoints, retain both host observations and
all four client outcomes even when readiness fails. Check one rejected
round, a client timeout and the existing success path offline. Require
the same strict receipt and recovery window. See the
[recovery procedure](../../ntpsec/docs/OPERATIONS.md#receiver-trial-recovery).

## W-021 native reporting

For a future baseline, bind both unit identities before activation and
report only completed segment progress. Use existing local tests to
check identity drift, expiry and incomplete evidence. Keep the receiver
and service recovery guards and the original attended deadline.

## W-021 decision and verifier records

Restrict the future baseline receiver to one protected decision for
the admitted identities and incident. Retain the verifier manager
result before unload. Require the matching successful exit for final
acceptance, within the original restart window. Qualify offline only.

## W-023 independent qualification

Use [the manager check](../../ntpsec/tests/qualify_receiver_manager.py)
only inside a disposable, network-disabled systemd container named
by hostname `w023-lab`, with no devices from the host. Mount the
maintained scripts at `/source` and the check at `/probe.py`, both
read-only. Use a fresh container for each of
`python3 -IB /probe.py failed-worker` and
`python3 -IB /probe.py timeout`. Also run `refused` and `late-failure`
in fresh containers for launch rejection and abnormal verifier exit. Bound the container lifetime and
retain the probe status and stop result separately. The first case
checks baseline admission and recovery after an early worker exit.
The second forces a short worker timeout and failed health sample.
The test uses a sleep service and substitutes the device and sample.
Use the existing receiver suite for UART reversal and expired deadlines.
Neither test changes the production runtime or proves real time quality.

For the proposed always-on monitor, keep the [baseline contract](../../ntpsec/docs/OPERATIONS.md#baseline-supervision).
Verify operation-specific access and manager continuity across logout
before relying on the [Jetson system unit](../../ntpsec/docs/OPERATIONS.md#jetson-access-and-independent-recovery-checks). Do not copy the workstation login
key. The [clock budget](../../../homelab-monitoring-observability/supervision/README.md#full-interval-clock-budget)
must cover the entire admitted interval. Recheck actual source selection
and clock continuity when taking an anchor. Preserve the original
receipt and recovery limits.

## W-024 rolling reboot and startup observation

December 25 request. Full host reboots only. Keep current time1 values,
GPSD, PPS and receiver configuration. No network changes. Operator
attendance and console recovery access required. Review the existing
IPv4 redirect to .50 with Aaron before accepting any interruption.

1. Compare trusted identities and reviewed private inputs. Record current
   boot IDs at admission. Confirm timeservice, selected PPS, reach 377,
   leap 0, stratum 1 and independent IPv4 and IPv6 replies on both.
   Check pending firmware, power, capacity, active jobs and recovery access.
   Restore the failed .50 Munin service once after verifying its fixed
   addresses. Verify master polling before relying on it.
2. Reboot .51 once with systemctl, retaining .50, then .50 once only
   after .51 has passed. No simultaneous outage. Allow 5 minutes for
   SSH and 32 minutes from each reboot for convergence. Check peer
   health, identity and exactly one boot transition. Capture restart,
   initial SHM selection, clock step and first sustained PPS. Verify
   service and listener state, three authenticated peers, reach, leap,
   stratum, independent client replies, offset and jitter. Check both
   Munin addresses and master polling. If the same bind error recurs,
   start Munin once after the fixed addresses are ready.
3. Stop on drift, loss of peer or observation, missed deadline or
   failed checks. Preserve the serving peer. Aaron takes console recovery
   for inaccessible nodes. No second reboot, configuration change,
   failover, install or forced recovery. Recheck leap timer forecasts
   after the normal postboot job and reconcile OBS-05. Use retained
   statistics to review settling separately. Use complete UTC days
   after convergence for future calibration.

## W-008 controlled NMEA proposal

December 25 amendment for future extended trials. Aaron confirmed AC-004.
Apply full reach to selected PPS. Keep NMEA reachable, three authenticated
reachable NTS associations and at least one selectable network alternative.
Record partial network history in the service journal. A missed upstream
poll alone does not invalidate PPS timing. Loss of timing, authentication,
fallback or independent client service invalidates settled observation.
Use the same check at admission, for three acquisition confirmations,
during capture and on return to zero. Keep the 900-second acquisition
limit, independent clients, supervision and automatic recovery. The
separate zero rehearsal and consumed operations retain their original terms.

The direct-start procedure below was consumed before W-025. Use only
the [extended offset trial](#extended-offset-trial) for the next run.

The [settled estimates](WORK.md#static-correction-reassessment) are
candidates. This is independent of W-023 and of the release checker.
No reboot, UBX change or PPS removal. The direct service requires a
separately authorized interruption. [Observed startup path](WORK.md#w-008-startup-comparison).

On .51 only apply [the trial patch](shm51.patch) to a staged copy of
the admitted file after exact comparison with the .50 mirror at d6b4a83.
Require the installed direct ntpd arguments and absent pps_startup key.
Check the applied file differs by only one directive and reverse the patch
offline to verify the original. Preserve original owner, mode and bytes.
Do not install the trial into either fresh-host profile.

| Order | Host | Proposed SHM unit 0 time1 | Decision |
| --- | --- | ---: | --- |
| First | j2-svntp1 | +0.050238 s | Qualify the correction on .51 only. |
| Later | j2-svntp | +0.049279 s | Hold separately. Investigate December 24 spread and the IPv4 redirect dependency before a second decision. |

1. Before live review, qualify a reversible host-specific path against
   the installed NTPsec build. Check the exact refclock renderer, PPS
   startup helper, mirror, supervisor, installer and recovery checks.
   The current NMEA directive lacks an offset. Prove one corrected
   SHM(0) and unchanged preferred SHM(2), including fresh rendering.
   Do not infer support for runtime changes. If a daemon restart is
   necessary, review interruption and settling separately before use.
2. Propose 60 attended minutes. Reserve the last 30 for recovery.
   A restart of timeservice also interrupts GPSD. Allow up to 15 minutes
   for selection and PPS reach after restart.
   If checks fail or full PPS reach is late, restore
   the original immediately and restart once. Recheck the entire service.
   Escalate failed restoration immediately and retain attendance. No retry.
   Restore by minute 30 unless independent continuing coverage is proven. Require trusted identity and boot continuity, unchanged
   receiver schedule, verified UTC validity evidence, peer capacity,
   selected PPS, reach 377, stratum one, leap zero, authenticated peers,
   healthy logs and independent dual-stack clients. Recover on loss of
   synchronization, unsafe selection, client failure or config drift.
   Restore the exact zero baseline and repeat native and client checks.
3. Separate transition data from estimation. Before leaving attendance,
   verify stable service and independent recovery coverage for any
   continuing exposure. Otherwise restore zero. Collect two subsequent
   complete settled UTC days with retained peer, loop and clock records.
   Use the established 1,350 samples per series, PPS selection and clean
   clock criteria. Report excluded windows, extremes and selection counts.
4. Compare observed daily median to ±2 ms and P5–P95 width to 12 ms.
   Check for clusters and material PPS or client regression against
   baseline. Missing evidence withholds acceptance. A failed spread
   screen cannot be repaired by tuning a constant. Successful centering
   does not establish actual fallback or independent absolute UTC.
   Require a separate decision for PPS-loss testing or permanent adoption.
   W-017 owns accepted fresh-install and recovery coverage.

## Extended offset trial

December 25. Aaron approved .51 only, +0.050238 s, two complete
settled UTC days after W-025. Preserve .50, PPS preference, receiver
settings and learned drift. The former attended controller is consumed.
Follow the [monitoring decision](WORK.md#w-008-monitoring-decision).
Use NTPsec statistics and ntpviz for measurement and Munin for health
alerts. Keep the external client check and local recovery independent
of hourly publication and five-minute graph samples.

1. Verify both hosts at zero, authenticated peers, GNSS UTC, both client
   families, free space and retention of peer, loop and clock statistics.
   Aaron accepts consecutive valid RMC UTC seconds consistent with
   three authenticated NTS peers for this offset-only measurement.
   Recheck at admission. Keep explicit receiver resolution unverified.
   Compare the refreshed profile against both the final configuration
   and the cold promotion command. Reject any mismatch.
2. Before the interruption, rehearse host-local restoration of the exact
   baseline and service restart on expiry, control loss and unsafe health.
   Prove it without workstation, alert delivery or operator intervention.
   Bind the backup, candidate, boot and unit identity. Stop on drift.
   Verify independent detection and a named responder through recovery.
3. Attend activation and apply the W-008 selection and client limits.
   Exclude the transition day. Start at the first UTC midnight after
   qualification. Fix the end at the second following UTC midnight.
   Do not extend to replace gaps. On client failure, loss of PPS after
   selection, upstream disagreement or observer loss, restore early.
4. Verify exact zero and both hosts after restoration. Retain the original
   failure if interrupted. Apply W-008 daily criteria separately. Record
   receiver UTC limitations. No permanent adoption or PPS-loss testing.

### W-008 independent client and alert path

Use [the client](../../ntpsec/operations/shm-client.py) with a new
operation key on .51 and the pinned Jetson host identity. Restrict the
Jetson login to the .51 source and the fixed client command. Bind the
Jetson boot and non-temporary addresses at admission. No forwarding
or administrative queries. Retire the temporary login and key at close.

The attended acquisition period precedes the settled measurement.
After initial selection require fresh NTP responses from both hosts
on both families on every round. A successful host health check alone
cannot renew the watchdog. Use the existing native service checks and
the client's observe function within the same worker. Reject source
changes, reboots, late replies and partial responses. Exit to automatic
zero restoration on failure. Keep systemd expiry independent of the
client. Never use the deliberate rehearsal pause during measurement.

Use the W-022 primary route for an authorized alert. A test verifies
delivery only. Bind incident authority and acknowledgement to the
actual trial before launch. Verify recovery even when notification
fails. Review the retained results after the second UTC day.

### W-008 workstation availability

Aaron attends activation and final verification. During settled capture
the operator workstation may disconnect or reboot. Resume observation
from the retained private operation directory. Never launch twice.
If the session ends before handoff, reconcile host state and admission
before continuing. The workstation and Codex supply no heartbeat.

```mermaid
flowchart LR
    J[Jetson checks both servers] --> G[.51 guard]
    G --> T[.75 deadline and alerts]
    T -->|Accepted observation| G
    G -->|Loss, unsafe health or expiry| Z[.51 restores zero]
    Z --> V[Native checks and attended review]
```

Only fresh Jetson replies, service health and timer feedback sustain
settled capture. Stop early on loss. The local guard restores zero
without waiting for a response. If the workstation is unavailable at
expiry, verify the automatic result on return and preserve missed
deadlines. A reminder cannot restart Codex or accept recovery.

## W-025 parity operation

Change j2-svntp1 only after verifying both nodes and independent dual-stack
service. Use the accepted .50 helper inventory and version 3 configuration
with .51's accepted builds. Normalize only the six reproduced cache records.
Preserve the .51 original manifest, unmanaged files, modes and hashes in
the root-only operation directory. Review valid drift, leap expiry and
unchanged boot. Require the independent 20-minute systemd timer before
stopping timeservice. Set ntp.conf to root-owned 0640 with unchanged bytes.
Leave zero correction, receiver, PPS preference, unit and drift untouched.

Observe PPS, reach, NTS, jitter, leap, journal and both client families.
Require full reach and three consecutive checks 30 seconds apart before
acceptance. Stop on drift, loss of peer service, failed activation or
unsafe health. Recover by minute 18 if unaccepted. The host timer restores
on workstation loss. Verify restored or accepted files and both hosts.
Aaron attends with console access. Do not reboot or start a trial.

### W-008 zero recovery check

One attended interruption on .51 with .50 healthy and serving.
Verify the installed identities, zero correction, service, PPS, NTS,
drift and both client families before admission. The [probe](../../ntpsec/operations/shm-zero-recovery.py)
arms a 90-second local start fallback before stopping the production
unit. The transient unit's exit starts the unchanged service. Require
a new invocation before cancelling fallback. On controller error inspect
boot, service and timer immediately. Allow one manual start only if
inactive and automatic starts are exhausted. No replay or configuration
edits. Stop on drift. Require PPS, all five sources at full reach,
three NTS peers, leap zero, stratum one, offset within 5 ms, PPS jitter
at most 1 ms and independent dual-stack responses on three observations
at least 30 seconds apart. Review logs. Hold after 15 minutes without
acceptance and keep console coverage for recovery. Allow 30 minutes
total. Retire only verified operation scratch after retaining evidence.
No calibration, receiver changes or reboot.
