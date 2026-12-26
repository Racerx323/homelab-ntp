# Source upgrade work

## Current position

December 25 evening. W-018 [both host files matched](RESULT.md#w-018-inactive-installation). Proxy staging and cutover remain open.

December 25 evening. W-018 [protected issuance passed](RESULT.md#w-018-sender-custody). Host installation subsequently passed.

December 25. [W-018 local sender and verifier checks passed](RESULT.md#w-018-offline-qualification). The [credential check](RESULT.md#december-25-evening-custody) found neither password installed.

December 19. W-019 resolved for both timers. The .51 checker reported a legacy layout without an SHM build. December 9 upgrade acceptance stands. W-020 closed December 24 with a documented retention gap.

## Next action

W-018. [Offline edge passed](RESULT.md#w-018-replacement). [Client TLS passed](RESULT.md#w-018-network-preflight). Use the [current baseline](RESULT.md#december-25-evening-custody) to bind the two inactive operations following [custody qualification](RESULT.md#w-018-custody-review) after [isolated staging](../../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-069-ntp-replacement). Complete HA candidate review under the [activation proposal](PLAN.md#w-018-activation-proposal). Both inactive host files now verified.

## W-019 scheduled checks

Resolved for recurrence. [Both runs completed](RESULT.md#december-14-release-checks).
[W-025](../2026-12-13-serial-shm-trial/WORK.md#w-025-production-parity) supersedes the legacy .51 inventory. Use the current accepted manifest for the next comparison. Keep the December 9 manifest as historical evidence.

## W-020 receipt retrieval

Resolved December 24 by [retention disposition](RESULT.md#w-020-december-24-disposition).
The four historical links below are unavailable. Preserve the attended results
and both target recovery journals. Reopen if an original or a verifiable
archive appears. Returned to [portfolio W-017](../../../homelab-docs/changes/2026-12-19-engineering-portfolio/RESULT.md#december-24-receipt-disposition).

## Prior record

**Both source upgrades passed December 9.** Aaron confirmed the IPv4 redirect
on .51 for the .50 window. The latest dual-stack client checks passed for both
hosts. W-019 confirmed December 14 recurrence on both hosts.

**Accepted on .50:** NTPsec 1.2.6 and GPSD 3.28, manifest
`41aaea371cda58daacd808c0d05555fe94270b095a41d2f323097593ab7d8bf2`.
[Execution](../../../.local-evidence/homelab-ntp/current/source-upgrade-50-20261209/execution.out)
· [Post-commit verification](../../../.local-evidence/homelab-ntp/current/source-upgrade-50-20261209/post-commit.out)

**Accepted on .51:** NTPsec 1.2.6 and GPSD 3.28, manifest
`665e705c08b9b7bf28b99a6cbd7ed786a227d2149717004241f674094624cabe`.
[Execution](../../../.local-evidence/homelab-ntp/current/source-upgrade-first-native-20261209/attended-upgrade.out)
· [Post-commit verification](../../../.local-evidence/homelab-ntp/current/source-upgrade-first-native-20261209/post-commit.out)

| Item | State | Disposition |
| --- | --- | --- |
| W-001 | Resolved | Discovery read both publisher listings and the commit-specific fleet SHM source. Version parsing, partial results, baseline handling and delivery deduplication have offline coverage. |
| W-002 | Resolved | The workstation command prepares a host-specific native build, verifies the protected handoff, previews the candidate and gates the install on operator approval. Local tests cover cancellation, stale approval and recovery before installation. Clockmaker's existing suite exercises installation and journal rollback. |
| W-003 | Resolved | Both installed services passed a scheduled commissioning run on December 9. Aaron confirmed both test messages and both update alerts. Weekly recurrence begins December 14. |
| W-004 | Resolved | Publisher pins verified December 9. Native build, cutover, guard arming and withdrawal, and independent client acceptance passed on .51. Guard expiry and rollback were not exercised by this successful upgrade. |

December 9 admission verified both pinned SSH identities and active time services. Both release inspections found six changed Python cache files. The peer also has a different installed supervisor whose digest appears in its earlier production observation. Preserve the accepted manifests and full upgrade preflight. Aaron approved verifying the application binaries and applicable SHM artifacts for checker onboarding. Full-release reconciliation subsequently passed on both hosts.

December 9 first native preparation on j2-svntp1 reached staging. The login
build environment produced group-writable GPSD outputs. Clockmaker rejected
them during inventory. Set the build subprocess umask to 0022 for fresh and
update builds and keep the inventory mode check. Rebuild from signed inputs.

Fresh-host follow-up: the NTP foundation package selection now includes Git.
Foundation acceptance records its version; both production hosts received Git
during their attended upgrade preparation. The source compiler inputs remain
owned by the application build recipe.

## W-018 secure release notifications

Open under AC-002. [Origin](../../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md#service-handoffs).
The shared edge is accepted. [W-018](RESULT.md#w-018-offline-qualification)
still needs genuine source and verifier pairing, attended delivery, timer
evidence and rescan. Return results to AC-013 and Notification W-034.

### December 25 test scope

The existing state test mocks send. Exercise the fixed HTTPS request and
credential checks, then use disposable Caddy accounts on loopback to check
source separation and rejection without contacting a delivery service.
Stop at local proof. Live staging and routing require separate authority.

## Standing limits

Preserve the plan’s acceptance and recovery requirements. No operational
authority carries forward from a dated record.

## Portfolio

```json
{
  "schema": 1,
  "project": "source-upgrades",
  "owner": "homelab-ntp",
  "status": "in-progress",
  "last_reconciled": "2026-12-25",
  "next_action": "W-018",
  "blocked_by": [
    "W-018 migration requires separate NTP verifier and delivery qualification"
  ],
  "decisions": [],
  "reviews": []
}
```
