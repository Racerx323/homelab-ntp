# NTP fleet deployment readiness

Reconciled **December 3, 2026** from retained outcomes and Aaron's decisions.
This is deployment status, not a fresh inspection or execution authorization.

The [architecture plan](ntp-architecture-deployment-plan-v1.0.md) owns requirements;
[OPERATIONS](OPERATIONS.md) and [fleet qualification](FLEET-QUALIFICATION.md) own
procedures. [Phase 4](PHASE4-PROPOSAL.md) owns the rebuild proposal; this document
owns current status and open work. [HISTORY](../HISTORY.md) and linked outcomes
preserve completed and failed attempts.

## Decision and next action

**Dashboard observation in progress — December 3 to December 4, 17:33:40 CST.** After timer resumption, the replacement’s 17:30 spool and 17:33 render passed. The peer published at 17:03 and Munin reported healthy scheduler and cleanup values. At the December 4 endpoint, verify all 24 ordinary hourly cycles and sustained dashboard health. [Resumed pair](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/calendar-resume-accepted.json) · [Peer publication](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/master-postresume-peer.out) · [Munin](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/master-postresume-munin.out) · [Observation window](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/scheduled-observation.json). Aaron confirmed both [browser checks](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/browser-confirmation.json) and accepted the one-time [V3 exception](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/operator-exception.json) covering rehearsal commands and timer evidence timing.

**Independent maintenance check — December 4 after 05:45 CST.** Correlate genuine scheduler receipts with needrestart reporting and statistics retention, and assess each separately. The first leap invocation passed December 3 at 10:08:44 CST. Four-week recurrence remains due. [Maintenance outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-maintenance-execution-20261203-v1/outcome.md) · [Approved check](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-maintenance-job-check-20261204-v1/review.md) · [Seal](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-maintenance-job-check-20261204-v1/sealing.json)

The [installed replacement reporter](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-needrestart-recipient-preparation-20261203-v1/outcome.md) now sets the fleet Mailrise recipient for manual invocation. Cron supplies the same recipient to the guarded scheduled run. December 4 scheduled-job evidence remains pending.

| System | Accepted or observed position | Remaining work |
| --- | --- | --- |
| j2-svntp1, .51 | Aaron accepted Phase 3 on November 26 with D6/D7 and earlier limitations. It serves traffic and powers the shared antenna through DC PASS. Current tuning is accepted. | Ordinary monitoring and the retained limitations below; do not reopen acceptance because the replacement failed. |
| j2-svntp, .50 / ::50 | Foundation, source installation, pairing, activation, independent clients, commit and 30-minute stability passed. Aaron accepted V7’s 11.637-microsecond start-to-start shortfall. Postboot availability and precision passed. [V7 stability assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-assessment.json) · [December 3 reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) | Scheduled maintenance evidence, the separate 48-hour NTP observation and operator production acceptance. Kuma 14/3 remain paused until that review. |
| J1-SVMF dashboard | Serving peer (.51): Aaron accepted the permanent dashboard November 30 with the late boundary check and recorded limitations. | AB-W-022 remains due at Aaron’s next approved master maintenance reboot. |
| J1-SVMF replacement dashboard (.50) | Publication, browser checks and last-good restoration passed with the V3 exception above. Replacement Munin onboarding is complete (P4-W-025). | Assess the 24 scheduled cycles at the December 4 endpoint. |

### Historical December 2 acquisition failure

The [December 2 continuation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v1/outcome.md)
is consumed. Its 30-minute proof activation failed precision: final PPS/system
offset **−33.520729 ms**, jitter **2.050124 ms**, against 5 ms/1 ms limits.
Journal handling and all three IPv6 NTS associations passed. Controller failure
restoration synchronized bootstrap at 12:48:22 CST. It disarmed the timer before
expiry; fixed deadline readback is not independent timer-expiry proof.

