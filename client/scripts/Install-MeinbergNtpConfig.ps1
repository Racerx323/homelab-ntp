#requires -Version 5.1
#requires -RunAsAdministrator
[CmdletBinding(SupportsShouldProcess)]
param()

$ErrorActionPreference = 'Stop'

function Get-NtpConfigPath([string]$Arguments) {
    # Accept conventional Windows service arguments, including quoted paths.
    $tokens = [regex]::Matches($Arguments, '(?:[^\s"]+|"[^"]*")+')
    if (($Arguments -replace '[^"]', '').Length % 2) { throw 'Unbalanced quotes in the service command.' }
    $paths = @()
    for ($i = 0; $i -lt $tokens.Count; $i++) {
        $arg = $tokens[$i].Value.Replace('"', '')
        if ($arg -cmatch '^(?:-l|--logfile(?:=|$))') {
            throw 'Service command overrides logfile. Reconcile it before applying the standard.'
        }
        if ($arg -cin @('-c', '--configfile')) {
            if (++$i -ge $tokens.Count) { throw 'Missing service configuration path.' }
            $paths += $tokens[$i].Value.Replace('"', '')
        } elseif ($arg -cmatch '^(?:-c|--configfile=)(.+)$') {
            $paths += $Matches[1]
        } elseif ($arg -cmatch '^-[^-].*[cl]') {
            throw "Ambiguous combined service option: $arg"
        }
    }
    if ($paths.Count -eq 0) {
        throw 'Service has no explicit -c path. Confirm its active file and configure an explicit path before retrying.'
    }
    if ($paths.Count -ne 1 -or $paths[0] -notmatch '^[A-Z]:[\\/]' -or $paths[0].Contains('%')) {
        throw 'Expected one absolute local configuration path in the service command.'
    }
    return [IO.Path]::GetFullPath($paths[0])
}

function Set-NtpServiceState($Controller, [string]$State) {
    $Controller.Refresh()
    if ($Controller.Status -ne $State) {
        if ($State -eq 'Stopped') { $Controller.Stop() } else { $Controller.Start() }
        $Controller.WaitForStatus($State, [TimeSpan]::FromSeconds(30))
    }
}

$services = @(Get-CimInstance Win32_Service | Where-Object { $_.PathName -match '(?i)[\\/]ntpd\.exe(?:"|\s|$)' })
if ($services.Count -ne 1) { throw "Expected one installed ntpd.exe service. Found $($services.Count)." }
$service = $services[0]
if ($service.PathName -notmatch '^\s*(?:"(?<exe>[A-Z]:\\[^"]+\\bin\\ntpd\.exe)"|(?<exe>[A-Z]:\\[^\s"]+\\bin\\ntpd\.exe))(?<args>\s.*|$)') {
    throw "Cannot identify an unambiguous Meinberg bin\ntpd.exe installation in $($service.PathName)"
}
$exe = Get-Item -LiteralPath $Matches.exe
$arguments = $Matches.args
$installRoot = $exe.Directory.Parent.FullName
$configPath = Get-NtpConfigPath $arguments
if (-not [IO.File]::Exists($configPath)) { throw "Active configuration missing: $configPath" }
if ($service.State -notin @('Running', 'Stopped')) { throw "Service state is $($service.State). Retry when stable." }
$wasRunning = $service.State -eq 'Running'
$controller = Get-Service -Name $service.Name

