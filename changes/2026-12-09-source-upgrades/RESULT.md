# Repository qualification

- AC-001. On December 9 the discovery parser returned NTPsec 1.2.6 and GPSD
  3.28 from the publishers. The public main revision resolved and its SHM source
  was readable by commit. Existing checked-in pins are 1.2.5 and 3.27.5.
- AC-002. Offline tests exercised partial discovery, a delivery failure, retry,
  and suppression after successful delivery. The timer and service passed unit
  validation. Downstream delivery and scheduled runs remain open under W-003.
- AC-003. The protected handoff accepted matching bytes and rejected a changed
  payload. Workstation cancellation and stale approval ended before installation.
  The independent recovery path checked predecessor state before returning
  service. First native acceptance and recovery remain open under W-004.

The offline suite completed 907 tests with eight conditional skips. The native
SHM test passed in an isolated IPC namespace on the workstation. ShellCheck,
systemd unit verification, Markdown lint and the checker-directory secret scan
passed. The workspace verification helper ran at the multi-repository parent
and could not identify a Git change set. Native build, guard expiry and
production delivery have no receipt for this change.

## Native checker commissioning on December 9

Both hosts passed the operator-approved checker input verification. The running
GPSD exposed its version via its read-only local protocol greeting. A transient
commissioning timer invoked the installed systemd service on each host at
11:50 CST. Both exited zero and recorded both available updates. Aaron confirmed
receipt of the test and actual update notifications for each host. The persistent
weekly timers remain enabled, and both time services remained active. Native
source-upgrade and recovery qualification are still pending.

## December 9 predecessor and source qualification

All twelve changed cache files matched a byte-for-byte native recompilation
of their pinned Python sources. The peer's installed supervisor matched the
repository at revision 7c840065 and its November accepted observation. Both
updated manifests passed Clockmaker's full installed-file comparison before
and after registration. Each host retains its original manifest beside the
new one. Both time services and checker timers remained active.

NTPsec 1.2.6 and GPSD 3.28 passed detached-signature verification with the
existing pinned signing keys. The source recipe, asset manifest and fleet
recipe reference now bind these versions for the next build. The installed
applications remain at NTPsec 1.2.5 and GPSD 3.27.5.

## December 9 attended upgrade on j2-svntp1

Aaron confirmed the IPv4 redirect on .50. The operator command installed the
159-file candidate, restarted timeservice, observed a GPSD fix and PPS, and
committed after independent IPv4 and IPv6 queries passed for both hosts.
Post-commit inspection verified the full accepted manifest, active service,
new executable versions and withdrawal of the armed recovery timer. The
rollback journal remains on .51 under `/var/lib/ntp-fleet/accepted-1796840933549343630`.

## December 9 attended upgrade on j2-svntp

The .50 native build and guarded cutover passed with the redirect confirmed on
.51. GPSD receiver and PPS acceptance, both independent client families on both
hosts, installed release inspection and guard withdrawal passed. Timeservice
was active with zero automatic restarts. Recovery material is retained on .50
under `/var/lib/ntp-fleet/accepted-1796841714565210723`.

## December 14 release checks

On December 19 both active timers reported last triggers matching
the service journals. The .50 run took place at 09:26:50–09:26:52 CST
and .51 at 09:45:29–09:45:30 CST. Both completed successfully with
NTPsec 1.2.6 and GPSD 3.28 unchanged. The .50 SHM source matched.
The [checker](../../ntpsec/operations/source-upgrade/release_check.py)
reported a legacy layout without an SHM build on .51 and skipped that
comparison. No new notification receipt is inferred.

Private evidence `overdue-20261219.yLvCgh5Y` contains the timer and reporting
checks. NTP retains them through evidence reconciliation.

## W-020 December 24 disposition

The .50 execution and post-commit output and the .51 attended upgrade
and post-commit output remain unavailable. No matching controller receipts
were located at the four links or by mapped-owner filename review of
workspace evidence. Each recorded root-private target recovery directory
still holds operation and state records. Neither contains the controller
outputs. Preserve those records for recovery. No evidence establishes
deletion, an alternate archive, or a byte-equivalent replacement.

Close retrieval with an explicit evidence limitation. The attended summaries
remain the basis of December 9 acceptance. Independent re-verification of
the exact historical output is unavailable. Preserve the original links for
provenance. Reopen on discovery. December 14 recurrence and the separate
December 9 reporting-verifier gap remain independent.

