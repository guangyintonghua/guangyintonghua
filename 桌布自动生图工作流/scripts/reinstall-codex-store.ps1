param(
  [switch]$LaunchAfterInstall
)

$ErrorActionPreference = "Stop"
$productId = "9PLM9XGG6VKS"
$packageName = "OpenAI.Codex"
$packageFamilyName = "OpenAI.Codex_2p2nqsd0c76g0"
$logPath = Join-Path ([Environment]::GetFolderPath("Desktop")) "Codex重装日志.txt"

function Write-Log {
  param([string]$Message)
  $line = "[{0}] {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $Message
  $line | Tee-Object -FilePath $logPath -Append
}

function Get-CodexProcesses {
  Get-Process -ErrorAction SilentlyContinue | Where-Object {
    $_.ProcessName -ieq "Codex" -or $_.ProcessName -ieq "codex"
  }
}

Write-Log "开始 Codex Store 版重装流程。"
Write-Log "日志文件: $logPath"

while ($true) {
  $running = @(Get-CodexProcesses)
  if ($running.Count -eq 0) {
    break
  }

  Write-Log ("检测到 Codex 仍在运行，等待你关闭窗口。进程数: {0}" -f $running.Count)
  Start-Sleep -Seconds 5
}

$before = Get-AppxPackage -Name $packageName -ErrorAction SilentlyContinue
if ($before) {
  Write-Log ("准备卸载当前版本: {0}" -f $before.Version)
  Remove-AppxPackage -Package $before.PackageFullName
  Start-Sleep -Seconds 3
} else {
  Write-Log "未检测到已安装的 Codex 包，跳过卸载。"
}

Write-Log "刷新 Microsoft Store / winget 软件源。"
winget source update

Write-Log "从 Microsoft Store 重新安装 Codex/ChatGPT 桌面包。"
winget install --id $productId --source msstore --accept-package-agreements --accept-source-agreements

$after = Get-AppxPackage -Name $packageName -ErrorAction SilentlyContinue
if (-not $after) {
  throw "安装命令结束后仍未检测到 $packageName。请打开 Microsoft Store 搜索 ChatGPT/Codex 手动安装。"
}

Write-Log ("重装完成，当前版本: {0}" -f $after.Version)
Write-Log ("包名: {0}" -f $after.PackageFullName)

if ($LaunchAfterInstall) {
  Write-Log "尝试启动 Codex。"
  Start-Process ("shell:AppsFolder\{0}!App" -f $packageFamilyName)
}

Write-Log "流程结束。"
Read-Host "按回车关闭此窗口"
