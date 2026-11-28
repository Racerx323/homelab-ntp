# Separate-host ntpviz pipeline

V4 completed a bounded native J1-SVMF trial and removed its temporary installation.
This does not deploy a permanent dashboard. The [permanent-service proposal](../docs/PHASE3AB-PROPOSAL.md#permanent-dashboard-proposal--november-27)
records approved P1–P6 policies and remaining live acceptance; the two-start
trial helpers must not simply be enabled as a permanent service.
[Phase 3B](../docs/PHASE3AB-PROPOSAL.md) defines acceptance; the
[readiness ledger](../docs/PRODUCTION-READINESS.md#phase-3a3b-work-ledger)
owns remaining deployment work.

`build.py` builds the pinned NTPsec 1.2.5 release with the destination's Python
and compiler. It stages upstream installation privately, then retains only
ntpviz and its matching Python package/native extension. It does not install a
time daemon. Run it unprivileged with explicit `--source` and new `--output`
paths. Source bytes must match its pinned digest. No historical evidence path
is required. Build logs and failed-build markers are retained in the output. The bounded
trial uses `build-launch.py` for one nonblocking systemd submission with
file-backed stdout/stderr and explicit timeout/error status. Successful launch
is not build acceptance: the runbook checks retained native completion and the
release manifest before dependent work. A consumed or uncertain launch is never
reissued.

Debian 12 build prerequisites used in local qualification: netbase,
build-essential, bison, pkg-config, python3-dev and libssl-dev. Plotting requires
gnuplot-nox and fonts-liberation. A minimal image without netbase failed two
upstream service-name lookup tests; adding the database resolved them. Native
package resolution/installation remains part of the future approved operation.
The release is specific to its Python ABI and architecture; never copy the local
qualification binary to J1-SVMF.

`pipeline.py` provides snapshot, spool, receive, render and publication commands:

- `export`: forced-command, bounded dated statistics snapshot; only `stats-v1`
  is allowed through SSH. Active undated aliases are excluded. Appending writers
  are handled by copying the initial complete-line prefix; truncation fails.
- `spool` / `serve`: atomically copy statistics under a confined local job, then
  permit the restricted SSH account to read only the fresh private spool.
- `receive`: validate regular archive members and manifest hashes before
  exposing an immutable private snapshot.
- `render`: serialize real ntpviz generation of 1-, 7- and 30-day reports. Reject
  stale inputs and gnuplot failure reports; include actual coverage timestamps.
- `publish`: atomically replace an owned `current` symlink with a complete
  generation. Return the previous destination; republishing that generation
  restores the previous report. Failed rendering cannot replace it.

Raw snapshots and keys must remain outside the served tree. A dedicated
read-only collector must not join J2's writable `ntp` group. The [bounded trial runbook](DEPLOYMENT.md) owns account/key installation and
cleanup. It changes no source ACLs. The local spool uses root ownership plus the ntp
supplementary group, an empty capability set and a read-only source mount to
read mixed retained ownership; remote collection remains unprivileged. `job.py` consumes at most two attempts and
records partial failure; the native units impose resource/time bounds. The
trial tests one hourly refresh; permanent cadence remains measurement-dependent. Do not run
these helpers against production under a consumed inspection approval.

Apache configuration belongs to
[homelab-monitoring-observability/Apache2](../../../homelab-monitoring-observability/Apache2/README.md),
including its candidate ntpviz vhost. Existing Munin configuration, listeners,
DNS and fleet ingress remain under their current owners. Candidate private ACLs
and certificate paths require admission checks; configuration presence is not
proof of private access.

Local qualification exercised the actual Debian 12/Python 3.11 build and
1/7/30-day rendering with synthetic short-history data. Focused tests cover
snapshot selection, verified active hardlink aliases, pinned-directory reads,
append/rotation/truncation handling, forced-command/path restrictions, archive traversal,
atomic publication/restoration and refusal of foreign publication targets.
These checks do not establish target authentication, capacity, scheduled
refresh, browser access or production recovery.

Native isolated OpenSSH/Apache checks also verify forced-command restrictions,
key expiry/removal, TLS/private ACL behavior and report restoration. Those tests
use synthetic certificate/content and loopback; native target admission remains
required. The execution review binds the runbook and all cross-repository inputs.

The mixed-ownership regression uses `native_ntpviz.py --prepare-spool-access`
in a disposable Podman fixture, then `--spool-access` with its statistics mounted
read-only and spool writable. It reproduces root:root 0640 and ntp:ntp 0640 files
under a 0750 directory, drops capabilities, and checks reader isolation and
last-good preservation. This tests native DAC/mount behavior, not the target's
systemd namespace or capacity. Unit syntax is checked separately; target effective
confinement remains admission work. The original fixture-parent 0700 mismatch is
retained in the qualification record, with its corrected 0755 result.

The combined access fixture now includes all four active aliases alongside mixed
root/ntp ownership. Dated input permits one link or a verified two-link active
pair; extra or mismatched links are rejected. Rotation may detach an alias while
leaving the dated inode readable. Dated-path or source-directory replacement and
truncation fail without replacing the last spool. The collector assumes ordinary
append-only statistics writers; its bounded prefixes are not an atomic multi-file
snapshot and cannot detect every truncate-and-regrow race.

The local `native_ntpviz.py --build-launch` mode uses disposable user-systemd
units to qualify nonblocking submission, retained success, nonzero exit, timeout
journals and cleanup. It substitutes a short test process and duration for the
compiler and 45-minute bound; it does not qualify target capacity or privileged
service isolation. The ordinary pipeline tests exercise real subprocess output
retention on success, failure, timeout and missing-executable errors.

The permanent candidate uses [PERMANENT.md](PERMANENT.md), `recurring.py`,
`spool.py` and `permanent/` units/configuration. It has no expiry/start counter
or historical boot prerequisite. Focused local tests exercise publication,
retention, resource rejection, partial command output and monitoring parsing;
they do not establish deployment, native scheduled operation or capacity beyond V4.