## W-018 offline qualification

December 25. The maintained source sent release bodies over HTTP. The
candidate now uses a fixed HTTPS host and path, system trust, a separate
systemd password per node and a pending marker before POST. No automatic
retry or redirect. Both proposed accounts in the
[registry](../../../homelab-notification/apprise-api/configs/fleet-senders.json)
passed actual Python HTTPS requests to network-disabled Caddy using a
disposable trusted certificate, two loopback source addresses and separate
bcrypt imports. Both rejected absent, incorrect and cross-account credentials,
GET and a query variant. Caddy terminated at a local 200 response.
Existing installed units and the serving edge remain unchanged. No real
credential, upstream delivery, HA acceptance or scanner result is implied.

Follow [fleet onboarding](../../../homelab-notification/apprise-api/docs/FLEET_SENDERS.md#add-a-sender).
Before installation check actual source addresses against both proxies,
pair dedicated imports outside existing globs, test both address families
and obtain scoped approval. Preserve history and return one authorized
receipt and first scheduled outcome per node to W-034. No receiver change.

## W-018 network preflight

December 25. Both trusted host profiles resolved the dual-stack Apprise
VIP. Both checker timers were active. All twelve TLS handshakes
to the two proxies and VIP over IPv4 and IPv6 validated the expected
name and same wildcard. Each client socket selected its registered
source. No POST. Proxy-side identity, actual verifier custody, HA release,
client rollout, receipts and scheduled acceptance remain open.
See the [activation proposal](PLAN.md#w-018-activation-proposal).

## W-018 replacement

December 25. Aaron directed progression. [Caddy W-069](../../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-069-ntp-replacement)
returned isolated sender, matcher and verifier checks. Use primary-first route replacement after confirming exposure controls. Stage two private pairs under the reviewed HA procedure. Keep
installed HTTP callers until dual-stack edge and per-sender delivery pass.
No credential installation or production activation occurred.

## W-018 custody review

Both hosts have active timers, idle checkers, no pending delivery marker
and no sender credential. The preferred route used the expected source
for each. The [pair controller](https://github.com/Racerx323/homelab-notification/blob/main/apprise-api/scripts/pair_sender.py)
now binds host, boot, credential directory and mode to the approved scope.
Local disposable .51 then .50 handoffs passed both verifier checks.
Two live edges had the same release and five existing accounts. Staging
needs independent first issuance and separately bound inactive operations.
No live key creation, route selection, delivery or installation.

## December 25 evening custody

W-018. Ten source-upgrade tests passed. Notification [rechecked paired admission](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#evening-caller-and-handoff-checks)
and registry boundaries, including final password length. Pinned SSH confirmed both expected
hosts, active timers, idle successful services and absent password files.
Keep the installed path during W-008. Do not use a staging operation as
first issuance. Under [sender custody](../../../homelab-notification/apprise-api/docs/FLEET_SENDERS.md#ntp-credential-handoff)
bind independent values to .51 then .50. Verify root-owned 0700 directories
and single-link 0600 files against the protected source on the admitted
boot. Stop on any partial pair. Require [W-069](../../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-069-ntp-replacement)
to recheck the accepted parent after certificate work before exposure.
No credential issuance, staging or timer changes.

## W-018 sender custody

Notification verified both new credentials in the existing protected sender
project. No target file changed. Retain the private fleet-advance-sEIFpdCv
receipt through W-018 and W-069 acceptance. After W-008B recovery, check
host identity, file absence and the matching verifier for each inactive
stage. Stop on partial state. Verify both edges and VIP before cutover.

December 25. [Notification deposit](../../../homelab-notification/apprise-api/docs/FLEET_SENDERS.md#ntp-credential-handoff)
passed separately on both isolated identities. No sender, proxy or timer
changed. Use W-069 to bind the current parent and the two inactive scopes
after the trial and certificate changes.

## W-018 inactive installation

Aaron authorized the host-only deposit during an idle edge window.
Both timers were active and the checkers idle with successful results.
Neither installed checker referenced the credential. Pinned reads
confirmed both private values distinct. The .51 then .50 deposits and
independent comparisons passed on December 25. Root directories are 0700
and each single-link file is 0600. No timer, route or service changed.
Retain fleet-advance-sEIFpdCv hostbindings1, hostready1 and sender-deposit1
under Notification through W-018 acceptance. Do not repeat issuance
or deposit. Recheck both hosts before [proxy pairing](../../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-069-deployment-review).
