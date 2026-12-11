# Deferred NTP optimizations

Aaron accepted the current J2 tuning on November 26, 2026. Optional experiments
below are deferred; none is required to retain J2 acceptance. Aaron owns future
selection. Revisit only for a demonstrated deficiency or a specific measured
improvement hypothesis. Rejected commands remain rejected. Required hardware,
security and Phase 3B dashboard work are not optional tuning.

This preserves the detailed OPT-001–007 assessments from the governing plan.
The plan retains stable section links; this document owns the detailed
assessments and revisit conditions. Update them here rather than duplicating
experiments in the plan. No experiment or target action is authorized here.

Use the plan’s Phase 3A baseline/change/restore procedure, one change at a time,
with comparable measurements, approved recovery and peer/antenna continuity.
Preserve OBS-02/D1–D5, D6/D7 and other accepted limitations.

## OPT-001: dedicated Pi 4 timing and telemetry proposal

Evaluated on October 12, 2026 against the pinned GPSD 3.27.5/NTPsec 1.2.5
sources and Raspberry Pi OS Lite Trixie architecture. These are design
dispositions, not measured performance results or live-action approvals.

| Item | Disposition and reason | Placement |
| --- | --- | --- |
| OPT-001-01: APT ntpsec, gpsd, gpsd-clients | Reject this installation command. Both applications and their clients come from pinned source; distro packages would conflict with that lifecycle. | Source lifecycle; Phases 2/3 |
| OPT-001-02: pps-tools | Required and already in the foundation recipe/pins. Provides kernel PPS diagnostics; it is not an additional optimization. | Foundation; Phase 3 hardware acceptance |
| OPT-001-03: setserial | Omit unless a verified serial-driver need emerges. The maintained GPSD supervisor initializes its selected UART with stty and GPSD at 115200; setserial is not a demonstrated prerequisite. | Phase 3 hardware review if needed |
| OPT-001-04: ntpsec-ntpviz | Required private dashboard; use the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz) for source/dependency selection, placement and exposure. | Phase 3B; routine monitoring |
| OPT-001-05: isolcpus=3 nohz_full=3 rcu_nocbs=3 | Experimental, not a baseline requirement. These flags neither pin ntpd to CPU 3 nor reserve that CPU for PPS IRQs. Check kernel support, task/IRQ/workqueue placement and housekeeping; boot-time scheduler-domain isolation is inflexible. Prefer a reversible affinity/cpuset trial. Full dynticks targets mostly-userspace workloads and can increase kernel-entry/exit overhead; ntpd/GPSD perform kernel I/O. | Phase 3A |
| OPT-001-06: performance governor / cpufrequtils | Experimental. The governor requests the highest permitted policy frequency; it does not prevent thermal/firmware throttling or guarantee clock stability. Measure power/temperature and frequency wander. Inspect the actual driver and persistent policy mechanism; cpufrequtils is absent from the retained Trixie arm64 main index and is not an assumed prerequisite. | Phase 3A; resolve any selected tool separately |
| OPT-001-07: arm_freq=1500 | Do not impose this as a timing requirement. It sets a CPU frequency parameter, not a fixed NTP timebase; the supported default depends on board/firmware and a forced value can reduce performance. Preserve supported defaults unless a separate measured experiment justifies a change. | Phase 3A |
| OPT-001-08: gpu_mem=16 | Optional memory saving with no demonstrated timing benefit on this 4 GB host. It affects legacy GPU allocation and disables some GPU features; verify firmware and console/recovery requirements before changing it. It is not a replacement for checking actual graphics/CMA use. | Phase 3A |
| OPT-001-09: disable-bt / hciuart | Conditional hardware configuration, not general latency tuning. On Pi 4 the overlay can make PL011 UART0 primary; verify aliases, serial-console settings, actual device and enable_uart need. Disable an observed hciuart service only when Bluetooth is intentionally disabled. Do not assume the device name from a sample. | Phase 3 step 5 |
| OPT-001-10: pps-gpio on GPIO 4 or 18 | PPS input setup is required; either example pin is unapproved until wiring is verified. The receiver is Uputronics u-blox M8; history records HAT rev 5.9, but exact BCM PPS GPIO/edge and the target mapping still need confirmation. Use the existing hash-bound pinup workflow and check RTC/PoE conflicts. | Phase 3 step 5 |
| OPT-001-11: disable systemd-timesyncd | The existing requirement is one clock-discipline daemon. Inspect services/processes and inhibit any actual competitor, including timesyncd, within the activation bundle; do not assume it exists or blindly purge packages. GPSD remains the measurement provider. | Phase 3 step 5 |
| OPT-001-12: static network / remove NetworkManager | Static addressing is already required. Use the observed supported manager and preserve RA global IPv6/default route plus explicit DNS VIPs. No evidence supports removing NetworkManager for timing precision. Preserve required Avahi/mDNS and management services. | Phase 3 step 4; Phase 8 validation |
| OPT-001-13: ppswatch -a /dev/pps0 and zero jitter | Correct the acceptance claim. The pinned pps-tools includes ppswatch and ppstest, but identify the actual PPS device first. Observe edge, increasing sequences, missing pulses and timestamp/interval distributions under representative load, then prove GPSD SHM and ntpd PPS selection. One-second pulses do not prove zero jitter, UTC accuracy or a healthy end-to-end service. | Phase 3 steps 5/6; Phase 3A measurement |

