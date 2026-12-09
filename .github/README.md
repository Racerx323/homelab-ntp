# Homelab NTP

[![Harness Score](https://raw.githubusercontent.com/Racerx323/homelab-ntp/badges/harness-badge.svg)](https://github.com/Racerx323/homelab-ntp/actions/workflows/harness-score.yml)

The badge shows the last published maturity level. Open the linked workflow for
current run status. The image becomes available after the first successful publication.

This repository covers the Raspberry Pi time servers running NTPsec and GPSD
and the Windows clients that use them. Start with the [project overview](../README.md).

| Task | Guide |
| --- | --- |
| Build a server or commission a fresh host | [Server build](../ntpsec/README.md) and [fleet qualification](../ntpsec/docs/FLEET-QUALIFICATION.md) |
| Diagnose or recover an installed service | [Operations](../ntpsec/docs/OPERATIONS.md) |
| Check which stages the fleet has passed | [Production readiness](../ntpsec/docs/PRODUCTION-READINESS.md) |
| Configure a Windows time client | [Client overview](../client/README.md) and [Meinberg setup](../client/configs/windows-meinberg/README.md) |

## Contribute

[Open an issue](https://github.com/Racerx323/homelab-ntp/issues/new/choose)
for bugs, documentation corrections, feature requests, or questions.
Read the [contributing guide](CONTRIBUTING.md) before submitting a pull request.
See [governance](GOVERNANCE.md) for maintainer responsibilities and the
[code of conduct](CODE_OF_CONDUCT.md) for community expectations.
Report vulnerabilities privately through the [security policy](SECURITY.md).
