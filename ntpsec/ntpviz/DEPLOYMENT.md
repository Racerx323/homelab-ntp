# Bounded J1-SVMF ntpviz trial

This is an operator-executed runbook, not an unattended installer. Execute only
under a review binding this file, its helpers, units and Apache candidate to a
digest. Capture command, start/end time, stdout, stderr and return status from
admission onward. Preserve failures. No consumed operation is reusable.

## Scope and outcome

Targets: `ama@10.1.0.51` (`j2-svntp1`) and `pi@10.1.3.83` (`J1-SVMF`), using
established SSH host keys and existing administration access. The node SSH alias
is `10.1.0.137`; the master alias is `svmf.local.theama.co`. Neither alias grants
permission to substitute another host. Inspect identities before changes and
record current boot IDs for this operation. Recheck them before each phase;
unexpected reboot stops progression. Preparation-time boot IDs are historical.

The trial installs a confined statistics copy job and restricted read account,
builds destination-native plotting tools, runs one benchmark and, conditionally,
one scheduled refresh and private static publication. It demonstrates withdrawal
and last-good restoration, then removes trial credentials, jobs and site. It does
not leave an indefinitely scheduled dashboard. Measurements support the later
permanent cadence decision. This is the smallest bounded deployment/recovery
trial; permanent dashboard acceptance remains open.

Maximum operation: three hours from the recorded admission epoch. The key expires
at that deadline. Root-owned `/etc/ntpviz-trial.json` also enforces it, and
`job.py` consumes at most two starts even when they fail. Each timer has one
relative elapse, no recurrence and no install target. Do not enable timers or
restart a consumed job to obtain a pass. No automatic retry, reboot, notification,
DNS, Caddy, firewall, NTP configuration or existing service restart is included.

## Admission and dependency resolution

1. Verify both hostnames, SSH host keys, current boot IDs, package-manager health,
   expected OS/Python/architecture (master Debian 12/Python 3.11/arm64; node Debian
   13/Python 3.13/arm64), and existing time/monitoring health. Preserve the output
   before checking predicates. Use `systemctl is-active timeservice.service` on
   J2; preserve its config and supervisor hashes. On J1-SVMF record Apache,
   Munin-node and cron state, `apache2ctl -t`, `apache2ctl -S`, active listeners,
   and a trusted dual-stack Munin page/graph check. These same checks recur at
   the benchmark and recovery boundaries. Preserve the admitted enabled/active
   Apprise/Mailrise service owners and existing container health on the shared
   master; no notification test is included. Check root/system.slice memory
   controller availability before installation. The actual build and render
   cgroups must then pass the shared guard before work. Do not substitute
   `ntp.service`.
2. Verify named trial accounts/groups, paths, units, vhost and DNS name do not
   collide with another owner. Accounts `ntpviz-read` on J2 and `ntpviz` on master
   must be absent. All paths in the ownership table must be absent. Abort on
   collision; this trial does not adopt or replace an existing deployment.
3. Require at least 2 GiB available master memory and 12 GiB available filesystem
   space; node must retain its 10 GiB free-space/5% free-inode floors plus 140 MiB
   spool allowance. Reserve 2 GiB for master build/trial data and stop before
   exceeding it. These are protective trial admission bounds, not proven capacity.
4. Validate the existing public certificate chain/SAN for
   `ntpviz.local.theama.co`, SSL module, existing 443 listeners and approved LAN
   access ranges in the Apache candidate. Do not export the private key. Confirm
   the operator workstation fits the candidate ACL. No new listener is permitted.
   Name collision checks are read-only; absent DNS is expected to leave ordinary
   name/browser acceptance open. Use explicit `curl --resolve` for trial HTTPS.
