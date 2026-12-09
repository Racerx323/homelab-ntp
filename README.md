# Homelab NTP

This repository covers the independently operated Raspberry Pi time servers
running NTPsec and GPSD, and the Windows clients that synchronize with them.

## Servers

- Use the [NTPsec deployment guide](ntpsec/README.md) for the server build and
  configuration workflow, or [fleet qualification](ntpsec/docs/FLEET-QUALIFICATION.md)
  to commission a fresh host.
- Follow the [operations guide](ntpsec/docs/OPERATIONS.md) to diagnose, maintain
  or recover an installed service.
- Consult the [architecture plan](ntpsec/docs/ntp-architecture-deployment-plan-v1.0.md)
  for topology, ownership and acceptance criteria.
- Check [production readiness](ntpsec/docs/PRODUCTION-READINESS.md) for current
  fleet status and open actions. The [deployment history](ntpsec/HISTORY.md)
  records accepted milestones and deviations. Each live stage requires approval
  covering that operation.

The [input manifest](ntpsec/configs/installation-assets.json) pins the image,
packages and signed sources used by the [fetch tool](ntpsec/scripts/fetch-installation-assets.py).
Credentials, raw captures, recovery data and execution receipts remain private.

## Windows clients

The [fleet client overview](client/README.md) links the Meinberg NTP configuration
and PowerShell installer. On a client with Meinberg NTP already installed, follow
the [Windows guide](client/configs/windows-meinberg/README.md) to preview the
change, apply it and verify that both fleet servers are reachable and one is
selected for synchronization.
