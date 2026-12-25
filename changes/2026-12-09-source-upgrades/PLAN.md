# Fleet source upgrades

AC-001. Each host discovers stable GPSD and NTPsec releases and compares its compiled SHM helper with the fleet source. Verify dry-run output and error handling.

AC-002. Weekly notifications reach the saved fleet Apprise destination. Verify duplicate suppression locally and confirm one authorized delivery and one scheduled check per host.

AC-003. A workstation operator previews and approves one native candidate. Verify predecessor binding, peer continuity, rollback and independent client acceptance. Live installation needs a separately approved candidate.

## W-018 activation proposal

Scope is release notification only. Keep GPSD, NTPsec, time service,
routing, receiver state and Monday timer cadence untouched. No live
approval or execution bundle exists yet.

1. Freeze the [locally tested checker](RESULT.md#w-018-offline-qualification),
   service, timer and installer against the reviewed checkout. Use the
   [registry and pair procedure](../../../homelab-notification/apprise-api/docs/FLEET_SENDERS.md#add-a-sender).
   Verify trusted SSH, hostname, current boot, idle checker, history,
   outstanding delivery, rollback files, DNS and CA trust. Avoid Monday
   09:00–10:00 Chicago and pending catch-up. Reconcile source address
   at each proxy. Verify peer health and independent operator access.
2. Prepare an inactive pair per host. Stage only the protected password
   at its sender and the separate verifier at each edge. Never pool
   accounts. Test the complete successor fragment against absent, wrong
   and crossed credentials, wrong methods, paths and sources. Preserve
   all existing senders. Review both Caddy releases and recovery under
   the HA lifecycle before selecting a serving change.
3. Stage inactive verifiers for .51 then .50 on both proxies.
   Use the existing primary-first replacement procedure for the route
   with the hash-bound staged publisher. Confirm separate preparation
   and exposure in the payload. The installed default lacks this split.
   Verify A before exposure, then B and the VIP. Stop if early replication
   is possible. Reserve standby-first order for platform maintenance. Verify both
   proxy routes, VIP and backend health before activating j2-svntp1,
   then j2-svntp only after first-host acceptance. Allow 30 attended
   minutes per sender with ten reserved for recovery. Hold its timer
   during substitution. Verify manifest, service credential isolation
   and dry run. Require one authorized labeled delivery per host to
   existing Pushover, Discord and email destinations. Confirm once on
   each, preserve history and verify timer restoration.
4. Stop for drift, unexpected boot, wrong origin, service failure,
   ambiguous delivery or approaching recovery reserve. Preserve pending
   markers. No retry after POST until reconciled. Restore prior checker,
   service and timer together only under approved recovery. Keep working
   proxy routes until no dependent sender needs them. No automatic HTTP
   fallback. Follow the first scheduled result and rescan before W-034
   release. No permission to disable port 8000 follows from these checks.
