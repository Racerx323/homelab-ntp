# Phase 4 preparation history

Historical November 30 inspection, transfer and network-repair context. These
steps completed under their own reviews; they are not a current work queue or
authorization to replay. The [governing plan](ntp-architecture-deployment-plan-v1.0.md#replacement-commissioning-and-acceptance) retains the approved scope and acceptance criteria.

## Original operator arrangement — before November 30 transfer

Aaron identified a Uputronics three-way GPS splitter with one DC PASS and two
DC BLOCK outputs. J1-svntp connects to DC PASS and supplies antenna power;
J2-svntp1 connects to one DC BLOCK output. The unused DC BLOCK output is capped.
Aaron's final correction identifies J1-svntp's Uputronics Raspberry Pi GPS+RTC
HAT as revision 6.4 and J2-svntp1's as revision 5.9. This supersedes the earlier
both-6.4 statement. Aaron performs the antenna-cable move; the agent observes
only within separately approved scope.

## Historical transfer procedure — completed under V3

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

The sequence above is historical preparation. The November 30 V3 operation
completed the operator cable exchange and measured J2 continuity, as recorded
below. Powered handling remains an operator disposition, not manufacturer
certification. Replacement-card imaging and shutdown remain unperformed.

## Historical preparation and consumed observations — November 30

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

## Measured return-path defect — November 30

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
