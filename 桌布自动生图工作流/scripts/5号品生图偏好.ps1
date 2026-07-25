param(
    [switch]$Cleanup
)

$WorkspaceRoot = 'E:\AI工具\淘宝店运营流\桌布自动生图工作流'
$ProductRoot = Join-Path $WorkspaceRoot '产品素材\5号品'
$TempRoot = Join-Path $WorkspaceRoot '临时图\5号品'

function Test-UnderWorkspace {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $resolved = [System.IO.Path]::GetFullPath($Path)
    $root = [System.IO.Path]::GetFullPath($WorkspaceRoot)
    return $resolved.StartsWith($root, [System.StringComparison]::OrdinalIgnoreCase)
}

function Get-FiveProductPromptPack {
    [pscustomobject]@{
        WorkspaceRoot = $WorkspaceRoot
        ProductRoot    = $ProductRoot
        TempRoot       = $TempRoot
        BasePrompt     = @(
            '8K, 高清, 杰作, 极致画质, 桌布电商生图, 深蓝底小白花桌布',
            '花型细小、分布自然、疏密有变化，必须严格按实物图案复刻，不要创新设计，不要改花点位置、大小、朝向、疏密和排列，整体干净克制，偏法式编辑感',
            '米白编结流苏花边，约3厘米宽，结构清晰，流苏轻而不乱，必须真实还原',
            '棉布印花质感，轻薄柔软，真实日用，不要做成缎面或厚织感',
            '主图与详情图统一为深蓝白花主线，但每张图的场景、机位、家具和版式必须明显不同'
        ) -join '，'
        NegativePrompt = @(
            '大花, 花团, 花海, 脏蓝, 灰蓝, 黄白花, 厚重桌布, 硬挺布料, 缎面感, 厚织感, 明显褶皱, 暗纹, 提花纹, 压纹, 过甜, 过可爱, 花型创新设计, 花型重画, 花距改动, 花型重组, 花点位置改变, 花点放大, 花点缩小, 花点规则化',
            '圆桌布, 硬角, 撑起来, 普通毛边, 针织边, 蕾丝边, 过度精修花边, 重新设计花边, 夸张摆拍, 低质, 模糊, 变形, 水印, 文字错乱, 花边创新设计, 花边重画',
            '同一房间重复, 同一家具重复, 同一构图重复, 风格跳变, 过度装饰, 过曝'
        ) -join '，'
        DetailStyle    = '偏夜色法式编辑感，使用留白、对比、秩序感和轻杂志版式；花型必须严格复刻实物，不允许重新设计。'
        SceneRule      = '同一产品内统一深蓝白花主线；每张图的桌型、房间、机位、光线和版式都要换；花型本身必须按实物图复刻，花点位置、大小、疏密和排列都不得改动。'
        LaceRule       = '花边必须严格按统一花边参考图执行：米白编结流苏结构清楚，宽度约3厘米，只做真实实物还原，不允许重新设计花边结构。'
        WhitePrompt    = '8K, 高清, 杰作, 纯白背景产品展示, 深蓝底小白花桌布平铺展示, 画面干净克制, 布料纹理清晰, 花型细小分散且必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图, 布面平整, 边缘整齐, 米白编结流苏花边清楚, 商业电商白底图, 真实材质, 无多余道具'
        MainImagePrompts = @(
            [pscustomobject]@{ Slot = '白底图'; Prompt = '8K, 高清, 杰作, 纯白背景产品展示, 深蓝底小白花桌布平铺展示, 画面干净克制, 布料纹理清晰, 花型细小分散且必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图, 布面平整, 边缘整齐, 米白编结流苏花边清楚, 商业电商白底图, 真实材质, 无多余道具' },
            [pscustomobject]@{ Slot = '1比1主图-晨光圆桌'; Prompt = '8K, 高清, 杰作, 深蓝小白花桌布的1比1主图, 晨光餐桌家居场景, 浅米色墙面和浅木家具, 桌布铺在方桌上但呈圆桌使用效果, 仅保留一张圆桌主图, 四角自然垂坠, 布面平整, 画面中心感强, 少量餐具和一枝花作点缀, 花型必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图, 质感真实, 轻编辑感' },
            [pscustomobject]@{ Slot = '1比1主图-边几'; Prompt = '8K, 高清, 杰作, 深蓝小白花桌布的1比1主图, 边几或小圆桌场景, 近景构图, 一只玻璃瓶花器和一本书做点缀, 蓝底白花清楚可见, 花边流苏完整露出, 花型必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图, 轻复古居家感, 画面安静, 机位略低, 商品识别度高' },
            [pscustomobject]@{ Slot = '1比1主图-柜面'; Prompt = '8K, 高清, 杰作, 深蓝棉布印花桌布主视觉, 柜面或长案台场景, 浅色墙面、木柜、陶器或果盘, 桌布作为深色焦点, 侧光柔和, 花型点状分布清楚且必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图, 布角自然下垂, 布面真实平整, 有生活方式感但不拥挤' },
            [pscustomobject]@{ Slot = '1比1主图-窗边'; Prompt = '8K, 高清, 杰作, 深蓝白花桌布1比1生活场景图, 窗边自然光, 木椅和浅布艺背景, 桌布铺在方桌上, 画面留白适中, 花边流苏沿桌沿形成节奏, 花型必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图, 轻复古又干净, 场景和前几张完全不同, 不要重复同一套家具' },
            [pscustomobject]@{ Slot = '1比1主图-晚餐桌'; Prompt = '8K, 高清, 杰作, 深蓝白花桌布1比1主图, 晚餐布置场景, 低饱和餐盘、蜡烛和金属餐具, 桌布稳定地撑起餐桌氛围, 仍然真实日用, 不要华丽过头, 画面有高级晚间感, 布面平整, 花边完整, 花型必须严格照实物图案复刻, 花点位置、大小、疏密和排列完全锁定参考图' }
        )
        DetailPageModules = @(
            [pscustomobject]@{ Screen = 1; Title = '首屏氛围'; Purpose = '建立深蓝白花的第一印象。'; Layout = '大图 + 短标题 + 少量英文副题，留白足一点。'; PromptHint = '深蓝桌布主视觉，浅背景，编辑页开页感；花型必须严格照实物图案复刻，花点位置、大小、疏密和排列完全锁定参考图。' },
            [pscustomobject]@{ Screen = 2; Title = '花型细节'; Purpose = '展示花型的细小密度和颜色干净度。'; Layout = '近景特写 + 一句短说明。'; PromptHint = '白花点状分布，纹样清楚，不要脏蓝；花型必须严格照实物图案复刻，花点位置、大小、疏密和排列完全锁定参考图。' },
            [pscustomobject]@{ Screen = 3; Title = '花边细节'; Purpose = '展示米白编结流苏边的真实结构。'; Layout = '大特写 + 竖向排版说明。'; PromptHint = '编结、包边、流苏长度和密度都要看得出；花边只可按实物图复刻。' },
            [pscustomobject]@{ Screen = 4; Title = '材质触感'; Purpose = '强调薄、柔软、自然垂坠。'; Layout = '布面局部 + 材质短句。'; PromptHint = '真实纺织纹理，轻薄柔和，不要厚挺；不要改花型。' },
            [pscustomobject]@{ Screen = 5; Title = '场景延展'; Purpose = '展示不同家具和空间里的搭配效果。'; Layout = '一到两张场景图，版式松一些。'; PromptHint = '浅木、米色、陶器、窗光，蓝白对比明显；花型不允许创新设计，花点位置、大小、疏密和排列完全锁定参考图。' },
            [pscustomobject]@{ Screen = 6; Title = '收尾页'; Purpose = '用一句短文案和一张氛围图收束。'; Layout = '大留白 + 终页标题 + 小句子。'; PromptHint = '强调夜色法式、轻复古、编辑感收尾；花型必须与实物一致，花点位置、大小、疏密和排列完全锁定参考图。' }
        )
        CleanupTargets  = @(
            $TempRoot
        )
    }
}

function Invoke-FiveProductTempCleanup {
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

$pack = Get-FiveProductPromptPack

if ($Cleanup) {
    Invoke-FiveProductTempCleanup
    return
}

$pack | ConvertTo-Json -Depth 5
