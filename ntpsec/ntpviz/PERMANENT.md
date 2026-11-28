# Permanent ntpviz lifecycle

P1–P6 are approved for repository implementation and local qualification.
The [coordinated command runbook](permanent/EXECUTION.md) binds commissioning,
first-send ordering, acceptance and restoration. This procedure is not live authority. The trial runbook and its consumed receipts
remain historical; use current repository inputs and a current-operation backup.
No pilot receipt or private evidence directory is required at runtime.

## Inputs and ownership

Use `permanent/svmf.json`, `pipeline.py`, `recurring.py`, `spool.py`,
`resource_admission.py`, `job.py` (resource reader only), `build.py` and
`build-launch.py`. Build the declared NTPsec release on master; use its verified
manifest and native ABI, not a workstation binary. The permanent units live under
`permanent/`; the older `units/` directory is trial-only.

The [approved policies](../docs/PHASE3AB-PROPOSAL.md#permanent-dashboard-proposal--november-27)
own limits and acceptance. Apache's candidate, Munin's ntpviz profile, DNS's
[record delta/procedure](../../../homelab-dns/Unbound/docs/ntpviz-records.md) and
network IPAM remain in their owning repositories. Preserve accepted J2 sources,
permissions, services, existing master applications and the separate memory-boot
backup. Nothing here changes listeners, fleet ingress, Caddy or source retention.

## Installation and admission

The execution review must bind exact files, hosts, permitted native commands and
recovery. Reuse the bounded trial's proven native account/build/key/site commands,
with these permanent inputs; never execute its expired configuration or two-start
controller. Before mutation record current host identity/boot, service health,
protected hashes, listeners, certificate/SAN/ACL and current owned-path inventory.
Stop on foreign objects. A routine reboot before admission is allowed; an
unexpected reboot during deployment requires reconciliation.

Create `ntpviz-read` on J2 (fixed-command SSH shell, locked password, no ntp/sudo
membership) and `ntpviz` on master (nologin, private group), only if absent or
explicitly adopted in the review. Install source/root configuration 0644 under
root-owned 0755 parents. Do not install files from a consumed archive.

| Host | Path | Owner and mode |
| --- | --- | --- |
| J2 | `/usr/local/lib/ntpviz/{pipeline,spool}.py` | root:root 0644 |
| J2 | `/var/lib/ntpviz-spool` | root:ntpviz-read 2750 |
| J2 | `/var/lib/ntpviz-read/.ssh/authorized_keys` | root:root 0644; parents root:root 0755 |
| Master | `/opt/ntpviz` implementation/native release | root:root; dirs 0755, source 0644 |
| Master | `/etc/ntpviz.json`, `/etc/ntpviz-known-hosts` | root:root 0644 |
| Master | `/var/lib/ntpviz/{snapshots,summaries}` | ntpviz:ntpviz 0700 |
| Master | `/var/lib/ntpviz-status` | ntpviz:ntpviz 0755; status files 0644 |
| Master | `/var/www/ntpviz` and `releases` | ntpviz:ntpviz 0755; generated pages 0644 |
| Both | exact applicable permanent service/timer | root:root 0644 |

Use native `install -d`, `install -o ... -g ... -m ...`, then read back hashes,
ownership and modes. For updates, stage sibling files on the destination
filesystem, validate, fsync and atomically rename; retain the exact current
operation backup before replacement. Record enabled/active state before changes.
Root-owned implementation and config cannot be changed by the job. The status
reader gets no raw-data/key permissions. Run `systemd-analyze verify` on the
actual installed units before `daemon-reload`; do not enable timers yet.

Generate a new Ed25519 key on master as `ntpviz`, private 0600. Never export it.
Install only its public half on J2 in the dedicated root-owned authorized file:
`restrict,from="10.1.3.83",command="/usr/bin/python3 -I -B /usr/local/lib/ntpviz/pipeline.py serve --file /var/lib/ntpviz-spool/current.tar"`.
There is no `expiry-time`, periodic rotation, renewal job or credential-age alert.
Use established pinned host keys (including hashed entries), the configured alias,
strict checking and explicit source binding. Prove authorized read, denial of an
unapproved command and forwarding, and remote-reader exclusion from raw stats.

Run one explicit confined spool and render. Both the build and render must pass
the shared effective resource guard before work. A configured MemoryMax alone
is not admission. Preserve command streams, native results and cgroup evidence.
Require host reserve floors, native command success, complete/fresh input,
publication in 300 seconds, peak at most 512 MiB and output at most 128 MiB.
No replay or hidden immediate retry follows failure.

## Recurrence, records and retention

Enable node spool minute 00 UTC and master render minute 03 UTC only after the
explicit first run, private site and monitoring checks pass. Timers have no
persistent catch-up. `recurring.py` serializes work, records overlap and captures
a fresh boot ID per invocation; it rejects boot changes within that invocation.
A node boot ID is recorded from each fresh immutable capture, not pinned forever.

The current page is the commit point. Each page names its preceding generation
and input digest, so interruption after publication can reconcile retention
without relying on a later status write. Keep current/previous snapshots and
reports, with one working generation. Unknown paths, foreign ownership, extra
links and unsafe traversal fail pruning. An interrupted temporary copy/render is
removed under the next invocation's lock; the last-good page is never evicted to
obtain space. Failed collection/render retains bounded stderr and command status in private
0600 summaries. The public monitoring record contains only selected scalar
status fields; renderer output and commands are never published there.

Runtime data has a 1 GiB allowance; native build/release storage is separately
limited to 1 GiB at admission/cleanup. Check logical and allocated sizes. The
supervisor polls aggregate runtime/report/log budgets while commands run and
kills the child process group on exhaustion. This is **bounded abort monitoring,
not a hard aggregate disk quota**; polling can overshoot temporarily. Native
per-file limits and free-space reserves remain required. Before deployment,
qualify this behavior on the intended filesystem and reject unexplained excess.
Do not claim `LimitFSIZE` is an aggregate cap.

Summaries retain 30 days within 32 MiB, prioritizing the latest failure. No global
journal, source statistics or private evidence pruning occurs. Source files are
bounded complete-line prefixes, not an atomic multi-file snapshot; append-only
writer behavior remains an assumption. No gap-free 31-day history is claimed.

The independent Munin plugin reads status and native service/timer properties.
A normal in-flight render keeps prior health for at most 300 seconds. Missing or
malformed status, failure, timeout, cleanup failure, overlap or disabled master
scheduler is not OK. Publication/input ages warn above 90 minutes and are critical
above 120 minutes. Node spool failure is exposed through failed/stale collection;
this does not independently prove the node timer's enabled state between copies.

## Owner integrations and acceptance

Install the owning Munin profile as an addition to J1-SVMF, preserving its existing
plugin/contact selection. Verify actual config/fetch, scheduled polling, native
limits and existing deduplication. No synthetic notification is authorized here.
Configure/validate Apache through its owner and perform a graceful reload;
accept private dual-stack HTML/PNG and raw/key denial before publishing DNS.
Use the DNS owner's existing paired transaction, including both full restarts
per node and linked DNS/Proxy VIP continuity; there is no application DNS installer.

After initial acceptance, observe 24 ordinary scheduled cycles over 24 hours.
Retain native success, source/publication timestamps, resources, pruning bounds,
monitoring limits and co-resident health. Require normal resolver answers and
trusted ordinary-name IPv4/IPv6 browser access; address overrides are trial
checks only. Failed cycles remain failures, not substituted manual runs.
Actual reboot persistence needs a separately approved master maintenance or
explicit bounded deferral; enabling a timer does not establish it.

## Recovery, interruption and key retirement

Stop and disable owned timers before restoration; stop owned jobs and confirm
terminal state before touching their files. Never stop unrelated NTP, Munin,
notification or proxy services. Preserve current results and exact state first.
Restore the retained previous page using `recurring.py --config /etc/ntpviz.json
--restore-generation GENERATION`, verify its exact
HTML/PNG hashes and both-family access, then restore the recorded implementation/config
and native enabled/active state. Do not silently repoint a page outside owned
numeric releases. The last-good report remains available during job failures. Restoration updates only
its retention-link metadata and leaves monitoring failed until a fresh scheduled
success; it does not claim a new successful render.

For retirement or suspected compromise, withdraw the exact dedicated authorized
key first, prove authentication denial, then remove its master private key after
owned jobs are terminal. Do not restore a suspect key. Planned replacement uses
two equally restricted keys for at most 30 minutes, proves the new path, switches
master, withdraws the old key and proves denial; no scheduled replacement exists.

If deployment fails, remove only verified newly owned files/accounts/units, or
restore exact current-operation backups. Restore Apache's original enabled state,
validate and gracefully reload; restore DNS through its owner with both full
restarts and paired checks. Withdraw only the added Munin selection. Check existing
service health and dual-stack Munin pages/graphs afterward. Packages and unrelated
backups remain unless the approved review explicitly covers them.

Controller loss does not authorize a replay: inspect current job/timer state and
records, then resume only declared recovery. Jobs have native time/resource bounds;
failed work cannot publish. Record cleanup failure distinctly and leave monitoring
critical until it is actually resolved.

## Qualification and sealing boundary

Local tests cover the reusable job and owner candidates, including real subprocess
termination/partial output, atomic page restoration, current/previous pruning,
unsafe-link and aggregate-budget rejection, configuration schema, per-invocation
boot capture, independent monitor parsing and exact contact candidate hashes.
These tests do not establish a newly installed native deployment.

Before sealing, complete the coordinated operation's exact file-publication and
restoration commands, current contact candidate inputs and DNS paired baseline.
Use `Munin/scripts/prepare_ntpviz_contacts.py` to derive the minimal config and
matching enable marker from verified existing bytes. It performs no installation
or sends. Do not insert a second master section or replace existing contact scopes.
The deployment review must carry these concrete inputs and the DNS owner's
prepared transaction, not just refer to policy prose. Missing current target
inputs can be declared as bounded admission reads; no read is authorized by this
repository preparation alone.

### Exact file and contact publication

The coordinated manifest maps each source to one host, destination, mode and
expected prior digest (or `absent`). Use `publication.py publish` with that row
and a unique root-private record directory. It writes and syncs the backup and
record before an atomic sibling rename, then checks readback. Do not overwrite
an existing operation record. `publication.py restore` compares the current file
with the recorded candidate before restoring original bytes and metadata, or
removing a newly created file. It refuses foreign drift. Recovery may reconcile
an already-restored file; that is not permission to repeat publication.

The contact set uses the monitoring owner's `publish_ntpviz_contacts.py`, with
its bound `publication.py`, parser, expected hashes and candidate bytes. It
verifies the installed gate source, acquires the existing exclusive contact
lock, checks all baseline bytes and performs native in-memory parsing. It then
publishes config, helper and marker in that order, checks `enabled()` without
sending and releases the lock. On an ordinary failure it restores all records
under the same lock; after controller loss use its explicit `restore` action.
An interrupted set is fail-closed until restoration; it must never be reported
as unchanged alert availability. Retain partial logs and resolve it promptly.
No gate replacement, extra contact scope or test message is included.

The DNS baseline is a separate owner contract. Aaron reports that Webmin on the
Kuma Pi was retracted and purged; `webmin-j2-svpi3bmf.local.theama.co` must not be
reintroduced. The November 23 accepted candidate predates that correction and
cannot establish today's baseline. A locally derived post-retraction baseline
must be verified on both nodes, together with NXDOMAIN for the retired alias,
before any coordinated mutation. If it differs, retain the actual bounded
observations and stop; do not restore an obsolete alias or substitute the repo
mirror wholesale. DNS recovery restores only the admitted post-retraction bytes.
