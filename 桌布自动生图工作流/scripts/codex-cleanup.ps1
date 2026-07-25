param(
    [int]$LoopMinutes = 10,
    [int]$GeneratedImageAgeHours = 12,
    [int]$WorkspaceTempAgeHours = 24,
    [int]$CodexCacheAgeDays = 7,
    [int]$CodexTempAgeDays = 3,
    [switch]$Once
)

$ErrorActionPreference = 'Stop'

$WorkspaceRoot = Split-Path $PSScriptRoot -Parent
$AiRoot = Split-Path (Split-Path $WorkspaceRoot -Parent) -Parent
$CodexHome = Join-Path $AiRoot 'CodexHome'

function Test-PathUnderRoot {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path,
        [Parameter(Mandatory = $true)]
        [string]$Root
    )

    $resolvedPath = [System.IO.Path]::GetFullPath($Path)
    $resolvedRoot = [System.IO.Path]::GetFullPath($Root).TrimEnd('\')
    return $resolvedPath.StartsWith($resolvedRoot, [System.StringComparison]::OrdinalIgnoreCase)
}

function Get-DirectorySizeBytes {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    if (-not (Test-Path $Path)) {
        return 0
    }

    $sum = Get-ChildItem -LiteralPath $Path -Recurse -Force -File -ErrorAction SilentlyContinue |
        Measure-Object Length -Sum
    return [int64]($sum.Sum | ForEach-Object { if ($_ -ne $null) { $_ } else { 0 } })
}

function Write-Status {
    param(
        [string]$Message
    )

    $stamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    Write-Host "[$stamp] $Message"
}

function Remove-OlderThan {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path,
        [Parameter(Mandatory = $true)]
        [datetime]$Cutoff,
        [string]$Label = 'item'
    )

    if (-not (Test-Path $Path)) {
        return 0
    }

    $removed = 0
    Get-ChildItem -LiteralPath $Path -Force -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.PSIsContainer) {
            return
        }

        if ($_.LastWriteTime -lt $Cutoff) {
            Remove-Item -LiteralPath $_.FullName -Force -ErrorAction SilentlyContinue
            $removed++
        }
    }

    Write-Status "${Label}: removed $removed stale files from $Path"
    return $removed
}

function Remove-EmptyDirs {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    if (-not (Test-Path $Path)) {
        return
    }

    Get-ChildItem -LiteralPath $Path -Directory -Recurse -ErrorAction SilentlyContinue |
        Sort-Object FullName -Descending |
        ForEach-Object {
            $child = Get-ChildItem -LiteralPath $_.FullName -Force -ErrorAction SilentlyContinue
            if (-not $child) {
                Remove-Item -LiteralPath $_.FullName -Force -ErrorAction SilentlyContinue
            }
        }
}

function Get-WorkspaceTempPath {
    $tempName = [string]::Concat([char]0x4E34, [char]0x65F6, [char]0x56FE)
    return Join-Path $WorkspaceRoot $tempName
}

function Invoke-CleanupPass {
    $generatedImages = Join-Path $CodexHome 'generated_images'
    $workspaceTemp = Get-WorkspaceTempPath
    $codexCache = Join-Path $CodexHome 'cache'
    $codexTemp = Join-Path $CodexHome '.tmp'

    $generatedCutoff = (Get-Date).AddHours(-$GeneratedImageAgeHours)
    $workspaceCutoff = (Get-Date).AddHours(-$WorkspaceTempAgeHours)
    $cacheCutoff = (Get-Date).AddDays(-$CodexCacheAgeDays)
    $codexTempCutoff = (Get-Date).AddDays(-$CodexTempAgeDays)

    $targets = @(
        [pscustomobject]@{ Path = $generatedImages; Root = $CodexHome; Label = 'generated_images'; Cutoff = $generatedCutoff },
        [pscustomobject]@{ Path = $workspaceTemp; Root = $WorkspaceRoot; Label = 'workspace temp'; Cutoff = $workspaceCutoff },
        [pscustomobject]@{ Path = $codexCache; Root = $CodexHome; Label = 'codex cache'; Cutoff = $cacheCutoff },
        [pscustomobject]@{ Path = $codexTemp; Root = $CodexHome; Label = 'codex temp'; Cutoff = $codexTempCutoff }
    )

    foreach ($target in $targets) {
        if (-not (Test-Path $target.Path)) {
            continue
        }

        if (-not (Test-PathUnderRoot -Path $target.Path -Root $target.Root)) {
            throw "refusing to clean outside root: $($target.Path)"
        }

        $before = Get-DirectorySizeBytes -Path $target.Path
        Remove-OlderThan -Path $target.Path -Cutoff $target.Cutoff -Label $target.Label | Out-Null
        Remove-EmptyDirs -Path $target.Path
        $after = Get-DirectorySizeBytes -Path $target.Path
        $freed = [math]::Round(($before - $after) / 1MB, 2)
        $current = [math]::Round($after / 1MB, 2)
        Write-Status "$($target.Label): freed about $freed MB, current size about $current MB"
    }

    $logsPath = Join-Path $CodexHome 'logs_2.sqlite'
    $logsWalPath = Join-Path $CodexHome 'logs_2.sqlite-wal'
    $summary = [pscustomobject]@{
        LogsSizeMB        = [math]::Round((Get-DirectorySizeBytes -Path $logsPath) / 1MB, 2)
        LogsWalSizeMB     = [math]::Round((Get-DirectorySizeBytes -Path $logsWalPath) / 1MB, 2)
        CacheSizeMB       = [math]::Round((Get-DirectorySizeBytes -Path $codexCache) / 1MB, 2)
        GeneratedMB       = if (Test-Path $generatedImages) { [math]::Round((Get-DirectorySizeBytes -Path $generatedImages) / 1MB, 2) } else { 0 }
        CodexTempMB       = if (Test-Path $codexTemp) { [math]::Round((Get-DirectorySizeBytes -Path $codexTemp) / 1MB, 2) } else { 0 }
        WorkspaceTempMB   = if (Test-Path $workspaceTemp) { [math]::Round((Get-DirectorySizeBytes -Path $workspaceTemp) / 1MB, 2) } else { 0 }
        AvailableMemoryMB = [math]::Round((Get-Counter '\Memory\Available MBytes').CounterSamples[0].CookedValue, 0)
    }

    Write-Status ("summary: logs_2.sqlite={0} MB, logs_2.sqlite-wal={1} MB, cache={2} MB, generated_images={3} MB, codex_temp={4} MB, workspace_temp={5} MB, available_memory={6} MB" -f `
        $summary.LogsSizeMB, $summary.LogsWalSizeMB, $summary.CacheSizeMB, $summary.GeneratedMB, $summary.CodexTempMB, $summary.WorkspaceTempMB, $summary.AvailableMemoryMB)
}

if ($Once) {
    Invoke-CleanupPass
    return
}

while ($true) {
    Invoke-CleanupPass
    Start-Sleep -Seconds ([Math]::Max(60, $LoopMinutes * 60))
}
