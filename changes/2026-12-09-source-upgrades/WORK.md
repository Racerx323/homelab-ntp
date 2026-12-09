# Source upgrade work

**Both source upgrades passed December 9.** Aaron confirmed the IPv4 redirect
on .51 for the .50 window. The latest dual-stack client checks passed for both
hosts. The next ordinary weekly release checks are due December 14.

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
