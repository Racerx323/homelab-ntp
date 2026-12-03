# Phase 3A/3B proposal

Prepared November 26; permanent-service proposal added November 27, 2026.
**Permanent dashboard accepted November 30 with retained limitations.**
The dated proposals and trial boundaries below are historical;
[readiness](PRODUCTION-READINESS.md) owns current Phase 4 work. Aaron
accepted J2 Phase 3 with D6/D7. This proposal preserves that acceptance,
OBS-02/D1–D5 and all other limitations. OBS-05 recurrence was accepted and closed
on November 27; ordinary maintenance continues independently.

The architecture plan owns requirements; this document retains the dated proposal and acceptance basis.
The [permanent runbook](../ntpviz/PERMANENT.md) owns current operating policy. [Readiness](PRODUCTION-READINESS.md#phase-3a3b-work-ledger) owns task status
and decisions; HISTORY owns milestones; OPERATIONS owns reusable procedures.
No parallel change ledger is introduced.

## Recommended sequence

Historical November 26 sequence; subsequent deployment and acceptance are
recorded above. It is not a current preparation instruction.

Retain the accepted J2 settings, reconcile explicit fleet inputs, and qualify a
private ntpviz dashboard on **J1-SVMF as the candidate analysis host**. Proposed
name: **ntpviz.local.theama.co**, subject to inventory/DNS ownership and collision
checks. Aaron approved J1-SVMF qualification and this FQDN on November 26.
The November 27 V4 trial now supplies bounded actual-host capacity, collection,
private publication and recovery evidence. Permanent service, DNS publication
and ordinary-name browser acceptance subsequently passed; November 30 acceptance
retains the late boundary limitation and deferred reboot-persistence check.

Complete dashboard acceptance before the next production NTPsec installation.
Do not rebuild j1-svntp or alter its antenna power, DNAT or peer configuration.
The existing second-host procedure remains locally qualified, not natively proven.

## Phase 3A: retain the accepted baseline

Propose no new tuning. The completed observation met its native precision limits
(maximum absolute PPS offset 0.040046 ms, jitter 0.019977 ms), with no observed
client-response failures. Those results establish the accepted operational
baseline, not optimal performance or absolute UTC accuracy.

| Existing proposal | Proposed decision now | Revisit condition |
| --- | --- | --- |
| OPT-001 baseline dependencies, device mapping and single clock discipline | Retain accepted source-built GPSD/NTPsec, observed devices and timeservice.service; keep fleet packages in their owning repositories | Changed platform or demonstrated lifecycle defect |
| OPT-001 CPU isolation, frequency/governor and GPU-memory changes | Defer optional tuning; preserve existing values | Measured deficiency and one bounded comparison |
| OPT-002 antenna, selection thresholds and SHM calibration | Preserve accepted antenna arrangement, validity/fallback policy and calibration | Sustained evidence identifies a specific receiver/path issue; shared-power recovery established |
| OPT-003 serial flags, real-time scheduling, IRQ placement and IPC changes | Keep rejected commands rejected; defer unadopted experiments | Verified driver/effective scheduling evidence and a measurable hypothesis |
| OPT-004 polling/network experiments | Defer shorter PPS polling and network tuning; retain baseline acquisition and required plotting | Comparable plot evidence supports a trial without frequency/availability regression |
| OPT-005 receiver tuning | Preserve current receiver configuration; no receiver writes | Exact model/firmware/control protocol and justified measurement plan |
| OPT-006 coalescing, service, swap, audio and panic-policy changes | Defer optional changes; preserve accepted recovery and fleet maintenance | Observed interference or a separately justified reliability requirement |
| OPT-007 NTS upstream selection | Retain accepted authenticated upstreams | Measured reach/authentication/reliability problem; provider diversity remains a limitation |

Aaron accepted the current tuning and these optional deferrals on November 26.
Detailed proposals remain in [future optimizations](FUTURE-OPTIMIZATIONS.md). If later selected, each experiment uses the existing
plan's baseline/change/restore method. No fresh inspection is needed merely to
decide to leave the accepted configuration unchanged.

Reconcile clockmaker inputs against accepted J2 manifests and repository mirrors:
service name, source/recipe digests, credential/device mappings, configuration,
leapfile and health predicates. Separate reusable defaults from host-specific
addresses, GPIO/SHM mapping and runtime state. Report differences before editing
runtime inputs. Do not encode J2 boot IDs, pilot receipts or private evidence
paths as fresh-install prerequisites. Existing accepted evidence may inform this
review, but installation takes a clean checkout, declared artifacts and explicit
host inputs. Webmin, watchdog, needrestart and Munin stay with their owners.

## Phase 3B: private plotting service

Use the governing [statistics policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz).
Initial input is J2's ordinary statistics; add the primary only after its later
installation. Use matching pinned NTPsec Python modules/ntpviz and compatible
reviewed gnuplot dependencies built for the analysis host. No distro package
mixing, copied cross-architecture extensions, time daemon or clock privileges.

Proposed service design:

- Non-root analysis account on the approved separate host. A dedicated credential
  permits only bounded statistics reads from J2, with pinned host keys and fixed
  allowed paths; no interactive shell, forwarding, remote root or NTP writes.
  Qualify rotation/active-file handling and stable copies before plotting.
- Configurable local directories separate copied inputs, temporary output and
  published static pages. Store immutable artifacts once by digest. Keep raw
  statistics, private keys and state outside the served tree.
- Serialize collection/rendering, publish only complete output atomically, retain
  the last successful dashboard on failure, and clean only owned temporary data.
  Show both generation time and newest input time. Retain at least 31 days of
  copied statistics, plus generated views and temporary-generation allowance.
- The existing Apache service owns the static HTTPS backend; its candidate lives
  in homelab-monitoring-observability/Apache2. The bounded trial uses explicit
  address resolution, existing listeners and a private ACL. Fleet ingress, DNS
  and network policy remain with their owners; the trial changes none of them.
  Permanent routing and ordinary-name browser acceptance remain separate. Verify
  certificate trust and intended IPv4/IPv6 access before exposure.
- Render 24-hour, 7-day and 30-day views where data permits. Label actual coverage
  and gaps. Show local offset, jitter/stability and separate serial/PPS/network
  peer plots with correct labels and UTC windows. Shorter history does not block
  initial dashboard acceptance or imply a complete 30-day baseline.
- Use a native timer and bounded jobs after measurement establishes safe limits
  and cadence. Route freshness/failure monitoring through existing fleet monitoring
  and approved notification policy; any test send needs exact-message approval.

The original measurement prerequisite is satisfied for V4's two actual workloads,
not all future loads. The proposal below preserves its caps. OBS-02 remains a
conditional planning input, not proof of event-burst capacity or shared-disk
reserves. Adding another NTP node requires a new storage/capacity assessment.

## Permanent dashboard proposal — November 27

**Policy decision:** Aaron approved all P1–P6 policies and repository-only
implementation/local qualification on November 27. P4 uses a permanent restricted
key without scheduled renewal. This is not live execution authority: target
contact, credential creation on hosts, deployment and notifications remain separate.
Keep the consumed V4 archive unchanged and build future deployments from current
repository sources and declared release artifacts, without historical receipts
or `.local-evidence` as runtime dependencies.

### Measured basis

[V4 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-trial-20261127-v4/outcome.md)
and its verified master export establish:

| Measurement | First render | Scheduled refresh |
| --- | ---: | ---: |
| Total job duration | 16.393 s | 16.606 s |
| Cgroup peak memory | 239.0 MiB | 227.1 MiB |
| CPU usage | 7.726 s | 7.820 s |
| Raw copied statistics | 13,426,678 bytes | 13,445,705 bytes |
| Transfer archive | 13,537,280 bytes | 13,547,520 bytes |
| Complete report output | 1,118,368 bytes | 1,127,636 bytes |
| Actual input span | 30.701 days | 30.745 days |

Both 1/7/30-day report sets passed required PNG checks, private dual-stack HTTPS
and last-good restoration. Restricted authentication, real cgroup limits and
owned cleanup passed. Two runs do not prove indefinite reliability. Spans do not
prove gap-free data. Mixed-owner reads and verified hardlink aliases remain
supported; per-file complete-line prefixes are non-atomic and assume ordinary
append-only writers. Preserve all accepted J2 limitations and earlier failures.

### P1 — cadence and workload limits

The approved policy is maintained in [permanent ntpviz operations](../ntpviz/PERMANENT.md#p1--cadence-and-workload-limits).

### P2 — bounded copies, reports and records

The approved policy is maintained in [permanent ntpviz operations](../ntpviz/PERMANENT.md#p2--bounded-copies-reports-and-records).

### P3 — independent failure and staleness visibility

The approved policy is maintained in [permanent ntpviz operations](../ntpviz/PERMANENT.md#p3--independent-failure-and-staleness-visibility).

### P4 — credential lifecycle and recovery

The approved policy is maintained in [permanent ntpviz operations](../ntpviz/PERMANENT.md#p4--credential-lifecycle-and-recovery).

### P5 — DNS ownership and ordinary-name access

The approved policy is maintained in [permanent ntpviz operations](../ntpviz/PERMANENT.md#p5--dns-ownership-and-ordinary-name-access).

### P6 — implementation and live acceptance

The approved policy is maintained in [permanent ntpviz operations](../ntpviz/PERMANENT.md#p6--implementation-and-live-acceptance).

## Bounded qualification and acceptance

| ID | Required evidence before closure |
| --- | --- |
| AB-AC-01 | Aaron selects retain-baseline/defer-tuning dispositions; fleet input comparison lists reusable versus host-specific values and unresolved differences |
| AB-AC-02 | Selected host/name, OS/architecture, dependency identities, current services, free bytes/inodes and allowed collection/ingress paths verified; existing workloads protected |
| AB-AC-03 | Actual-host rendering measurements support explicit storage allowance, job bounds and refresh/staleness thresholds; dependencies match the pinned application |
| AB-AC-04 | Scoped collection cannot write NTP configuration or escape allowed paths; complete input/report publication, overlap control and last-good restoration qualified |
| AB-AC-05 | Private dual-stack browser access, correct plots/labels/history, scheduled refresh and stale/failure visibility accepted; no raw logs/credentials exposed |
| AB-AC-06 | Deployment/recovery records, owned-key retirement, timer withdrawal and prior-page restoration demonstrated; reusable operations updated before releasing Phase 4 |

The original bounded trial supplied partial evidence for AB-AC-02–06. P1–P6
specify the remaining permanent-service work; no criterion is closed merely by
writing this proposal. Recovery remains scoped to the new application and its
owning integrations, never the accepted NTP stack or source retention.

## Decisions and preparation result

Accepted: J2 tuning/optional deferrals, J1-SVMF, the dashboard FQDN and a permanent
non-expiring restricted key without scheduled renewal. V4 completed its finite
trial and cleanup. Aaron approved hourly cadence, storage/retention bounds,
monitoring thresholds, 24-hour acceptance and repository-only implementation. Actual reboot-persistence requires proof or an
explicit deferral; it is not silently waived.

Repository implementation proceeded into approved permanent deployment attempts.
V3 was withdrawn after a timer-resume/freshness failure; no dashboard remains
installed. Its successful build, native release access, collection, rendering and
restoration evidence remains retained. The reusable procedure is
[PERMANENT.md](../ntpviz/PERMANENT.md), whose timer-resume procedure requires
correction before reuse. [Readiness](PRODUCTION-READINESS.md#phase-3a3b-work-ledger)
owns the next action. No successor is sealed or authorized. Accepted
J2/OBS-02/D1–D5/D6/D7/watchdog/OBS-05 outcomes remain unchanged.

## Permanent-deployment reassessment — November 27, 2026

AGENTS.md requires a design reassessment after a second deployment-machinery
failure. Narrow successor corrections did not satisfy that requirement. This
assessment uses retained results and current repository code only; no target
contact, new qualification claim or execution authority is implied.

### Current position

The product path has substantial native evidence: build and ABI compatibility,
readable protected release publication, actual resource enforcement, restricted
collection with mixed owners/active aliases, rendering, private dual-stack
publication, last-good restoration and credential withdrawal. V3 also completed
one genuine hourly pair. These facts do not disappear because commissioning
failed. Capacity remains limited to measured workloads and retained assumptions.

The permanent deployment is absent following verified withdrawal. DNS/contact
activation, ordinary-name browser acceptance, 24-hour scheduled operation and
persistence disposition remain open. Preserve J2 acceptance and all limitations.
Do not describe removed V3 files as currently deployed.

### Why successors kept failing

- The permanent attempts exposed distinct integration omissions: incorrect
  contact-baseline provenance, inherited release permissions, then timer-resume
  behavior incompatible with spool freshness. Fixing each guard separately did
  not establish the end-to-end deployment/recovery path.
- Tests cover publication, restoration and stale-input rejection separately.
  The inspected recurring/pipeline/publication tests and native access qualifier
  do not establish the actual timer stop/restore/start sequence. Unit syntax and
  `Persistent=false` were treated as stronger evidence than they provide for
  activation/resumption. V3 proves an immediate resume-triggered invocation;
  its exact native scheduling cause still needs qualification.
- Execution introduced unqualified controller predicates for HTML structure,
  implicit Munin host selection, SSH denial wording and empty unit-list status.
  Retained observations resolved these without repeating mutations, but the
  measurement errors show that prose plus improvised checks is not a sufficiently
  qualified executable procedure.
- The sealed all-or-withdraw commissioning contract couples a scheduling error
  to full teardown and another build. Withdrawal correctly followed the approved
  contract; that does not demonstrate the contract is efficient. Any different
  hold/recovery policy must be explicit in a future review, not invented live.

### Revised preparation method

1. Keep the existing pipeline, recurring job, publication helper and owner
   integrations. Do not build another orchestration framework or capacity fixture.
   Put shared admission/execution command definitions and result predicates into
   the existing procedure/helpers where missing; eliminate execution-time guesses.
   Record observations before assertions and classify unsupported measurements
   separately from failed workloads and failed cleanup.
2. Qualify the whole scheduling transition: first enable, an ordinary hourly pair,
   stopped-timer restoration, resumption and interruption recovery. Establish
   whether an activation can run immediately and how fresh source data is ensured
   before any permitted render. Preserve the 600-second freshness check, restricted
   reader, caps and no-hidden-retry rule. An explicit commissioning action must
   never be counted as a genuine hourly success.
3. Use the retained V3 sequence to reproduce the defect in the smallest existing
   test. Use a native systemd timer check for scheduling semantics, not a mocked
   scheduler. Local native behavior is bounded evidence for that environment;
   any unresolved target-specific behavior belongs in an explicit, non-sending,
   bounded qualification step before another full deployment. Do not rebuild or
   deploy the dashboard merely to learn timer behavior.
4. Audit the remaining unexecuted DNS/browser/contact/acceptance steps together
   against their existing owner contracts and retained captures. For each unresolved
   predicate, identify its current input, native command, expected result, failure
   evidence and recovery branch. Reuse already qualified owner operations rather
   than duplicating them. Do not turn historical runtime observations into pins.
5. Before sealing, demonstrate that the corrected transition and remaining exact
   command predicates have applicable evidence, with native uncertainties stated.
   Keep the 24 genuine hourly successes and final operator acceptance. Consider
   a narrowly defined commissioned-but-unaccepted hold only as a proposed recovery
   change requiring Aaron's agreement; the consumed V3 contract is unchanged.

This is a preparation hold on another successor, not a stop on useful repository
work. AB-W-018 tracks scheduling correction; AB-W-019 tracks the whole-procedure
reassessment and evidence closure. No broader cleanup or evidence deletion is
needed to answer these questions. Preserve consumed bundles and successful results.

### Qualification disposition — November 27, 2026

The local native timer qualifier now exercises initial activation, a calendar
pair, stop, stale-source rejection, backward/forward publication restoration,
one fresh commissioning prime, resume and two later calendar pairs. It uses the
real forced-reader freshness check and publication/restoration helpers. The
workstation user manager is systemd 255.4; accelerated calendars and tiny report
inputs test the transition, not J1-SVMF capacity or exact target timing. Its stale
invocation waited about 19.8 seconds; it did not reproduce V3's immediate trigger.
The target-specific cause remains unknown. All temporary units were removed.

The reusable runbook now treats immediate activation as possible and requires one
explicit fresh spool before initial timer activation and once after rehearsal.
This expands the proposed commissioning commands and must be bound in a future
execution review. It is not authority to refresh or retry a consumed operation.
The 600-second reader cutoff, resource caps, no retry policy and 24 genuine hourly
successes remain unchanged. Interruption beyond the freshness margin stops for
state reconciliation; it does not grant another prime.

`ntpviz/acceptance.py` supplies common read-only result predicates. Six retained
V3 inputs qualify HTML structure, SSH authentication denial, native invocation
completion and empty unit-list handling. Separate tests distinguish failure and
missing evidence. Explicit Munin host selection is required; the diagnostic
capture's compressed response cannot establish its exact full service list, so
future admission must retain the complete raw response and admitted baseline.

The remaining owner boundaries were reviewed together:

| Boundary | Shared implementation and acceptance | Failure/recovery |
| --- | --- | --- |
| DNS | DNS owner's `load_inputs`, `paired_gate`, admitted boot receipt and one-use dispatch; before gate must match preliminary boots. Fresh bundle validity must cover commissioning, 24-hour observation and recovery. Preserve the verified baseline without Kuma Webmin. | No next node after failed pair; owner rollback restores exact baseline. Do not renew or delete consumed receipts. |
| Ordinary name | Both DNS nodes, VIPs and normal resolver return exact A/AAAA; trusted HTTPS HTML/PNG over both families, without explicit resolution overrides; Aaron confirms browser/labels. | Five-minute cache bound; retain unresolved TTL/answer/TLS evidence. No cache flush, DNS repair or bypass. |
| Contacts | Existing `publish_ntpviz_contacts.py` verifies gate bytes, baseline config/helper/marker and native parser, then publishes under the exclusive gate lock. Marker is last; partial publication restores under that lock. | Preserve parser stdout/status before assertion; restore exact set and verify enabled integrity. No synthetic send or forced limits. |
| Scheduled acceptance | Count unique native calendar invocations and successful per-run summaries during a new 24-hour interval. Bind summaries to the admitted boot and invocation; preserve failed/missing and extra activation runs separately. Existing Munin polls establish health/limits. | Any failure blocks unconditional acceptance; no replay or implicit waiver. Preserve/export before full withdrawal under the existing policy. |
| Persistence | No reboot in this operation. | Must remain open or receive an explicit bounded deferral; configuration enablement cannot close it. |

The shared cycle predicate now checks 24 distinct consecutive UTC calendar slots,
unique native invocations, summary timestamps contained by the native invocation,
boot continuity, fresh source captures, resource admission and publication limits.
Local tests cover a complete window and missing, duplicate and failed cycles.
This is not a fabricated 24-hour target result: only one genuine V3 calendar pair
exists. Calendar-origin journal/timer evidence, complete raw Munin selection and
prune/monitoring/browser boundaries remain mandatory live evidence. The helper
cannot infer them from a successful summary.

AB-W-018 is locally qualified with the stated native-evidence limit. AB-W-019's
reassessment and local predicate qualification are complete; exact successor
assembly must bind these helpers, current timer-property observations and a fresh
DNS validity/contact worker identity. Native admission must record version,
calendar/monotonic timers, fragments and drop-ins before workload execution. An
unexpected definition stops before work. Immediate activation itself is supported
by the fresh-source transition; its unexplained V3 cause is not claimed resolved.
No successor is sealed and no live action is authorized. The next action is one
successor assembly/integrity review, not another isolated correction or rebuild.

### V4 execution disposition — November 27, 2026

AB-W-019 is reopened. Shared predicates and native timer tests did not cover the
actual account/directory/publication command assembly used at execution. V4
omitted the record parent required by publication.py and failed its first write
attempt before destination mutation. Its admission collector also introduced a
standalone GPSD-unit requirement absent from the accepted supervisor contract.
Native evidence resolved that measurement error without a unit change.

V4's newly created node objects were exported, verified and removed; master was
read-only and no build/render/DNS/contact work started. AB-W-020 requires the
exact native publication commands, parent creation, exclusive claims and declared
service ownership to be qualified together before another seal. Keep the existing
helpers and manual-native procedure; no additional transaction framework or
weaker guard is justified. The missing-directory fix alone is insufficient.

### Exact command qualification — November 27, 2026

AB-W-020 is resolved locally. The executable `publication-sequence` block in
EXECUTION.md is now the source for both qualification and future execution.
It checks every selected manifest source, baseline, mode and destination parent
before claiming a private record parent once. Publication and reverse restoration
use existing helpers. Complete node/master manifest rows passed in disposable
roots; the original missing-parent failure, partial-claim replay refusal and
foreign-drift refusal are retained tests. No account, service or target capacity
claim is derived from these file operations.

Node supervision has its own named read-only capture block and a shared
acceptance.py predicate. Retained V4 service/process observations and the exact
protected supervisor configuration pass it. Missing processes or a different
supervisor fail. No standalone GPSD unit requirement is introduced. Capture needs
no remote staging; validation runs on the controller from frozen inputs.

AB-W-019's previous closure was premature: helper tests did not constrain ad hoc
execution commands. It is locally resolved by binding the actual blocks as well
as the previously qualified timer/owner boundaries. Named markers identify
publication, supervision, bootstrap and preliminary DNS blocks; positional fence
selection and replacement command generation are prohibited. Bootstrap account
creation remains a native operation, not proven by local file tests. Future
sealing must verify the block/helper digests and exact manifest, contact and DNS
bindings. V4 is not replayable and no successor is sealed by this qualification.

## V5 accounting and remaining-transition reassessment — November 28, 2026

This is a repository/retained-evidence assessment, not a correction qualification
or execution review. V5 is consumed and verified withdrawn. Its source files and
results remain unchanged. AB-W-021 stays open; no successor should be sealed yet.

### Cause and evidence limit

The 19:00 spool succeeded. At 19:03, native resource admission and restricted
collection passed. While the renderer was running, `recurring.check()` called
`bounded()`/`usage()` on the report tree. `usage()` enumerated pathnames and then
called `lstat()`. The renderer moves its completed `.render-*` directory to its
numeric generation name. The retained traceback identifies a vanished temporary
PNG in that scan; the controller subsequently terminated the renderer. Return
code -9 does not establish an OOM kill. Last-good publication and withdrawal
passed. The precise instant of the target rename was not separately captured.

A deterministic local reproduction uses the unchanged repository scanner and
real filesystem renames at its traversal boundaries. It reproduces the same
missing-PNG exception. It also demonstrates a distinct unsafe result: moving a
root after validation but before `os.walk()` begins can return zero usage for a
nonempty tree. The existing success-path test substitutes synchronous rendering,
so it does not exercise concurrent scans and generation rename. These results
qualify the defect explanation, not a correction, capacity or native deployment.
See the [reproduction record](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-accounting-reassessment-20261128-v1/reproduction.json).

### Smallest coherent correction to implement and qualify

Keep the existing controller, renderer and budgets. Treat an active-tree scan as
a measurement that may be incomplete, rather than an atomic snapshot. A bounded
retry must restart the entire accounting pass, not skip missing entries or reuse
partial totals. Make traversal errors explicit; validate directory identity and
avoid following substituted links. A completed pass must account for both logical
and allocated bytes, aggregate runtime, each generation, incoming archive and
command-output limits. Missing roots or repeated churn must fail with retained
phase/path/attempt/status evidence, not produce zero or default healthy values.
Do not retry a workload, extend its deadline or relax a limit.

Keep strict checks for quiescent cleanup and the final post-render/pre-publication
boundary. Concurrent append remains sampled abort monitoring, not a filesystem
quota or a guarantee against brief overshoot. Bound rescanning within the existing
command deadline; record unsuccessful measurements before rejection. Final
accounting after the child exits must succeed before publishing.

Qualify in the existing recurring tests using real filesystem operations at
controlled scan boundaries: creation, directory rename and removal, followed by
an exact quiescent total. Include exhausted rescan/missing-root rejection,
unsafe links/ownership, unchanged budget rejection and preservation of the last
good page plus partial command evidence. Exercise the actual pipeline's staging
to numeric-generation transition with a disposable local renderer; make no host
capacity claim. Stop expanding tests once those correctness questions are settled.
Do not accept a catch-and-continue patch or tests that merely return mocked totals.

### Remaining transitions and evidence required before sealing

| Transition | Retained evidence and remaining work |
| --- | --- |
| Admission, publication, build and credential | V5 passed native named blocks, actual resource admission, release readback and forced-command/source/forwarding boundaries. Reuse their implementations; do not repeat capacity fixtures. A successor still needs fresh host/configuration admission and new owned operation inputs. |
| Initial activation and ordinary pair | V5 passed a fresh prime and the 18:03 render; 19:03 exposed accounting concurrency. Preserve the three-prime/one-manual-render ceiling, 600-second source cutoff, separate activation records and genuine calendar origin. Bind the explicit native empty-monotonic-property measurement; do not require an omitted systemctl property. |
| Rejection, backward/forward restoration and resume | V3 has restoration evidence; V5 did not reach this step. Qualify corrected accounting across publication, both previous-generation restores, pruning and fresh-prime resume together. Bind exact lock, generation arguments, page hashes and commands before sealing; each restoration changes metadata, while HTML/PNG bytes must remain exact. |
| Paired DNS | V5 never consumed its write gate. Use the DNS owner's current verifier/runner and exact paired baseline/candidate, with a new successor identity and sufficient validity. Declare the before/apply-secondary/paired/apply-primary/paired and rollback invocations explicitly, preserve admitted boot continuity, and never reuse V5 receipts as authority. Retired Kuma Webmin remains absent. |
| Ordinary-name browser | Explicit-resolution trial checks are not ordinary DNS acceptance. Require exact A/AAAA, trusted dual-stack HTML/PNG without overrides, bounded cache observation and Aaron's plot/label confirmation. A longer TTL is a disposition, not permission to flush caches. Public rendered status metadata is distinct from forbidden raw/key paths. |
| Contact first-send boundary | The owner publisher has existing local parse/publication/partial-restoration tests but no V5 live activation. Bind the complete config/helper/marker/gate set and concrete publish/restore argv, including an existing private parent and a fresh exclusive records child. Require native parser and current baseline integrity. Select ntpviz contacts only after resumed scheduled success and ordinary healthy Munin polls; no forced limits or synthetic send. |
| Twenty-four-hour closeout | Shared predicates check summaries/native completion, but the operator must also retain timer-origin records, all failed/extra invocations, node records, both pruning boundaries and normal monitoring. Fix the start/end and exact extraction/predicate inputs before sealing. Do not infer 24 cycles from timer enablement or start a second sampler. |
| Interruption and withdrawal | V5 verified stop, export, key denial, reverse publication and cleanup before DNS/contact activation. Retain that evidence. Later partial contact/DNS branches still require the owner restore/rollback paths, reverse ordering and failure records; no implied live proof of those unexecuted branches. |
| Reboot persistence and final acceptance | Remain separate: an approved maintenance check or Aaron's explicit bounded deferral with owner/deadline. No reboot, implicit waiver or final dashboard acceptance is included in preparation. |

The existing all-or-withdraw policy remains authoritative for consumed reviews.
Do not introduce a hold policy during execution. Successful native build, access,
resource enforcement and rendering evidence remains useful, but cannot excuse
this recurring-path failure. Fresh-install timing remains AB-W-006; J2 acceptance
and OBS-02/D1–D5/D6–D7 are unchanged.

**Next:** implement and qualify the coherent accounting correction and bind the
remaining exact commands/predicates in existing helpers/runbook. Reconcile this
matrix against results before successor assembly. No target access or new seal
was performed during this assessment.

### November 28 local qualification disposition

AB-W-021 is locally resolved. The preceding reassessment is retained as the
historical diagnosis; this disposition supersedes its implementation checkpoint.
Descriptor-relative traversal pins directory identity, checks entry changes and
rejects unsafe objects or incomplete walks. An active command permits at most
three complete measurement attempts within its original deadline, discarding
partial totals. Quiescent cleanup and final pre-publication checks remain strict.
Logical/allocated, aggregate, generation, archive and output budgets are unchanged.
This remains sampled abort monitoring, not a quota or atomic filesystem snapshot.

The existing tests now exercise actual pipeline subprocess staging/rename,
incomplete-publication rejection, exact backward/forward HTML/PNG restoration,
and subsequent rendering/pruning. A churn failure retains last-good publication,
incomplete-accounting diagnostics and partial child output/status. The disposable
plot producer establishes lifecycle correctness only, not target capacity.

The runbook binds the restoration block, fixed calendar/empty-monotonic checks,
paired DNS owner commands and reverse rollback, contact publication/restoration
with exclusive records, and exact 24-hour journal/summary correlation. Both
retained V5 timer definitions pass the current predicate. Owner tests cover DNS
and contact failure/restoration boundaries. Closeout rejects missing, duplicate,
failed or extra runs and incomplete accounting; it does not infer timer origin.

Native corrected scheduling and fresh-prime resume, DNS/contact activation,
ordinary-name browser checks, complete 24-hour acceptance and persistence remain
unproved. A successor must bind fresh operation/owner transaction identities,
validity and current baseline admission. No historical receipt is reusable
execution authority. V5 and its failure remain unchanged. All J2 limitations and
non-expiring restricted-key policy remain unchanged.

**Next:** assemble and verify the successor using these exact implementations and
runbook commands. No target contact, new seal or deployment occurred here.