$template = Join-Path $PSScriptRoot '..\configs\windows-meinberg\ntp.conf'
$configText = [IO.File]::ReadAllText($template).Replace('C:/Program Files (x86)/NTP/', ($installRoot.Replace('\', '/') + '/'))
$configText = $configText -replace '\r?\n', "`r`n"
$encoding = [Text.UTF8Encoding]::new($false)
$sha = [Security.Cryptography.SHA256]::Create()
try { $desiredHash = [BitConverter]::ToString($sha.ComputeHash($encoding.GetBytes($configText))).Replace('-', '') }
finally { $sha.Dispose() }
$originalHash = (Get-FileHash -LiteralPath $configPath).Hash
$configChanged = $desiredHash -ne $originalHash

$account = $service.StartName
$sid = switch -Regex ($account) {
    '^LocalSystem$' { [Security.Principal.SecurityIdentifier]::new('S-1-5-18'); break }
    '^NT AUTHORITY\\Local\s?Service$' { [Security.Principal.SecurityIdentifier]::new('S-1-5-19'); break }
    '^NT AUTHORITY\\Network\s?Service$' { [Security.Principal.SecurityIdentifier]::new('S-1-5-20'); break }
    default {
        $name = $account -replace '^\.\\', "$env:COMPUTERNAME\"
        [Security.Principal.NTAccount]::new($name).Translate([Security.Principal.SecurityIdentifier])
    }
}

$logDir = 'C:\ProgramData\Meinberg\NTP\Logs'
$log = Join-Path $logDir 'ntp.log'
# Refuse redirected or user-owned log paths before an elevated service uses them.
$trustedOwners = @('S-1-5-18', 'S-1-5-32-544', $sid.Value, [Security.Principal.WindowsIdentity]::GetCurrent().User.Value)
foreach ($path in @('C:\ProgramData\Meinberg', 'C:\ProgramData\Meinberg\NTP', $logDir, $log)) {
    if (Test-Path -LiteralPath $path) {
        $item = Get-Item -LiteralPath $path -Force
        if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -or
            $item.PSIsContainer -ne ($path -ne $log) -or
            (Get-Acl -LiteralPath $path).GetOwner([Security.Principal.SecurityIdentifier]).Value -notin $trustedOwners) {
            throw "Unexpected log path type or owner: $path"
        }
    }
}
$rule = [Security.AccessControl.FileSystemAccessRule]::new($sid, 'Modify', 'ContainerInherit, ObjectInherit', 'None', 'Allow')
$needsGrant = $true
if ([IO.Directory]::Exists($logDir)) {
    $acl = Get-Acl -LiteralPath $logDir
    foreach ($ace in $acl.GetAccessRules($true, $true, [Security.Principal.SecurityIdentifier])) {
        if ($ace.IdentityReference -eq $sid -and $ace.AccessControlType -eq 'Allow' -and
            ($ace.FileSystemRights -band $rule.FileSystemRights) -eq $rule.FileSystemRights -and
            $ace.InheritanceFlags -eq $rule.InheritanceFlags -and $ace.PropagationFlags -eq 'None') {
            $needsGrant = $false
        }
    }
}

Write-Output "Service $($service.Name) ($($service.State)), account $account, config $configPath, log $log"
if (-not ($configChanged -or $needsGrant)) {
    Write-Output 'Fleet configuration and log permissions are current.'
    if (-not $wasRunning) { Write-Output 'Service is stopped. Runtime verification is pending.' }
    return
}
$action = @()
if ($needsGrant) { $action += "Prepare $logDir and grant Modify to $account" }
if ($configChanged) { $action += "Back up and replace $configPath" }
if ($wasRunning) { $action += 'Restart service and verify fresh log output' }
if (-not $PSCmdlet.ShouldProcess($env:COMPUTERNAME, ($action -join '. '))) { return }

$lock = [IO.FileStream]::new("$configPath.fleet.lock", 'CreateNew', 'Write', 'None', 4096, [IO.FileOptions]::DeleteOnClose)
$token = [Guid]::NewGuid().ToString('N')
$stage = "$configPath.$token.tmp"
$backup = "$configPath.$token.bak"
$installed = $false
$serviceTouched = $false
try {
    $controller.Refresh()
    if ($controller.Status.ToString() -ne $service.State -or (Get-FileHash -LiteralPath $configPath).Hash -ne $originalHash) {
        throw 'Service state or configuration changed during discovery. Run again.'
    }
    if ($needsGrant) {
        [void][IO.Directory]::CreateDirectory($logDir)
        $acl = Get-Acl -LiteralPath $logDir
        $acl.AddAccessRule($rule)
        Set-Acl -LiteralPath $logDir -AclObject $acl
    }
    if ($configChanged) {
        [IO.File]::Copy($configPath, $backup)
        if ((Get-FileHash -LiteralPath $backup).Hash -ne $originalHash) { throw "Backup verification failed: $backup" }
        Write-Output "Verified backup: $backup"
        [IO.File]::WriteAllText($stage, $configText, $encoding)
    }
    if ($wasRunning) {
        $serviceTouched = $true
        Set-NtpServiceState $controller 'Stopped'
    }
    if ($configChanged) {
        [IO.File]::Replace($stage, $configPath, [System.Management.Automation.Language.NullString]::Value)
        $installed = $true
    }
    if ($wasRunning) {
        $baseline = if ([IO.File]::Exists($log)) { (Get-Item -LiteralPath $log).Length } else { 0 }
        Set-NtpServiceState $controller 'Running'
        $timer = [Diagnostics.Stopwatch]::StartNew()
        do {
            $controller.Refresh()
            if ($controller.Status -ne 'Running') { throw "Service entered $($controller.Status) after startup." }
            if ([IO.File]::Exists($log) -and (Get-Item -LiteralPath $log).Length -gt $baseline) {
                Write-Output "Service is running and wrote fresh output to $log"
                return
            }
            Start-Sleep -Milliseconds 500
        } while ($timer.Elapsed.TotalSeconds -lt 30)
        throw "No fresh output in $log within 30 seconds."
    }
    Write-Output 'Service remains stopped. Runtime verification is pending.'
} catch {
    $failure = $_.Exception.Message
    try {
        if ($installed) {
            if ($wasRunning) { Set-NtpServiceState $controller 'Stopped' }
            [IO.File]::Copy($backup, $stage)
            [IO.File]::Replace($stage, $configPath, [System.Management.Automation.Language.NullString]::Value)
            if ((Get-FileHash -LiteralPath $configPath).Hash -ne $originalHash) { throw 'Restored file hash mismatch.' }
            Write-Output "Restored previous configuration from $backup"
        }
        if ($serviceTouched) {
            Set-NtpServiceState $controller 'Running'
            Write-Output 'Previous service state restored (Running).'
        }
    } catch { throw "Installation failed: $failure. Recovery failed: $($_.Exception.Message). Config: $configPath. Backup candidate: $backup" }
    throw "Installation failed: $failure"
} finally {
    try { if ([IO.File]::Exists($stage)) { [IO.File]::Delete($stage) } }
    finally { $lock.Dispose() }
}
