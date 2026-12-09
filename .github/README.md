# Homelab NTP

![License](https://badgen.net/github/license/Racerx323/homelab-ntp)
![last commit](https://badgen.net/github/last-commit/Racerx323/homelab-ntp)
[![Open Issues](https://badgen.net/github/open-issues/Racerx323/homelab-ntp)](https://github.com/Racerx323/homelab-ntp/issues?q=is%3Aissue%20state%3Aopen)
<!-- markdownlint-disable-next-line MD033 -->
<a href="https://app.thecoderegistry.com/verify/vault/a2422c02-57c4-4e39-a3bc-95d38e943811" target="_blank" rel="noopener noreferrer"><img src="https://thecoderegistryprod.blob.core.windows.net/public-web/verification-badges/level-1/vault/a2422c02-57c4-4e39-a3bc-95d38e943811/default-style_1-2ff3a6964bbc.png?v=1796851664" alt="The Code Registry Verification Badge" width="100" /></a>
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