5. Resolve missing master dependencies through native APT using current signed
   metadata and its existing sources/pins. Allowed requested packages: `netbase`,
   `build-essential`, `bison`, `pkg-config`, `python3-dev`, `libssl-dev`,
   `gnuplot-nox`, `fonts-liberation`. Capture `dpkg-query`, `apt-cache policy` and
   `apt-get -s --no-install-recommends install` for only missing packages. Record
   exact candidate versions and the complete dependency closure before installation.
   Permit only new packages needed by these roots: no upgrades, removals, daemon
   replacements, firmware/kernel/initramfs or time-service packages. Stop on any
   such proposal, unsigned source, unrelated package hook or package lock conflict.
   Download the exact closure first and inspect maintainer scripts/triggers for
   service effects. Install only that recorded closure with `--no-remove`,
   `--no-install-recommends`, noninteractive mode and `NEEDRESTART_MODE=l`.
   Do not use `full-upgrade`, autoremove or an unreviewed substitute package.
   Node needs only its already installed Python, OpenSSH and systemd tools.
6. Preserve package logs and installed-version delta. Failure requires state
   inspection (`dpkg --audit`, service health) before any further action. Package
   repair is outside this trial. New compiler/font/library dependencies may remain
   installed after withdrawal; record them explicitly, without speculative removal.

## Owned paths and installation

| Host | New owned objects | Ownership/mode |
| --- | --- | --- |
| J2 | `/usr/local/lib/ntpviz/pipeline.py` | root:root, 0644; parent 0755 |
| J2 | `/var/lib/ntpviz-spool` | root:ntpviz-read, 2750; atomically generated current.tar 0640 |
| J2 | `/var/lib/ntpviz-read/.ssh/authorized_keys` | root:root 0644; home and .ssh root:root 0755 |
| J2 | `ntpviz-spool.service`, `ntpviz-spool.timer` in `/etc/systemd/system` | root:root 0644 |
| Master | `/opt/ntpviz/{pipeline.py,job.py,build.py,build-launch.py,resource_admission.py,release}` | root:root; directories 0755, code/modules 0644 |
| Master | `/var/lib/ntpviz` and `snapshots` | ntpviz:ntpviz 0700; private key 0600 |
| Master | `/var/www/ntpviz` and `releases` | ntpviz:ntpviz 0755; only rendered reports served |
| Master | `/etc/ntpviz-known-hosts`, `/etc/ntpviz-trial.json` | root:root 0644 |
| Master | `ntpviz-render.service`, `ntpviz-render.timer` in `/etc/systemd/system` | root:root 0644 |
| Master | `/etc/apache2/sites-available/002-ntpviz.local.theama.co-ssl.conf` and its enabled symlink | root-owned candidate from Apache2 |

Create system accounts with their matching private groups, password `*`, no sudo
membership, and the listed homes. `ntpviz-read` needs `/bin/sh` for OpenSSH's
forced-command launch; its sole key cannot run a shell. Master `ntpviz` uses
`/usr/sbin/nologin`. Do not join the node account to `ntp` or change source ACLs,
modes, ownership, log rotation or service configuration. The local spool job
runs locally as `root:ntpviz-read` with supplementary `ntp`, no capabilities,
no network and read-only source mounts; only its new spool is persistently writable.
Root ownership is needed for retained root:root 0640 files; the ntp group permits
reading ntp-owned 0640 files and traversing the ntp-owned 0750 source directory.
This is not remote root access: the SSH account remains unprivileged and cannot
read originals or write the spool. UID 0 still has owner access despite the empty
capability set, so the read-only namespace is a required control, not optional.

Before the first spool start, record metadata for the same dated 31-day selection
used by `snapshot`: owner/group/mode, link count and size. Preserve observations
before assertions. Admit readable regular dated files with one link, or two links
only when the same-directory undated stream alias is regular and has the same
device/inode. Record both names/identities for linked candidates. Never export the
undated alias. Reject missing/mismatched/symlink aliases, more than two links and
unexpected source/destination traversal. Do not skip unreadable candidates or
alter their permissions. Snapshot opens relative to a pinned directory descriptor
and validates dated identity before/after reading. An alias may rotate away while
the retained dated inode stays valid; replacement of the dated file or source
directory fails. Copy only the initial complete-line prefix under append;
truncation or observed same-size rewriting fails and preserves the last spool.
This is not a filesystem-wide point-in-time snapshot: append-only writer semantics
remain a prerequisite, and truncate-and-regrow between observations cannot be
excluded by size/mtime alone. Capture effective
unit identity, supplementary groups, capability set and read-only/write paths.
The first bounded spool invocation is native admission of these controls; failure
consumes it and enters cleanup, never a live permission adjustment and retry.

