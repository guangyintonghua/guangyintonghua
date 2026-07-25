---
name: ecommerce-image-copy-generation
description: Generate complete e-commerce image and copy sets for new tablecloth products, including white-background product images, 1:1 main images, 3:4 main images, 3:4 detail-page posters, and SKU workbook updates. Use when Codex needs to plan, prompt, generate, revise, self-check, export, or clean up buyer-facing WeChat/Taobao tablecloth visuals, especially when a new product must be fully completed without mixing up main-image layouts and detail-page layouts.
---

# 电商图文生成技能

## 目标

为每个新品一次性完成整套可交付物：

1. 白底图
1. `1:1` 主图
1. `3:4` 主图
1. `3:4` 详情图
1. `SKU` 表格回填

交付标准不是“先出一些能看的图”，而是：

- 比例正确
- 页型正确
- 花型和花边正确
- 文案排版正确
- 表格已填写
- 成品目录可直接交付

## 开始前必读

先读取以下内容，再开始生成：

1. 产品文件夹内参考图、花边图、源图、SKU 表格
1. 工作区内流程说明和产品专用偏好脚本
1. 当前产品是否已有旧成品、缓存、草稿或被替换版本
1. `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\README.md`

优先读取：

- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\生图流程与偏好说明.md`
- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\scripts\<产品名>生图偏好.ps1`
- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\产品素材\premium-tablecloth-editorial\SKILL.md`
- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\产品素材\premium-tablecloth-editorial\tablecloth_editorial_pipeline.py`

如果发现产品专用规则与通用规则冲突，以产品专用规则为准。

## 风格知识库用法

每个新品先从 `版式风格知识库` 里选一张风格卡，再确定版式模板和提示词骨架。

推荐顺序：

1. 先看 `README.md` 的选择路径
1. 再看 `风格选择矩阵.md`
1. 再打开对应的 `风格卡`
1. 最后套用 `版式模板库.md` 和 `提示词骨架.md`

目标不是每次重写，而是把“产品气质 -> 家具主题 -> 版式 -> 提示词”做成可复用组合。

## 品号直达

如果用户只说“`N号品生图`”，先读取：

1. `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\品号直达工作流.md`
1. `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\品号索引.md`
1. `E:\AI工具\淘宝店运营流\桌布自动生图工作流\生图流程与偏好说明.md`

然后再进入该品号的产品素材目录，优先看参考图、SKU 表、专用偏好脚本和已有成品目录。

## 竞品图库用法

如果你要我根据竞品图反推风格和提示词，把图片直接放进：

- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\竞品图库\待识别`

推荐命名：

- `01_法式碎花_主图.jpg`
- `02_刺绣流苏_详情页.png`
- `03_拼布桌布_餐桌场景.webp`

识别时优先看这些信息：

1. 主图构图
1. 详情图版式
1. 家具主题
1. 光线和色调
1. 文案风格
1. 产品卖点强调点

如果图片已经整理好，我会直接按图给你输出：

- 风格判断
- 版式判断
- 可复用提示词
- 适合的家具主题
- 可以加入知识库的关键元素

## 先做产品方案

正式生图前，先输出一份简短方案，至少包含：

- 产品视觉关键词
- 家居风格、配色、光线、材质表达
- 花型、花边、流苏、包边的锁定要求
- 白底图、主图、详情图的数量
- 各张图的用途和页型
- 场景差异矩阵
- `SKU` 表格需回填的字段

不要跳过这一步。很多错误都出在没有先定义“这张图是什么页型”。

## 总流程

1. 读取产品素材、表格、流程说明、产品偏好
1. 定产品级视觉方向
1. 列场景矩阵
1. 先出白底图
1. 再出 `1:1` 主图
1. 再出 `3:4` 主图
1. 最后出 `3:4` 详情图
1. 回填 `SKU` 表格
1. 逐张自检
1. 清理中间稿，只保留成品和必要素材

不要把详情图和主图混着做。不要先凑出拼图，再把拼图硬裁成详情页。

## 产品级硬规则

### 花型和花边

- 花型必须严格照实物参考图复刻。
- 不允许改花点位置、大小、疏密、朝向、排列。
- 不允许把小碎花做成大花、规整花、装饰化花团。
- 不允许“为了更好看”重画花型、补花、删花、平均花距。
- 花边、流苏、包边必须按正确参考图复刻。
- 不允许把编结流苏边改成普通毛边、针织边、蕾丝边或重新设计的装饰边。

### 材质和垂坠

- 桌布默认是日用棉布印花质感：轻薄、柔软、真实。
- 不要做成厚重、硬挺、缎面、塑料感、提花感、压纹感。
- 布角必须自然下垂，不能撑成硬角。
- 圆桌场景必须看出是方布铺圆桌，不要生成圆桌布。

### 风格一致与差异化

- 同一产品内部统一风格。
- 不同产品之间必须切换视觉方向。
- 同一产品内每张图的场景、机位、桌型、房间、道具、版式必须拉开。
- 不要长期复用同一套桌椅、同一面墙、同一种窗边斜光。

## 新品风格引擎

每个新品都要先生成一张“风格卡”，再开始出图。风格卡不是说明文，而是用来锁定本产品的独立视觉语言。

### 风格卡必须包含

- `主风格`：本产品的核心家居气质
- `副风格`：仅作为调味，不可喧宾夺主
- `配色`：背景、家具、道具、字色的主次关系
- `版式家族`：主图和详情图各自采用哪种结构
- `文案语气`：中文偏高级、英文偏编辑页还是偏说明页
- `镜头策略`：俯拍、斜俯、正面、特写、远景的分配
- `差异点`：相对上一款产品，至少改变哪些元素

### 每个新品必须至少改变的 4 个轴

相邻两个产品之间，至少改变以下 4 项中的 3 项，最好 4 项都变：

1. 空间原型
1. 家具原型
1. 版式原型
1. 文案原型
1. 光线原型
1. 标题风格

### 可选风格原型

每个新品从下面挑一个主风格，不要长期固定同一个：

- `法式编辑感`
- `温柔侘寂感`
- `轻复古家居感`
- `自然田园感`
- `清透极简感`
- `暖调生活方式感`
- `窗光杂志感`

### 可选版式原型

每个新品的主图和详情图至少各选一种版式主线，不要全套都套同一个模板：

- `左文右图`
- `上文下图`
- `大图压字`
- `分栏对照`
- `局部放大 + 注释`
- `场景图 + 信息卡`
- `表格页 + 产品页`

### 风格落地规则

- 先定风格卡，再定每一页的提示词。
- 详情图里的 6 屏可以统一风格，但不能统一版式。
- 同一产品的主图和详情图要共享风格卡，但不能共享同一版式模板。
- 如果上一款产品已经用过某间房、某套字体、某种标题结构，这一款必须换掉。
- 每个新品都要有新的“主标题表达”和新的“排版节奏”，不能只换颜色。
- 不要为了新风格而破坏产品识别度，花型和花边仍然必须优先锁定实物。

## 页型边界

这是本技能最重要的部分。

### 白底图是什么

白底图是商品信息图，不是氛围图。

要求：

- 纯白或近白背景
- 不加生活化复杂道具
- 重点看清商品本体、花型、花边、整体形态
- 不加营销大标题，除非用户明确要求

### `1:1` 主图是什么

`1:1` 主图是列表点击图和主图轮播图。

要求：

- 主体集中
- 缩略图识别度高
- 可带少量短文案
- 桌布主体占比明确
- 更偏“商品主视觉”，不是杂志详情页

禁止：

- 把详情页长文案结构套到 `1:1` 主图
- 用同一张图简单裁成多张主图

### `3:4` 主图是什么

`3:4` 主图是开屏主视觉，不是详情页。

要求：

- 纵向占位强
- 编辑感更明显
- 可做海报式构图
- 文字比 `1:1` 主图更从容，但仍属于“主视觉”

禁止：

- 用拼图、参数表、大段说明把 `3:4` 主图做成详情页
- 从 `1:1` 主图直接硬裁出 `3:4`

### `3:4` 详情图是什么

详情图是买家决策页，不是主图的另一种比例。

要求：

- 默认 `6` 屏
- 每屏一个主卖点
- 每屏版式明显不同
- 信息和图片围绕该页主题展开
- 读下来有顺序感，而不是六张重复主图

禁止：

- 把主图样式重复六遍充当详情图
- 先做方图拼版，再裁成 `3:4`
- 文字被裁掉
- 页面上下大留白，只是“方图放进竖框”
- 用宽度长度标注线段破坏画面，除非用户明确要求

## 白底图规范

最少 `1` 张。

要求：

- 白底干净
- 商品边缘完整
- 花型清晰
- 花边清楚
- 桌布形态真实
- 阴影克制

白底图自检：

- 颜色是否接近实物
- 花型是否走样
- 花边是否改结构
- 背景是否干净
- 商品是否容易裁切

## `1:1` 主图规范

建议 `4` 到 `5` 张。

常用槽位：

1. 日常餐桌
1. 边几或小桌
1. 柜面或长案台
1. 窗边生活方式
1. 待客或晚餐氛围

要求：

- 每张场景不同
- 主体清楚
- 道具少而准
- 文案少而清楚
- 不遮挡关键花型和花边

## `3:4` 主图规范

建议 `2` 到 `5` 张，按产品和用户要求调整。

要求：

- 直接按 `3:4` 构图生成，不靠后裁切补比例
- 有完整竖版节奏
- 画面可做开屏主视觉
- 标题、留白、主体三者关系完整

自检：

- 文字是否完整
- 顶部和底部是否是假留白
- 主体是否被挤到一侧导致像错误裁切

## `3:4` 详情图规范

默认 `6` 屏：

1. 首屏氛围
1. 花型细节
1. 材质触感
1. 花边细节
1. 场景延展
1. 尺寸或收尾页

### 详情图 1 首屏氛围

- 作用：建立第一印象
- 样式：大图 + 短标题 + 少量副文案
- 要求：像详情首屏，不像主图重复页

### 详情图 2 花型细节

- 作用：讲颜色、花型、密度
- 样式：大面积花型近景或分栏近景
- 要求：花型必须读得清，不能失真

### 详情图 3 材质触感

- 作用：讲轻薄、柔软、纹理、垂感
- 样式：布面褶皱和垂边特写

### 详情图 4 花边细节

- 作用：讲编结、包边、流苏结构
- 样式：边缘大特写
- 要求：结构清楚，不要用假的精致装饰边替代

### 详情图 5 场景延展

- 作用：讲适配空间
- 样式：与主图不同的环境页
- 要求：仍然要像详情页，而不是又一张主图

### 详情图 6 尺寸或收尾页

- 如果做尺寸页：保留尺寸表和桌型信息，默认不要加宽度长度标注线段
- 如果做收尾页：用氛围和一句短文案收束

## 详情图标准提示词骨架

下次新商品优先直接按 `dt01` 到 `dt06` 六屏分别生成，不要先生成主图再改叫详情图。

先替换这些变量：

- `<PRODUCT_TITLE>`：商品名
- `<HOUSE_STYLE>`：产品家居风格
- `<HOUSE_PALETTE>`：家居配色
- `<VISUAL_TRAITS>`：颜色、花型、材质、花边特征
- `<PATTERN_LOCK>`：花型锁定要求
- `<LACE_LOCK>`：花边锁定要求

所有详情图提示词都要保留这段公共约束：

```text
Use case: photorealistic-natural
Asset type: Taobao detail page image tablecloth listing image
Primary request: generate one premium ecommerce detail-page poster for <PRODUCT_TITLE>
House style: <HOUSE_STYLE>
House palette: <HOUSE_PALETTE>
Subject: <VISUAL_TRAITS>
Constraints: <PATTERN_LOCK>; <LACE_LOCK>; use true 3:4 vertical composition from the start; keep all typography fully visible; do not make this page look like a main image extension; no square image pasted onto a vertical canvas; no cropped-off headline; no large fake blank bands; no watermark
```

### `dt01` 首屏氛围骨架

```text
Scene/backdrop: editorial cover scene with the tablecloth as the main visual and generous but controlled copy area
Composition/framing: portrait composition, hero opener, complete page structure, strong product presence with reserved typography zone
Lighting/mood: soft natural daylight, premium magazine opening mood
Props: minimal vase, bowl, one refined accent only
Typography direction: large serif English title + short Chinese title + one short subtitle
Page goal: build first-screen purchase desire and make the page read like a real detail-page opener, not a main image
```

### `dt02` 花型细节骨架

```text
Scene/backdrop: close tabletop study emphasizing print readability and color accuracy
Composition/framing: portrait composition, close-up fabric study occupying most of the frame, with a clean editorial text column
Lighting/mood: soft window light, low contrast, accurate color
Props: no clutter, keep focus on pattern readability
Typography direction: English editorial heading + 2 short Chinese lines + 2 to 3 supporting bullets
Page goal: explain floral scale, spacing, and navy tone clearly; must read as a pattern-study page
```

### `dt03` 材质触感骨架

```text
Scene/backdrop: close edge scene showing fabric weave, soft drape, and relaxed corners
Composition/framing: portrait composition, one hanging edge or folded drape as the hero, text placed in a separate breathing area
Lighting/mood: angled side light that reveals weave and softness
Props: minimal props only
Typography direction: English heading + concise Chinese material copy
Page goal: show thin cotton feel, softness, and natural droop; must read as a material page
```

### `dt04` 花边细节骨架

```text
Scene/backdrop: close detail scene that gives the lace edge and tassels enough room to read clearly
Composition/framing: portrait composition, hem and tassels as the visual hero, structure readable at a glance
Lighting/mood: controlled side light, crisp edge texture
Props: none or extremely minimal
Typography direction: English heading + Chinese detail copy + optional small inset circle if the model can keep it clean
Page goal: show braided border, tassel spacing, and real edge workmanship; must read as a lace-detail page
```

### `dt05` 场景延展骨架

```text
Scene/backdrop: alternate home setting such as console, tea table, balcony table, or side table, still within the same house style
Composition/framing: portrait composition, wider environment context, visible furniture difference from main images
Lighting/mood: warm indoor daylight or soft window light
Props: books, tray, candle, cup, or vase, but restrained
Typography direction: English heading + short Chinese scene-adaptation copy
Page goal: show the tablecloth works in more than one space; must read as a lifestyle extension page, not another hero main image
```

### `dt06` 尺寸页骨架

```text
Scene/backdrop: clean structured layout with a real table scene on one side and a readable size information block on the other
Composition/framing: portrait composition, fully used canvas, no fake blank bands, product and size table both complete
Lighting/mood: warm beige editorial ecommerce lighting
Props: minimal decorative elements only
Typography direction: English heading + Chinese size intro + simple readable table
Page goal: make size selection easy; default do not add width/length dimension lines unless the user asks for them
```

### `dt06` 收尾页骨架

```text
Scene/backdrop: calm closing scene with large but controlled negative space and a memorable final product presence
Composition/framing: portrait composition, clean closing-page rhythm, centered or side-weighted depending on product
Lighting/mood: balanced soft light, quiet editorial ending
Props: minimal props only
Typography direction: one short English heading or footer + one short Chinese closing line
Page goal: close the detail-page sequence cleanly; must feel like a final poster page, not another main image
```

如果模型容易跑偏，直接在每屏后面追加一句：

```text
This is a dedicated detail-page poster with copy layout, not a main-image variation.
```

## 文案规则

- 中文为主，英文只做氛围标题
- 标题短，副文案具体
- 优先考虑高级感、购买欲、移动端可读性
- 浅底用深字，深底用浅字
- 不要把制作约束写进成片
- 不要让文字压住花型重点、花边重点、垂坠重点

常见英文标题可用：

- `FRENCH EDIT`
- `COLOR STUDY`
- `TEXTURE NOTE`
- `LACE DETAIL`
- `STYLE SCENE`
- `SIZE GUIDE`

## `SKU` 表格回填规则

生成完成后，必须更新产品目录内 `SKU` 表格。

默认读取工作表：

- `SKU信息登记`

至少检查并回填：

- `B2`：商品标题
- `B3`：导购标题
- `B6`：风格标签
- `B27`：如果原值是 `3厘米`，改为 `无`

回填要求：

- 标题与当前产品最终视觉方向一致
- 标题不要超长，不要堆词
- 风格标签要能反映颜色、风格、材质、边缘特征
- 保存后确认文件未损坏

不要只出图不填表。

## 输出目录规则

最终成品必须按产品目录归位：

- `白底图`
- `1比1主图`
- `3比4主图`
- `详情图`

文件名要按产品名顺序输出，例如：

- `<产品名>白底图1`
- `<产品名>主图1`
- `<产品名>详情图1`

如果工作流脚本已有正式发布目录逻辑，优先走正式发布逻辑，不要手工乱放。

## 自检规则

交付前必须逐张自检，不能只看其中一张。

每张图都检查：

- 比例是否正确
- 页型是否正确
- 文案是否完整无裁切
- 是否出现大留白假 `3:4`
- 花型是否仍与实物一致
- 花边是否仍与实物一致
- 颜色是否漂移
- 是否与同套其他页面过于重复

特别检查详情图：

- 是否误做成主图样子
- 是否只有一张主图思路换了几个标题
- 是否靠方图裁切假装成详情页
- 尺寸页是否出现不必要的标注线段

如果自检不合格，先返工，再交付，不要把“差不多”版本当成完成版。

## 清理规则

- 临时图、缓存图、提示词草稿、中间导出、被替换版本，任务结束后清理
- 只清理工作区内路径
- 不删除用户未确认的外部文件
- 最终只保留成品图和必要参考素材

## 最终检查清单

交付前确认：

1. 白底图、`1:1` 主图、`3:4` 主图、`3:4` 详情图齐全
1. 详情图不是主图样式重复
1. 所有竖版页都是真正竖版构图，不是后裁切补比例
1. 花型、花边、材质、颜色符合参考图
1. 文字没有错字、截断、遮挡和不可读问题
1. `SKU` 表格已回填并保存
1. 成品目录已落盘
1. 中间稿已清理
