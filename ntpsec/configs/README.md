# Production configuration by host

Use the named mirrors to compare a running node with its accepted configuration.
For a fresh installation, generate configuration from the new host’s own inputs
and measured receiver pairing. [Fleet qualification](../docs/FLEET-QUALIFICATION.md)

## Fresh installation

Start with [Fleet Qualification](../docs/FLEET-QUALIFICATION.md). The additional
host supplies its identity, addresses, account IDs and observed receiver mapping.
Use [the .50 policy](j2-svntp-fleet-policy.json) as an example. It pins
[source-build-recipe.json](source-build-recipe.json), the fleet NTP template and
the systemd unit. Foundation, Webmin and scheduled needrestart setup belong to
the [foundation owner](../../../homelab-server-configs/foundation/docs/NTP-COMMISSIONING.md).

## Production mirrors

| Configuration | j2-svntp (.50) | j2-svntp1 (.51) |
| --- | --- | --- |
| `/etc/ntp.conf` | [NTPsec mirror](j2-svntp-ntp.conf) | [NTPsec mirror](j2-svntp1-ntp.conf) |
| `/etc/ntpsec-timeservice.json` | [Supervisor mirror](j2-svntp-timeservice.json) | [Supervisor mirror](j2-svntp1-timeservice.json) |
| `timeservice.service` | [Shared unit](../templates/timeservice.service) | Same unit |
| Build, hardware, network and runtime inputs | [Fleet policy](j2-svntp-fleet-policy.json) and [host inventory](../../../homelab-server-configs/inventory/prod/hosts/j2-svntp.yaml) | [Host inventory](../../../homelab-server-configs/inventory/prod/hosts/j2-svntp1.yaml). The original deployment used the [hardware](host-hardware-recipe.json), [network](host-network-recipe.json), [runtime](host-runtime-recipe.json) and [cutover](service-cutover-recipe.json) recipes. Its [release manifest](accepted-source-release.json) and [startup gate](production-startup-gate.json) belong to that deployment. |
| Webmin and mail | [Webmin LAN profile](../../../homelab-server-configs/Webmin/configs/profiles/j2-svntp-lan-http.json). [Foundation configuration](../../../homelab-server-configs/foundation/ansible/configure.yaml) selects the shared [msmtp account](../../../homelab-server-configs/msmtp/configs/msmtprc) and [aliases](../../../homelab-server-configs/msmtp/configs/msmtp_aliases). | [Webmin policy](webmin-http-policy.json). Use the [fleet mail deployment instructions](../../../homelab-server-configs/msmtp/docs/msmtp-secrets-configuration.md#fleet-default-route) on both hosts. |
| ntpviz on the master | [Named instance profile and unit overrides](../ntpviz/permanent/j2-svntp/) | [Root dashboard profile](../ntpviz/permanent/svmf.json) and [default units](../ntpviz/permanent/). Both instances use the [permanent runbook](../ntpviz/PERMANENT.md). |
| Munin master registration | [Replacement stanza](../../../homelab-monitoring-observability/Munin/master/configs/j2-svntp.conf.example) | [Peer stanza](../../../homelab-monitoring-observability/Munin/master/configs/j2-svntp1.conf.example). The monitoring repository owns both. |

## Package and artifact verification

[installation-assets.json](installation-assets.json) records the artifacts and
digests. The verifier uses the [GPSD](public-keys/gpsd.gpg) and [NTPsec](public-keys/ntpsec.gpg)
public keys named by the manifest. Verify [leap-seconds.list](leap-seconds.list)
against the approved source and check its expiry at use. The [RTC manifest](rtc-installation-assets.json)
pins the reviewed hwclock package for RTC commissioning.

To reproduce the pinned foundation cache, run these commands from the
repository root. Set `CACHE` to a new private directory path outside Git.
The fetcher creates it and refuses to merge an earlier attempt.

```bash
/usr/bin/python3 -I -B ntpsec/scripts/fetch-installation-assets.py --group foundation --cache "$CACHE"
/usr/bin/python3 -I -B ntpsec/scripts/fetch-installation-assets.py --group foundation --cache "$CACHE" --verify-only
```

The October 15, 2026 Debian snapshot supplies the exact ARM64
`libexpat1-dev` and `zlib1g-dev` archives removed from the rolling mirror.
Keep the pinned sizes and digests. For a new installation, repeat
[foundation preflight](../scripts/run-foundation-preflight.py) against the
current manifest and fresh signed package metadata. If the dependency plan,
runtime versions or archive hashes disagree, stop and review the pins
together. Do not add the snapshot to host APT sources, force a downgrade
or reuse a resolution bound to an older manifest.

For the reviewed mail or Munin cache, run [the asset fetcher](../scripts/fetch-installation-assets.py)
with `--selection mail` or `--selection munin` and an explicit `--cache` path.
Use `--verify-only` to check an existing cache. These selections fix the order
and scope to eight and fifteen packages respectively. Download groups under
`--group` have broader membership.

## Earlier .51 commissioning and diagnostic inputs

| Operator task | Inputs and consumer |
| --- | --- |
| Compare the original build | `accepted-packages.tsv` and `accepted-source-release.json` describe .51. The [host configuration runner](../scripts/run-host-configuration.py) checks them against its admitted release. |
| Inspect foundation inputs | `foundation-recipe.json` and `foundation-resolution-policy.json` feed foundation preflight. |
| Inspect host hardware, network and runtime | The host configuration runner selects `host-hardware-recipe.json` or `host-runtime-recipe.json` by operation. The [network runner](../scripts/run-host-network.py) takes `host-network-recipe.json`. |
| Inspect receiver acquisition or discovery | The [GPSD acquisition runner](../scripts/run-gpsd-acquisition.py) uses `gpsd-acquisition-recipe.json` and `receiver-runtime-inputs.json`. The [runtime discovery runner](../scripts/run-runtime-discovery.py) uses `runtime-discovery-recipe.json`. |
| Diagnose cutover, boot or PPS behavior | `service-cutover-recipe.json` and `runtime-diagnostic-recipe.json` feed [cutover](../scripts/run-service-cutover.py). `production-startup-gate.json` records the peer’s startup baseline. `pps-monitor-policy.json` records the original monitoring policy. |
| Inspect NTS transport | `nts-transport-inspection.json` also feeds the [network owner's preparation tool](../../../homelab-network/Ubiquiti/ntp-ipv6/prepare.py). |

The former NTP reporter copy matched the fleet source at
[`30f6ff4`](https://github.com/Racerx323/homelab-server-configs/blob/30f6ff4c6cfe8223a487d8372f069624e59e5867/Needrestart/scripts/needrestart.sh).
The [fleet reporting procedure](../../../homelab-server-configs/Needrestart/README.md)
owns the reporter, guarded schedule and recipient configuration for both hosts.

## Maintenance

Both nodes use the [leap service](../templates/ntpleapfetch-j2.service) and
[timer](../templates/ntpleapfetch.timer). The replacement publication payloads
match both files byte-for-byte. The deployed statistics rule invokes the
retention success reporter. Follow the [fresh-host maintenance procedure](../docs/OPERATIONS.md#install-scheduled-maintenance-on-a-fresh-host) to install the [receipt-writing logrotate rule](../templates/ntpstats-retention-with-receipt.logrotate).
Use the [operations runbook](../docs/OPERATIONS.md#statistics-monitoring-and-dashboard)
for scheduled result checks.

## Mirror provenance

The replacement mirrors were recovered from the installed-file backups in the
verified V7 activation export. Their hashes and the shared unit hash match
both the stability boundary and the attended post-reboot readback. The
candidate comment in the replacement NTP file is part of the recorded bytes.
Both hosts are in production. [V7 export verification](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-window2-continuation-20261202-v7/run/stability-closeout-export-verification.json) · [Post-reboot readback](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-reboot-persistence-20261203-v1/run/sample-041.stdout)

The peer supervisor mirror preserves the accepted bytes. Its NTP mirror has a
later comment correction with the accepted directives preserved.
[Peer input reconciliation](https://github.com/Racerx323/homelab-ntp/blob/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs/FLEET-INPUT-RECONCILIATION.md)