Before installation record the absence checks and a receipt listing every created
account/path, UID/GID, content hash, ownership and mode. Append progress after each
mutation. Root-owned deployment files come only from the checked sealed bundle.
Use native `install -d`, `install -m`, `useradd --system --user-group` and
`systemctl daemon-reload`; no command constructs are accepted from the SSH client.

### Native build launch and completion

Install the sealed `build-launch.py` and `resource_admission.py` alongside
`build.py` and `job.py`; verify all four installed hashes before any start.
The new private
`/opt/ntpviz/build-launch` directory is root-owned 0700, claimed exclusively by
the launcher and exported before cleanup. Admit absence of `ntpviz-build.service`
and `/var/lib/ntpviz/build-release`; an existing launch record or unit requires
reconciliation, not another launch. Run once as root:

```sh
/usr/bin/python3 -I -B /opt/ntpviz/build-launch.py --records /opt/ntpviz/build-launch
```

The helper submits `systemd-run --no-block --remain-after-exit` with
`Type=oneshot`, `User=ntpviz`, `MemoryMax=1G`, `CPUQuota=50%`, `TasksMax=128`,
`TimeoutStartSec=45min`, `TimeoutStopSec=15s` and `KillMode=control-group`.
The build uses the fixed source `/var/lib/ntpviz/source.tar.gz` and new output
`/var/lib/ntpviz/build-release`. Source SHA-256 must be
`6fb191cddaf607e7754b1f6915a1a61dc4018b3e4eef3d2ffacec961c9682949`.
No upstream daemon is installed. Do not substitute blocking systemd-run, `--wait`,
`--collect`, a generic command timeout around the whole build, or another helper.

Launch exit zero proves submission only. The helper's 30-second timeout bounds
manager communication, not compilation. Both streams go directly to exclusive
files before the command starts; terminal status records nonzero exit, timeout
or spawn failure. SSH stdout/stderr must likewise be redirected to private files
from launch, with exit status retained. If submission or transport is uncertain,
read the existing unit and journal; never resubmit. The operation's interruption
rule permits reconciliation, retrieval and cleanup only.

After submission, record current boot ID, unit InvocationID, ExecMainStartTimestampMonotonic
and the launch receipt. Observe the existing unit at bounded checkpoints, using
its 45-minute start deadline (and 15-second stop grace), within the three-hour
operation limit. No later phase starts until completion is accepted:

```sh
systemctl show ntpviz-build.service -p LoadState -p ActiveState -p SubState \
    -p Result -p ExecMainCode -p ExecMainStatus -p InvocationID \
    -p ExecMainStartTimestampMonotonic -p ExecMainExitTimestampMonotonic
journalctl -u ntpviz-build.service --no-pager
```

Preserve observations before assertions. `activating` means pending, not failure
or success. Success requires the admitted boot and recorded InvocationID,
`ActiveState=active`, `SubState=exited`, `Result=success`, `ExecMainCode=1` and
`ExecMainStatus=0`, the successful pre-workload resource-admission journal
record, plus complete upstream configure/build/install logs, version
check and release-manifest verification. Missing/unloaded unit, changed invocation,
failed/timeout result, or absent release evidence cannot pass. RemainAfterExit
retains successful native status until explicit cleanup. Never infer success
from inactive/not-found with default zero fields.

