param(
    [switch]$Cleanup
)

$WorkspaceRoot = 'E:\AI工具\淘宝店运营流\桌布自动生图工作流'
$ProductRoot = Join-Path $WorkspaceRoot '产品素材\3号品'
$TempRoot = Join-Path $WorkspaceRoot '临时图\3号品'

function Test-UnderWorkspace {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $resolved = [System.IO.Path]::GetFullPath($Path)
    $root = [System.IO.Path]::GetFullPath($WorkspaceRoot)
    return $resolved.StartsWith($root, [System.StringComparison]::OrdinalIgnoreCase)
}

function Get-ThreeProductPromptPack {
    [pscustomobject]@{
        WorkspaceRoot = $WorkspaceRoot
        ProductRoot    = $ProductRoot
        TempRoot       = $TempRoot
        BasePrompt     = @(
            '8K, 高清, 杰作, 极致画质, 桌布电商生图, 浅灰底小碎花桌布',
            '花型细小、密度适中、轻盈柔和、法式轻复古家居感',
            '米白编结流苏花边，约3厘米宽，结构清晰，流苏更轻但层次正确',
            '方形桌布铺在圆桌上，四角自然垂坠，桌布薄而柔，不要撑起，不要硬角',
            '主图和详情图统一风格，详情页做杂志风排版，允许少量英文视觉文案'
        ) -join '，'
        NegativePrompt = @(
            '大花, 厚重桌布, 硬挺布料, 圆桌布, 角撑起来, 硬直角, 普通毛边',
            '错误花边结构, 针织边, 蕾丝边, 过度蓬松流苏, 过强对比, 过暗',
            '低质, 模糊, 变形, 水印, 文字错乱, 夸张摆拍, 风格跳变'
        ) -join '，'
        DetailStyle    = '杂志风排版，标题高级、留白克制、分层清晰，少量英文点缀即可。'
        SceneRule      = '同一产品内保持统一家居风格；不同产品之间再切换风格。'
        LaceRule       = '花边严格按统一花边参考图执行，米白编结流苏结构必须可见，宽度约3厘米。'
        CleanupTargets  = @(
            $TempRoot
        )
    }
}

function Invoke-ThreeProductTempCleanup {
    $targets = @($TempRoot)

    foreach ($target in $targets) {
        if (-not (Test-UnderWorkspace -Path $target)) {
            throw "拒绝清理工作区外路径：$target"
        }

        if (Test-Path $target) {
            Get-ChildItem -LiteralPath $target -Force -ErrorAction SilentlyContinue | Remove-Item -Force -Recurse -ErrorAction SilentlyContinue
        }
    }
}

$pack = Get-ThreeProductPromptPack

if ($Cleanup) {
    Invoke-ThreeProductTempCleanup
    return
}

$pack | ConvertTo-Json -Depth 5
