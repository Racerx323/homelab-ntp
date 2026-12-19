# NTPsec fleet deployment

`scripts/clockmaker.py` is the master source lifecycle interface. It provides
`prepare`, `preflight`, `build`, `update`, `configure`, `inspect`, `install` and
`rollback`, plus `apply-configuration`, `activate`, `prove-recovery`, `check-client`,
`accept-service`, `recover-service` and `restore-service`. Fresh profile preparation, configuration staging and source-file
installation need no previous pilot operation. Existing aliases still work.

Local qualification covers two independent host profiles, input drift and
isolated file installation, configuration, activation and recovery. Native source builds on a second machine,
service activation, boot persistence and hardware acceptance are **not established**
by these tests. Use the fresh service lifecycle below; historical activation wrappers are retained
for their existing callers and are not fresh-install prerequisites.

## Documentation by task

| Task | Canonical document |
| --- | --- |
| Invoke clockmaker and understand its inputs | This README and the CLI command reference below |
| Find the configuration for either production host | [Configuration by host](configs/README.md) |
| Commission a fresh host, including foundation/owner handoffs | [Fleet qualification](docs/FLEET-QUALIFICATION.md) |
| Operate, diagnose, maintain or recover an installed service | [Operations](docs/OPERATIONS.md) |
| Understand topology, ownership and acceptance requirements | [Architecture plan](docs/ntp-architecture-deployment-plan-v1.0.md) |
| Find current state, one next action and open obligations | [Production readiness](docs/PRODUCTION-READINESS.md) |
| Operate the accepted dashboard and its approved P1–P6 policies | [Permanent ntpviz](ntpviz/PERMANENT.md) |
| Consider optional tuning without reopening accepted settings | [Future optimizations](docs/FUTURE-OPTIMIZATIONS.md) |
| Trace a dated decision or deployment result | [HISTORY](HISTORY.md) and its original outcome links |

Historical operations, completed preparation and approved observation contracts
remain for provenance. They are labelled at their entrypoints and must not be
used as fresh-install prerequisites or authorization to replay. The supported
fresh-host first-start/recovery path still has open qualification work; reorganized
documentation does not close it. Foundation and other fleet packages stay with
their owning repositories.

## Fresh source lifecycle