Export the unit properties, journal and launcher/build logs before stopping the
build unit. Only after acceptance copy the verified release to `/opt/ntpviz/release`,
re-own root and remove group/other write bits. Do not copy the workstation's
native extension. Keep node installation and other dependent mutation after this
build acceptance; the controller must not launch them while its build result is
pending or unknown. On interruption/failure, use the covered cleanup below.

Generate a dedicated Ed25519 key as `ntpviz` at `/var/lib/ntpviz/id_ed25519` with
no passphrase. Copy only the already trusted J2 host-key entries under alias
`10.1.0.137` into `/etc/ntpviz-known-hosts`; no trust-on-first-use or keyscan trust.
Install exactly one public-key line on J2, substituting only the generated key
and the UTC three-hour expiry (OpenSSH `YYYYMMDDHHMMSSZ`):

```text
restrict,from="10.1.3.83",expiry-time="EXPIRY",command="/usr/bin/python3 -I -B /usr/local/lib/ntpviz/pipeline.py serve --file /var/lib/ntpviz-spool/current.tar" PUBLIC_KEY
```

The root-owned JSON has `expires_epoch`, `master_boot_id` and `node_boot_id` from
this admission. Start with no attempt directories. Do not reset their counters.
Native unit verification must pass on each target before starting anything.
Confirm SSH public-key authentication and the existing user matching policy via
`sshd -T -C`; no global sshd configuration change or reload is required.

## Benchmark, conditional publication and one scheduled refresh

1. Start `ntpviz-spool.service` once. Verify its native result, final spool mode,
   last-good atomic replacement and unchanged source permissions/configuration.
   Prove `ntpviz-read` cannot read original statistics or write the spool.
   From master, using the exact key/alias/source options in `job.py`, prove a
   forbidden command (`id`) and remote forwarding fail. These are scoped access
   checks, not additional rendering attempts. Successful `stats-v1` transfer is
   performed by the first job below, avoiding redundant full transfers.
2. Start `ntpviz-render.service` once. It captures its claim and logs before SSH,
   binds source to `10.1.3.83`, verifies node boot/hostname and freshness, renders
   real 1/7/30-day reports and records cgroup peak memory, CPU, duration and output
   bytes. Full job caps: 1 GiB, 50% CPU, 64 tasks, 15 minutes, 128 MiB per file.
   A complete report is published only if total duration ≤300 seconds, peak
   memory ≤512 MiB and report size ≤128 MiB. Failure preserves the prior symlink
   and result; no limit increase or retry is authorized. The publication may
   exist on disk but is not web-exposed until Apache acceptance below.
3. Record `systemctl show` result, CPU/memory accounting and the job result before
   service state can be replaced. Verify existing Apache/Munin/time health and
   protected boot/configuration continuity. Compare available memory and existing
   service errors with admission. Any attributable regression stops exposure.
   Short history is labelled; it cannot prove full 30-day capacity. If actual
   input lacks serial/PPS/network streams, report the missing view, not a pass.
4. Only on successful benchmark and unchanged co-resident health, install/enable
   the sealed new Apache site. Preserve a copy/hash of the entire prior enabled
   site list and Munin vhost. Run `apache2ctl -t` and `apache2ctl -S` before
   `systemctl reload apache2`. Parse failure means remove only the new site;
   no reload. Verify trusted TLS, HTML, required PNGs and private access over both
   master IPv4 and ULA using the intended FQDN with explicit address resolution.
   Check raw/key paths are denied or absent. A private ACL fixture is not proof
   of external/controller filtering. Existing Munin HTML/PNG checks must still pass.
5. If successful, start the node single-elapse spool timer, then the master
   single-elapse render timer within 30 seconds. They fire at +59/+60 minutes;
   `AccuracySec=1s` and no recurrence. A delayed/missing spool fails freshness;
   it does not authorize an immediate retry. Neither timer is enabled at boot.
   The second attempt must complete by the three-hour expiry. Retain its result,
   resource metrics and timer journal. This demonstrates one scheduled refresh,
   not indefinite service reliability or a permanent refresh interval.
