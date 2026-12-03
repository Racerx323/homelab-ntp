# Fleet input reconciliation

> **Retained record — not a current execution instruction.**
> Dated November 26 input comparison, retained for provenance. Exact-match
> statements below apply to that comparison, not subsequent repository edits.
> The fleet procedure owns current reusable input rules.
> Use [current readiness](PRODUCTION-READINESS.md) for current scope and obligations.

Repository review, November 26, 2026. No live reads or runtime edits. Comparison
uses the accepted OBS-09 entry hashes, whose continuity passed the full window,
and current repository files. Evidence informs this review; fresh installation
must never read that private capture or require its boot ID.

| Accepted target input | Repository input | Result |
| --- | --- | --- |
| `/etc/ntp.conf` | `configs/j2-svntp1-ntp.conf` | Exact match |
| `/etc/systemd/system/timeservice.service` | `templates/timeservice.service` | Exact match |
| `/usr/local/libexec/timeservice.py` | `scripts/timeservice.py` | Different bytes; validator extraction only, AST equivalence verified |
| `/usr/local/sbin/ntpd` | `configs/accepted-source-release.json` | Accepted manifest digest matches |
| `/usr/local/sbin/gpsd` | `configs/accepted-source-release.json` | Accepted manifest digest matches |
| `/usr/local/bin/ntpq` | `configs/accepted-source-release.json` | Accepted manifest digest matches |

## Reusable and host-specific inputs

- Retain `timeservice.service`, source-built daemon paths, non-root NTP execution,
  explicit foreground arguments, canonical drift/leap/statistics locations and
  hash-bound configuration/release manifests. Generate fresh release manifests
  from declared artifacts; do not install the historical J2 build manifest.
- J2's `eth0`, LAN ACLs, NTS upstream selection, UART/PPS devices, serial rate,
  SHM 0/2 mapping and numeric daemon IDs are host inputs, not fleet defaults.
  Validate intended mappings and installed credentials on each target.
- `production-startup-gate.json` includes `acquisition_policy: wait`; the older
  `service-cutover-recipe.json` lacks that field. Use explicit acquisition policy
  in new configuration profiles; do not copy the historical cutover recipe as
  an accepted current supervisor profile. The exact accepted JSON was recovered
  from the October 26 maintenance snapshot; its SHA-256 matches the November 24
  OBS-09 protected hash. The explicit [J2 mirror](../configs/j2-svntp1-timeservice.json)
  retains those bytes and is a host input, not a generic default.
- The fresh service validator allows 90–1200 seconds for activation. The accepted
  watchdog recovery contract allows up to 1800 seconds for convergence and then
  1800 seconds stability. These are separate contracts, not interchangeable
  evidence. Decide the fresh-host acquisition/recovery budget before its trial;
  do not silently increase timeouts or claim watchdog acceptance proves it.
- The leapfile is mutable maintenance data. Supply a current validated leapfile
  and provenance; do not pin a future build to the old cutover recipe's digest.
- Fleet OS, Webmin, watchdog, needrestart and Munin remain in their owning repos.

## Disposition

Comparison completed. The accepted supervisor bytes match Git revision
`7c8400652de7418dfe91a9af3f56ec7e4c47ef8f`. The current script extracts the
startup-gate assignment and guard into `validate_startup_gate()`, returning the
same gate. Inlining that helper makes the entire module AST identical to the
accepted version. This explains the hash difference without claiming the newer
bytes were deployed. Existing startup/supervisor tests provide local regression
qualification; no deployment is needed to reconcile this difference.

The recovered JSON has SHA-256
`cf1787ce8766cac4a0e070080fa94244024ba8be2dedf94833154eb5014d9125`.
Its gate exactly matches `production-startup-gate.json`; its daemon arrays and
UART match the older cutover recipe. The only gate addition is explicit
`acquisition_policy: wait`. Fresh profiles can bind the maintained supervisor
and explicit host configuration without reading the snapshot or a pilot receipt.

AB-W-003 is resolved as an input reconciliation, not second-host acceptance.
AB-W-006 retains the separate fresh-host timing decision. No runtime input was
changed. Preserve the byte-identical NTP mirror's historical candidate comment
until a deliberate configuration publication; the comment does not revoke J2
acceptance. Current leapfile validation remains an installation-time requirement.
