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