6. Save the second publication target, republish the first successful generation
   using `pipeline.py publish`, and confirm its page over HTTPS; republish the
   second and verify it again. Do not delete either generation before export.
   This explicitly exercises last-good restoration with actual generated content.

A provisional hourly cadence is supportable only if both measured runs satisfy
the publication gates and existing workloads remain healthy. Recommend final
bounds/cadence from measured results; do not silently enable a recurring timer.
Storage sizing must include 31 days of copied history, event-burst uncertainty,
temporary reports and an explicit bounded retention policy. OBS-02/D1–D5 remain
unchanged. No continuous-retention or staleness-monitor acceptance is implied by
two finite snapshots.

## Recovery, interruption and terminal cleanup

On failure, do not retry a consumed start. Retain build properties/journal, then
stop `ntpviz-build.service`, the two new timers and new jobs. `TimeoutStartSec`/`KillMode=control-group` bound child work on controller loss;
the single-elapse timers cannot recur, job starts are capped at two, and the key
expires. Reconnect within the same operation only to inspect state, retrieve
results and clean up. A different boot or ownership/content drift prevents
blind restoration and requires operator disposition. No reboot or fallback-card
operation is included.

Before deleting anything, export command logs, both claims/results, input and
report manifests, package delta, native resource results, site/unit receipts and
recovery checks. Verify local exported hashes against the target. Do not export
the private key. Cleanup is mandatory even after a successful trial:

1. Stop the new timers and services. Disable only the new Apache site, verify
   native syntax and reload Apache gracefully. Verify original enabled-site list,
   listeners and Munin access. If reload fails, retain diagnostics and the original
   known configuration; no restart or unrelated service correction is authorized.
2. Remove the owned public key and prove the dedicated credential can no longer
   authenticate. Remove its private key from master after the denial check.
3. Remove only receipt-matching files/links and trial accounts/groups. Validate
   names, UID/GID and path ownership against the receipt before deletion. Export
   required results first. Do not `userdel -r`, follow links, remove unexpected
   files, recursively delete an unverified path or remove package dependencies.
   Generated state is removable only below the recorded fresh trial roots after
   its manifest/export verification; reject unexpected links or mount points.
4. After recording its terminal result, stop/reset only the owned transient
   `ntpviz-build.service` and verify it is unloaded. Remove the four owned unit
   files, reload systemd and confirm no trial jobs,
   timers, credentials or site remain. Verify J2 time/configuration/source
   permissions and master Apache/Munin health match the admission contract.
   Record dependency packages retained, evidence location and any cleanup failure.

The final result distinguishes dependency/build success, actual host measurement,
collection restrictions, scheduled refresh, HTTPS/graph acceptance, restoration
and cleanup. DNS, permanent scheduling/retention, monitoring integration and
ordinary-name browser acceptance remain Phase 3B work, never inferred from this
bounded trial. Existing J2 Phase 3 acceptance and all exceptions remain intact.

### Effective resource admission

Deploy `resource_admission.py` beside both build.py and job.py. Both entrypoints
invoke it before source extraction, compilation, collection or rendering. It
checks their own cgroup, not configured systemd properties: the 1 GiB memory cap,
50% CPU quota, 128 build/64 render task cap, memory current/peak/events and CPU
accounting, with ancestor delegation and limits. Observations and expected values
are emitted before rejection; render also retains them in its attempt result.
Build admission failures are retained in the native unit journal. Export that
journal even when no build output directory exists. Missing controls reject the
workload; do not substitute a configured MemoryMax or process-only measurement.

Local contract tests reproduce the inspected master's missing-controller value
and prove that both entrypoints stop before work. They do not establish host
readiness or capacity. A future approved boot correction must verify the native
controller and interfaces; the subsequent authorized trial must pass admission
inside each actual workload unit. Ancestor checks cannot reserve shared capacity
against concurrent services. Preserve the existing workload and publication caps.
