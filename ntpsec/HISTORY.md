# NTPsec deployment history

Use [production readiness](docs/PRODUCTION-READINESS.md) for current state.
The [complete commissioning record](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md) preserves the original
decisions, failures, observations and evidence references through December 8.
For offline access from a full clone, run
`git show d6b4a8353b7e12d38cbeb13b2254e16f94612f70:ntpsec/HISTORY.md`.
Use the same revision for retired source. Historical approvals are spent.

## December 25 retirement

The October 14 Windows capture confirmed native discovery after the WSL
observation missed replies. Retired the paired capture, comparison and
diagnostic tools with their tests. Keep the client protocol checker and
its PTR, SRV and address tests. The release checker ledger supersedes
the W-018 transport prompt. The existing OBS09_RETAINED_RUN and
OBS09_RETAINED_BUNDLE replay has no equivalent in the pairing tool. Keep the OBS-09 reader for retained-run
verification and Clockmaker's observer for live device pairing.

## December 8 — commissioning controller retirement

Fresh commissioning uses [Clockmaker and the fleet procedure](docs/FLEET-QUALIFICATION.md).
The October RTC, mail, Webmin, package elevation, base OS update, pre-rebuild,
source build and service-monitor controllers have been retired from new use.
The RTC worker and postboot verification, maintenance producers, observation
checks and network/watchdog diagnostic dependencies continue to have callers.
The network owner's legacy NTS review binds the checkout's Python file digests.
Reconstruct a consumed review from its approved source revision when investigating it.

Completed phase proposals, observation reviews and the earlier readiness snapshot are available in the [December 8 project tree](https://github.com/Racerx323/homelab-ntp/tree/1391a5b7ef3082b1efc27768c49424ab21d6f134/ntpsec/docs). Use the [fleet guide](docs/FLEET-QUALIFICATION.md) for installation and [readiness](docs/PRODUCTION-READINESS.md) for current host status.

## Phase 8 host evidence reconciliation, December 6

[Original outcome and supporting evidence](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md#phase-8-host-evidence-reconciliation-december-6).

### Phase 8 inventory comparison

[Original outcome and supporting evidence](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md#phase-8-inventory-comparison).

### Phase 3A tuning disposition by host

[Original outcome and supporting evidence](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md#phase-3a-tuning-disposition-by-host).

### Replacement RTC evidence

[Original outcome and supporting evidence](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md#replacement-rtc-evidence).

### October 13: receiver identity and runtime inputs accepted

[Original outcome and supporting evidence](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md#october-13-receiver-identity-and-runtime-inputs-accepted).
