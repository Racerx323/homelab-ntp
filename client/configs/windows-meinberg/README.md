# Meinberg NTP on Windows

Use the [fleet configuration](ntp.conf) on clients with the
[Meinberg NTP package](https://www.meinbergglobal.com/english/sw/ntp.htm#ntp_stable)
already installed. From the repository root, open Windows PowerShell 5.1
as Administrator and preview the change.

```powershell
.\client\scripts\Install-MeinbergNtpConfig.ps1 -WhatIf
```

Check the service, account, and active configuration path in the output.
A standard installation uses `C:\Program Files (x86)\NTP\etc\ntp.conf`.
The installer reads the service's explicit configuration argument. If it is
missing or ambiguous, resolve the active file before deploying. The installer
adjusts the drift and leap file paths to the detected NTP installation.

Apply the configuration with the same command, omitting `-WhatIf`.

```powershell
.\client\scripts\Install-MeinbergNtpConfig.ps1
```

The installer prepares `C:\ProgramData\Meinberg\NTP\Logs` for the service
account and prints the path of the verified backup when it replaces the
configuration. A running service restarts and must append to `ntp.log` within
30 seconds of startup. An activation failure triggers configuration recovery
and reports whether the service returned to Running. The log directory and
its permissions are retained. A stopped service stays stopped.

After startup, run `ntpq -pn` from the installation's `bin` directory
(use `.\ntpq.exe -pn` in PowerShell). Check that reach becomes nonzero for
both fleet peers and that one gains the `*` marker after synchronization.
Repeat installer runs skip the backup and restart when the file and
permissions already match.
