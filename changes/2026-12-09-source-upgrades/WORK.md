# Source upgrade work

**Next action:** prepare the first host-specific native candidate from the reviewed
checkout. Both predecessor manifests passed full native inspection after the
December 9 reconciliation. NTPsec 1.2.6 and GPSD 3.28 are pinned and signed.

| Item | State | Disposition |
| --- | --- | --- |
| W-001 | Resolved | Discovery read both publisher listings and the commit-specific fleet SHM source. Version parsing, partial results, baseline handling and delivery deduplication have offline coverage. |
| W-002 | Resolved | The workstation command prepares a host-specific native build, verifies the protected handoff, previews the candidate and gates the install on operator approval. Local tests cover cancellation, stale approval and recovery before installation. Clockmaker's existing suite exercises installation and journal rollback. |
| W-003 | Resolved | Both installed services passed a scheduled commissioning run on December 9. Aaron confirmed both test messages and both update alerts. Weekly recurrence begins December 14. |
| W-004 | Open | Publisher pins verified December 9. Qualify the native build, cutover, independent recovery timer and restored or accepted host service in the approved window. |

December 9 admission verified both pinned SSH identities and active time services. Both release inspections found six changed Python cache files. The peer also has a different installed supervisor whose digest appears in its earlier production observation. Preserve the accepted manifests and full upgrade preflight. Aaron approved verifying the application binaries and applicable SHM artifacts for checker onboarding. Full-release reconciliation subsequently passed on both hosts.

December 9 first native preparation on j2-svntp1 reached staging. The login
build environment produced group-writable GPSD outputs. Clockmaker rejected
them during inventory. Set the build subprocess umask to 0022 for fresh and
update builds and keep the inventory mode check. Rebuild from signed inputs.
