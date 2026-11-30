# Phase 4 — J1 readiness and rebuild proposal

Prepared November 30, 2026. Repository preparation only; no target contact,
controller change, power change, installation or execution is authorized.
Aaron approved the timing contract below. The bounded read-only inspection completed November 30; the rebuild remains preparation only.

The [architecture plan](ntp-architecture-deployment-plan-v1.0.md#phase-4-rebuild-and-accept-j1-svntp)
owns requirements; [OPERATIONS](OPERATIONS.md) and
[FLEET-QUALIFICATION](FLEET-QUALIFICATION.md) own reusable procedures.
[Readiness](PRODUCTION-READINESS.md#phase-4-work-ledger) owns tasks and decisions;
HISTORY owns milestones. This proposal defines the next operational scope,
not a second task ledger.

## Intended result and accepted baseline

Clean-install the primary role currently named `j1-svntp` with replacement
hostname `J2-SVNTP`, planned production IPv4 `10.1.0.50` and ULA
`fd36:5aa8:6971:1::50`, using the reusable `clockmaker.py` lifecycle. Preserve
its working Debian 11 card intact as the exclusive replacement recovery medium.
Aaron selected DHCP for first boot and will supply its address. Production static
addresses remain a later network-owner step; verify all identities at admission.
This is not an in-place distribution upgrade or a copy of J2's private receipts.

J2 Phase 3 is accepted, current tuning is retained, reusable-input reconciliation
AB-W-003 is complete, and the permanent ntpviz dashboard is accepted November 30.
Preserve OBS-02/D1–D5, D6/D7 and all dashboard limitations, including late closeout
boundaries and Aaron's separately deferred master reboot-persistence check.
Those accepted outcomes release preparation for Phase 4; they do not prove J1
hardware, current client continuity or authorize primary shutdown.

## Readiness facts and gaps

| Area | Retained fact | Required before the affected action |
| --- | --- | --- |
| Surviving service | J2 accepted with GPS/PPS and dual-stack client evidence | Current health and independent IPv4/IPv6 client responses, then evidence under the selected antenna maintenance arrangement |
| Shared antenna | November 30 V3 transfer completed: J2 on DC PASS, J1 on DC BLOCK, unused port capped | Preserve this mapping; revalidate J2 reference/client health before J1 outage |
| Recovery/media | New SanDisk High Endurance microSDXC 128 GB, retained Debian 11 card and operator KVM confirmed | Bind exact image/write verification and card identities; preserve exclusive old-card replacement |
| Primary platform | Plan requires fresh supported Debian/Raspberry Pi OS commissioning | Current board/HAT/receiver/boot media, architecture, kernel, UART/PPS and interface identity; no copying J2 mappings or boot IDs |
| Network | Plan specifies primary .50/::50 and independent servers | Current addresses/routes/DNS, intended clients, complete UniFi rule/source-list baseline and single-rule handover |
| Base OS | Fleet-owned prerequisite | Approved image, authenticated artifacts, all applicable updates and required reboot, explicit exceptions, clean package state |
| Core lifecycle | Repository implementation and local qualification exist | Fresh J1 profiles, actual native preflight, source/build dependencies and newly approved timing implemented/qualified |
| Maintenance/integration | Core clockmaker does not install every fleet component | Owner-specific watchdog, Webmin, needrestart, Munin, leap/retention/reporting procedures and J1 dashboard addition; prevent missing or duplicated jobs |

### Original operator arrangement — before November 30 transfer

Aaron identified a Uputronics three-way GPS splitter with one DC PASS and two
DC BLOCK outputs. J1-svntp connects to DC PASS and supplies antenna power;
J2-svntp1 connects to one DC BLOCK output. The unused DC BLOCK output is capped.
Aaron's final correction identifies J1-svntp's Uputronics Raspberry Pi GPS+RTC
HAT as revision 6.4 and J2-svntp1's as revision 5.9. This supersedes the earlier
both-6.4 statement. Aaron performs the antenna-cable move; the agent observes
only within separately approved scope.

### Historical transfer procedure — completed under V3

Aaron explicitly elects to perform the powered cable exchange; shutdown is not
required under his handling disposition. Record this as the operator's decision,
not a manufacturer hot-plug certification. J1 rev6.4/J2 rev5.9 identities are
resolved. No HAT removal, power-control command or added antenna supply is
included. The agent assesses measurements; Aaron handles the connections.

1. Identify both hosts at the KVM, label the occupied splitter ports and host
   cables, and retain the original mapping. Leave the unused DC BLOCK capped.
   Capture J2's current GPS/PPS selection and independent IPv4/IPv6 client
   responses before touching the connections. A failed baseline stops transfer.
2. Using the verified connector-handling method, exchange the two occupied
   connections: J2 to DC PASS, J1 to DC BLOCK. Do not bridge the outputs or add
   another power feed. Record the start/end of the antenna-power interruption;
   do not describe this as uninterrupted GPS reception.
3. Keep J1 running. Verify fresh receiver/PPS observations, selected PPS with
   fresh reference timestamps, stratum 1/leap 0, and independent source-bound IPv4/IPv6
   client responses from J1-SVMF. Cached selection or a single response alone
   does not establish reference recovery. Proposed bound: allow up to the
   approved 30-minute convergence allowance, then require three consecutive
   samples 90 seconds apart meeting offset ≤5 ms and jitter ≤1 ms.
   Record any client-response failures; do not silently waive them.
4. If the reference or client gate fails, stop cutover preparation, reverse the
   occupied-port exchange using the same safe handling, and verify service in
   the original mapping. Retain the failure; do not repeat the transfer
   automatically. J1 remains powered and its original card unchanged.
5. Once J2 continuity passes, execute only the separately bound network-owner
   DNAT handover. Verify the intended rule state and real redirected client
   traffic; direct probes to J2 do not prove DNAT. If this fails, restore the
   recorded network baseline and keep J1 running. Do not invent a standby rule
   or assume automatic failover.
6. Only after both gates pass and the separately reviewed shutdown scope verifies
   Kuma maintenance for J1 host and NTP monitors, shut down J1 through its console, isolate its
   PoE power, remove and label the working Debian 11 card, and install the new
   SanDisk High Endurance microSDXC 128 GB card. The image and installation
   procedure must be bound separately before this step. Keep the recovery card
   intact and never boot a second host with the same J1 address.
7. For failed rebuild recovery, retain partial results, shut down/isolate J1,
   reinstall the original card, and verify its console, network and NTP service.
   Keep J2 supplying antenna power and serving redirected clients during this
   recovery. Return DNAT to J1 only after verified service under the approved
   recovery branch. Restoring the card does not require moving antenna power
   back; any later reversal must repeat continuity checks.

Replacement media and operator KVM access are confirmed by Aaron. The actual transfer and J2 continuity remain unverified; powered handling is
an explicit operator disposition, not a completed physical qualification. No power, cable, card or network change has occurred.

### Current network handover baseline — November 30

The J1-first correction and subsequent [V3 J2 handover](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-handover-20261130-v3/outcome.md)
are complete. Existing UDP/123 DNAT targets .51 and the restricted same-LAN SNAT
companion matches .51, translating source to 10.1.0.1. The nine-member redirect
group is unchanged; Local Servers: NTP contains .50/.51 only. J2 now powers the
antenna through DC PASS; J1 uses DC BLOCK and the unused port remains capped.
Fresh reference/client continuity, paired publication and bounded ordinary
traffic checks passed. J1 remains running; no shutdown or Kuma pause occurred.

The earlier preparation sections retain their original assumptions and sequence;
they do not describe the current cable or rule state. Do not restore the old .3.1
exemption or TCP/UDP redirect. Two saves are not atomic; live rollback was not
exercised. No secondary redirect or automatic failover exists. Return both targets
to .50 only after J1 acceptance under separate authority. IPv6 redirection remains
required before project closeout under P4-W-007.

### Kuma maintenance before J1 shutdown

Before shutdown or upgrade, identify the Kuma host monitor for 10.1.0.50 and the
NTP service monitor targeting J1 by actual ID/type/endpoint. Follow the owning
[Kuma procedure](../../../homelab-monitoring-observability/uptime-kuma/docs/OPERATIONS.md):
record prior state, pause those individual monitors and verify both pauses before
shutdown. Keep J2/NTP1 and unrelated monitors active. Transfer/handover leaves J1
running, so do not pause them merely for preparation or to hide a failed check.

The shutdown review must bind the maintenance end or next attended checkpoint,
with Aaron responsible for restoration. On cancellation or recovery, restore only
the active state changed by this operation and verify fresh successful host/NTP
heartbeats; preserve pre-existing pauses. An overdue pause or failed heartbeat
remains open. No broad alert suppression or notification test is included.

### Historical preparation and consumed observations — November 30

The following records describe earlier preparation, not the current network
baseline or authority. The renewed review above owns the next handover inputs.

Retained V2 inspection integrity was rechecked locally: all 16 entries in its
result-integrity manifest match. No consumed collector was executed. The peer
scope uses the installed `/usr/local/bin/ntpq` and `timeservice.service`; master
probes explicitly bind `10.1.3.83` and `fd36:5aa8:6971:1::83`. Reuse those
repository-owned measurement paths in a new operation, not archived executable
imports. Their successful retained results establish previous command behavior,
not present health or post-transfer continuity.

| Transition | Qualification result and remaining evidence |
| --- | --- |
| Original wiring → J2-powered antenna | Mapping and reverse operation are defined. J2 HAT identity is operator-confirmed as revision 5.9; Aaron elects the powered cable exchange; no manufacturer hot-plug certification or completed physical qualification is claimed. |
| Reference reacquisition → shutdown permission | A single peer snapshot is insufficient. Bind repeated selected-association/reference observations and independently responding clients to the transfer interval; require current reference updates, not just a retained reach register. The measurement appendix binds local ntpq system/selected-association reads; native selected-association fields still need read-only admission. Reach may remain 377 and is not a freshness clock. |
| UDP-only refinement → IPv4 handover | Preserve existing rule identity and source/interface scope. The nine-member list is complete and the server-list correction is decided. Exact controller baseline/readback and all list consumers remain to bind. |
| Listed-client request → translated reply | J1-SVMF `.83` is not a redirect-list member. Select volumio 10.1.0.48 (operator terminal access confirmed); bind its query tool and a reviewed destination, then correlate its ordinary UDP/123 request/reply with gateway translation evidence. Never spoof a listed source or add the master to the list for the test. |
| Client exception removal → no upstream bypass | A successful redirected reply is expected, not a denial failure. Establish that the matching flow was translated and did not leave toward the original external destination; a timeout alone is also insufficient. Inspect other matching allows, preserve J1/J2 upstream access and account for stateful flow entries without flushing unrelated state. |
| Failed network verification → restoration | Restore captured rule/list values and order, verify readback and J1 traffic, and prohibit J1 shutdown. If restoration reinstates the known client exception, retain it as unresolved remediation. |
| Failed installation → old card | KVM and original card are confirmed. Restore only with J1 powered off and as an exclusive replacement; keep J2-powered antenna and redirected service until J1 is verified. |

The network owner's existing `Ubiquiti/ntp-ipv6/run.py` implements firewall
policy/list reads and writes, not a qualified DNAT transaction. Do not invoke
that mutation-capable runner as a read-only NAT inspection or guess an endpoint.
The smallest remaining network baseline is an operator-assisted inspection of
the named NAT rule, both named address lists, their consuming firewall rules
and native ordering/identifiers. Alternatively prepare a strictly GET-only
capture after confirming supported controller endpoints. No authenticated
controller access is included in this preparation.

The [combined operation](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-transfer-network-20261130-v1/outcome.md)
was approved, entered admission and stopped on November 30 because supplied
UniFi flow detail did not establish translated tuples. J1/J2 admission and
Volumio operator inputs were retained; no controlled probe or physical/network
change occurred. It is consumed, with no cleanup needed.

The network-owned [return-path procedure](../../../homelab-network/Ubiquiti/ntp-path-inspection.md)
and [V2 review](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-path-inspection-20261130-v2/review.md)
address the missing reply observation and operator coordination together. The
consumed V1 packet capture proves ordinary forward translation; no controlled
query ran. V2 prepares a complete, verified query before any capture, excludes
appliance traffic, and adds J1's route and bounded packet observation. V2 was subsequently approved and stopped at native admission: J1 lacks tcpdump.
No client staging, capture or query occurred; it remains consumed. The direct
J1-to-Volumio route is observed, but reply emission/receipt are unproved. Resolve
a feasible endpoint observation before another review; no installation or NAT
change is authorized. See
P4-W-008 for the reassessment and closure condition.

The [Volumio capability inspection](/home/aaron/code/.local-evidence/homelab-network/current/phase4-volumio-capture-readiness-20261130-v1/outcome.md)
completed: tcpdump was not in the login path, and noninteractive sudo was denied.
Aaron subsequently reports passwordless sudo configured; preserve the dated
observation. The locally qualified [reply-source alternative](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-reply-source-20261130-v1/review.md)
requires neither sudo nor endpoint capture: one unconnected UDP query records
the actual sender and nonce alongside a narrow gateway capture. Direct SSH and
compile-only readiness remove manual query-paste timing. The real loopback test
establishes implementation behavior, not live reply delivery. Fresh execution
approval/native admission remain required; no installation or NAT repair is included.

### Measured return-path defect — November 30

The [completed reply-source observation](/home/aaron/code/.local-evidence/homelab-network/current/phase4-ntp-reply-source-20261130-v1/outcome.md)
received J1's nonce-matching response at Volumio from the actual J1 address, while
gateway conntrack retained UNREPLIED. Forward DNAT preserved the client's source.
With the retained direct return route, this establishes a reply bypassing reverse
translation for the tested same-LAN transaction. It does not establish every
client's behavior. The diagnostic is consumed, with no configuration change.

Before S1/S2 handover, prepare the network-owned return-path correction and exact
rollback using actual supported UniFi controls; merely changing `.50` to `.51`
does not correct this observed mechanism. Verify client-visible reply identity,
server exemptions and policy scope in a new approved operation. Source NAT/hairpin
support is a candidate to assess, not a chosen or authorized rule. P4-W-009 owns
this preparation, separate from the IPv6 closeout obligation.

The network owner now maintains the concrete [correction and rollback proposal](../../../homelab-network/Ubiquiti/ntp-return-path-correction.md):
a scoped source-NAT companion to gateway LAN address, restricted to the nine
clients and active backend UDP/123, with no forced source port. J1 repair must
pass before the future paired J2 handover. The proposal explicitly covers shared
server-side identity/rate controls, routed direct-query side effects, state expiry,
server-list correction and exact baseline restoration. Native/controller IDs,
order and supported post-DNAT matching remain to bind; this is not executable
approval. No live reads or changes occurred during this preparation.

## Approved timing contract and implementation gap

Aaron approved on November 30:

- Allow up to **30 minutes for fresh activation to converge**, retaining the
  precision checks: selected PPS absolute offset at most 5 ms, jitter at most
  1 ms, three consecutive samples 90 seconds apart.
- Use a separate **45-minute independent recovery deadline** for the unfinished
  activation transaction. Do not reset that deadline on reconnect or retry.
- Retain fresh external-client evidence and at least five minutes remaining for
  acceptance/commit. With convergence consuming 30 minutes, budget the following
  ten minutes for client checks/commit and reserve the last five for recovery.

The implementation now admits 90–1800 seconds of convergence and records a
2700-second activation recovery deadline. Configuration-only recovery retains
1800 seconds. Timer creation derives its remaining delay from that recorded
deadline; reconnecting does not restart it. Local boundary and abandoned-trial
recovery tests pass. The independent client requires Linux and the declared
hostname, not the server's Debian 13/aarch64 platform. Native capabilities and
J1 recovery remain unproved until the separately approved trial.

Precision convergence is distinct from boot/network and usable-NTP availability.
Retain the accepted recovery-stage distinctions; do not describe 30 minutes as
permission for ordinary service outage. Aaron approved 30 minutes of post-convergence
stability observation on November 30 without restarting the daemon. That stability period is
outside the unfinished activation timer and cannot be shortened by a quick boot.
For final J1 production observation, Aaron approved the established 48-hour ordinary-
service criteria with J1-specific sources and entry checks on November 30.
Historical J2 exceptions do not automatically apply to J1. J2 evidence is not
J1 acceptance.

## Smallest current-state inspection to prepare

Prepare one read-only readiness scope, with separately bound host/controller
captures where ownership requires it. Derive checks from the reusable execution
requirements rather than a weaker parallel preflight. Use established host keys
and hostname, admitting the current boot ID per operation. Missing known-host
identity or authentication is an input gap, not permission to accept a new key.

- **J1:** read OS/architecture/board identifiers, boot/root mapping, package and
  installed tool versions, service/unit state and configuration, accounts,
  network/listeners, device metadata, bounded time/GPS state through existing
  endpoints, storage/inodes and hardware-health observations. Record current
  boot configuration and update policy. No apt refresh/upgrade, UART open,
  receiver command, stress test, watchdog open, write or service invocation.
- **J2 and independent client:** bounded current NTP/GPS/PPS service observations
  and IPv4/IPv6 client responses. Identify the actual client/source addresses.
  Use the Windows network stack for workstation mDNS checks; known WSL multicast
  limitations are not proof of absent advertisement.
- **Network owner:** inspect current primary/standby DNAT, address families,
  enablement, ordering, source scope and rollback identities. Controller GET
  output that omits NAT state is insufficient; use a supported read-only export
  or operator-provided rule view. No mutation fallback or broad secret export.
- **Operator physical inputs:** exact antenna maintenance mapping and replacement
  card/console details. Read-only software cannot establish power continuity.

Bound commands, log size, duration and permitted queries in the executable
inspection review; preserve partial output and status before assertions. The
result must identify which execution prerequisites are established and which
remain unproved. The [bounded inspection review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-readiness-20261130-v2/review.md)
completed J1/J2/master reads and fixed-source client probes; all roles are consumed.
NAT export and physical continuity are excluded and remain separately required.

## Proposed rebuild sequence and approval boundaries

1. Complete current readiness and qualify the timing correction locally. Bind
   host, configuration and service profiles to declared authenticated artifacts,
   a reviewed checkout and configurable cache/work/current-run journals.
2. Prepare and separately authorize the antenna continuity procedure. Verify J2
   GPS/PPS and both client families with that arrangement before J1 shutdown.
3. Under the network owner's separately approved operation, retarget the repaired
   DNAT and SNAT pair from J1 `.50` to J2 `.51` after J2 continuity passes.
   Verify both rule readbacks and real redirected traffic. There is no secondary rule. On failure restore the exact
   baseline and keep J1 running; final Phase 6 policy remains separate.
4. Verify the scoped Kuma maintenance gate before shutdown. Preserve the primary
   card and current configuration. Commission the new OS
   on separate media under the fleet owner's scope, finish updates/reboot and
   verify native prerequisites before NTP installation. Do not boot both media
   as concurrent hosts sharing .50/::50.
5. Execute the reviewed clockmaker prepare/build/configure/install/apply/activate/
   client/accept sequence. Use `timeservice.service`, not stock GPSD/NTP units.
   Start disabled at boot until native and external acceptance pass. Keep
   current-run backups and receipts outside the target's sole failure domain.
6. Qualify the bounded recovery branch and one explicitly approved ordinary
   reboot, with current identities, automatic startup and post-boot health.
   Controller-loss recovery, deliberate failure injection and notifications must
   be explicitly included where needed; this prose grants none of them.
7. Complete J1 maintenance/monitoring and dashboard owner integrations, hardware,
   mail/watchdog and sustained-observation gates before production acceptance.
   Reuse working owner procedures; do not build a new framework per component.
8. After J1 acceptance, return the existing IPv4 DNAT/SNAT targets to J1 and verify
   actual client traffic. Record final antenna power mapping and retained
   recovery ownership. Later DNS/SRV and Phase 6–8 work stay separately scoped.

Use one coherent node deployment/recovery review where practical, plus required
owner-controlled network/power actions. Include bounded diagnostics and recovery
inside their approval instead of asking at each command. Do not seal while exact
hardware, execution inputs or affected client behavior remain unspecified.

## Recovery and acceptance criteria

| ID | Required result |
| --- | --- |
| P4-AC-01 | J2 serves real IPv4/IPv6 clients with verified antenna-power continuity during the planned J1 outage |
| P4-AC-02 | Fresh updated OS and explicit J1 inputs; no historical pilot/evidence directory required to install |
| P4-AC-03 | Native source build, configuration, timeservice, GPS/PPS/NTS, client restrictions/discovery and approved timing pass |
| P4-AC-04 | Independent unfinished-activation recovery, restoration and planned reboot outcomes captured; failures not replayed or hidden |
| P4-AC-05 | Fleet maintenance, monitoring, reporting and J1 plots work under their owners; selected production observation passes or Aaron dispositions exceptions |
| P4-AC-06 | Primary DNAT restored only after acceptance, real traffic verified, recovery records exported and owned staging retired |

On failed installation, retain partial records and use the reviewed current-run
restore path. If necessary, power off J1 and reinstall its preserved old card as
an exclusive replacement. Keep J2 DNAT active while verifying the old primary's
service; only then consider restoring primary traffic. Preserve the established
antenna power arrangement through fallback. Never take both nodes down together.
A failed measurement is not permission to repeat a mutation or weaken a limit.

## J1 installation validation and input binding — November 30

Aaron's explicit objective is to validate the repeatable `clockmaker.py` install
through J1's rebuild, yielding a correct, working NTPsec server with the accepted
tuning. Do not bypass a lifecycle defect with a pilot wrapper or a hand-edited
passing receipt. Correct reusable code, qualify the affected transition, then
resume only within the operation's approved authority. Retain defects and partial
results; successful eventual installation does not erase failed attempts.

Use the accepted J2 tuning as the starting policy, with J1-specific identity and
measured device/account inputs. Optional experiments remain in
[FUTURE-OPTIMIZATIONS](FUTURE-OPTIMIZATIONS.md). Optimization acceptance means the
approved timing, resource, resilience and maintenance criteria pass on J1; it does
not claim an unmeasured optimum or guarantee that no future error can occur.

### Imaging and initial access record

The new 128 GB card is not imaged. Prepare it away from the running server. Before
any write, Aaron identifies the new removable device by model and hardware/device
identity; the preserved Debian 11 card must not be the selected destination.
Use the plan's Raspberry Pi OS Lite 64-bit Trixie image. Record exact image
release, source/digest verification, Imager version, selected device and successful
write verification. Aaron selected `J2-SVNTP`, `ama`, DHCP for first boot and the existing operator
SSH public key. He supplies the DHCP address after boot. Never place a private key,
password or Wi-Fi secret in repository inputs or the review.

Set locale/timezone to the intended operating values (America/Chicago), with
Ethernet management; do not invent Wi-Fi credentials. First boot requires KVM
verification of the actual hostname (including any Imager normalization), OS/architecture, medium and new SSH host-key fingerprint.
Keep the old trusted key for old-card recovery. Use the new verified key only for
the new OS; no automatic trust replacement or disabled host-key checks. The new
card is an exclusive replacement, never another running .50 host.

### Declared values versus native-derived values

| Output/input | Bound policy and source | Native completion rule |
| --- | --- | --- |
| Host/platform | Replacement J2-SVNTP (legacy recovery j1-svntp); Raspberry Pi OS Lite Trixie arm64; rev6.4 HAT; new 128 GB card | Record board, OS/kernel, boot/root device, firmware and image identity after first boot; admit new boot ID |
| Network | .50/22, gateway 10.1.0.1, planned ULA fd36:5aa8:6971:1::50/64; DNS VIP .55/::55; Ethernet | First boot uses DHCP at the operator-reported address. Network owner binds actual interface/MAC, connection owner, IPv6 route/RA and resolver configuration before later static publication; preserve current .51 NAT |
| host.json | Closed clockmaker schema, verified replacement hostname, hash-bound source-build-recipe.json | Populate exact installed package map and actual Python version/module directory after base commissioning; no guessed package versions |
| Source artifacts | Existing recipe: GPSD 3.27.5, NTPsec 1.2.5, two build jobs and pinned publisher hashes | Verify signatures/provenance and cache bytes; select any source update through explicit review, not an implicit latest-version download |
| configuration.json | Canonical drift/leap/statistics paths; maintained timeservice unit; approved three NTS servers and LAN ACL policy | Bind J1 NTP text, unexpired leapfile and supervisor bytes; validate each digest through configure preflight |
| UART/refclocks | 115200 baud, supported /dev/serial0 and /dev/pps0 interfaces; wait acquisition policy | Confirm devices, pin/overlay and actual distinct TOFF/PPS SHM mapping on new OS. Legacy SHM0/1 and J2 SHM0/2 do not determine new J1 mapping |
| NTP privilege | Explicit non-root ntp:ntp account; source-built foreground daemons | Fleet owner provisions account; record actual UID/GID and expected native credential arrays, then verify runtime credentials |
| service.json | J1 target .50/::50; 1800-second convergence, 30-second samples, three consecutive passes, offset <=5 ms/jitter <=1 ms | Bind newly generated release/configuration manifests, mapped peers and credentials; use real preflight, not synthetic outputs |
| Independent client | J1-SVMF; fixed sources 10.1.3.83 and fd36:5aa8:6971:1::83 | Verify native client capabilities, routes and mDNS before trial; Windows boundary discovery uses Windows networking, not WSL |
| Kuma maintenance | Host: j1-svntp ID 14; NTP ID 3; Aaron reports both UP | Bind actual endpoint/type, interval, current active state and timestamp; verify both paused before shutdown and restored afterward |
| Acceptance | 30-minute post-convergence stability; separate 48-hour observation approved | Verify fresh J1 entry gates and independent streams; no inherited J2 exception silently closes a J1 failure |

Do not fill native-derived fields with nulls, placeholder versions or fixture data
in an executable profile. Generate the ordinary closed-schema files once those
values exist, validate with the same implementation used for execution and retain
the generated hashes. A sealed operation may authorize that bounded generation
from reviewed discovery rules; it must not require new-OS observations before the
new OS can be commissioned. This is not permission for unbounded discovery or
unreviewed configuration changes.

### Fleet commissioning ownership and verification

Base OS imaging, full update and required reboot precede the core trial. Bind
firmware/EEPROM behavior and package simulation to the image; do not repeat the
J2 historical update wrappers. Provision runtime accounts, UART/PPS/RTC/network
through their owners. Resolve hardware details from retained J1 boot configuration
and fresh native state, not assumed equivalence with J2's HAT revision.

Webmin, watchdog and needrestart belong to server-configs; mail to its fleet
owner; Munin and ntpviz integration to monitoring. The foundation directory's
application procedures are not a ready-made J1 installer. Bind J1-specific owner
inputs before using them. Keep these dependencies explicit in the final review:
core installation success is not completion of host maintenance, mail delivery,
watchdog recovery, graph integration or final production observation. No notification
test or failure injection is authorized by this preparation.

The native trial must preserve complete build/test logs, fresh phase-specific
preflight results, installation/configuration receipts, real client-challenge
results, recovery outcomes and reboot measurements. Export them off-node. Require
no unresolved installation error, configuration drift or unexplained acceptance
failure. Explain benign diagnostics individually; do not suppress all warnings.
Do not broaden tests or add orchestration merely to reproduce target hardware in
a fixture. Existing local lifecycle tests support contracts, not J1 qualification.

## Concrete next checkpoint

The [J1 shutdown/rebuild review](/home/aaron/code/.local-evidence/homelab-ntp/current/phase4-j1-rebuild-preparation-20261130-v2/review.md)
now binds the ordered maintenance/shutdown, fresh-card commissioning, clockmaker
lifecycle, conditional old-card recovery and Kuma restoration. It is review-only;
the new card is not imaged and image/provisioning and native-derived J1 execution inputs remain
unbound. Replacement identity is J2-SVNTP/ama with DHCP first boot and the
existing public key; Aaron supplies its address. Aaron reports Kuma host ID 14 and NTP ID 3 both UP; exact configuration
and active-state readbacks remain admission requirements. He approved 30-minute
stability and 48-hour J1 observation. The four-hour attended window is approved; select its start when ready. P4-W-004 and P4-W-010 own these gaps.

The transfer is complete and consumed, with J2 supplying antenna power and both
IPv4 NAT targets at .51. Do not replay it or use its approval for shutdown.
No target access, pause, imaging, installation or shutdown occurred while
preparing this review. Preserve current J2 acceptance and separate obligations.
