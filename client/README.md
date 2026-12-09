# Fleet NTP clients

Windows clients running Meinberg NTP use the fleet NTPsec servers
`ntp1.local.theama.co` and `ntp.local.theama.co`.

Follow the [Windows installation guide](configs/windows-meinberg/README.md)
to preview and apply the fleet settings, then verify synchronization with
both servers.

- [Fleet ntp.conf](configs/windows-meinberg/ntp.conf) defines time sources,
  access restrictions, and logging.
- [PowerShell installer](scripts/Install-MeinbergNtpConfig.ps1) applies the
  configuration to an existing Meinberg installation and verifies startup
  logging when it restarts the service.