The [retained assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v1/outcome.md#retained-timingfrequency-reassessment--december-2)
finds zero combined offset passes in 59 measurements and frequency correction
0 → 138.929 → 100.801 ppm. Drift/leap/statistics directives were already present;
runtime drift/protocol statistics were not exported in that operation. The subsequent
read-only observation found drift absent and retained protocol frequency-acquisition
events. This does not establish the cause of failed precision or absent persistence.
Do not seed drift from another host or from these unsettled measurements.

Owned upload/client staging was exported, content-verified and retired. Protected
release/controller/recovery dependencies, EEPROM inhibition and the old Debian 11
card remain retained. Kuma **14/3 remain paused** until Aaron's production-acceptance
review. Peer, antenna and network policy were unchanged by this operation.

## Accepted basis and deferred work

| Acceptance | Binding record and retained limits |
| --- | --- |
| J2 Phase 3 / OBS-09 | [Aaron's November 26 acceptance](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md), [finish outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/finish-outcome.md). All 577 slots per stream completed; 275 RRDs remained fresh. D6/D7 retain three distinct unexplained SSH resets with no observed collection or NTP-response failure. Acceptance is not an unconditional errors criterion pass. |
| OBS-02 / D1–D5 | [Accepted October 24](/home/aaron/code/.local-evidence/homelab-ntp/current/obs02-acceptance-20261024-v1/outcome.md) as a qualified growth baseline and conditional storage budget. Retain late cadence/gaps, unmeasured protostats bursts/reserve sufficiency, composed failure coverage and native inode-alert rounding; additional 10 GiB/386,433-inode planning reserves are not measured capacity. No replacement study is scheduled. |
| Watchdog exception | [October 30 one-test disposition](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-timing-disposition-20261030-v1/acceptance.md) satisfies J2's prerequisite. Exact independent reset timing and hardware attribution remain unproved. No repeat panic is required solely for that missing measurement; the exception does not accept another host or alter fleet requirements. |
| OBS-05 recurrence | [Aaron accepted November 27](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/acceptance.md): genuine November 26 17:54:07 CST successful no-change run. This gate is closed; ordinary recurrence review continues. |
| Permanent dashboard | [November 30 acceptance](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/acceptance.md) against the [closeout assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/closeout-assessment.md). Twenty-four scheduled pairs passed. Late November 30 checks do not prove the exact November 29 endpoint. Retain append-only/non-atomic input assumptions, history/burst-capacity limits and unexplained connection-close entries. |
| Power and management scope | Reported USW-Pro-48-POE / 600 W / PoE+ plus ordinary-load health accepted without measured per-port reserve. Workstation IPv4/IPv6 Webmin access accepted without proving external/controller filtering. Aaron owns master network-persistence verification at its next separately approved maintenance. |

The [master memory correction](/home/aaron/code/.local-evidence/homelab-server-configs/current/svmf-memory-boot-20261127-v1/outcome.md)
and protected boot backup remain separate recovery obligations. Optional tuning is
retained in [FUTURE-OPTIMIZATIONS](FUTURE-OPTIMIZATIONS.md), not a commissioning gate.

## Monitoring and deferred observation register

Rows concern accepted j2-svntp1 unless noted. Retained acceptance does not establish
future success or accept the replacement. Keep recurring checks under their owning
operations procedures; future checkpoints are not automatic reminders or approvals.

| ID | Current disposition | Follow-up / owner |
| --- | --- | --- |
| OBS-01 | Genuine retention/provenance and master evidence accepted October 22. | Preserve recurring four-stream retention and failure visibility. |
| OBS-02 | Accepted with D1–D5; qualified planning baseline only. | Preserve the limits above; no further sampling scheduled. |
| OBS-03 | Genuine reporter/cron completion and master consumption accepted October 22. | Preserve quiet success, locks, failure-mail handling and recurring evidence. |
| OBS-04 | [October 24 controlled argument-failure route accepted](/home/aaron/code/.local-evidence/homelab-ntp/current/obs04-cron-failure-delivery-test-20261024-v2/outcome.md), including operator receipt. | No replay. Full diagnostics, scanner crashes, provider fanout reliability and exact SMTP disposition are outside that proof. |
| OBS-05 | Four-week leap recurrence accepted and closed November 27. | Aaron: last observed next trigger **December 24, 17:59:59 CST**, review by December 25 at that time if unchanged. Reconcile actual schedule after reboot/change; do not force a run. |
| OBS-06 | October 27 initial postboot leap invocation and schedule observed October 28. | Recurrence subsequently accepted under OBS-05; preserve both records. |
| OBS-07 | Expanded Munin collection/graphs, attribution, contacts and bounded mail recovery accepted. | Follow the [coverage/persistence matrix](PRODUCTION-OBSERVATION-CONTRACT.md#coverage-and-persistence-reconciliation); Aaron owns master network persistence at approved maintenance. |
| OBS-08 | Ordinary-load thermal/undervoltage and fan/control evidence accepted November 26. | Continue ordinary health review; absent RPM and measured port reserve remain unproved. No stress-capacity claim. |
| OBS-09 | November 24–26 observation accepted with D6/D7. | Ordinary weekly/post-maintenance review; investigate relevant recurrence within applicable authority. Earlier failed windows remain consumed. |
| OBS-10 | RTC set/readback and warm-boot initialization accepted. | Battery-backed power-loss retention untested; separately approved Phase 8 test or explicit disposition. |
| OBS-11 | Permanent ntpviz accepted November 30. | Aaron: timer startup and a genuine scheduled pair after next approved J1-SVMF reboot (AB-W-022). |
| OBS-12 | Webmin idle temporary capacity inspected. | Assess disk/RAM before large uploads/backups; no such workload acceptance is implied. |

## Phase 4 work ledger

[PHASE4-PROPOSAL](PHASE4-PROPOSAL.md) owns P4-AC criteria and the
[whole commissioning reassessment](PHASE4-PROPOSAL.md#whole-commissioning-reassessment--december-2).
Rows below state current disposition, not successive preparation instructions.
Resolved defects do not imply whole-host acceptance. Prior receipts remain linked
through HISTORY, outcomes and the historical snapshot.

| ID | State | Current disposition / closure condition |
| --- | --- | --- |
| P4-W-001 | Resolved | November 30 V2 inspected legacy J1, peer and master; ama access and dated platform/identity facts established. Wrong-account V1 remains preserved. |
| P4-W-002 | Resolved | November 30 V3 antenna/NAT handover passed. Peer rev5.9 is DC PASS; replacement rev6.4 is DC BLOCK; unused port capped. About one minute interruption reported; exact cable times and live reversal unproved. NAT remains .51. |
| P4-W-003 | Resolved | Shared 30-minute convergence / 45-minute activation recovery bounds implemented and locally qualified. This resolves timing implementation, not native convergence or expiry (P4-W-029/030). |
| P4-W-004 | In progress | Core commissioning passed through activation, independent clients, recovery expiry, stability with the V7 exception and attended reboot. Remaining work covers integrations, the 48-hour NTP observation and operator acceptance. Aaron verified the image release and card write. Imager version and full-image digest remain unrecorded. |
| P4-W-005 | Resolved | Independent Linux client contract no longer imposes server Debian/architecture checks. Keep actual fixed-source dual-stack/mDNS acceptance as a native result. |
| P4-W-006 | Deferred | Aaron chose stable Codebase Memory plus explicit repository refreshes. Agent maintains freshness; at a supporting release, qualify multi-repository watch ownership before enabling it. |
| P4-W-007 | Open | Network owner: IPv6 redirection is absent and required before project closeout (Phase 6). Bind source/target policy, exemptions, recovery and real redirected-client checks. IPv4 removal of client 10.1.3.1 from upstream exemptions already passed. |
| P4-W-008 | Resolved | No-install reply-source query and gateway state established the same-LAN asymmetric return path. Earlier missing-query/capture-capability failures preserved. |
| P4-W-009 | Resolved | J1-first IPv4 correction passed: narrow SNAT, UDP-only redirect and client exemption removal; Volumio and ordinary traffic checks passed. Comparison-sequencing deviation retained; live rollback not exercised. |
| P4-W-010 | In progress | Kuma host 14 (.50 TCP/22, 60 s) and NTP 3 (ntp.local.theama.co:123, 300 s) remain paused. Aaron owns maintenance review at replacement production acceptance; restore only original states and verify fresh heartbeats. Deadline-only card rollback is superseded by safe fail-forward holds; safety recovery remains binding. |
| P4-W-011 | Resolved | Paired NAT publication and partial-save/inverse recovery locally qualified; November 30 forward handover passed. Conditional live rollback was not exercised. |
| P4-W-012 | In progress | V9 accepted the foundation baseline with all 29 generic Munin plugins. Replacement NTP Munin onboarding passed under P4-W-025. Genuine maintenance reporting, statistics retention, four-week leap recurrence and sustained dashboard operation remain open. |
| P4-W-013 | Resolved | Approved direct-LAN Webmin HTTP profile passed V9 canonical dashboard/refresh and independent family transport. Caddy onboarding cancelled. No new live denied-client or separate per-family authenticated-session proof. |
| P4-W-014 | Resolved | Cache-path binding, explicit-EOF mail check and remaining foundation transition corrections carried through V9. Original failures and controller discrepancies preserved. |
| P4-W-015 | Resolved | Munin package launch/wait/output handling corrected; V9 native package installation completed with clean audit. No package replay remains due. |
| P4-W-016 | Resolved | Munin two-fixed-listener command contract corrected and verified in V9 independent polling. |
| P4-W-017 | Resolved | Explicit libsocket6-perl dependency and native import/listener checks passed; V9 closed foundation browser acceptance. |
| P4-W-018 | Resolved | Webmin cap restricted to hosts at most 1 GiB; replacement uncapped dashboard passed V9 without OOM/restart. Preserve accounting and host-specific policy. |
| P4-W-019 | Resolved | Managed/generated configuration, safe metadata/cache handling and Munin archive-path normalization corrected. Preserve original failures; V9 completed remaining native baseline transitions. |
| P4-W-020 | Resolved | Shared owner Webmin configure/start/containment replaced operation-only unconditional reset. V9 exercised the corrected path successfully. |
| P4-W-021 | Resolved | Owner executable provenance/assembly verification is linked and applied. This verifies source binding, not native runtime acceptance or complete fresh-host behavior. |
| P4-W-022 | Resolved | Canonical-hostname full dashboard/refresh plus independent fixed-family DNS/HTTP receipt gate passed V9. IP-literal redirects no longer imply separate family sessions. |
| P4-W-023 | Resolved | December 1 paired AAAA/PTR DNS publication and resolver checks passed. Intermediate query failure remains unexplained; live rollback not exercised; protected DNS backups retained. |
| P4-W-024 | Resolved | The corrected journal selector and socket predicate passed native configuration preflight and apply. Activation, client checks and commit subsequently passed. [V6 outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v6/outcome.md) |
| P4-W-025 | Complete | [Replacement Munin onboarding](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-deployment-20261203-v2/outcome.md) passed 33-reader dual-stack seed/warm checks, two scheduled updates and private HTML/PNG verification. Peer graph continuity passed. The [export and cleanup review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-export-preparation-20261203-v1/review.md) includes a [completed read-only inventory](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-export-preparation-20261203-v1/inventory-outcome.md) of duplicate staging and rollback records. The [Verified export and retirement](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-retirement-20261203-v1/outcome.md) completed December 3. Both original rollback directories remain. All eleven staging duplicates were retired and both PPS series advanced at the next scheduled update. Producer acceptance remains separate. |
| P4-W-026 | Resolved | V2 corrected installed/controller CLI parity; subsequent one-helper releases preserve complete manifest/backup lineage. No source rebuild required. |
| P4-W-027 | Resolved | V3 corrected socket admission and passed native apply preflight/configuration application. Activation acceptance remains separate. |
| P4-W-028 | Resolved | December 2 settled replacement-MAC IPv6 permits, bounded startup journal classification and actual NTS association checks passed. Preserve minsane and real-error rejection. |
| P4-W-029 | Resolved | Target reload readback preserved the deadline (+0.596509 s). In the independent December 2 proof the native guard fired at 18:14:48 CST after 45 minutes and restored synchronized bootstrap by 18:14:52 on the same boot. That expiry run included no additional post-arm reload. [Recovery timeline](../HISTORY.md) |
| P4-W-030 | Resolved | The replacement entered cold acquisition with drift absent. The corrected path reached same-process promotion and subsequently passed native precision, stability and postboot client checks. The earlier failed precision run remains documented above. [V5 recovery receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v5/outcome.md) · [V7 stability assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-assessment.json) · [December 3 reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) |
| P4-W-031 | In progress | The corrected owner paths passed native startup, independent recovery expiry and committed-service checks on the replacement. Remaining integrations and uninterrupted fresh-host commissioning still require evidence. This host completed commissioning stages across several continuations. |
| P4-W-032 | Resolved | December 2 documentation consolidation completed: canonical README/fleet/operations/owner guidance, sole OPT catalogue, transferred dashboard policies, historical handoffs and retained generator paths. Markdown, cross-repository links/anchors, original ledger/contract preservation and secret checks pass. P4-W-033 closes inherited evidence-location gaps; no executable or native acceptance change. |
| P4-W-033 | Resolved | All 32 retired review locators reconciled: 20 historical-archive members and 12 byte-identical nested copies retained by approved deduplication. Review hashes/sizes and containing archive identities verified; dead links repaired. The unresolved classification was an incomplete manifest lookup, not missing evidence. See [verified locators](OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2). No replay or evidence deletion. |
| P4-W-034 | Resolved | Retirement assessment records current consumers, verified replacements and active obligations in Phase 4. No new deletion set is established: previously verified duplicate reviews are already retired; current acceptance/recovery and unresolved commissioning evidence remain required. Reassess individual candidates when their recorded triggers are met. |
| P4-W-035 | Resolved | Assembly exposed that fresh input generation requires new same-boot pairing for a new release. The owner refresh-service path now preserves bound installed mapping/configuration and refreshes only startup policy/references. The initial path preserved data but did not establish shared validation; P4-W-036 records the subsequent correction. Native admission remains required. |
| P4-W-036 | Resolved | Fresh, refresh and native admission now share service-profile validation; both generators share one writer. Refresh binds the prior manifest and permits changes only in the three helper payloads. Both reject a non-independent client before output; retained input generation preserves mapping/configuration and acceptance. V2 bindings are refreshed: all 50 members pass provenance/integrity, three helpers change and 162 payloads remain unchanged. Prior preparation is preserved; V2 later failed the separate inspection invocation under P4-W-037; native checks remain open. |
| P4-W-037 | Resolved | Root cause: installed-state inspect reused predecessor-state validation. Corrected owner dispatch and real retained-file CLI checks pass; install/rollback checks remain strict. Remaining command predicates and local/native boundaries are reconciled in Phase 4; repository lifecycle, static and secret checks pass; the documentation lint correction is verified separately. V2 remains consumed. V3 binds conditional, exact retirement of its empty ROOT/source-only CODE; actual retirement remains pending execution approval. |
| P4-W-038 | Resolved | V4 compiled the native ARM helper and verified the segment grant and daemon credentials. V5 verified controller-path SHM restoration and reached same-process promotion. V7 passed stability with its recorded exception. [V5 recovery receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v5/outcome.md) · [V7 stability assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-assessment.json) |
| P4-W-039 | Resolved | Recovery uses the installed SHM helper from the controller, installed CLI and two-file runner layouts. V5 verified native controller-path restoration and guard cleanup. Fresh-host repeatability remains with P4-W-031. [V5 recovery receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v5/outcome.md) |
| P4-W-040 | Resolved | Assembly found refresh-service rejected the existing CLI-only update kind. The owner now accepts it only when all startup/runtime payloads are unchanged and preserves configuration; startup refresh retains its distinct policy update. Seven owner tests and actual frozen CLI generation against all 168 retained V4 payloads pass. Only the service helper changes; all configuration bytes and native payloads remain unchanged. Target publication/admission remain separate. |
| P4-W-041 | Resolved | V6 accepted current-invocation key and NTS events during activation and commit. The first committed-service stability sample inspected the whole boot and rejected 31 prior-invocation records. The corrected committed-service entrypoint retained all 31 as earlier evidence, accepted eight in-interval records and rejected a negative control at the interval boundary. Activation and commit retain the transaction start. V7 completed native stability with Aaron’s timing exception. The repository observer now schedules from the first measured start and checks the full span before reporting completion. A delayed-wakeup regression passed locally. Postboot precision and independent clients passed on December 3. |

### Preserved operating boundaries

Foundation precedes clockmaker; service-dependent integrations follow activation.
The replacement's complete production acceptance remains open. Its direct Webmin
exception is trusted-LAN HTTP at ntp.local.theama.co:10000; no Caddy onboarding.

Aaron approved two attended windows of up to four hours, with forward work ending
at hour three and the final hour reserved for recovery. Those approvals do not
create a fresh execution window or authorize replay. Preserve native safety
containment and independent recovery; deadline expiry alone does not require an
old-card rollback. New live work needs its applicable review and authority.

## Phase 3A/3B work ledger

The [proposal](PHASE3AB-PROPOSAL.md) owns AB-AC criteria; the
[ntpviz runbook](../ntpviz/README.md) owns recurring operation. Permanent policies
include hourly collection/rendering, bounded retention, independent failure/freshness
monitoring and a permanent restricted key without scheduled expiry or renewal.
Revocation and access restrictions remain required.

| ID | State | Current disposition |
| --- | --- | --- |
| AB-W-001 | Resolved | Plan and ownership review completed. |
| AB-W-002 | Resolved | Current J2 tuning accepted; optional experiments deferred to FUTURE-OPTIMIZATIONS. |
| AB-W-003 | Resolved | Accepted input reconciliation completed; host-specific hardware/address values remain explicit. |
| AB-W-004 | Resolved | Native host/dependency inspection completed; later capacity results belong to AB-W-005/013. |
| AB-W-005 | Resolved | Native trial and permanent deployment accepted; reboot persistence remains AB-W-022. |
| AB-W-006 | Resolved | Approved convergence/recovery timing implemented under P4-W-003; fresh-host acceptance remains Phase 4. |
| AB-W-007 | Resolved | Mixed-owner spool read contract corrected; source permissions and unprivileged remote reader preserved. |
| AB-W-008 | Resolved | Verified active hardlink aliases, append/rotation and unsafe-path boundaries qualified; non-atomic prefixes remain a limitation. |
| AB-W-009 | Resolved | Nonblocking build submission and retained completion corrected and exercised natively. |
| AB-W-010 | Resolved | Master memory-controller correction and effective native resource admission passed; protected boot backup retained. |
| AB-W-011 | Resolved | Aaron approved P1–P6, including a non-expiring restricted key. |
| AB-W-012 | Resolved | Recurring lifecycle and owner publication/recovery implementation completed; permanent native acceptance is AB-W-013. |
| AB-W-013 | Resolved | Aaron accepted permanent dashboard November 30 with late-boundary and existing limitations. |
| AB-W-014 | Resolved | DNS baseline reconciled; retired Kuma Webmin alias preserved absent in deployment. |
| AB-W-015 | Resolved | Contact marker bound to actual worker specification rather than archive digest. |
| AB-W-016 | Resolved | Root-owned release permissions corrected and unprivileged native access verified. |
| AB-W-017 | Resolved | HTML, Munin selection and withdrawal measurement contracts reconciled; original failures preserved. |
| AB-W-018 | Resolved | Fresh spool, timer resume and genuine calendar-pair behavior accepted in permanent operation. |
| AB-W-019 | Resolved | Whole-procedure publication/DNS/contact/browser/closeout qualification completed; earlier failures retained. |
| AB-W-020 | Resolved | Exact publication and reverse restoration command paths qualified and exercised. |
| AB-W-021 | Resolved | Concurrent storage accounting, pruning and remaining transitions qualified; permanent acceptance passed. |
| AB-W-022 | Deferred | Aaron: verify enabled timer startup and a genuine scheduled node/master pair at next separately approved J1-SVMF maintenance reboot. Do not infer persistence from enablement. |

## Work ledger

These completed observation tasks remain identifiable; detailed attempts and
qualification limits are preserved in the outcomes and historical snapshot.

| Work item | State | Closure |
| --- | --- | --- |
| W-OBS09-01 | Resolved | November 9 incomplete-run status reconciled; original failure preserved. |
| W-OBS09-02 | Resolved | Observation moved from reboot-prone workstation to master; completed window accepted. |
| W-OBS09-03 | Resolved | November 24–26 final window and D6/D7 accepted November 26. |
| W-OBS09-04 | Resolved | Fixed client/access inputs qualified; deployment admission/authentication completed. |
| W-OBS05-01 | Resolved | Genuine recurrence accepted November 27; ordinary follow-up remains OBS-05. |

## Phase 3 gate reconciliation

J2 Phase 3 is accepted with the exceptions above. Runtime/all-source startup,
saved-drift restart, client/discovery, warm-boot RTC initialization, leap maintenance,
Webmin, reporting, statistics retention, Munin and ordinary-load hardware checks
have retained accepted results. Do not turn older failed precision/startup attempts
back into current J2 gates or transfer its acceptance to the replacement.

The [Phase 3 reconciliation](PHASE3-PREREQUISITE-RECONCILIATION.md),
[observation contract](FINAL-OBSERVATION-CONTRACT.md) and acceptance records retain
the detailed scope. RTC battery retention, master persistence, broader access
coverage and workload-specific capacity remain limited as listed above.

## Separate rollout and reproducibility work

- Phase 3A tuning is accepted; optional experiments remain deferred.
- Phase 3B dashboard is accepted; AB-W-022 remains deferred.
- Phase 4 replacement commissioning and full repeatability remain unproved.
- Phase 5 remaining primary/SRV DNS requirements are not closed by accepted A/AAAA/PTR work.
- Phases 6–8 retain IPv6 redirect, both-node inventory, end-to-end acceptance and
  RTC power-loss obligations under the governing plan.

## Historical handoff notes — superseded

The [December 2 historical snapshot](PRODUCTION-READINESS-ARCHIVE-20261202.md)
preserves the previous document, all resolved-row detail and superseded handoffs.
It is not an execution plan. Original consumed artifacts and failures remain
unchanged; dated milestones belong in [HISTORY](../HISTORY.md).

Maintain this document by **replacing current status**, not appending another
resume block. Keep one next action, concise ledger dispositions, explicit open
obligations and evidence links. Record each result once in its outcome/HISTORY;
a snapshot or local test never grants live authority or establishes native acceptance.
