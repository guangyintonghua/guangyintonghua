param(
    [switch]$Cleanup
)

$WorkspaceRoot = 'E:\AI工具\淘宝店运营流\桌布自动生图工作流'
$ProductRoot = Join-Path $WorkspaceRoot '产品素材\4号品'
$TempRoot = Join-Path $WorkspaceRoot '临时图\4号品'

function Test-UnderWorkspace {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $resolved = [System.IO.Path]::GetFullPath($Path)
    $root = [System.IO.Path]::GetFullPath($WorkspaceRoot)
    return $resolved.StartsWith($root, [System.StringComparison]::OrdinalIgnoreCase)
}

function Get-FourProductPromptPack {
    [pscustomobject]@{
        WorkspaceRoot = $WorkspaceRoot
        ProductRoot    = $ProductRoot
        TempRoot       = $TempRoot
        BasePrompt     = @(
            '8K, 高清, 杰作, 极致画质, 桌布电商生图, 深蓝底小白花棉布印花桌布',
            '花型细小、点状分布、轻盈克制、法式编辑感',
            '棉布印花质感，轻薄柔软，真实日用，不要做成缎面或厚织感',
            '布面尽量平整，桌面上不要出现明显皱痕、深褶皱或鼓包，不要暗纹、提花纹、压纹阴影',
            '白花要干净、清晰、不过暖，不要偏黄，不要发灰',
            '圆桌图只保留一张，其他主图改成长桌、长方桌、柜子或边几场景',
            '方形桌布铺在圆桌上时，四角自然垂坠，桌布薄而柔，不要撑起，不要硬角',
            '详情页走杂志风排版，允许少量英文视觉文案，蓝底更适合大留白和强对比版式'
        ) -join '，'
        NegativePrompt = @(
            '大花, 花团, 密集花海, 脏蓝, 灰蓝, 发黄白花, 厚重桌布, 硬挺布料, 缎面感, 厚织感, 圆桌布, 明显褶皱, 皱巴巴, 起鼓, 暗纹, 提花纹, 压纹, 阴影纹理',
            '所有主图都做圆桌, 硬角, 撑起来, 普通毛边, 针织边, 蕾丝边, 过度精修花边, 重新设计花边, 低质, 模糊, 变形, 水印, 文字错乱',
            '过甜, 过可爱, 风格跳变, 过于繁杂, 过度装饰, 过曝, 过度华丽'
        ) -join '，'
        DetailStyle    = '深蓝法式编辑感，强调留白、对比、秩序感和杂志页气质。'
        SceneRule      = '同一产品内保持深蓝白花主线统一；不同产品之间再切换家居风格。'
        LaceRule       = '若出现花边或边缘结构，必须严格还原参考图：米白编结流苏花边，能看出编结、包边、流苏长度和密度，只做真实实物还原，不要重塑成更精美、更完整的装饰边，不得改成普通毛边、针织边或蕾丝边。'
        MainImagePrompts = @(
            [pscustomobject]@{
                Slot = '白底图'
                Prompt = '8K, 高清, 杰作, 纯白背景产品展示, 深蓝底小白花桌布平铺展示, 画面干净克制, 布料纹理清晰, 花型细小均匀, 布面平整, 边缘整齐, 商业电商白底图, 真实材质, 无多余道具'
            },
            [pscustomobject]@{
                Slot = '1比1主图-圆桌'
                Prompt = '8K, 高清, 杰作, 深蓝底小白花桌布, 轻复古餐桌家居场景, 浅色木质餐椅和米色背景, 桌布铺在方桌上但呈圆桌使用效果, 仅保留一张圆桌图, 四角自然垂坠, 布面平整, 不要明显皱痕, 杂志感构图, 高级留白, 少量英文视觉文案'
            },
            [pscustomobject]@{
                Slot = '3比4主图-长桌'
                Prompt = '8K, 高清, 杰作, 深蓝棉布印花桌布主视觉, 长桌或长方桌家居空间, 浅米色墙面和暖木家具, 深蓝桌布作为强对比焦点, 白色小花点状分布, 布角自然下垂, 布面平整, 画面有呼吸感, 高级杂志风, 留白明显, 花边真实朴素'
            },
            [pscustomobject]@{
                Slot = '主图4文案版-柜子'
                Prompt = '8K, 高清, 杰作, 深蓝棉布印花桌布, 主视觉构图更克制, 搭配柜子、边几或长案台的家居布景, 画面下方或侧边预留短文案框, 编辑页感排版, 蓝白强对比, 桌布真实铺设, 布面平整, 花边朴素真实, 不要塞满文字, 文案框短而精'
            },
            [pscustomobject]@{
                Slot = '主图5场景版-长案'
                Prompt = '8K, 高清, 杰作, 深蓝棉布印花桌布在晨光或午后自然光里呈现, 长案台或长桌家居场景, 花型小而清晰, 场景宁静, 低饱和, 真实布料垂坠, 布角自然下垂, 布面平整, 花边真实朴素, 轻杂志风, 高级感生活方式画面'
            }
        )
        DetailPageModules = @(
            [pscustomobject]@{
                Screen = 1
                Title = '首屏氛围'
                Purpose = '先建立深蓝白花的第一印象。'
                Layout = '大图 + 短标题 + 少量英文副题，留白多一点。'
                PromptHint = '深蓝桌布主视觉，浅背景，杂志开页感，标题短。'
            },
            [pscustomobject]@{
                Screen = 2
                Title = '花型细节'
                Purpose = '近景展示花型密度和色彩干净度。'
                Layout = '左图右字或上图下字，文字少而准。'
                PromptHint = '白花点状分布，细节清楚，不要脏蓝。'
            },
            [pscustomobject]@{
                Screen = 3
                Title = '材质与触感'
                Purpose = '强调布面质感、轻薄感、垂坠感。'
                Layout = '局部特写 + 一句材质说明。'
                PromptHint = '真实纺织纹理，柔软垂坠，边缘自然。'
            },
            [pscustomobject]@{
                Screen = 4
                Title = '场景延展'
                Purpose = '展示搭配浅色家具后的使用效果。'
                Layout = '一到两张场景图，排版节奏更松。'
                PromptHint = '浅色餐椅、米色墙面、木色桌椅，突出蓝白对比。'
            },
            [pscustomobject]@{
                Screen = 5
                Title = '规格信息'
                Purpose = '把尺码、适用桌型、购买信息做成编辑页。'
                Layout = '留白区 + 小字号说明 + 尺寸列表。'
                PromptHint = '信息清晰，视觉克制，别做成纯参数表。'
            },
            [pscustomobject]@{
                Screen = 6
                Title = '收尾页'
                Purpose = '以一句短文案和一张氛围图收束。'
                Layout = '大留白 + 终页标题 + 小句子。'
                PromptHint = '强调深蓝法式、轻复古、编辑感收尾。'
            }
        )
        CleanupTargets  = @(
            $TempRoot
        )
    }
}

function Invoke-FourProductTempCleanup {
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

$pack = Get-FourProductPromptPack

if ($Cleanup) {
    Invoke-FourProductTempCleanup
    return
}

$pack | ConvertTo-Json -Depth 5
