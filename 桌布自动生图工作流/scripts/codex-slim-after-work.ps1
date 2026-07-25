param(
    [switch]$SkipBackup
)

$ErrorActionPreference = 'Stop'

$WorkspaceRoot = Split-Path $PSScriptRoot -Parent
$AiRoot = Split-Path (Split-Path $WorkspaceRoot -Parent) -Parent
$CodexHome = Join-Path $AiRoot 'CodexHome'
$BackupRoot = Join-Path $CodexHome '_cleanup-backup'
$Timestamp = Get-Date -Format 'yyyy-MM-dd-HHmmss'

function Write-Status {
    param([string]$Message)
    $stamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    Write-Host "[$stamp] $Message"
}

function Get-FileSizeMB {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) {
        return 0
    }

    return [math]::Round(((Get-Item -LiteralPath $Path).Length / 1MB), 2)
}

function Assert-CodexStopped {
    $running = Get-Process -Name Codex,codex -ErrorAction SilentlyContinue
    if ($running) {
        throw 'Codex is still running. Close all Codex windows and rerun this script after tasks complete.'
    }
}

function Backup-FileIfExists {
    param(
        [string]$Path,
        [string]$DestinationRoot
    )

    if (Test-Path -LiteralPath $Path) {
        Copy-Item -LiteralPath $Path -Destination $DestinationRoot -Force
    }
}

Assert-CodexStopped

$logsDb = Join-Path $CodexHome 'logs_2.sqlite'
$logsWal = Join-Path $CodexHome 'logs_2.sqlite-wal'
$logsShm = Join-Path $CodexHome 'logs_2.sqlite-shm'
$stateDb = Join-Path $CodexHome 'state_5.sqlite'
$stateWal = Join-Path $CodexHome 'state_5.sqlite-wal'
$stateShm = Join-Path $CodexHome 'state_5.sqlite-shm'
$cleanupTargets = @(
    Join-Path $CodexHome '.tmp',
    Join-Path $env:USERPROFILE '.codex\cache',
    Join-Path $env:USERPROFILE '.codex\.tmp',
    Join-Path $env:USERPROFILE '.codex\tmp'
)

$beforeLogs = Get-FileSizeMB -Path $logsDb
$beforeWal = Get-FileSizeMB -Path $logsWal

if (-not $SkipBackup) {
    $backupDir = Join-Path $BackupRoot $Timestamp
    New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
    Backup-FileIfExists -Path $logsDb -DestinationRoot $backupDir
    Backup-FileIfExists -Path $logsWal -DestinationRoot $backupDir
    Backup-FileIfExists -Path $logsShm -DestinationRoot $backupDir
    Backup-FileIfExists -Path $stateDb -DestinationRoot $backupDir
    Backup-FileIfExists -Path $stateWal -DestinationRoot $backupDir
    Backup-FileIfExists -Path $stateShm -DestinationRoot $backupDir
    Write-Status "Backup created at $backupDir"
}

if (Test-Path -LiteralPath $logsDb) {
    & sqlite3 $logsDb "PRAGMA journal_mode=DELETE; VACUUM; PRAGMA journal_mode=WAL;"
    Write-Status 'Compacted logs_2.sqlite'
}

if (Test-Path -LiteralPath $stateDb) {
    & sqlite3 $stateDb "PRAGMA journal_mode=DELETE; VACUUM; PRAGMA journal_mode=WAL;"
    Write-Status 'Compacted state_5.sqlite'
}

foreach ($target in $cleanupTargets) {
    if (Test-Path -LiteralPath $target) {
        Remove-Item -LiteralPath $target -Recurse -Force -ErrorAction SilentlyContinue
        Write-Status "Removed cache directory $target"
    }
}

$afterLogs = Get-FileSizeMB -Path $logsDb
$afterWal = Get-FileSizeMB -Path $logsWal

Write-Status "logs_2.sqlite: ${beforeLogs} MB -> ${afterLogs} MB"
Write-Status "logs_2.sqlite-wal: ${beforeWal} MB -> ${afterWal} MB"