The proposal's root-domain/Reddit/YouTube references do not identify specific
evidence for its timing claims. Use these primary references and the selected
build's local manuals; inspect kernel/firmware differences before applying
current upstream guidance to the pinned target:

- [Linux CPU isolation](https://www.kernel.org/doc/html/latest/admin-guide/cpu-isolation.html),
  [CPUFreq](https://www.kernel.org/doc/html/latest/admin-guide/pm/cpufreq.html)
  and [PPS API](https://www.kernel.org/doc/html/latest/driver-api/pps.html).
- Raspberry Pi [UART mapping](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/configuration/interfaces.adoc),
  [frequency/thermal management](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/raspberry-pi/frequency-management.adoc)
  and [legacy GPU memory](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/legacy_config_txt/memory.adoc).
- Pinned NTPsec [SHM driver](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/docs/driver_shm.adoc)
  and the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz).

## OPT-002: indoor antenna placement and SHM calibration

Evaluated on October 12, 2026. Indoor/window placement is a proposed scenario,
not a newly verified site observation. Obstruction, reflective surroundings
and some glazing can degrade reception; neither a particular serial delay nor
loss of valid time follows from placement alone. Establish actual reception
and receiver behavior before changing clock-selection policy.

The goal remains correct time with GPS/PPS preference when valid. Falling back
to accepted independent network sources during invalid GPS time is protective,
not an optimization failure. Both receivers share the antenna/splitter and
primary-supplied antenna power; an antenna move is a common physical change
that can affect both services. Review its scope, power/cable continuity,
expected service impact and restoration explicitly rather than treating it
as an isolated software experiment on the standby.

| Item | Disposition and reason | Placement |
| --- | --- | --- |
| OPT-002-01: window placement and small antenna moves | Assess actual sky visibility, obstructions/glazing, antenna mounting/orientation, interference and cable/splitter health. A small move may help, but two inches is not a guaranteed remedy. Compare candidate locations using reception and timing records over representative satellite geometry, not a single snapshot; preserve shared antenna power. | Phase 3 hardware acceptance; Phase 3A comparison for later moves |
| OPT-002-02: tos mindist 0.002 | Conditional selection experiment, not an indoor-GPS preset. The pinned default is 0.001 seconds; 0.002 doubles the global minimum distance to 2 ms. It affects selection/intersection and anticlockhop behavior for all sources, not just PPS jitter. A measured high-jitter association can justify investigation, but this does not restore invalid GPS data or repair multipath. Keep the reviewed baseline unless selection logs demonstrate a need. | Phase 3A; accepted host ntp.conf only after comparison |
| OPT-002-03: tos maxdist 1.5 | No new optimization: 1.5 seconds is already the pinned default synchronization-distance threshold. It is not a GPS fade timer or a guarantee of bridging loss of fix. Preserve validity/aging checks and accepted network fallback rather than increasing tolerances to retain a bad reference. | Phase 3 runtime configuration and loss/recovery acceptance |
| OPT-002-04: serial SHM calibration | Confirm that serial samples reach SHM unit 0 on each host. Record the protocol, message schedule, baud and GPSD timing behavior. With valid receiver time and PPS selected, measure the median signed unit 0 offset over settled windows. If the bias is repeatable, calculate the serial correction in seconds: `candidate time1 = current time1 − median residual offset`. For example, a −42 ms residual with `time1` at zero gives a candidate of +0.042 s. Record the reference and its uncertainty, the correction, and the median and 5th–95th percentile range before and after the trial. Evaluate PPS calibration separately. | Phase 3A; per-node host configuration if justified |
| OPT-002-06: center SHM offset using ntpq -p | Useful initial diagnosis, not sufficient calibration evidence. Serial offset is relative to the already disciplined system clock and may reflect UART/receiver message latency. A PPS-disciplined local clock can help compare the serial path, but it does not independently prove GPS/PPS UTC accuracy. Use sustained statistics, receiver time-validity/accuracy reports where available and an independent reference of known uncertainty for absolute claims. | Phase 3A measurement |
| OPT-002-07: gpsmon and four satellites above SNR 30 | Monitor through the reviewed running GPSD endpoint without opening the live UART independently or issuing receiver-control commands. Use observed versus used satellites, signal-strength units, geometry/fix status, UTC validity and reported time accuracy. Four satellites above 30 is a screening heuristic, not a universal timing/PPS criterion. Verify the exact M8 model/firmware and available timing mode; do not assume every M8 supports survey-in or needs a continuous 3D fix for valid time. | Phase 3 hardware/time acceptance; Phase 3A observation |
| OPT-002-08: logging versus immediate tuning | Establish the bounded measurement baseline defined in the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz) before calibration or selection changes. | Phase 3 baseline instrumentation; Phase 3A |

Use `/etc/ntp.conf`, the governed source-built runtime path, rather than the
proposal's distro-package `/etc/ntpsec/ntp.conf`. No numeric calibration, global
threshold change, receiver-mode change or antenna move is adopted by this
evaluation. Preserve GPS/PPS, leap/stratum and failover checks when comparing
any later candidate.

Primary evidence is the pinned NTPsec [tos documentation](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/docs/miscopt.adoc)
and the SHM driver above, plus pinned GPSD [gpsmon](https://gitlab.com/gpsd/gpsd/-/blob/1d622f5b2c7bf79fc117185be10048e7d4e73c66/man/gpsmon.adoc)
and [timing guidance](https://gitlab.com/gpsd/gpsd/-/blob/1d622f5b2c7bf79fc117185be10048e7d4e73c66/www/gpsd-time-service-howto.adoc).
Receiver-specific validity and timepulse behavior must be checked against the
identified module's u-blox documentation and actual configuration; generic
M8 or older LEA examples do not select a mode for this hardware.

## OPT-003: serial latency, scheduling and IRQ affinity

Evaluated on October 12, 2026. Establish a bound capture and actual configuration
before diagnosing the serial pipeline. Measure serial/coarse GPS timing and
PPS timing separately, then identify any driver or scheduling contribution.

| Item | Disposition and reason | Placement |
| --- | --- | --- |
| OPT-003-01: infer a kernel latency problem from serial jitter | Collect a timestamped baseline first: actual UART driver/device, receiver protocol/message schedule, baud, GPSD/SHM mappings, full ntpq association status, offsets over time and applied calibration. Receiver emission, serialization and sampling can contribute; a single serial jitter value does not identify the cause. | Phase 3 hardware/time baseline; Phase 3A diagnosis |
| OPT-003-02: setserial ttyAMA0 low_latency and rc.local | Reject the proposed 8250 explanation for the expected Pi PL011 path; verify the actual driver rather than assuming a device name. Upstream Linux 6.18 serial_core can retain the low_latency flag, but the inspected PL011 driver does not implement a special low_latency delivery path. A successful ioctl or displayed flag is not proof of improved timing. Check the actual Raspberry Pi kernel before any applicable experiment; do not add setserial or rc.local persistence on this basis. | Phase 3 UART identification; Phase 3A only if driver evidence justifies a trial |
| OPT-003-03: gpsd.service FIFO override | Reject this deployment target: the approved lifecycle is combined timeservice.service, not a separate gpsd.service. A scheduling policy on the combined supervisor can be inherited by GPSD, ntpd and helpers, unless explicitly reset or changed; it is not a GPSD-only adjustment. Any per-process/thread policy needs a separately reviewed lifecycle adaptation and observed effective scheduling. | Phase 3A, after baseline service acceptance |
| OPT-003-04: FIFO 45 and Nice=-20 guarantee instant processing | Unadopted experiment with no guaranteed latency or jitter result. FIFO can preempt normal runnable work but does not eliminate IRQ, I/O, locks or throttling delays and can starve other work. Nice is not the FIFO priority control. Inspect actual thread policy, privileges, RT limits/budget and built-in behavior: pinned GPSD attempts nice(-10) as root; NTPsec can request FIFO with -N/-P. Do not infer effective policy from a unit file alone or add arbitrary priority 45. | Phase 3A; explicit starvation/access recovery and measured benefit required |
| OPT-003-05: serial IRQ on CPU 2 adjacent to isolated CPU 3 | Conditional experiment, not a selected configuration. OPT-001 did not adopt CPU 3 isolation. CPU numbering does not establish an optimal cache placement; IRQ affinity does not pin GPSD/ntpd tasks or the separate GPIO PPS path. Identify the IRQ from the actual driver/sysfs mapping and counters, not a presumed tty name or IRQ 35. Check routability/shared users, allowed/effective affinity and any active irqbalance. Hex mask 4 denotes CPU 2; verify delivery and persistence without hard-coding a boot-dependent IRQ number. | Phase 3A |
| OPT-003-06: restart gpsd/ntpsec to clear SHM and compile calibration | Reject the commands for this source deployment. Use the reviewed combined service transaction if a restart is needed; do not activate competing stock units. Restarting does not prove SysV SHM resources were removed and is not a compilation step for ntp.conf. Do not delete/reset shared memory as an optimization; preserve ownership/state and define any recovery separately. | Phase 3 lifecycle; approved Phase 3A transaction if needed |
| OPT-003-11: next-day logging | Use the capture windows and acceptance limits in the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz). Logging and receiver access still require scoped approval. | Phase 3 baseline instrumentation; Phase 3A |

No serial flag, RT priority, CPU/IRQ placement, IPC reset
or restart is adopted. Inspect effective behavior before testing one justified
change; retain a conservative source-selection and restoration path.

Evidence: pinned NTPsec [priority options](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/ntpd/ntpd.c);
pinned GPSD [priority handling](https://gitlab.com/gpsd/gpsd/-/blob/1d622f5b2c7bf79fc117185be10048e7d4e73c66/gpsd/gpsd.c);
upstream Linux 6.18 [PL011](https://github.com/torvalds/linux/blob/v6.18/drivers/tty/serial/amba-pl011.c)
and [serial core](https://github.com/torvalds/linux/blob/v6.18/drivers/tty/serial/serial_core.c);
[IRQ affinity](https://www.kernel.org/doc/html/latest/core-api/irq/irq-affinity.html)
and systemd 257 [execution policy/inheritance](https://github.com/systemd/systemd/blob/v257/man/systemd.exec.xml).
Upstream Linux is comparison evidence; the actual 6.18.50+rpt-rpi-v8 driver,
configuration and effective runtime policy remain authoritative on the node.

## OPT-004: GPSD time-service HOWTO tuning

Evaluated on October 12, 2026 against GPSD 3.27.5, NTPsec 1.2.5 and the
Pi 4 UART/GPIO-PPS and Ethernet paths. Only applicable proposals are retained.
The HOWTO is guidance; the pinned applications and observed Raspberry Pi
kernel, driver and link state determine the supported controls.

| Item | Disposition and potential improvement | Placement |
| --- | --- | --- |
| OPT-004-01: GPSD continuous acquisition and kernel PPS | Baseline requirement already supported by timeservice=yes and pps-tools. Verify that GPSD continuously acquires without an interactive client, uses the observed kernel PPS device/API and exports fresh serial and PPS samples to the intended SHM units. Kernel capture avoids userspace wakeup delay in the PPS timestamp. Verify device access and privilege drop in the combined service; package presence alone does not prove kernel PPS use. | Phase 3 hardware/runtime acceptance |
| OPT-004-02: ntpviz measurement procedure | Use the comparison procedure in the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz) for approved tuning trials. | Phase 3 instrumentation; Phase 3A; maintenance |
| OPT-004-03: shorten PPS SHM polling | Worth testing after baseline acceptance. NTPsec's SHM driver supports minpoll/maxpoll down to 0, a one-second interval. Compare the accepted interval with shorter fixed intervals on the PPS association alone; serial and network polling are separate decisions. More frequent discipline updates may reduce offset/jitter but can worsen frequency stability. Select from matched results under the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz), not the smallest setting by default. | Phase 3A |
| OPT-004-04: ARP and network polling | Conditional network-path trial. Observe IPv4 ARP and IPv6 neighbour discovery for the actual next hop, including the gateway for routed upstreams, and correlate resolution with delay/offset spikes. Linux reachability ageing is not a fixed 60-second deletion deadline. If resolution is a measured cause, compare an agreed local-server polling profile; a maxpoll of 5 caps the interval at 32 seconds only with a compatible minpoll. Respect upstream rate policy and load. This cannot improve GPIO PPS capture. | Phase 3 network baseline; Phase 3A |
| OPT-004-05: thermal stability | Required cooling/power health is already in Phase 3. Correlate fan transitions, temperature and load with frequency wander, PPS timing and client error. Consider a supported, steadier fan policy only if it improves measured stability without overheating, undervoltage or excessive wear. Preserve the installed PoE HAT's safety controls; an optional policy must be rendered and accepted per node. | Phase 3 thermal acceptance; Phase 3A |
| OPT-004-06: power-saving and scheduling ticks | Conditional experiments, not mandatory boot settings. Governor tuning remains OPT-001-06. Assess nohz=off separately on the actual kernel; it disables idle tick suppression and may reduce wakeup variation while adding interrupts, power and heat. Verify kernel support, effective idle/tick behavior and workload, then compare PPS/client metrics and thermal stability with reboot restoration. Do not combine it with the CPU-isolation trial. | Phase 3A |
| OPT-004-07: IEEE 802.3az / EEE | High-priority network-latency candidate if supported and active. Inspect the observed Ethernet driver, host and switch-port EEE negotiation, LPI state, link errors and baseline client delay. Compare EEE enabled/disabled on one controlled link; wakeup latency is a plausible network timestamp effect. Evaluate host and switch controls separately and accept only repeatable benefit with link/access, power/thermal and reboot checks. Do not assume a supported feature is active. | Phase 3 network baseline; Phase 3A; switch changes owned by homelab-network |
| OPT-004-08: software-timestamped PTP | Technically applicable as an optional LAN service extension, deferred pending a client precision requirement. It may improve selected wired clients' synchronisation but does not improve the GPS/PPS input or ordinary NTP clients automatically. Verify software TX/RX timestamp support on both ends, network transport/domain, switch path and LinuxPTP provenance. Preserve NTPsec as the server's clock owner; any PTP-to-NTP SHM integration needs unique units and prevention of source feedback, competing clock servos and election loops. Define GPS-loss/holdover announcements, client failover and recovery before an architecture change or installation. | Separate architecture/network/client decision before Phase 3A implementation |

Start with the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz)
and thermal/link observation; prioritise PPS polling and
active EEE trials when their baselines justify them. ARP, governor and tick
changes require evidence of a relevant contribution. PTP remains an optional
extension, not a deployment prerequisite. No tuning values, new packages or
live changes are adopted by this review.

Evidence: the requested [GPSD HOWTO](https://github.com/ntpsec/gpsd/blob/master/www/gpsd-time-service-howto.adoc)
and the [pinned GPSD copy](https://gitlab.com/gpsd/gpsd/-/blob/1d622f5b2c7bf79fc117185be10048e7d4e73c66/www/gpsd-time-service-howto.adoc);
pinned NTPsec [SHM polling](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/docs/driver_shm.adoc),
the [statistics, retention and ntpviz policy](ntp-architecture-deployment-plan-v1.0.md#statistics-30-day-retention-and-ntpviz) and its pinned references;
Linux [ARP](https://man7.org/linux/man-pages/man7/arp.7.html),
[neighbour handling](https://github.com/torvalds/linux/blob/v6.18/net/core/neighbour.c),
[tick suppression](https://www.kernel.org/doc/html/latest/timers/no_hz.html)
and [GENET EEE controls](https://github.com/torvalds/linux/blob/v6.18/drivers/net/ethernet/broadcom/genet/bcmgenet.c);
[LinuxPTP configuration](https://www.linuxptp.org/documentation/ptp4l/).

## OPT-005: Uputronics u-blox M8 receiver tuning

Evaluated on October 12, 2026. These receiver settings apply independently
of the client time daemon. Evaluate them with the existing GPSD/NTPsec SHM
path; exact module, firmware and protocol support remain to be verified.

| Item | Disposition and potential improvement | Placement |
| --- | --- | --- |
| OPT-005-01: receiver identity and protocol version | Required before configuration. Capture MON-VER, module/HAT identity, supported GNSS and affected configuration blocks. Select ubxtool's protocol version from the receiver response, not a copied value of 18. Preserve UART 115200 and use the pinned GPSD tool with an explicitly selected device/endpoint. | Phase 3 receiver baseline; all receiver trials |
| OPT-005-02: NAV5 stationary dynamic model | Strong candidate for the fixed antenna. Model 2 assumes stationary operation and is intended for timing/static applications. Trial changing only the dynamic-model field, retaining existing fix mode, masks and other navigation settings. Compare receiver time validity/accuracy, PPS continuity and NTP/client metrics; a suitable model is not itself proof of improved UTC accuracy. | Phase 3A |
| OPT-005-03: PMS full power | Worth testing if the receiver is currently using power saving. CFG-PMS setup 0 selects full power on supporting firmware; protocol support starts at 18. Read the complete power configuration before/after because predefined setups can change multiple settings. Assess continuous tracking, PPS/SHM availability, time accuracy, power and heat. If already full power, retain it without a redundant trial. | Phase 3 receiver baseline; Phase 3A if needed |
| OPT-005-04: GNSS constellation selection | Conditional reception/timing experiment. Verify model/firmware capability, simultaneous-constellation and channel-allocation limits, antenna/filter bandwidth and actual used satellites. Compare supported combinations over representative sky conditions. Enabling Galileo or disabling GLONASS/SBAS is not a universal improvement; retain a working combination unless measured timing/availability improves. Any change disabling an active GNSS includes the manufacturer's cold-start recommendation and recovery window. | Phase 3A |
| OPT-005-05: NMEA 4.10 | Conditional protocol compatibility setting when Galileo/BeiDou NMEA reporting is used. It changes message representation, not enabled constellations or PPS precision. Verify support and existing format, then check GPSD parsing, UART message load, valid time and SHM freshness. Retain existing working UBX/NMEA output unless a reporting requirement justifies a change. | Phase 3 receiver/GPSD compatibility; Phase 3A with a constellation trial |
| OPT-005-06: ITFM interference monitor | Optional diagnostic improvement. Monitor supported UBX-MON-HW interference indicators and trial ITFM only where useful. Bind the active-antenna classification to the actual antenna/splitter path; it does not configure antenna power. The monitor needs a good initial fix and an interference baseline for interpretation. Measure detection usefulness and false alarms; enabling telemetry does not remove interference or establish better timing. | Phase 3A diagnostics; maintenance if adopted |
| OPT-005-07: TP5 antenna cable delay | Potential absolute PPS bias correction, not a serial-jitter adjustment. Derive the value from this installation's cable lengths/types, propagation data and splitter/RF-path delay, with uncertainty and independent timing validation where available. Treat each receiver branch separately. Read/merge the complete supported TP5 message, preserving pulse index, period, width, polarity, time grid, locked/unlocked behavior and other delays. Do not duplicate the same correction elsewhere. | Phase 3 PPS configuration; Phase 3A calibrated refinement |
| OPT-005-08: save and cold start | Required persistence/recovery procedure for adopted settings, not an optimization. Verify supported storage rather than assuming EEPROM. Read back actual values, test in volatile state where supported, and save only the accepted profile with the intended configuration/storage masks. Cold start is conditional on the changed settings and firmware guidance, particularly disabled GNSS; define PPS interruption, reacquisition and valid-time acceptance. Receiver configuration survives independently of the SD card, so rollback must restore the receiver as well. | Approved receiver transaction; Phase 3 reboot/persistence acceptance; maintenance |

Prioritise identity/configuration capture, then a stationary-model trial and
full-power trial where needed. Constellation selection and cable compensation
require additional reception/path evidence. No receiver command, setting or
persistent profile is adopted by this evaluation.

Proposal: [Uputronics M8 tuning guide](https://github.com/tiagofreire-pt/rpi_uputronics_stratum1_chrony/blob/main/steps/advanced_ublox_m8_tuning.md).
Authority: u-blox [M8 receiver/protocol manual, UBX-13003221 R28](https://content.u-blox.com/sites/default/files/products/documents/u-blox8-M8_ReceiverDescrProtSpec_UBX-13003221.pdf),
sections 4.2, 8.1, 13.4, 15.2/15.3, 19 and the applicable CFG messages;
pinned GPSD [ubxtool manual](https://gitlab.com/gpsd/gpsd/-/blob/1d622f5b2c7bf79fc117185be10048e7d4e73c66/man/ubxtool.adoc)
and [UBX command implementation](https://gitlab.com/gpsd/gpsd/-/blob/1d622f5b2c7bf79fc117185be10048e7d4e73c66/gps/ubx.py).

## OPT-006: applicable system tuning

Evaluated on October 12, 2026 for Pi 4/Trixie and the source-built
GPSD/NTPsec stack. Retain applicable proposals only; do not transfer another
board's settings or observed results. Existing UART/PPS mapping, GPU allocation,
daemon scheduling, thermal policy and PTP decisions remain in OPT-001,
OPT-003 and OPT-004 rather than duplicating those trials.

| Item | Disposition and potential improvement | Placement |
| --- | --- | --- |
| OPT-006-01: CPU/cache topology inspection | Useful input to an affinity experiment, not an optimization itself. Inspect CPU/cache topology and effective task/IRQ placement using available sysfs/tools first. hwloc is optional analysis tooling if its visualisation adds value; it is not a timing-stack dependency. Do not install it merely to confirm four cores. | Phase 3A baseline; OPT-003 affinity trials |
| OPT-006-02: Ethernet interrupt coalescing | Strong new network-latency candidate. Identify the actual driver/kernel and supported timer, frame-threshold and adaptive controls. Upstream Linux 6.18 GENET exposes RX delay, RX/TX frame thresholds and adaptive RX; RX timing is quantised in approximately 8.192-microsecond steps. Trial lower effective RX moderation against the accepted settings, with adaptive behavior controlled and readback verified. Reduced receive delay can increase IRQ/CPU load and disturb PPS scheduling; compare client offset/jitter, packet loss, PPS/SHM health and thermal behavior under idle and representative network load. | Phase 3 network baseline; Phase 3A |
| OPT-006-03: service and maintenance activity | Conditional housekeeping based on observed active work and measured load. Review dependencies before disabling an unused service. Preserve Avahi for required mDNS, supported networking/access, time-service supervision, mail/needrestart reporting, leap maintenance and security updates. If update activity causes a measured disturbance, review its schedule/resource policy within the maintenance lifecycle rather than permanently masking update services. | Phase 3 service acceptance; maintenance; Phase 3A comparison |
| OPT-006-04: swap and memory pressure | Retain a working memory policy until measurement justifies a change. The retained package manifest records rpi-swap and systemd-zram-generator; inspect actual swap devices, priorities, generator configuration and any disk backing/writeback. Compressed-RAM swap is different from SD-card swap. Correlate paging/compression, memory pressure, disk I/O and OOM events with timing under operational and build/maintenance load. Review disk-backed changes separately; disabling all swap can trade latency for killed services without any benefit when swap is idle. | Phase 3 memory/storage baseline; Phase 3A if pressure is observed |
| OPT-006-05: onboard audio | Optional headless housekeeping only when the audio device/services are actually enabled and unused. A supported dtparam=audio=off setting may remove unused resources; no timing benefit is assumed for an inactive audio path. Verify console/recovery requirements and observed interrupts/load, then measure any claimed benefit and retain exact boot restoration. | Phase 3 hardware profile; Phase 3A if justified |
| OPT-006-06: panic reboot timeout | Availability/recovery proposal, not precision tuning. A positive kernel.panic value schedules reboot after a kernel panic; it does not recover every hang. Consider only after boot/access recovery, peer service and shared-antenna power continuity are proven. Choose the delay with crash-evidence retention, watchdog policy and boot-loop/manual-recovery controls; do not adopt an arbitrary ten-second delay. | Phase 3 recovery acceptance; maintenance/reliability |

Prioritise a measured coalescing trial after network/time baseline acceptance.
Service and memory-policy changes need evidence of active interference; audio
and topology tooling are optional housekeeping. No new package, boot setting,
service disablement, memory policy or recovery timeout is adopted here.

Proposal: [advanced system tuning guide](https://github.com/tiagofreire-pt/rpi_uputronics_stratum1_chrony/blob/main/steps/advanced_system_tuning.md).
Evidence: Linux 6.18 [GENET coalescing implementation](https://github.com/torvalds/linux/blob/v6.18/drivers/net/ethernet/broadcom/genet/bcmgenet.c),
kernel [zram behavior](https://www.kernel.org/doc/html/latest/admin-guide/blockdev/zram.html)
and [panic policy](https://www.kernel.org/doc/html/latest/admin-guide/sysctl/kernel.html#panic),
[zram-generator configuration](https://github.com/systemd/zram-generator/blob/v1.2.1/man/zram-generator.conf.md)
and systemd 257 [timer scheduling](https://github.com/systemd/systemd/blob/v257/man/systemd.timer.xml).
The actual Raspberry Pi kernel, effective units and generated swap state
remain authoritative on the target.

## OPT-007: public NTS upstreams for Arlington, Texas

Evaluated on October 12, 2026 for the operator's Arlington, Texas location.
Public NTS upstreams provide authenticated network sanity/fallback references
alongside the existing GPS/PPS profile. Provider documentation establishes
candidates, not local performance or accepted live associations.

| Candidate | Provider evidence and disposition |
| --- | --- |
| time.cloudflare.com | Cloudflare documents public NTS and global anycast. First candidate for a local-path trial; routing from the actual ISP determines the endpoint and delay. DFW delivery, lowest latency and superior reliability are not established by the anycast claim. |
| ohio.time.system76.com | System76 currently lists this as a public NTS service. US regional comparison candidate; accept from actual NTP delay, offset/jitter, availability and authenticated traffic. |
| oregon.time.system76.com | System76 currently lists this as a public NTS service. Regional/path comparison alternative to Ohio; both share one operator and do not establish independent-provider diversity. |

| Item | Disposition and potential improvement | Placement |
| --- | --- | --- |
| OPT-007-01: locality and ranking | Compare from each NTP node's actual egress path, separately for advertised IPv4/IPv6 service. Measure authenticated NTP delay distributions, offset/jitter, dispersion, loss and availability across representative windows. Geographic names or TLS connection times alone cannot rank time-transfer quality or establish one-way path symmetry. Preserve DNS/route and provider identity with the comparison. | Phase 3 upstream/network acceptance; Phase 3A refinement |
| OPT-007-02: correct NTS configuration | Use provider-confirmed FQDNs with NTPsec's server hostname nts syntax and normal certificate validation. NTS-KE normally uses TCP 4460; time packets use the negotiated NTP destination/port, normally UDP 123. The key-exchange port is not the NTP data port. Keep poll settings in the separately reviewed source profile; no geographic claim justifies a fixed poll ceiling. | Phase 3 runtime configuration and network policy |
| OPT-007-03: trustworthy selection and diversity | Compare operator, network/path and timing-reference dependencies as well as delay. Keep a compatible UTC/leap policy and independently useful sanity sources; NTS authenticates the sender and packets, not the correctness of its clock or network path. Multiple System76 regions or multiple Cloudflare addresses do not count as multiple independent operators. Define the final set and GPS/PPS-loss behavior in the accepted host profile. | Phase 3 source-selection acceptance; maintenance |
| OPT-007-04: authentication and reachability | Require valid hostname/chain/time checks, successful NTS-KE/cookies and sustained authenticated NTP replies for every chosen association. A completed TLS handshake alone is insufficient. Confirm CA store, sane RTC/system time, DNS and egress, including NTP-node exceptions to any UDP 123 redirection and negotiated destinations. Do not bypass validation or silently replace an NTS source with unauthenticated NTP to pass acceptance. | Phase 3; Phase 6 network policy; Phase 8 end-to-end checks |
| OPT-007-05: maintained provider list | Recheck provider service/access policy, DNS, certificate renewal, leap behavior and measured path quality during maintenance. Retain only verified candidates in the rendered configuration; community lists are discovery leads, not operational acceptance. Provider withdrawal or changed behavior requires a reviewed replacement and regression checks. | Installation assets after profile selection; maintenance |

These three names are a provisional shortlist, not a final geographically
optimised or independently diversified profile. No upstream configuration,
network allowance, provider probe from an NTP node or source-selection change
was executed or adopted by this review.

Evidence: Cloudflare [NTS documentation](https://developers.cloudflare.com/time-services/nts/)
and [anycast NTP service](https://developers.cloudflare.com/time-services/ntp/);
System76's [provider-maintained endpoint list](https://system76.com/time/);
pinned NTPsec [NTS client configuration and verification](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/docs/NTS-QuickStart.adoc),
[NTS options](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/docs/includes/nts-commands.adoc)
and [ntpq diagnostics](https://gitlab.com/ntpsec/ntpsec/-/blob/42b5703303c8c7e6513f3a119cfab670924dd7be/docs/includes/ntpq-body.adoc).