Follow the [fleet commissioning sequence](docs/FLEET-QUALIFICATION.md#execution-sequence-after-approval)
for fresh installation, receiver pairing and configuration. The install receipt
and protected backup support `rollback --input RECEIPT --sha256 RECEIPT_SHA`.
For an update, install preflight and installation also require
`--previous RELEASE --previous-sha256 SHA`.

Preparation and staging outputs must not already exist. Preflight does not grant
authorization or suppress execution-time checks. Build logs and installation
journals remain after failure; partial installation requires state inspection
before recovery. Fleet baseline applications are not installed by these modes.

`inspect --input RELEASE --sha256 SHA` verifies the files currently installed
against that release, whether it was a fresh install or an update. Use the old
installed manifest before an update and the new manifest afterward. It rejects
missing or changed files and reports expected/observed records. It does not
establish daemon health or create installation preflight state. The legacy
`inspect --previous ... --previous-sha256 ...` form retains predecessor snapshot
semantics; prefer `preflight --for install` for that purpose. Adding predecessor
arguments to a post-install check is wrong: the predecessor files are no longer
the expected installed state.

## Fresh configuration and service lifecycle

These modes implement the Raspberry Pi UART/PPS platform currently supported by
`timeservice.py`: `/dev/serial0`, `/dev/pps0`, and the runtime paths below.
They do not provision accounts, hardware overlays, networking or fleet packages.
The target needs a non-root NTP user/group, systemd, the installed release from
fresh preparation (including the declared fleet helpers), and an inactive/disabled
`timeservice.service`. Conflicting time/GPSD services and sockets must be inactive.
The supported bootstrap is `systemd-timesyncd.service`, enabled or disabled and
active or inactive. Other baselines fail preflight for explicit adaptation.

Extend the configuration profile with `leapfile: {"path": "leap-seconds.list",
"sha256": "..."}`. Supply an unexpired file; no download occurs. The NTP config
must declare `/var/lib/ntpsec/drift/ntp.drift`, `/var/log/ntpstats/`, and
`/var/lib/ntpsec/leap-seconds.list`. Includes are unsupported. The timeservice
configuration must pass the supervisor's startup-gate and daemon-argument
validation, including the explicit non-root `ntpd -u USER:GROUP` account.

Create a service profile using the following schema. Paths are relative to this
profile; replace the example identity, addresses, hashes and health criteria with
reviewed host inputs, including observed credentials (real, effective, saved and
filesystem IDs). `peers` must contain the two mapped SHM names and three NTS
association names. Declare the independent client hostname and source addresses.
Health bounds are 90–1800 seconds, at least three samples at least 30 seconds
apart, offset at most 5 ms and jitter at most 1 ms.

```json
{
  "schema": 1,
  "hostname": "ntp-west.example.test",
  "release": {"path": "candidate/release.json", "sha256": "..."},
  "configuration": {"path": "configuration-profile.json", "sha256": "..."},
  "health": {
    "timeout_seconds": 300,
    "interval_seconds": 30,
    "consecutive_samples": 3,
    "offset_ms": 5,
    "jitter_ms": 1,
    "peers": ["SHM(0)", "SHM(1)", "nts-a.example.test", "nts-b.example.test", "nts-c.example.test"],
    "credentials": {
      "gpsd": {"uid": [0, 0, 0, 0], "gid": [0, 0, 0, 0]},
      "ntpd": {"uid": [123, 123, 123, 123], "gid": [123, 123, 123, 123]}
    },
    "ipv4": "192.0.2.51",
    "ipv6": "2001:db8::51"
  },
  "client": {"hostname": "client.example.test", "ipv4": "192.0.2.10", "ipv6": "2001:db8::10"}
}
```

For each phase, retain root preflight JSON in `STATE`, calculate its SHA-256,
and pass it unchanged to execution:

```text
clockmaker.py preflight --for apply-configuration --input SERVICE --sha256 SHA
clockmaker.py apply-configuration --input SERVICE --sha256 SHA --state STATE --state-sha256 STATE_SHA --journal NEW_JOURNAL
clockmaker.py preflight --for activate --input SERVICE --sha256 SHA
clockmaker.py activate --input SERVICE --sha256 SHA --state STATE --state-sha256 STATE_SHA --journal ANOTHER_NEW_JOURNAL
```

Preflight and execution share identity, release/configuration, device, directory,
service-state and native unit-parser checks. Each journal must be new with a
protected root-owned parent. Application backs up replaced files, installs the
four configuration files atomically, creates runtime directories with explicit
ownership, reloads systemd and leaves the service inactive. It leaves bootstrap
time service unchanged.

The fleet input generator now selects PPS-first acquisition when local drift is
absent and ordinary all-source startup when a usable numeric drift file is
present. It preserves that file; neither presence nor local qualification proves
convergence. See [first-start commissioning](docs/FLEET-QUALIFICATION.md#first-start-commissioning-status).
For an installed release needing the corrected startup helpers, stage them with
`refresh-cli --include-startup`; publish through the existing update path, without
rebuilding GPSD/NTPsec. This refresh includes the supervisor, PPS and SHM lifecycle
sources and compiles the small native SHM metadata helper on the build host.
See [SHM access and failure retention](docs/FLEET-QUALIFICATION.md#shm-access-and-persistent-startup-evidence).

Use `preflight --for prove-recovery` followed by `prove-recovery` with the normal
service/state/journal arguments for an explicitly approved expiry trial. It
returns with the native guard armed, without precision acceptance or a client
challenge. Observe actual timer expiry and restoration before a separate intended
activation; see [recovery](docs/FLEET-QUALIFICATION.md#recovery-and-interruptions).

Activation first arms a root-owned systemd recovery timer, stops bootstrap time,
then starts the supervised GPSD/NTP pair. Consecutive samples require the same
unrestarted invocation, exact daemon credentials, both refclocks reachable,
PPS selection, three authenticated/reachable NTS associations with cookies,
leap zero, stratum one, declared precision limits, local dual-stack UDP replies
and no new service/Avahi error-priority entries. Journal parsing is shared with
preflight. Failure retains output and restores the prior state.

A healthy trial returns `awaiting_acceptance`, leaving startup disabled and the
recovery timer armed. Transfer its `client-challenge.json` through the approved
operator channel to the declared independent client. On that client, use the
same pinned checkout/helper and capture JSON stdout and stderr separately:

```text
clockmaker.py check-client --input CHALLENGE --sha256 CHALLENGE_SHA
```

This performs native IPv4/IPv6 PPS/stratum-1 requests, administrative-query denial
and mDNS checks. It binds actual client source addresses, target boot/invocation,
a per-trial nonce and checker hash. Return the result through the approved
operator channel; a digest binds the record, not an independent cryptographic
attestation of who ran it. Do not hand-author an acceptance result.

On the target, within 120 seconds of the client measurement and before the
45-minute activation deadline, with at least five minutes remaining for commit/recovery:

```text
clockmaker.py accept-service --input JOURNAL/recovery.json --sha256 PLAN_SHA --client-result RESULT --client-result-sha256 RESULT_SHA
```

Acceptance rejects stale/mismatched results or missing recovery protection,
rechecks release/configuration and native health, then disables bootstrap startup
and enables timeservice. It writes `active_enabled` before cancelling the timer;
a racing timer cannot undo that committed state. This is bounded acceptance,
not proof of reboot persistence, independent UTC accuracy or sustained stability.

The 2700-second activation transient systemd timer runs a protected current-run copy of the
recovery code independently of the SSH/controller process. It also protects
configuration application until that phase completes. It survives controller
exit/SIGKILL, but not reboot or power loss. Recovery serializes against controller
operations with a bounded 90-second lock wait and a 300-second native service
limit. A wedged host or failed native recovery still requires console access.
Timer cleanup failures remain visible; terminal state prevents a late callback
from undoing completed work. There are no notification sends or automatic retries.

For an incomplete same-boot attempt, inspect retained state and use:

```text
clockmaker.py recover-service --input JOURNAL/recovery.json --sha256 PLAN_SHA
```

For intentional reversal of a completed activation or configuration application:

```text
clockmaker.py restore-service --input JOURNAL/recovery.json --sha256 PLAN_SHA
```

Restore activation first, then configuration, then source files if returning the
entire install to baseline. Completed restoration records a separate request and
preserves `completion.json`; interrupted restoration resumes through
`recover-service`. Completed restoration is operator-driven, not a new automatic
trial; retain attendance until it finishes. Both refuse changed boots, corrupt
backups and unrelated file drift. Runtime data is retained. A restored bootstrap
service is not proof of restored precision NTP. `expire-service` is the timer's
internal callback, not an operator retry command.

Source `rollback` supports both completed installs and partial installs whose
pre-mutation backups were completed. It accepts only original or intended files,
so interruption between replacement and progress recording is recoverable.
Interrupted rollback can resume using the same receipt; completed rollback cannot
be replayed. No service configuration is implicitly reversed. Assess state after
reboot before any recovery. Historical pilot evidence is never an input.

## Contract and ownership

Inputs: clean checkout, declared release artifacts, host/platform inventory and
current target observations. Outputs: installed configuration/service, health
results, installed-state manifest and deployment/recovery records. Artifact cache
and output paths must be caller-selected; no historical `.local-evidence` tree
is required. Updates may consume the installed-state manifest and their own backup.

Base OS maintenance, Webmin, watchdog and needrestart are fleet prerequisites
owned by `homelab-server-configs`. Munin is owned by
`homelab-monitoring-observability`; DNS and networking retain their own owners.
Clockmaker checks explicit prerequisite contracts rather than installing those
applications. NTP-specific reporting and metrics integration remain relevant.

## Installer and support entrypoints

| Task | Entrypoint |
| --- | --- |
| Build, install, start or recover an NTP node | Follow [Fleet Qualification](docs/FLEET-QUALIFICATION.md). It identifies the inputs for `prepare-fleet-inputs.py` and the ordered `clockmaker.py` commands, including RTC commissioning. |
| Maintain either production host | Use [Operations](docs/OPERATIONS.md) and [base OS maintenance](docs/BASE-OS-MAINTENANCE.md). Foundation owns package updates, Webmin and needrestart. |
| Verify NTP and monitoring after maintenance | Follow [post-maintenance checks](docs/OPERATIONS.md#after-maintenance). The monitoring owner consumes the NTP statistics inspector; the watchdog owner consumes the node, watchdog and cutover inspectors. |
| Diagnose NTS transport | The [network owner](../../homelab-network/Ubiquiti/ntp-ipv6/prepare.py) prepares the diagnostic. Its runner loads cutover inspection, protected staging and foundation transport code from this checkout. |
| Investigate an earlier commissioning attempt | See [deployment history](HISTORY.md) for the outcome and original evidence. |

## Implementation sequence and acceptance

Use [Fleet Qualification](docs/FLEET-QUALIFICATION.md#commissioning-lessons-and-owner-handoffs)
for the ordered handoffs, the [governing plan](docs/ntp-architecture-deployment-plan-v1.0.md#replacement-commissioning-and-acceptance)
for acceptance criteria, and [readiness](docs/PRODUCTION-READINESS.md) for host results
and P4-W-031. Both hosts reached production. The replacement completed the
sequence across several releases.

The independent client runs on the explicitly named Linux host with Python 3
and working dual-stack/mDNS paths; it does not need the server's Debian 13/aarch64
platform. Check actual probe capabilities before activation. The current checker
is not a native Windows implementation; WSL multicast failure cannot establish
absence of discovery. Configuration-only recovery retains its 1800-second bound.

### Native fresh-host input preparation

`prepare-fleet-inputs.py` renders host and service profiles from a digest-bound
policy and current package, Python and account observations. After installation,
`clockmaker.py observe-pairing` measures actual GPSD serial/PPS mapping and
credentials in a bounded native unit. Neither helper imports pilot records. See
[the fleet sequence](docs/FLEET-QUALIFICATION.md#native-input-rendering-and-pairing-discovery)
for ordering, protection and cleanup. Local qualification does not establish
fresh-host activation, recovery or reboot acceptance.

The observation tests need local IPv4 and IPv6 loopback sockets. Keep
test logs private independently of the suite’s file mask. The rejection
test sets the public directory mode explicitly inside its temporary tree.
A denied local socket leaves that test unverified.

### Optional observation replay

Run `python3 -I -B ntpsec/tests/test_service_observation.py` from the repository
root. Set `OBS09_RETAINED_RUN` and `OBS09_RETAINED_BUNDLE` to replay a complete
historical capture and its frozen inputs. Set `OBS09_NATIVE_IMAGE` to the local
Munin validation image to exercise the native parser using network-disabled
Podman. The ordinary suite runs the portable checks without private captures.
