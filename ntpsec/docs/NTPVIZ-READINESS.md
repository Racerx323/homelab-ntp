# ntpviz readiness qualification scope

> **Retained record — not a current execution instruction.**
> Historical November 26 inspection scope. The inspection and later permanent
> deployment completed; this document is not an outstanding readiness gate.
> Use [current readiness](PRODUCTION-READINESS.md) for current scope and obligations.

Aaron approved J1-SVMF qualification and ntpviz.local.theama.co on November 26.
The concrete [executable review](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-readiness-20261126-v1/review.md)
binds one read-only capture per host. Preparation does not approve execution
or deployment. PRODUCTION-READINESS AB-W-004 owns status.

## Questions and permitted measurements

| Question | Smallest sufficient measurement | Decision |
| --- | --- | --- |
| Which native dependencies fit? | J1-SVMF host-key/hostname identity, OS/architecture, installed Python and gnuplot package identities and executable paths; no installation or APT refresh | Select matching pinned NTPsec plotting modules and native dependencies |
| Where can plots run safely? | CPU/RAM inventory, current memory availability, relevant service/timer definitions, filesystem mount and free byte/inode metadata; no environment/credential dumps | Choose proposed account/directories and bounded benchmark scope; no capacity acceptance from an idle snapshot |
| How can statistics be copied? | J2 statistics directory/file metadata, owner/mode, rotation configuration and existing scoped SSH access policy; never read private keys or copy raw history | Define least-privilege read paths and retention/active-file handling |
| Does the selected name fit existing ingress? | Owning repository inventory/DNS/Caddy configuration first; only missing scoped live route/listener/public-certificate and DNS-answer checks | Identify collision, backend and TLS requirements without publishing DNS or changing Caddy |
| Can rollback preserve existing workloads? | Read relevant current service/endpoint configuration and ownership metadata | Define only new owned resources and exact restoration inputs |

Reuse accepted OBS-09 identity and storage observations as dated context, not
current admission or a plotting benchmark. Do not reuse its retired credentials
or consumed gateway. Capture the current boot ID at admission for continuity;
an ordinary reboot since OBS-09 is not a wrong-host failure.

## Execution boundary and outputs

Prepare concrete command arguments, path bounds, timeouts, output bounds and
SSH identities from repository-owned implementations and retained inventories.
Qualify command/result handling and retain partial stdout/stderr/status before
assertions. Bind these inputs and targets to a digest manifest for the live
review required by AGENTS.md; the design approval does not approve unspecified
commands. No extra framework or stand-in capacity tests.

No package refresh/install, key publication, raw-history transfer, rendering,
service/timer changes, notification, reboot or NTP configuration change. Unknown
inputs remain findings rather than guessed defaults. Output is a scoped native
readiness assessment and benchmark/deployment inputs. Actual-host rendering and
resource measurement belong in the subsequent explicitly authorized operation.

Both approved captures completed November 26. See the
[assessed outcome](/home/aaron/code/.local-evidence/homelab-ntp/current/ntpviz-readiness-20261126-v1/outcome.md).
The scope below describes the consumed inspection; it does not authorize replay.

## Prepared inspection limits

The frozen command list captures OS/Python/package identities, resource and
filesystem snapshots, service metadata, addresses/listeners, candidate-name NSS
answers and source-specific route lookups. J2 additionally provides bounded
statistics-file metadata, public NTP/supervisor/rotation configuration and
effective SSH policy for the proposed master source. It does not authenticate
from master to node or read raw statistics or private keys. Missing optional
packages and unresolved candidate-name answers are retained findings.

Each role has one exclusive receipt: 15 seconds per command, 180-second remote
collector alarm, 185-second native timeout and 210-second controller bound.
Partial output survives failure; no automatic retry. Metadata alone cannot
accept capacity, transport authorization, HTTPS or publication. Existing DNS
repository records cover Munin/svmf; the selected ntpviz name has no record in
the inspected local-zone configuration. No DNS or Caddy changes were made.
