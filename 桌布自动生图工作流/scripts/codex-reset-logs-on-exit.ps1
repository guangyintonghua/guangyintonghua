param(
    [int]$PollSeconds = 2
)

$ErrorActionPreference = 'Stop'

$WorkspaceRoot = Split-Path $PSScriptRoot -Parent
$AiRoot = Split-Path (Split-Path $WorkspaceRoot -Parent) -Parent
$CodexHome = Join-Path $AiRoot 'CodexHome'
$BackupRoot = Join-Path $CodexHome '_cleanup-backup'
$Stamp = Get-Date -Format 'yyyy-MM-dd-HHmmss'
$BackupDir = Join-Path $BackupRoot "${Stamp}-logs-reset"
$ReportPath = Join-Path $BackupDir 'reset-report.txt'

function Write-Status {
    param([string]$Message)
    $stamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    Write-Host "[$stamp] $Message"
}

function Get-CodexProcesses {
    Get-Process -ErrorAction SilentlyContinue |
        Where-Object { $_.ProcessName -ieq 'Codex' -or $_.ProcessName -ieq 'codex' }
}

function Wait-ForCodexExit {
    while ($true) {
        $running = @(Get-CodexProcesses)
        if ($running.Count -eq 0) {
            return
        }

        Start-Sleep -Seconds ([Math]::Max(1, $PollSeconds))
    }
}

function Backup-And-Remove {
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$Paths
    )

    New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null

    foreach ($path in $Paths) {
        if (-not (Test-Path $path)) {
            continue
        }

        $name = Split-Path $path -Leaf
        Copy-Item -LiteralPath $path -Destination (Join-Path $BackupDir $name) -Force
        Remove-Item -LiteralPath $path -Force
    }
}

if (-not (Test-Path $CodexHome)) {
    throw "CodexHome not found: $CodexHome"
}

$targets = @(
    (Join-Path $CodexHome 'logs_2.sqlite'),
    (Join-Path $CodexHome 'logs_2.sqlite-wal'),
    (Join-Path $CodexHome 'logs_2.sqlite-shm')
)

$existing = @($targets | Where-Object { Test-Path $_ })
if ($existing.Count -eq 0) {
    Write-Status 'No log database files found. Nothing to reset.'
    return
}

Write-Status 'Waiting for all Codex processes to exit before resetting oversized logs.'
Wait-ForCodexExit
Write-Status 'Codex has exited. Backing up and removing log database files.'

Backup-And-Remove -Paths $targets

$report = @(
    "timestamp=$([DateTime]::Now.ToString('s'))"
    "codex_home=$CodexHome"
    "backup_dir=$BackupDir"
) + ($existing | ForEach-Object {
    $item = Get-Item -LiteralPath (Join-Path $BackupDir (Split-Path $_ -Leaf))
    "{0}={1}" -f $item.Name, $item.Length
})

$report | Set-Content -LiteralPath $ReportPath -Encoding ASCII
Write-Status "Reset complete. Backup saved to $BackupDir"
