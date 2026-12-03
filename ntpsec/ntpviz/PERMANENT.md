# Permanent ntpviz lifecycle

Permanent deployment was accepted November 30 with the retained limitations in
[readiness](../docs/PRODUCTION-READINESS.md). P1–P6 below own the approved operating
policy; the proposal preserves its measured basis and decision history.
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

The [approved policies below](#approved-operating-policies) own limits and acceptance. Apache's candidate, Munin's ntpviz profile, DNS's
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

Select the instance once in the [coordinated runbook](permanent/EXECUTION.md#accounts-paths-and-file-publication).
Both hosts use the repository's [instance entrypoint](permanent/instance.py)
for account creation, credential steps, timer activation, stop and withdrawal.
The replacement has its own master account, key and publication roots.
The following peer baseline supplies the original instance defaults.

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

For replacement onboarding, use the additive J1-SVMF configuration from the
Munin owner's `master/configs/ntpviz-j2-svntp.conf.example`. Keep the main
Munin config and its recovery hardlink intact. Before staging, check absence of
the exact operation directory on both hosts. Bind the master's main config,
include directory and effective members using `publication.replacement_includes`
and stage that JSON as `munin-include-baseline.json`. The permanent publication
sequence compares it again before writing. Withdraw the addition through its own
publisher receipt.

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

## Approved operating policies

Transferred from the November 27 P1–P6 decision without relaxing limits. The
[proposal](../docs/PHASE3AB-PROPOSAL.md#permanent-dashboard-proposal--november-27)
retains the measured basis. Prospective deployment verbs below describe requirements
for a new operation, not unfinished work on the accepted dashboard or new authority.
The late boundary-check limitation and AB-W-022 reboot deferral remain in readiness.

### P1 — cadence and workload limits

- Start with J2 only. Use hourly UTC schedules: node spool at minute 00;
  master collection/render at minute 03. The three-minute separation allows the
  existing 120-second spool deadline and stop grace. Admit only a spool captured
  within ten minutes and statistics no more than 30 minutes old at render start.
- Serialize each job; skip overlap with a recorded failure rather than queueing
  work. No immediate automatic retry and no replay of missed hourly slots.
  Use no persistent catch-up; after reboot use the next scheduled slot.
  A deployment review includes one explicit initial qualification/publication.
- Preserve the build's 45-minute, 1 GiB, 50% CPU, 128-task bounds. Preserve render
  protection at 15 minutes, 1 GiB, 50% CPU and 64 tasks. Publication still requires
  total duration ≤300 seconds, memory peak ≤512 MiB and output ≤128 MiB.
  Missing effective cgroup limits/accounting reject work before source transfer
  or compilation. Keep the existing node spool confinement and limits.
- A failed job leaves the prior complete publication in place. Show generation,
  latest-input and coverage timestamps. A smaller/shorter view must say so;
  statistics are not a claim of absolute UTC accuracy or complete history.

### P2 — bounded copies, reports and records

Keep original J2 retention and permissions unchanged. Budget at least 31 days of
copied history per snapshot, while selecting the source's governed dated window;
never claim 31 complete days when fewer are available. Retain only current and
previous accepted snapshots and their matching report generations, plus one
in-progress snapshot/generation. Do not accumulate an hourly full-history archive.
The current 64 MiB statistics limit exceeds the accepted OBS-02 conditional
27.727 MiB scenario; neither value bounds unseen event bursts.

| Owned storage | Approved bound and pruning rule |
| --- | --- |
| J2 spool | Current plus atomic replacement; ≤65 MiB each, within the existing 140 MiB allowance |
| Master copied input | Two accepted snapshots plus one staged snapshot; ≤64 MiB data each, ≤256 files and ≤16 MiB per file; one incoming archive ≤65 MiB |
| Master reports | Current, previous and one staged generation; ≤128 MiB each |
| Application records | 30 days of small per-run summaries, capped at 32 MiB; latest failure details take priority over oldest successful summaries |
| Failed temporary content | Retain bounded diagnostics; remove owned incomplete input/output before the next attempt, preserving current/previous accepted generations |
| Runtime allocation | 1 GiB for the above, including manifests/temporary allowance; master payload subtotal is 673 MiB before metadata |
| Build/releases | Separate 1 GiB allowance; two verified releases plus build staging must fit, otherwise stop and reassess; combined application allowance 2 GiB |

Prune only verified owned objects under the same job lock, after a new generation
commits. Never prune the last good or rollback generation to obtain admission.
Refuse new work when the bounds cannot fit. Measure allocated bytes as well as
logical sizes; enforce safe abort of owned work on aggregate budget exhaustion.
These are approved application budgets, not an existing filesystem quota, and
per-file LimitFSIZE is not an aggregate disk cap. Qualification must establish
this behavior before recurring operation.

Retain the master admission floors of 2 GiB available memory and 12 GiB available
filesystem space; require an additional 5% available-inode floor. These do not
reserve space against other services. Native journals follow fleet retention;
do not alter global journald/logrotate policy. No source-statistics or historical
evidence cleanup is included. An over-budget event blocks new publication and
alerts; it does not silently shorten required history or raise limits.

### P3 — independent failure and staleness visibility

The existing Munin owner implements one master-local status integration, polled
at its existing cadence, independent of the render timer. Expose last attempt,
last successful publication, newest source timestamp, enabled/active scheduler
state, cleanup failure, resource/budget rejection and authentication failure. Export
only a small nonsecret status record readable by monitoring; never grant Munin
access to keys or raw statistics. Missing/malformed status is unknown/failure,
not a healthy default. A stale static page cannot update its own warning reliably;
the independent monitor is required even while last-good HTML remains available.

Approved thresholds: any completed nonzero/timeout/cleanup failure or unexpectedly
disabled scheduler is CRITICAL on the next poll; publication or newest-input age
>90 minutes is WARNING, >120 minutes is CRITICAL. A successful job clears a job
failure only when publication/input freshness and cleanup are also healthy.
Before the first successful deployment publication, state is uncommissioned,
never OK. Resource floors and application-budget exhaustion are CRITICAL.

Use existing Munin contact policy with deduplicated state transitions, not a new
sender or per-minute repeated messages. Fleet monitoring remains in
homelab-monitoring-observability. No endpoint is presumed to receive a message
merely because SMTP accepted it. Qualify status/limits locally without sends;
any actual delivery test needs its exact recipient, sender, subject, body and
attachments approved separately under the existing Mailrise restrictions.

### P4 — credential lifecycle and recovery

Use a new dedicated Ed25519 key generated on master, private mode 0600, never
exported. Keep existing pinned node host keys and explicit source binding to
10.1.3.83. The node key remains root-owned, restricted to the fixed fresh spool
command, source-limited, with shell/forwarding denied and no ntp-group membership
for the remote reader. The local root spool keeps supplementary ntp, no
capabilities and a read-only source mount; no source ACL adjustment.

Aaron selected a permanent, non-expiring key with no scheduled renewal or
expiry alerts. Omit the SSH authorization expiry option for this deployment;
retain all source, command, forwarding, ownership and file-mode restrictions.
Native job deadlines and overlap controls bound execution independently of the
credential lifetime.

Aaron owns revocation when access is retired, the host is replaced or compromise
is suspected. Replace a key only when needed through a reviewed operation:
publish an equally restricted replacement, prove authorized read and prohibited-
command denial, switch the master, remove the old key and prove authentication
denial. For planned replacement, keep overlap at most 30 minutes and record
partial failure. Suspected compromise requires prompt revocation, not continued
overlap or restoration of the suspect key.

Replace trial-only three-hour/two-start claims with persistent per-run records,
locking, native deadlines and explicit scheduler ownership. Capture current boot
IDs at each invocation: a reboot between independent jobs is normal; a boot
change within one job rejects that result. Never pin a permanent service to V4's
boot IDs or clear an uncertain attempt to rerun it.

Deploy from current sources, declared artifacts, host inputs and current-run
backups. Preserve a verified previous plotting release, configuration, key
credential identity/revocation state and current/previous report manifests. Recovery stops only owned
schedules/work, retains diagnostics, restores the known-good release/config/page,
and verifies existing services. Suspected credential compromise requires
revocation and a fresh key, not restoration of the suspect key. Complete
withdrawal removes only owned site/DNS records and credentials, with native
validation and original-site/service checks. Keep J2 time service and the
separate master boot backup outside this scope. Document operator recovery and
cleanup before sealing deployment; no consumed installer or trial replay.

### P5 — DNS ownership and ordinary-name access

Use direct private Apache HTTPS on J1-SVMF, using existing listeners and the
qualified vhost in homelab-monitoring-observability/Apache2. Keep the tested ACL
10.1.0.0/16 and fd36:5aa8:6971:1::/64; this does not prove external/controller
filtering. No Caddy, public exposure or firewall expansion is proposed.

Add `ntpviz.local.theama.co` to the owning IPAM service-name inventory and propose
A `10.1.3.83` / AAAA `fd36:5aa8:6971:1::83` in homelab-dns/Unbound. Preserve the
canonical svmf PTRs; do not invent a second reverse identity. These are proposed
values from current repository inventory and retained V4 evidence, not fresh
DNS observations. Admission must recheck collisions and certificate trust/SAN.

Use the DNS owner's atomic local-zone publication and one-node-at-a-time
Unbound/Pi-hole restart/recovery procedure. The two DNS nodes do not synchronize
Unbound zones; Caddy synchronization is separate. Account for linked DNS/reverse
proxy Keepalived failover. Publish records only after service admission; remove
or restore only operation-owned changes on failure. Prepare exact owner changes
and one coordinated review, respecting any separate DNS execution boundary.

Accept answers from both DNS nodes and the normal client resolver, then ordinary
`https://ntpviz.local.theama.co/` access without hosts-file or curl --resolve
substitution. Aaron verifies browser trust and useful labelled local/serial/PPS/
network views. Verify ordinary-name IPv4/IPv6 HTML/PNG paths independently and
raw/key-path denial. Do not mistake WSL mDNS limitations for unicast DNS failure;
no mDNS requirement is introduced. Keep TLS renewal with its existing owner.

### P6 — implementation and live acceptance

For a new deployment or behavior change, qualify the recurring lifecycle,
bounded retention, status/monitor integration, key revocation and installer/restorer
contracts. Reuse the existing pipeline and native services; no new transaction
framework or substitute capacity campaign. Relevant tests cover one normal cycle
and distinct boundaries: overlap, stale/malformed input, failed render retaining
last-good, unsafe pruning, aggregate budget exhaustion, key withdrawal and
reboot-between-versus-during-job semantics. Use retained V4 captures for known
native inputs; local tests do not qualify new host state.

Then prepare one digest-bound deployment/admission/acceptance/recovery review
with exact cross-repository inputs and current-fact checks. Use a 24-hour
ordinary-service acceptance interval after initial successful publication,
covering 24 hourly scheduled cycles, both snapshot/report prune boundaries,
monitor readings at the existing cadence, correct ordinary-name access and
co-resident health. Missing/failed scheduled cycles require disposition; no
unrecorded retries or implicit waiver. Exercise safe failed-publication and
last-good restoration only under that operation's explicit scope, with any send
separately approved. This is not another OBS-09 precision acceptance window.

Check installed scheduler enablement immediately. Actual reboot-persistence needs
a separately authorized master maintenance/reboot, or Aaron's explicit bounded
deferral with owner/deadline; configuration alone cannot close it. Do not reboot
the shared master merely because this proposal exists. Reconcile AB-AC-02–06,
update reusable OPERATIONS and owner documentation, and obtain dashboard
acceptance before releasing the next production NTP installation. Fresh-host timing implementation is resolved under P4-W-003; replacement
activation and independent recovery remain separate Phase 4 acceptance work.
