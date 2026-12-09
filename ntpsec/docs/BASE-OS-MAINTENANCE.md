# Base OS maintenance procedure

The [governing update gate](ntp-architecture-deployment-plan-v1.0.md#base-os-update-completion-gate)
defines acceptance. This procedure separates preparation from live changes.
[Readiness](PRODUCTION-READINESS.md) identifies the current checkpoint and
[HISTORY](../HISTORY.md) records outcomes. A review-only archive is not executable.

## Current maintenance approach

Use the fleet owner's [base OS maintenance and retained-control boundary](../../../homelab-server-configs/foundation/README.md#base-os-maintenance-and-retained-controls)
for reusable package preparation, execution, containment and recovery. NTP adds:

- Preserve a serving peer and verify the actual shared-antenna power source.
- Admit the declared combined timeservice lifecycle; a missing standalone
  gpsd.service is not by itself a failure.
- Preserve drift, leapfile, receiver/source configuration and statistics.
- Verify independent dual-stack service and ordinary precision/health after the
  approved update/reboot, without inventing a new startup policy.
- Allow the vendor EEPROM updater on both production Pis. Prepare recovery inputs for the current change. See [operations](OPERATIONS.md#after-maintenance).
