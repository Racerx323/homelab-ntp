# NTP fleet deployment readiness

Updated December 25, 2026.

## Decision and next action

**Aaron promoted j2-svntp (.50) to production on December 8 and confirmed that both Kuma monitors resumed successfully.** The 48-hour observation finished December 8. Each stream returned 577 on-time samples. Both clients and all native time checks passed. The workstation and authenticated browser checks finished within the endpoint allowance. Endpoint listener differences and retained limitations are recorded in the [observation outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntp-observation-20261206-v1/outcome.md).

[Both December 25 reboots](../../changes/2026-12-13-serial-shm-trial/WORK.md#w-024-execution)
passed. Munin on .50 recovered after the IPv6 bind failure. Both postboot
leap jobs passed. Recheck both timers after each boot and adjust the
OBS-05 review if the forecast changes.

| When | Open action |
| --- | --- |
| December 9 reporting evidence | NTP owner to locate an archived verifier and matching dispatch or document the historical gap. December 19 recurrence verified below. |
| January 22 at 13:00 CST, subject to reboot | Verify .50’s four-week leap maintenance. The December 25 boot superseded January 19. The postboot run passed. The next .50 trigger is January 22 at 11:26:14 CST. The peer’s recurrence was accepted November 27. [Reboot and timer evidence](../../changes/2026-12-13-serial-shm-trial/WORK.md#w-024-execution) |

**NTP mail alignment completed December 8.** Both nodes passed file readback,
reporter syntax, cron recipient and non-sending msmtp checks. Mailrise on port
8025 uses each node’s hostname-derived sender. Reports use `notify@mailrise.xyz`;
direct reporter failures, cron errors and mail addressed to root use
`notify.failure@mailrise.xyz`. Root-owned backups of changed files are in
`/var/backups/ntp-mail-z1asinxl` on .50 and `/var/backups/ntp-mail-ftwpmi76` on .51.
On December 8, .51’s existing 05:30 cron job regained one reporting-receipt
writer under the same lock, after the reporter exits successfully. The original
cron file is retained in `/var/backups/ntp-reporting-w39ebacd`. On December 19 the directory contained only
the old cron file. The December 9 verifier was absent and the available
journal starts December 10. The cause remains unknown. The December 19
05:30:01 CST cron dispatch ran the guarded scan with the success writer
chained to successful completion. The root-only reporting receipt records
success at 05:30:03 CST. This proves later recurrence only.
[Private evidence reference](../../changes/2026-12-09-source-upgrades/RESULT.md#december-14-release-checks).

[Desired fleet routing](../../../homelab-server-configs/msmtp/docs/msmtp-secrets-configuration.md#fleet-default-route)

Both weekly release checkers are enabled. Their December 9 commissioning timers
ran the production service, and Aaron received both update alerts for NTPsec
1.2.6 and GPSD 3.28. Both ordinary Monday runs completed December 14. The .51 checker skipped the SHM comparison on its legacy layout.
Both predecessor manifests passed full native inspection. Both hosts completed the attended
upgrade to NTPsec 1.2.6 and GPSD 3.28 on December 9 and passed independent
IPv4 and IPv6 client checks. [Source upgrade work](../../changes/2026-12-09-source-upgrades/WORK.md)

## Phase 8 post-change evidence

The December 8 review recovered 50 loop measurements and 50 PPS peer measurements per host for the master’s 15:10–16:03 CST postboot interval. Both Munin series showed sampled reach 377 and leap 0. The master published both dashboards. Orb on J1-SVMF made six DNS requests to OpenDNS on UDP/53 to discover its public IP. The requests received connection refusals. The log identifies the application and destination; it does not establish where the refusals originated.

**Historical coverage reconciled.** The replacement’s volatile journal for that interval is unavailable, so its service and DNS error history is unknown. The retained NTP samples and scheduled publication establish timing and dashboard health within their sampled coverage. The gateway lacks readings at both interval boundaries, so the exact historical redirect count is unknown. A separate same-boot reading from 16:46:36 to 16:50:42 CST showed 23 additional packets on each IPv4 redirect rule. Both gaps remain documented limits of the December 8 record; no retrospective measurement is outstanding. [Post-change evidence](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-postchange-20261208-v1/outcome.md).

OBS-01–04 and OBS-06–09 retain their existing acceptance and routine follow-up. OBS-05 still needs the replacement’s actual four-week result. OBS-10 records the accepted RTC limitation, OBS-11 has both post-reboot publications, and OBS-12 applies before a larger Webmin workload. If historical measurements are unavailable, record the missing coverage and date any fresh observations separately.

## Current service

- **j2-svntp (.50 / ::50)** serves production NTP over both families and the nine-client IPv4 redirect. Its antenna connection is DC BLOCK. Kuma host monitor 14 and NTP monitor 3 both reported UP after resumption on December 8. Its Debian 11 recovery card is retired. V7’s accepted stability exception was 11.637 microseconds.
- **j2-svntp1 (.51 / ::51)** is the alternate IPv4 redirect target and powers the antenna through DC PASS. Its Debian 11 recovery card is retired. Its November 26 service and November 30 dashboard acceptances retain their recorded limitations.
- **J1-SVMF** collects Munin graphs for both hosts and publishes both accepted ntpviz dashboards. Network and scheduled dashboard publication persisted across the December 8 master reboot.

## Recent results

| Date (CST) | Completed work and evidence |
| --- | --- |
| Dec 8 | **Pi firmware policy restored.** Both Pis use the vendor updater. The replacement applied the packaged November 17 bootloader; the peer already had the default policy. [Firmware and observation outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-postchange-20261208-v1/outcome.md) |
| Dec 8 | **J1-SVMF reboot persistence passed.** Both scheduled spool/render pairs published fresh reports. [Reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-master-reboot-20261208-v1/outcome.md) |
| Dec 8 | **Six owner repositories validated.** Exact commits, additional working-tree inputs, focused tests, baselines and secret scans are recorded in the [validation outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-closeout-validation-20261208-v1/outcome.md). |
| Dec 8 | **IPv4 handback to .50 passed.** Volumio and all five ordinary requests observed over 15 minutes received synchronized replies. [Network outcome](/home/aaron/code/.local-evidence/homelab-network/current/phase6-ipv4-handback-20261208-v1/outcome.md) |
| Dec 8 | **Single-client LoRa IPv6 trial passed.** The peer served the redirected request. LoRa verified the reply from its original destination. Both temporary rules were withdrawn and the original policy verified. [Trial outcome](/home/aaron/code/.local-evidence/homelab-network/current/phase6-lora-trial-20261208-v1/outcome.md) |
| Dec 6 | **NTP repository validation passed locally** at 80387ab with recorded working-tree changes. The full offline suite, private-namespace SHM test, applicable repository hooks, both secret scans and whitespace checks passed. [Validation and exact inputs](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-repository-validation-20261206-v1/outcome.md) |
| Dec 6 | **Phase 3A tuning reconciled for both hosts.** The peer’s accepted baseline was retained and no optional tuning experiment was adopted. [Configuration, recovery and reboot evidence by host](../HISTORY.md#phase-3a-tuning-disposition-by-host) |
| Dec 6 | **Resolver persistence verified on both NTP hosts.** Postboot profiles and effective resolver lists retained only the IPv4 and IPv6 DNS VIPs across the 15:43 CST router advertisement. IPv4 is static on both hosts. [Phase 8 evidence](../HISTORY.md#phase-8-host-evidence-reconciliation-december-6) |
| Dec 6 | **Replacement RTC readback passed.** The kernel initialized the December 3 boot from rtc0. UTC readback met the two-second tolerance under PPS synchronization; inspected fake-clock hooks were absent. The [fresh installer](FLEET-QUALIFICATION.md#rtc-write-and-reboot-receipt-for-fresh-hosts) now carries the RTC write receipt into postboot verification. The historical .50 commissioning-write receipt is missing. Fresh-host installation proof remains under P4-W-031. [RTC evidence](../HISTORY.md#replacement-rtc-evidence) |
| Dec 6 | **Phase 5 DNS records verified.** Both resolvers published the NTP SRV pair. Direct and VIP queries passed on all six client-facing endpoints. [Production outcome](/home/aaron/code/.local-evidence/homelab-dns/current/phase5-ntp-srv-20261206-v1/outcome.md) · [DNS correction scope](../../../homelab-dns/Unbound/docs/ntp1-ipv6-prerequisite-review.md#phase-5-resolver-coverage-through-december-6) |
| Dec 6 | **Two-host inventory comparison complete.** [Image, platform, media and evidence limits](../HISTORY.md#phase-8-inventory-comparison). Both hosts have four online cores, recorded running firmware and the original Raspberry Pi PoE HAT. The replacement has a u-blox M8. Aaron reported 1.8–5.9 W in the UniFi console. [December 6 inspection](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-inventory-dns-client-20261206-v1/outcome.md) |
| Dec 6 | **Munin alert delivery verified.** Following the master repair, ordinary cron raised CRITICAL at 11:30 and OK at 11:35. Aaron received both. The drill override was withdrawn and the original thresholds verified. [Repair](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-contact-repair-20261206-v1/outcome.md) · [Drill](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-scheduled-contact-drill-20261206-v1/outcome.md) |
| Dec 6 | **Replacement dashboard accepted.** All 24 cycles were verified. Both dashboards passed fresh IPv4/IPv6 report and PNG checks and ordinary-browser confirmation on December 6. The December 4 endpoint checks remain missing. [Closeout](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-closeout-20261206-v1/outcome.md) · [V3 rehearsal and timer exception](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntpviz-publication-20261203-v3/run/operator-exception.json) |
| Dec 6 | **Scheduled maintenance verified.** The retention receipt fell within the successful logrotate run. The reporting receipt followed the guarded needrestart scan. December 4 has separate evidence limitations. [Closeout](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-closeout-20261206-v1/outcome.md) · [December 4 retrospective](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-dec4-retrospective-20261206-v1/outcome.md) |
| Dec 3 | **Core commissioning and Munin onboarding passed.** The attended reboot verified availability, precision and independent clients. The master polled 33 readers over both families and recorded scheduled updates. [V7 stability](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-assessment.json) · [Reboot](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) · [Munin onboarding](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-deployment-20261203-v2/outcome.md) |

## Phase 4 work ledger

The [governing plan](ntp-architecture-deployment-plan-v1.0.md#replacement-commissioning-and-acceptance) defines P4-AC-01 through P4-AC-06. Open work is grouped by the decision or event that closes it.

| ID | State | Disposition |
| --- | --- | --- |
| P4-W-004 | Accepted | Aaron accepted the replacement for production on December 8 following commissioning, reboot and the 48-hour observation. Image release and card write were verified. [Media provenance](../HISTORY.md#phase-8-inventory-comparison). |
| P4-W-010 | Resolved | Kuma host 14 (.50 TCP/22, 60 s) and NTP 3 (ntp.local.theama.co:123, 300 s) resumed successfully on December 8 per Aaron. Both monitors were active and UP at 12:48:48 p.m. CST on December 8. The latest host and NTP heartbeats were 12:48:13 and 12:48:03 respectively. Aaron confirmed retirement of the replacement’s Debian 11 recovery card. [Heartbeat readback](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-ntp-observation-20261206-v1/run/finish/kuma-heartbeat.json). Deadline-only card rollback is superseded by safe fail-forward holds; safety recovery remains binding. |
| P4-W-012 | In progress | V9 accepted the foundation baseline with all 29 generic Munin plugins. Replacement NTP Munin onboarding passed under P4-W-025. December 6 scheduled reporting and retention passed; Aaron accepted the replacement dashboard with the endpoint limitation. Four-week leap recurrence remains open. |
| P4-W-031 | In progress | [Fresh commissioning sequence](FLEET-QUALIFICATION.md#commissioning-lessons-and-owner-handoffs) corrected. Offline replay with the [digest-verified .50 exports](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-20261201-v1/run/export-verification.json) reproduced all source-profile fields except the current helper manifest (9 to 13 helpers). Current configuration preflight and staging reproduced the complete retained preview byte-for-byte. Foundation identity and Webmin policy now come from the reviewed host/profile. Production acceptance stands. Continuous native installation including the RTC write and postboot receipt remains unobserved. |
| P4-W-007 | Cancelled December 8 | Aaron closed production IPv6 NTP redirection as infeasible with the current UniFi GUI. The temporary LoRa rules were withdrawn. Reconsider only if a future release supports the required device-scoped policy. [Network decision](../../../homelab-network/Ubiquiti/ntp-return-path-correction.md#default-lan-production-scope) |
| P4-W-006 | Deferred | Aaron chose stable Codebase Memory plus explicit repository refreshes. Agent maintains freshness; at a supporting release, qualify multi-repository watch ownership before enabling it. |

### Separate rollout and reproducibility work

- Phase 3A tuning is accepted; optional experiments remain deferred.
- Phase 3B dashboard is accepted; AB-W-022 passed December 8.
- Aaron accepted the replacement for production on December 8. Uninterrupted fresh-host repeatability remains open.
- Phase 5 DNS record verification is complete. Direct queries on each resolver and queries through both DNS VIPs passed.
- Phases 6–8 retain final end-to-end acceptance under the governing plan. See the [host-by-host Phase 8 evidence](../HISTORY.md#phase-8-host-evidence-reconciliation-december-6).

### Completed Phase 4 items and qualification limits

| ID | State | Disposition |
| --- | --- | --- |
| P4-W-001 | Resolved | November 30 V2 inspected legacy J1, peer and master; ama access and dated platform/identity facts established. Wrong-account V1 remains preserved. |
| P4-W-002 | Resolved | November 30 V3 antenna/NAT handover passed. Peer rev5.9 is DC PASS; replacement rev6.4 is DC BLOCK; unused port capped. About one minute interruption reported; exact cable times and live reversal unproved. NAT remains .51. |
| P4-W-003 | Resolved | Shared 30-minute convergence / 45-minute activation recovery bounds implemented and locally qualified. Native expiry and convergence subsequently passed (P4-W-029/030). |
| P4-W-005 | Resolved | Independent Linux client contract no longer imposes server Debian/architecture checks. Keep actual fixed-source dual-stack/mDNS acceptance as a native result. |
| P4-W-008 | Resolved | No-install reply-source query and gateway state established the same-LAN asymmetric return path. Earlier missing-query/capture-capability failures preserved. |
| P4-W-009 | Resolved | J1-first IPv4 correction passed: narrow SNAT, UDP-only redirect and client exemption removal; Volumio and ordinary traffic checks passed. Comparison-sequencing deviation retained; live rollback not exercised. |
| P4-W-011 | Resolved | Paired NAT publication and partial-save/inverse recovery locally qualified; November 30 forward handover passed. Conditional live rollback was not exercised. |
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
| P4-W-025 | Complete | [Replacement Munin onboarding](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-deployment-20261203-v2/outcome.md) passed 33-reader dual-stack seed/warm checks, two scheduled updates and private HTML/PNG verification. Peer graph continuity passed. The [export and cleanup review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-export-preparation-20261203-v1/review.md) includes a [completed read-only inventory](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-export-preparation-20261203-v1/inventory-outcome.md) of duplicate staging and rollback records. The [Verified export and retirement](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-munin-retirement-20261203-v1/outcome.md) completed December 3. Both original rollback directories remain. All eleven staging duplicates were retired and both PPS series advanced at the next scheduled update. December 6 scheduled producer verification is recorded under [Recent results](#recent-results). |
| P4-W-026 | Resolved | V2 corrected installed/controller CLI parity; subsequent one-helper releases preserve complete manifest/backup lineage. No source rebuild required. |
| P4-W-027 | Resolved | V3 corrected socket admission and passed native apply preflight/configuration application. V6 subsequently passed activation and commit. |
| P4-W-028 | Resolved | December 2 settled replacement-MAC IPv6 permits, bounded startup journal classification and actual NTS association checks passed. Preserve minsane and real-error rejection. |
| P4-W-029 | Resolved | Target reload readback preserved the deadline (+0.596509 s). In the independent December 2 proof the native guard fired at 18:14:48 CST after 45 minutes and restored synchronized bootstrap by 18:14:52 on the same boot. That expiry run included no additional post-arm reload. [Recovery timeline](../HISTORY.md) |
| P4-W-030 | Resolved | The replacement entered cold acquisition with drift absent. The corrected path reached same-process promotion and subsequently passed native precision, stability and postboot client checks. See the [December 2 acquisition failure](#historical-december-2-acquisition-failure). [V5 recovery receipt](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v5/outcome.md) · [V7 stability assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-assessment.json) · [December 3 reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/outcome.md) |
| P4-W-032 | Resolved | December 2 documentation consolidation completed: canonical README/fleet/operations/owner guidance, sole OPT catalogue, transferred dashboard policies, historical handoffs and retained generator paths. Markdown, cross-repository links/anchors, original ledger/contract preservation and secret checks pass. P4-W-033 closes inherited evidence-location gaps; no executable or native acceptance change. |
| P4-W-033 | Resolved | All 32 retired review locators reconciled: 20 historical-archive members and 12 byte-identical nested copies retained by approved deduplication. Review hashes/sizes and containing archive identities verified; dead links repaired. The unresolved classification was an incomplete manifest lookup, not missing evidence. See [verified locators](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/OPERATIONS-HISTORY.md#historical-evidence-link-resolution--december-2). No replay or evidence deletion. |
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
Both NTP nodes use direct Webmin HTTPS on port 10000. The December 25
[Webmin migration](../../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-25-first-webmin-wildcard-installations)
supersedes the historical HTTP exception. Preserve both startup permits.

Aaron approved two attended windows of up to four hours, with forward work ending
at hour three and the final hour reserved for recovery. Those approvals do not
create a fresh execution window or authorize replay. Preserve native safety
containment and independent recovery; deadline expiry alone does not require an
old-card rollback. New live work needs its applicable review and authority.

## Accepted basis and deferred work

| Acceptance | Binding record and retained limits |
| --- | --- |
| J2 Phase 3 / OBS-09 | [Aaron's November 26 acceptance](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/acceptance.md), [finish outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/obs09-master-deployment-20261124-v1-run/finish-outcome.md). All 577 slots per stream completed; 275 RRDs remained fresh. D6/D7 retain three distinct unexplained SSH resets with no observed collection or NTP-response failure. Acceptance is not an unconditional errors criterion pass. |
| OBS-02 / D1–D5 | [Accepted October 24](/home/aaron/code/.local-evidence/homelab-ntp/current/obs02-acceptance-20261024-v1/outcome.md) as a qualified growth baseline and conditional storage budget. Retain late cadence/gaps, unmeasured protostats bursts/reserve sufficiency, composed failure coverage and native inode-alert rounding; additional 10 GiB/386,433-inode planning reserves are not measured capacity. No replacement study is scheduled. |
| Watchdog exception | [October 30 one-test disposition](/home/aaron/code/.local-evidence/homelab-server-configs/current/watchdog-timing-disposition-20261030-v1/acceptance.md) satisfies J2's prerequisite. Exact independent reset timing and hardware attribution remain unproved. No repeat panic is required solely for that missing measurement; the exception does not accept another host or alter fleet requirements. |
| OBS-05 recurrence | [Aaron accepted November 27](/home/aaron/code/.local-evidence/homelab-ntp/current/obs05-recurrence-inspection-20261124-v1/acceptance.md): genuine November 26 17:54:07 CST successful no-change run. This gate is closed; ordinary recurrence review continues. |
| Permanent dashboard | [November 30 acceptance](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/acceptance.md) against the [closeout assessment](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-permanent-20261128-v1/closeout-assessment.md). Twenty-four scheduled pairs passed. Late November 30 checks do not prove the exact November 29 endpoint. Retain append-only/non-atomic input assumptions, history/burst-capacity limits and unexplained connection-close entries. |
| Power and management scope | Reported USW-Pro-48-POE / 600 W / PoE+ plus ordinary-load health accepted without measured per-port reserve. Workstation IPv4/IPv6 Webmin access accepted without proving external/controller filtering. The [December 8 reboot](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-master-reboot-20261208-v1/outcome.md) verified master network persistence. |

The [master memory correction](/home/aaron/code/.local-evidence/homelab-server-configs/current/svmf-memory-boot-20261127-v1/outcome.md)
has a separate rollback copy. Its owner may retire the on-host duplicate after checking the off-host original and closing the rollback obligation. Optional tuning is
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
| OBS-05 | Serving-peer recurrence accepted November 27. | Routine monitoring owns subsequent runs. After the December 5 reboot, the [timer readback](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-repository-validation-20261206-v1/timer-readback.txt) forecast January 2 at 22:08:39 CST. Peer commissioning is closed for this item. |
| OBS-06 | October 27 initial postboot leap invocation and schedule observed October 28. | Recurrence subsequently accepted under OBS-05; preserve both records. |
| OBS-07 | Expanded Munin collection/graphs, attribution, contacts and bounded mail recovery accepted. | Follow the [operational monitoring checks](OPERATIONS.md#statistics-monitoring-and-dashboard). The [December 8 reboot](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-master-reboot-20261208-v1/outcome.md) closed master network persistence. |
| OBS-08 | Ordinary-load thermal/undervoltage and fan/control evidence accepted November 26. | Continue ordinary health review; absent RPM and measured port reserve remain unproved. No stress-capacity claim. |
| OBS-09 | November 24–26 observation accepted with D6/D7. | Ordinary weekly/post-maintenance review; investigate relevant recurrence within applicable authority. Earlier failed windows remain consumed. |
| OBS-10 | RTC set/readback and warm-boot initialization accepted. | Aaron accepted unverified battery retention on both hosts on December 8. No power-loss test is required. The historical .50 commissioning-write receipt remains unavailable. |
| OBS-11 | Permanent ntpviz accepted November 30. | December 8 reboot verified both scheduled pairs (AB-W-022). |
| OBS-12 | Webmin idle temporary capacity inspected. | Assess disk/RAM before large uploads/backups; no such workload acceptance is implied. |

## Phase 3A/3B work ledger

The [governing plan](ntp-architecture-deployment-plan-v1.0.md#phase-3a-and-3b-acceptance-criteria) defines AB-AC-01 through AB-AC-06. The [dashboard runbook](../ntpviz/PERMANENT.md#approved-operating-policies) owns P1–P6.

| ID | State | Disposition |
| --- | --- | --- |
| AB-W-022 | Closed December 8 | Both render timers started automatically and published fresh generations from scheduled node spools. [Reboot outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/phase8-master-reboot-20261208-v1/outcome.md). |

### Completed Phase 3A/3B items

| ID | State | Disposition |
| --- | --- | --- |
| AB-W-001 | Resolved | Plan and ownership review completed. |
| AB-W-002 | Resolved | Current J2 tuning accepted; optional experiments deferred to FUTURE-OPTIMIZATIONS. |
| AB-W-003 | Resolved | Accepted input reconciliation completed; host-specific hardware/address values remain explicit. |
| AB-W-004 | Resolved | Native host/dependency inspection completed; later capacity results belong to AB-W-005/013. |
| AB-W-005 | Resolved | Native trial and permanent deployment accepted; reboot persistence passed under AB-W-022. |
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

The [Phase 3 reconciliation](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PHASE3-PREREQUISITE-RECONCILIATION.md),
[observation contract](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/FINAL-OBSERVATION-CONTRACT.md) and acceptance records retain
the detailed scope. RTC battery retention, broader access
coverage and workload-specific capacity remain limited as listed above.

## Historical December 2 acquisition failure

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
card were retained at that closeout. Kuma monitors 14 and 3 were paused then and resumed on December 8. Peer, antenna and network policy were unchanged by this operation.

## Historical handoff notes — superseded

The [December 2 historical snapshot](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/PRODUCTION-READINESS-ARCHIVE-20261202.md)
preserves the previous document, all resolved-row detail and superseded handoffs.
It is not an execution plan. Original consumed artifacts and failures remain
unchanged; dated milestones belong in [HISTORY](../HISTORY.md).

## Document maintenance - Do NOT mark this section as superseded

Maintain this document by **replacing current status**, not appending another
resume block. Keep one next action, concise ledger dispositions, explicit open
obligations and evidence links. Record each result once in its outcome/HISTORY;
a snapshot or local test never grants live authority or establishes native acceptance.

[Architecture plan](ntp-architecture-deployment-plan-v1.0.md) · [Operations](OPERATIONS.md) · [Fleet qualification](FLEET-QUALIFICATION.md)

## Check-in handoff

Review the scheduled run without starting maintenance. Retention expiry is unknown. If missed, inspect retained evidence before relying on recurrence. The [scheduled check-in](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#standing-reminders) prompts Aaron to resume. Confirm delivery at review.

## Portfolio reviews

```json
[
  {
    "task": "OBS-05",
    "due": "2027-01-22",
    "kind": "review",
    "resume": "2027-01-22T13:00-06:00",
    "reminder": "verified",
    "owner": "Aaron",
    "step": "Review the .50 four-week leap receipt and next timer. No console or rerun.",
    "evidence": "Native timer journal and maintenance receipt",
    "deadline": null
  }
]
```
