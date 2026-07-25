from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import textwrap
from dataclasses import asdict, dataclass
from pathlib import Path

from openpyxl import load_workbook
from PIL import Image, ImageColor, ImageDraw, ImageFont


WORKFLOW_ROOT = Path(__file__).resolve().parents[2]
ROOT = WORKFLOW_ROOT.parent
PRODUCT_ROOT = WORKFLOW_ROOT / "产品素材"
OUTPUT_ROOT = WORKFLOW_ROOT / "输出"
CACHE_ROOT = OUTPUT_ROOT / "image2缓存"
GENERATED_IMAGE_ROOT = Path(os.environ.get("CODEX_HOME", str(Path.home()))) / "generated_images"
FONT_PATH = Path(r"C:\Windows\Fonts\msyh.ttc")
SERIF_FONT_PATH = Path(r"C:\Windows\Fonts\STSONG.TTF")
DISPLAY_FONT_PATH = Path(r"C:\Windows\Fonts\georgia.ttf")
CURRENT_PRODUCT_NAME = ""


PRODUCT_COPY = {
    "1号品": {
        "title": "北欧米白深灰蓝波点流苏桌布",
        "guide_title": "米白蓝灰波点流苏桌布",
        "title_direction": "北欧低饱和波点桌布",
        "house_style": "北欧奶油原木家居风",
        "house_palette": "浅橡木、米白、雾灰、浅灰蓝",
        "visual_traits": "米白底、低饱和深蓝灰波点、流苏边、轻亚麻感",
        "style_tags": ["北欧简约", "低饱和", "波点", "流苏边", "轻亚麻感"],
        "hero_title": "米白蓝灰点",
        "hero_subtitle": "颜色柔和，家用更耐看",
        "pattern_label": "低饱和波点",
        "scene_hint": "适合日常餐桌、茶几、民宿陈设",
    },
    "2号品": {
        "title": "复古深底碎花流苏棉布桌布",
        "guide_title": "深底黄白碎花流苏桌布",
        "title_direction": "复古田园小碎花棉布桌布",
        "house_style": "复古田园木色庭院风",
        "house_palette": "深木色、原木、奶油白、鼠尾草绿、陶土色",
        "visual_traits": "深咖啡底、黄白小碎花、米白流苏花边、薄棉布、自然垂感",
        "style_tags": ["复古田园", "深底碎花", "米白流苏", "棉布印花", "轻薄垂感"],
        "hero_title": "深底黄白碎花",
        "hero_subtitle": "复古田园感更明显，木色餐桌更好搭",
        "pattern_label": "复古碎花更耐看",
        "scene_hint": "适合餐桌、早餐角、边柜、复古家居陈列",
    },
    "3号品": {
        "title": "法式浅灰小碎花流苏棉布桌布",
        "guide_title": "浅灰小碎花流苏桌布",
        "title_direction": "法式静雅浅灰小碎花桌布",
        "house_style": "法式静雅浅灰家居风",
        "house_palette": "雾灰、奶油白、浅木色、淡黄、鼠尾草绿",
        "visual_traits": "浅灰底、细小碎花印花、细短米白编结花边、轻薄棉布、自然垂感",
        "style_tags": ["法式静雅", "浅灰小碎花", "细短流苏", "轻薄棉布", "自然垂感"],
        "hero_title": "浅灰小碎花",
        "hero_subtitle": "细碎更耐看，边角更轻巧",
        "pattern_label": "浅灰小碎花",
        "scene_hint": "适合餐桌、边柜、阳台茶桌、法式家居陈列",
    },
    "5号品": {
        "title": "深蓝小白花流苏棉布桌布",
        "guide_title": "深蓝小白花流苏桌布",
        "title_direction": "深蓝法式编辑感小白花桌布",
        "house_style": "深蓝法式轻复古家居风",
        "house_palette": "浅米色、暖木色、奶油白、雾灰、少量金属点缀",
        "visual_traits": "深蓝底、细小白花点状分布、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["深蓝白花", "法式编辑感", "米白流苏", "轻薄棉布", "自然垂感"],
        "hero_title": "深蓝白花",
        "hero_subtitle": "颜色干净，编辑感更强",
        "pattern_label": "深蓝小白花",
        "scene_hint": "适合餐桌、边柜、茶桌与生活方式陈设",
    },
    "6号品": {
        "title": "浅灰小碎花流苏棉布桌布",
        "guide_title": "浅灰小碎花流苏桌布",
        "title_direction": "浅灰法式编辑感小碎花桌布",
        "house_style": "法式静雅浅灰家居风",
        "house_palette": "雾灰、奶油白、浅木色、淡米色、鼠尾草绿",
        "visual_traits": "浅灰底、细小碎花印花、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["法式编辑感", "浅灰小碎花", "高级版式", "轻薄棉布", "自然垂感"],
        "hero_title": "浅灰小碎花",
        "hero_subtitle": "轻柔落边，日常耐看",
        "pattern_label": "浅灰小碎花",
        "scene_hint": "优先选择能衬托浅灰细碎花、轻薄垂感与米白花边的真实家居场景；家具和道具需随画面功能变化，不套用固定空间。",
    },
    "7号品": {
        "title": "紫灰小黄花流苏棉布桌布",
        "guide_title": "紫灰小黄花流苏桌布",
        "title_direction": "紫灰法式轻复古小黄花桌布",
        "house_style": "法式轻复古暖灰家居风",
        "house_palette": "紫灰、奶油白、浅橡木、暖灰、少量黄铜或陶器色",
        "visual_traits": "紫灰底、细小黄色花枝印花、米白编结流苏花边、编结带下有一小截连接线再接流苏头、花边总宽约3厘米、轻薄棉布、自然垂感",
        "style_tags": ["法式轻复古", "紫灰小黄花", "高级版式", "轻薄棉布", "自然垂感"],
        "hero_title": "紫灰小黄花",
        "hero_subtitle": "柔和复古，日常耐看",
        "pattern_label": "紫灰小黄花",
        "scene_hint": "优先选择能衬托紫灰底色、黄色小花枝和米白编结流苏花边的真实家居场景；家具以浅木、暖灰、奶油白为主，避免高饱和紫色堆叠；流苏花边必须保持参考图的颜色和结构：编结带下有一小截连接线再接流苏头，总宽约3厘米，不能做成长坠流苏。",
    },
    "8号品": {
        "title": "复古拼布印花流苏棉布桌布",
        "guide_title": "复古拼布流苏桌布",
        "title_direction": "暖棕复古拼布编辑感桌布",
        "house_style": "复古民宿拼布家居风",
        "house_palette": "燕麦白、暖棕、焦糖、旧木色、少量墨黑",
        "visual_traits": "暖棕米白复古拼布、图块层次明显、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["复古拼布", "暖棕米白", "民宿编辑感", "轻薄棉布", "自然垂感"],
        "hero_title": "暖棕拼布",
        "hero_subtitle": "图块复古，氛围更完整",
        "pattern_label": "复古拼布印花",
        "scene_hint": "优先选择能衬托暖棕米白拼布图块、复古旧木和安静墙面的真实家居场景；避免法式浅灰和轻飘小花套路，转向民宿、餐边柜、长桌与旧木台面的复古编辑感。",
    },
    "9号品": {
        "title": "深底黄白碎花流苏棉布桌布",
        "guide_title": "深底黄白碎花流苏桌布",
        "title_direction": "深底英式早餐感碎花桌布",
        "house_style": "英式乡村早餐家居风",
        "house_palette": "深炭灰、燕麦白、黄油色、橄榄绿、旧木色",
        "visual_traits": "深底、白色小花簇配少量黄花点、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["英式乡村", "深底小花", "黄白点花", "轻薄棉布", "自然垂感"],
        "hero_title": "深底黄白花",
        "hero_subtitle": "早餐感更强，颜色更跳",
        "pattern_label": "黄白碎花",
        "scene_hint": "优先选择清晨厨房、早餐桌、窗边木桌等英式乡村生活场景；让黄白小花更明快，但避免和深蓝法式、黑底晚间场景混成一类。",
    },
    "10号品": {
        "title": "雾紫灰小花流苏棉布桌布",
        "guide_title": "雾紫灰小花流苏桌布",
        "title_direction": "雾紫灰暖复古小花桌布",
        "house_style": "暖灰法式复古家居风",
        "house_palette": "雾紫灰、奶油白、浅胡桃木、亚麻灰、少量黑色点缀",
        "visual_traits": "雾紫灰底、白色小花簇配少量黑色小花点、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["暖灰复古", "雾紫灰", "黑白小花", "轻薄棉布", "自然垂感"],
        "hero_title": "雾紫灰小花",
        "hero_subtitle": "灰紫更安静，复古更柔和",
        "pattern_label": "雾紫灰碎花",
        "scene_hint": "优先选择暖灰墙面、浅胡桃木、亚麻靠垫和较安静的室内场景；和 7号品拉开，不用黄色花枝语义，保持更静、更雾感的复古气质。",
    },
    "11号品": {
        "title": "米白棕黑小花流苏棉布桌布",
        "guide_title": "米白棕黑小花流苏桌布",
        "title_direction": "米白乡村餐叙感小花桌布",
        "house_style": "奶油乡村餐叙家居风",
        "house_palette": "米白、暖棕、墨黑、橄榄绿、浅木色",
        "visual_traits": "米白底、暖棕小花簇配少量墨黑小花、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["奶油乡村", "米白底小花", "暖棕墨黑", "轻薄棉布", "自然垂感"],
        "hero_title": "米白暖棕花",
        "hero_subtitle": "底色更轻，日常更好搭",
        "pattern_label": "米白小花",
        "scene_hint": "优先选择奶油色厨房、浅木餐桌、温和日光和更日常的家用场景；和 9号品同属乡村系，但这里更轻、更干净，不做深底早餐桌。",
    },
    "12号品": {
        "title": "黑底粉白小花流苏棉布桌布",
        "guide_title": "黑底粉白小花流苏桌布",
        "title_direction": "黑底现代花册感小花桌布",
        "house_style": "现代杂志感公寓风",
        "house_palette": "炭黑、旧粉、奶白、烟灰、少量黄油色",
        "visual_traits": "黑底、稀疏分布的粉白小花与少量淡黄点花、米白编结流苏花边、轻薄棉布、自然垂感",
        "style_tags": ["现代杂志感", "黑底小花", "粉白点花", "轻薄棉布", "自然垂感"],
        "hero_title": "黑底粉白花",
        "hero_subtitle": "底色更深，画面更利落",
        "pattern_label": "黑底小花",
        "scene_hint": "优先选择现代公寓、低饱和深色桌面、干净墙面和更有杂志封面感的室内场景；和 9号品同是深底，但这里更利落、更都市，不做早餐乡村语义。",
    },
}


@dataclass
class ProductContext:
    product_name: str
    product_dir: Path
    workbook_path: Path
    texture_image: Path
    edge_image: Path
    title: str
    guide_title: str
    title_direction: str
    house_style: str
    house_palette: str
    visual_traits: str
    category: str
    material: str
    sizes: list[str]
    prices: list[str]
    style_tags: list[str]
    hero_title: str
    hero_subtitle: str
    pattern_label: str
    scene_hint: str


@dataclass
class SceneSpec:
    scene_id: str
    bucket: str
    aspect_label: str
    size: tuple[int, int]
    headline: str
    subtitle: str
    prompt: str


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if FONT_PATH.exists():
        return ImageFont.truetype(str(FONT_PATH), size=size)
    return ImageFont.load_default()


def load_serif_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if SERIF_FONT_PATH.exists():
        return ImageFont.truetype(str(SERIF_FONT_PATH), size=size)
    return load_font(size)


def load_display_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if DISPLAY_FONT_PATH.exists():
        return ImageFont.truetype(str(DISPLAY_FONT_PATH), size=size)
    return load_serif_font(size)


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def reset_dir(path: Path) -> None:
    if path.exists():
        for child in path.iterdir():
            if child.is_file():
                child.unlink()
            else:
                shutil.rmtree(child)
    path.mkdir(parents=True, exist_ok=True)


def wrap_text(text: str, width: int) -> list[str]:
    return textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False)


def wrap_text_pixels(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int) -> list[str]:
    if not text:
        return [""]
    lines: list[str] = []
    current = ""
    for char in text:
        trial = current + char
        bbox = draw.textbbox((0, 0), trial, font=font)
        if current and (bbox[2] - bbox[0]) > max_width:
            lines.append(current)
            current = char
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


def text_block_height(line_count: int, font_size: int, line_gap: int) -> int:
    if line_count <= 0:
        return 0
    return line_count * font_size + (line_count - 1) * line_gap


def measure_text_block(
    draw: ImageDraw.ImageDraw,
    *,
    title: str,
    body: str,
    title_font_size: int,
    body_font_size: int,
    title_width_px: int,
    body_width_px: int,
    line_gap: int,
) -> tuple[int, list[str], list[str]]:
    title_font = load_font(title_font_size)
    body_font = load_font(body_font_size)
    title_lines = wrap_text_pixels(draw, title, title_font, title_width_px)
    body_lines = wrap_text_pixels(draw, body, body_font, body_width_px)
    total_height = text_block_height(len(title_lines), title_font_size, line_gap) + 8 + text_block_height(len(body_lines), body_font_size, line_gap)
    return total_height, title_lines, body_lines


def draw_multiline(
    draw: ImageDraw.ImageDraw,
    text: str,
    xy: tuple[int, int],
    font: ImageFont.ImageFont,
    fill: str,
    line_gap: int = 8,
    max_chars: int = 12,
) -> int:
    x, y = xy
    max_width_px = int(font.size * max_chars * 1.05)
    for line in wrap_text_pixels(draw, text, font, max_width_px):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + line_gap
    return y


def crop_cover(source: Image.Image, size: tuple[int, int], focus_bottom: bool = False) -> Image.Image:
    target_w, target_h = size
    src_ratio = source.width / source.height
    dst_ratio = target_w / target_h
    if src_ratio > dst_ratio:
        new_h = target_h
        new_w = int(new_h * src_ratio)
    else:
        new_w = target_w
        new_h = int(new_w / src_ratio)
    resized = source.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = max((new_w - target_w) // 2, 0)
    top = max(new_h - target_h - 40, 0) if focus_bottom else max((new_h - target_h) // 2, 0)
    return resized.crop((left, top, left + target_w, top + target_h))


def clean_edge_source(source: Image.Image) -> Image.Image:
    right = int(source.width * 0.8)
    bottom = int(source.height * 0.9)
    return source.crop((0, 0, right, bottom))


def clean_text(value: object, fallback: str) -> str:
    text = str(value or "").strip()
    if not text:
        return fallback
    if "?" in text and len(text.replace("?", "")) <= 2:
        return fallback
    return text


def build_listing_title(ctx: ProductContext) -> str:
    title = ctx.title.strip()
    if len(title) >= 30:
        return title[:30]

    suffix_parts: list[str] = []
    if ctx.category == "桌布":
        suffix_parts.extend(["餐桌", "茶几", "边柜", "装饰", "盖布", "家用", "布艺"])
    suffix_parts.extend([ctx.material, ctx.category, ctx.guide_title, ctx.title_direction])

    for part in suffix_parts:
        clean_part = str(part).replace("、", "").replace("，", "").replace(" ", "").strip()
        if not clean_part:
            continue
        if clean_part in title:
            continue
        title += clean_part
        if len(title) >= 30:
            return title[:30]
    return title[:30]


def build_guide_title(ctx: ProductContext) -> str:
    title = ctx.guide_title.strip()
    if len(title) >= 15:
        return title[:15]

    suffix_parts: list[str] = ["餐桌", "盖布", "家用", "台布", "茶几"]
    for part in suffix_parts:
        if len(title) >= 15:
            break
        if part in title:
            continue
        title += part
    if len(title) < 15:
        title += "布艺装饰"
    return title[:15]


def read_visual_copy(product_name: str) -> dict[str, str | list[str]]:
    copy = PRODUCT_COPY.get(product_name)
    if copy:
        return copy

    md_path = PRODUCT_ROOT / "印花布品类" / "识别分组结果.md"
    if not md_path.exists():
        raise RuntimeError(f"{product_name} 缺少产品文案与识别描述。")

    lines = md_path.read_text(encoding="utf-8").splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == f"- `{product_name}`":
            start = index
            break
    if start is None:
        raise RuntimeError(f"识别分组结果中未找到 {product_name}。")

    block: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("- `") and line.strip() != f"- `{product_name}`":
            break
        if line.strip():
            block.append(line.strip())

    title_direction = ""
    visual_traits = ""
    for line in block:
        if line.startswith("- 标题方向："):
            title_direction = line.split("：", 1)[1].strip()
        if line.startswith("- 视觉特征："):
            visual_traits = line.split("：", 1)[1].strip()

    if not title_direction:
        title_direction = f"{product_name}棉布桌布"
    if not visual_traits:
        visual_traits = "印花棉布、统一米白流苏花边、轻薄自然垂感"

    return {
        "title": title_direction[:30],
        "guide_title": title_direction[:30],
        "title_direction": title_direction,
        "house_style": "根据花型、色调和材质匹配的真实家居编辑风格",
        "house_palette": "以产品底色和花型色为主，家具与道具低饱和辅助",
        "visual_traits": visual_traits,
        "style_tags": ["印花桌布", "棉布", "流苏边", "轻薄垂感"],
        "hero_title": title_direction[:8],
        "hero_subtitle": visual_traits[:24],
        "pattern_label": title_direction[:10],
        "scene_hint": "适合家用餐桌、茶几、边柜和生活化陈设",
    }


def read_context(product_name: str) -> ProductContext:
    product_dir = PRODUCT_ROOT / product_name
    if not product_dir.exists():
        raise RuntimeError(f"产品目录不存在：{product_dir}")

    workbook_path = next(product_dir.glob("*.xlsx"))
    images = sorted([path for path in product_dir.iterdir() if path.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}])
    texture_image = next((path for path in images if "_ref" in path.stem.lower()), None)
    if texture_image is None:
        texture_image = next((path for path in images if "_source" not in path.stem.lower()), None)
    if texture_image is None:
        raise RuntimeError(f"{product_dir} 缺少布样参考图。")

    local_edge = next((path for path in images if "edge" in path.stem.lower() or "花边" in path.stem), None)
    global_edge = PRODUCT_ROOT / "花边图" / "统一花边参考图.jpg"
    edge_image = local_edge if local_edge else global_edge
    if not edge_image.exists():
        raise RuntimeError(f"{product_dir} 缺少花边参考图。")

    wb = load_workbook(workbook_path)
    ws = wb["SKU信息登记"]
    sizes = [str(cell.value) for cell in ws[7][1:4] if cell.value]
    prices = [str(cell.value) for cell in ws[8][1:4] if cell.value]
    category = clean_text(ws["B4"].value, "桌布")
    material = clean_text(ws["B10"].value, "棉布")

    copy = read_visual_copy(product_name)
    if product_name in PRODUCT_COPY:
        title = str(copy["title"])[:30]
        guide_title = str(copy["guide_title"])[:30]
        style_raw = "、".join(copy["style_tags"])
    else:
        title = clean_text(ws["B2"].value, str(copy["title"]))[:30]
        guide_title = clean_text(ws["B3"].value, str(copy["guide_title"]))[:30]
        style_raw = clean_text(ws["B6"].value, "、".join(copy["style_tags"]))
    style_tags = [item.strip() for item in style_raw.replace("，", "、").split("、") if item.strip()]

    return ProductContext(
        product_name=product_name,
        product_dir=product_dir,
        workbook_path=workbook_path,
        texture_image=texture_image,
        edge_image=edge_image,
        title=title,
        guide_title=guide_title,
        title_direction=str(copy["title_direction"]),
        house_style=str(copy["house_style"]),
        house_palette=str(copy["house_palette"]),
        visual_traits=str(copy["visual_traits"]),
        category=category,
        material=material,
        sizes=sizes,
        prices=prices,
        style_tags=style_tags,
        hero_title=str(copy["hero_title"]),
        hero_subtitle=str(copy["hero_subtitle"]),
        pattern_label=str(copy["pattern_label"]),
        scene_hint=str(copy["scene_hint"]),
    )


def build_prompt(
    ctx: ProductContext,
    *,
    aspect_label: str,
    scene_name: str,
    furniture_palette: str,
    decor_notes: str,
    composition: str,
    light: str,
    props: str,
    focus: str,
) -> str:
    constraint_profile = {
        "must_keep": [
            "reference fabric pattern reproduced exactly",
            "same floral dot size, density, spacing, and irregular placement as the source",
            "exact off-white woven tassel lace edge from the reference image",
            "thin cotton drape with natural corners",
        ],
        "forbidden": [
            "pattern redesign",
            "flower reshaping",
            "flower spacing changes",
            "motif rotation",
            "motif swapping",
            "motif averaging",
            "simplification of the print",
            "invented decorative pattern",
        ],
    }
    return "\n".join(
        [
            "Use case: photorealistic-natural",
            f"Asset type: Taobao {aspect_label} tablecloth listing image",
            f"Primary request: generate one premium ecommerce lifestyle image for {ctx.title}",
            "Input images: Image 1 reference fabric pattern; Image 2 is the exact correct tassel lace edge reference and must be matched closely",
            f"Scene/backdrop: {scene_name}",
            f"Scene direction: {ctx.scene_hint}",
            f"House style: {ctx.house_style}",
            f"House palette: {ctx.house_palette}",
            f"Furniture palette: {furniture_palette}",
            f"Decor notes: {decor_notes}",
            f"Product visual identity: this product's independent direction is {ctx.house_style}; build the room, furniture, light, and lens language from {ctx.visual_traits} and {', '.join(ctx.style_tags)} rather than copying another product set.",
            "Anti-repetition constraint: do not reuse the immediately previous product's hero formula, furniture combination, prop group, camera rhythm, or room zone; premium editorial quality is required, but the scene style must be product-specific.",
            "Constraint: keep a coherent visual world for this product, but vary scene function, support surface, room zone, camera height, crop, and props across the full set.",
            "Furniture variety constraint: across the product set, rotate compatible support types such as dining table, tea table, sideboard, console, bench, window ledge, breakfast nook, or pedestal; include wood, European, American, modern, or soft-home furniture only when it fits the product visual identity.",
            "Prop variety constraint: do not repeat a single vase-plus-cup formula. Rotate understated props such as ceramic vessel, slim book, tray, glassware, fruit bowl, modest branch, candle, folded napkin, plate, pitcher, or cushion; keep 1-3 props unless the scene is a hosting table.",
            "Depth-of-field constraint: use deliberate lens variation. Full scenes should have room depth, drape scenes should have edge-focused shallow separation, print studies should use high-oblique or top-down clarity, and material pages should use macro/raking-light depth. Keep the product and trim sharp.",
            "Constraint: use noticeably different camera angles across scenes; choose a dining table, tea table, console, sideboard, bench, ledge, or other domestic support only when it suits this product's pattern, color, material, and intended use.",
            "Constraint: every scene must show at least one visible real edge or corner with the exact trim; keep the tabletop fabric smooth, flat, and purchase-ready, with only light natural folds on the hanging drop.",
            "Constraint: the tablecloth corners must hang down naturally and softly; do not prop them open, brace them upward, or make them look stiff.",
            f"Subject: {ctx.visual_traits}; the product is a thin cotton printed tablecloth with the exact off-white woven tassel lace edge from Image 2 reference, a narrow braided border, a short connector strand below the border, and a small tassel head at the end; the tassels must not grow directly from the braided border; the trim color and structure must stay the same as Image 2; the entire trim including braid, connector, and tassel head must read about 3 cm wide, do not turn it into a long fringe",
            "Style/medium: premium ecommerce photography, realistic home textile rendering",
            f"Composition/framing: {composition}",
            f"Lighting/mood: {light}",
            "Color palette: keep the product color accurate; warm neutral interior tones are allowed but must not shift the tablecloth colors",
            "Materials/textures: thin cotton print, clear woven textile texture, smooth flat tabletop surface, natural drape at the edge only, no plastic sheen, no heavy thick fabric look",
            "Constraint profile (JSON):",
            json.dumps(constraint_profile, ensure_ascii=False, indent=2),
            f"Constraints: keep the pattern accurate and readable; tassel trim must be visible in every image and natural; the edge must include the braided band, short connector strand, and compact tassel head from Image 2; the trim color must not change; the print must be an exact reproduction of the reference fabric with no inventive redesign, no flower reshaping, no spacing changes, no simplification, no motif rotation, no motif swapping, no motif averaging; the floral dots must stay at the same density, same size, and same irregular placement as the source; {focus}; use props like {props}; no text; no watermark",
            "Typography direction: generate no text in the image. Reserve a naturally quiet wall, shadow, curtain, floor, foreground blur, or defocused zone where short Chinese copy can later sit directly on the photograph without a panel. The copy zone does not need to move for its own sake; prioritize varied editorial typography rhythm later, such as large cover title, small caption, side note, material annotation, or no-copy closing frame, while still keeping one edge trim visible.",
            "Avoid: a copied scene template from another product, collage, patchwork layout board, wrinkled messy tabletop fabric, flat pasted fabric, floating cloth, excessive blur, deformed tassels, missing connector strands, tassels growing directly from the border, extra layers, synthetic sheen, thick upholstery look, watermark, generated lettering",
        ]
    )


def select_editorial_scene_direction(ctx: ProductContext) -> dict[str, str]:
    """Match setting vocabulary to the product instead of reusing a fixed room template."""
    signals = " ".join([ctx.house_style, ctx.house_palette, ctx.visual_traits, *ctx.style_tags]).lower()
    if any(token in signals for token in ("深蓝", "深咖", "深底", "高对比", "复古")):
        return {
            "mood": "warm editorial vintage interior with controlled shadow and an intimate but credible home atmosphere",
            "surfaces": "walnut dining table, aged oak sideboard, European turned-leg table, cream upholstered chair, dark stained American breakfast bench, warm plaster, restrained brass or smoked glass",
            "props": "rotate ceramic vessel, slim book, modest glassware, small branch, brass candlestick, fruit bowl, folded napkin, or simple pitcher",
            "light": "rotate soft side-window light, low-contrast late-afternoon light, warm practical side glow, and shallow foreground-to-background falloff",
        }
    if any(token in signals for token in ("波点", "条纹", "几何", "北欧")):
        return {
            "mood": "graphic Nordic or quiet contemporary interior with disciplined lines and clean color separation",
            "surfaces": "pale oak dining table, ash bench, matte plaster ledge, painted wood console, pale stone pedestal, clean-lined black metal side table",
            "props": "rotate geometric ceramic, clear glass, restrained book, tray, folded napkin, simple plate, or low vase",
            "light": "rotate clean diffuse daylight, crisp window shadow, high-oblique print clarity, and controlled directional edge light",
        }
    if any(token in signals for token in ("田园", "暖色", "黄白", "陶土", "乡村")):
        return {
            "mood": "relaxed rustic or Mediterranean-inspired domestic setting, refined rather than themed",
            "surfaces": "weathered pine table, farmhouse breakfast table, shaker cabinet, painted hutch, cane chair, warm plaster ledge, simple Mediterranean stone surface",
            "props": "rotate small ceramic jug, fruit bowl, modest seasonal branch, glass pitcher, plate stack, checked napkin, candle, or woven basket",
            "light": "rotate warm natural daylight, breakfast-window side light, soft shade, shallow table-edge focus, and raking material light",
        }
    return {
        "mood": "quiet French, Scandinavian, or soft contemporary editorial interior selected for a light delicate textile",
        "surfaces": "ash dining table, pale oak tea table, limewash wall ledge, pale stone console, cream pedestal, cane bench, soft upholstered chair, simple window table",
        "props": "rotate low ceramic vessel, cup, small branch, slim book, tray, glassware, folded linen, candle, or modest flowers",
        "light": "rotate soft side-window daylight, curtain-diffused light, gentle shadow separation, foreground blur, and macro raking light",
    }


def build_adaptive_scene_sets(ctx: ProductContext) -> tuple[list[tuple[str, str, str, str, str, str, str, str, str]], list[tuple[str, str, str, str, str, str, str, str, str]], list[tuple[str, str, str, str, str, str, str, str, str]]]:
    direction = select_editorial_scene_direction(ctx)
    surfaces = direction["surfaces"]
    props = direction["props"]
    light = direction["light"]
    mood = direction["mood"]
    square = [
        ("sq01", "整体场景", f"{mood}; choose the strongest compatible table or tea surface, not necessarily a dining table", surfaces, "2-3 props selected for this product, not the same as later scenes", "square three-quarter full scene, product is dominant, two natural hanging edges visible, 35-50 mm room-depth feeling", light, props, "show the product in a believable use scene"),
        ("sq02", "花型近看", f"{mood}; restrained tabletop pattern study on a different support material from sq01", surfaces, "one prop only, placed near the edge so print remains readable", "square medium-close crop at tabletop height, fabric occupies the visual center, 50-85 mm shallow separation", "clean directional daylight or soft shadow edge", "one plate, glass, small book, or ceramic different from sq01", "show pattern scale and true color"),
        ("sq03", "自然垂感", f"{mood}; close study of one relaxed corner over a support surface not used in sq01 or sq02", surfaces, "nearly no props; edge and gravity are the subject", "square close crop, camera at the hanging edge, trim and relaxed fold crisp, background falls softly away", "controlled raking side light", "no prop or one very small neutral cue", "show thin material and natural drape"),
        ("sq04", "生活方式", f"{mood}; a second credible home-use moment in a different room zone and furniture family from sq01", surfaces, "new prop group, such as book+cup, pitcher+fruit, tray+candle, or branch+glassware", "square wider editorial view, surface and product clearly readable, no repeated chair-pair composition, foreground depth allowed", light, props, "show adaptability without reusing the cover scene"),
        ("sq05", "光影细节", f"{mood}; quiet textile still life with naturally occurring window, wall, curtain, or shadow framing", surfaces, "one understated prop and a visibly quiet copy zone, not the prop used in sq02", "square close but breathable composition, one corner fold and trim as focal point, 85-100 mm macro feeling", "soft directional daylight with visible falloff", "one cup, slim book, candle, or ceramic selected to differ from prior scenes", "create a premium photographic close"),
    ]
    portrait = [
        ("pt01", "画册封面", f"{mood}; full lifestyle cover scene on the best-fitting domestic surface, with a clear furniture identity", surfaces, "2-3 minimal props and a naturally quiet title area", "portrait full scene, product large in frame, clear room depth, no template-like symmetry, 35-50 mm feeling", light, props, "make a persuasive editorial cover"),
        ("pt02", "餐叙氛围", f"{mood}; a hosting or daily ritual scene chosen to suit the product, distinct from pt01 in furniture and props", surfaces, "a different prop family from pt01, such as glassware+plate, book+cup, fruit+pitcher, or tray+candle", "portrait medium-wide scene with foreground depth and a different camera height, product sharp and background soft", "side-window or late-afternoon light different from pt01", props, "show a believable lifestyle moment"),
        ("pt03", "图案观察", f"{mood}; elevated or top-down pattern composition using a support surface that does not compete with the print", surfaces, "minimal tabletop objects, ideally one prop only", "portrait elevated crop, product pattern and real scale immediately readable, fabric flat and sharp", "clean diffuse light or soft overhead daylight", "one plate, cup, small vessel, or book different from pt02", "show color and motif accurately"),
        ("pt04", "家具搭配", f"{mood}; use a console, sideboard, bench, ledge, tea surface, or other non-repeated furniture selected for this product", surfaces, "new styling group; avoid repeating vase/cup unless visually necessary", "portrait environmental composition, different room function from all prior scenes, stronger foreground or background depth", "light pattern distinct from pt01-pt03", props, "show product compatibility without forcing a dining set"),
        ("pt05", "边角触感", f"{mood}; textile and edge study with simple structural background", surfaces, "no decorative clutter; only one small scale cue if needed", "portrait close-up, hem, weave, and natural fold sharp; background falls away with 85-100 mm macro feeling", "raking side light that reveals weave", "no prop or one neutral ceramic different from prior pages", "show real material and edge construction"),
    ]
    detail = [
        ("dt01", "详情首屏", f"{mood}; strongest product-led full scene selected from the product's best use case", surfaces, "minimal props and one naturally quiet copy zone, not always upper right", "portrait full-bleed hero, product fills the image with realistic depth, 35-50 mm editorial cover feeling", light, props, "create purchase desire through photography"),
        ("dt02", "自然落边", f"{mood}; low-angle drape study on a different fitting domestic support", surfaces, "trim is visible, no staging clutter", "portrait low-angle medium-close composition, relaxed overhang and real edge structure, shallow background separation", "controlled side light", "one restrained object at most, different from dt01", "show how the cloth falls naturally"),
        ("dt03", "花型细看", f"{mood}; elevated print study with accurate motif scale and color", surfaces, "minimal objects that frame but never cover the product", "portrait top-down or high-angle crop, fabric pattern is the main subject, copy zone may be low-left or side-column", "clean diffuse or soft overhead light", "one cup, plate, small vase, or book, not repeated from dt02", "make the print easy to inspect"),
        ("dt04", "生活片段", f"{mood}; a distinct credible daily-use scene in another room zone and furniture family", surfaces, "new prop group and a different copy zone", "portrait scene with foreground framing and a non-repeated camera height; use doorway, chair back, curtain edge, or shadow only if it does not cover the product", light, props, "extend lifestyle imagination without copying dt01"),
        ("dt05", "材质花边", f"{mood}; macro textile study under raking light", surfaces, "no water, no performance demonstration, no busy props", "portrait macro or close crop, weave and actual edge treatment in sharp focus; background softly falls away", "soft raking light with clear texture", "no prop or one tiny scale cue", "show material, hem, and trim accurately"),
        ("dt06", "尺寸与收尾", f"{mood}; wide in-scale domestic frame chosen for the product's most natural use", surfaces, "minimal styling and a quiet area for a short size line, can be no-copy if image is strong", "portrait wide frame, furniture scale and relaxed product overhang visible, quieter final camera rhythm", "soft daylight or calm practical glow different from dt01", props, "close with a clear sense of scale and calm"),
    ]
    return square, portrait, detail


def build_scene_specs(ctx: ProductContext) -> list[SceneSpec]:
    square_scenes, portrait_scenes, detail_scenes = build_adaptive_scene_sets(ctx)
    specs: list[SceneSpec] = [
        SceneSpec(
            scene_id="white01", bucket="white", aspect_label="白底图", size=(1536, 1536),
            headline=ctx.hero_title, subtitle=ctx.hero_subtitle,
            prompt="\n".join([
                "Use case: product-mockup", "Asset type: Taobao white background product image",
                f"Primary request: create one photorealistic product image for {ctx.title}",
                "Input images: Image 1 reference fabric pattern; Image 2 is the exact correct tassel lace edge reference and must be matched closely",
                f"Subject: {ctx.visual_traits}; neatly draped on a real solid table, full product shape readable with naturally relaxed corners and visible narrow trim",
                "Scene/backdrop: pure clean white studio background; Style/medium: clean ecommerce studio photography",
                "Constraints: accurate print and edge reference, thin natural drape, no text, no watermark, no room scene, no floating cloth, no thick fabric, no deformed tassels",
            ]),
        )
    ]
    for scenes, bucket, aspect_label, size in ((square_scenes, "square", "1:1主图", (1536, 1536)), (portrait_scenes, "portrait", "3:4主图", (1536, 2048)), (detail_scenes, "detail", "详情页场景", (1536, 2048))):
        for scene_id, label, scene_name, furniture_palette, decor_notes, composition, scene_light, scene_props, focus in scenes:
            specs.append(SceneSpec(scene_id=scene_id, bucket=bucket, aspect_label=aspect_label, size=size, headline=label, subtitle=focus, prompt=build_prompt(ctx, aspect_label=aspect_label, scene_name=scene_name, furniture_palette=furniture_palette, decor_notes=decor_notes, composition=composition, light=scene_light, props=scene_props, focus=focus)))
    return specs


def build_scene_specs_legacy(ctx: ProductContext) -> list[SceneSpec]:
    """Deprecated fixed-scene catalogue retained only for source-history comparison.

    Production calls build_scene_specs(), which uses build_adaptive_scene_sets().
    Do not add new product scenes here.
    """
    if ctx.product_name == "6号品":
        square_scenes = [
            ("sq01", "奶油拱门", "soft french editorial still life inside a cream arch niche with a pale stone plinth", "cream arch niche, pale stone plinth, ivory pedestal", "one tall ceramic vase, one cup and saucer, one slim book, very quiet opener mood", "square composition, centered still-life scene, the cloth falls from a plinth instead of a table, one dominant focal prop", "soft side-window morning light", "one tall vase, one cup and saucer, one slim book", "show a gallery-like home vignette and clean drape"),
            ("sq02", "旧木柜", "still life arranged across an old wooden cabinet and a cream wall ledge", "old wooden cabinet, cream wall ledge, antique brass", "books, brass candleholder, dried flowers, cabinet kept secondary", "square composition, three-quarter angle, the cloth overlaps the cabinet edge but does not read as a dining setup", "soft warm indoor light", "books, brass candleholder, small vase", "show heritage editorial mood without ordinary dining-room repetition"),
            ("sq03", "窗边石膏墙", "soft side-window still life beside a pale plaster wall and a low window ledge", "pale plaster wall, low window ledge, soft curtain", "glass tray, white flowers, silver-toned cup, airy shadow separation", "square composition, close but open framing, one hanging corner and large breathing room", "window light with gentle shadow", "glass tray, white flowers, silver-toned cup", "show window-light magazine feel and thin cotton texture"),
            ("sq04", "百叶窗节奏", "louvered-window light rhythm across a calm wall ledge and warm interior backdrop", "louvered window, wall ledge, cream textile accents", "one folded napkin, one small tray, shutter shadow rhythm", "square composition, wide and calm, the cloth reads more horizontal, light rhythm from shutters", "morning sun filtered through shutters", "folded napkin, small tray, cup", "show subtle coordination through light instead of repeated furniture"),
            ("sq05", "低窗台", "close window-edge still life on a low ledge with quiet plaster wall and pale wood", "low window ledge, pale plaster wall, light wood", "one cup, one small book, soft shadow separation, very calm mood", "square composition, close-up angle, corner fold and tassels dominant, still clearly a home scene", "soft directional highlight", "cup, small book, linen napkin", "show light editorial calm and breathable negative space"),
        ]
        portrait_scenes = [
            ("pt01", "奶油拱门", "cream arch opener with a single display plinth centered beneath the niche", "cream arch niche, pale stone wall, ivory plinth", "one tall vase, one cup and saucer, reserve negative space for title", "portrait composition, centered opener, room depth kept soft", "soft side-window daylight", "tall vase, cup and saucer, slim book", "make the cloth read like a cover page in a quiet interior room"),
            ("pt02", "高端静陈", "formal still life with candlelight and a deep quiet wall backdrop", "ivory textile accents, dark wood base, candle glow, soft wine accents", "candles, glassware, books, formal hosting", "portrait composition, deep scene layering, product still first subject", "warm low-contrast evening light", "candle set, glassware, books", "show elevated hospitality without a dining-room cue"),
            ("pt03", "薄纱帘窗侧", "airy window-side still life beside sheer curtains and a soft shadow wall", "sheer curtain, pale plaster, glass highlights", "tea service, small blossoms, light shadow, breathing room", "portrait composition, gentle high angle, cloth fully readable, corners softly visible", "soft morning light", "tea cup, pastry plate, small flowers", "show a quieter morning rhythm and different scene shape"),
            ("pt04", "百叶窗联动", "sunlit shutter-rhythm scene with one coordinated textile accent and a soft cushion echo", "louvered window, warm wood, cream textile panel", "one textile accent, one soft cushion echo, folded cloth napkin, limited coordinated accents", "portrait composition, slightly wider frame, product dominant, room hints secondary", "window stripes and soft shade", "folded cloth napkin, one cushion echo, small tray", "show scene linkage without repeating the same furniture formula"),
            ("pt05", "窗边近景", "close window-edge study with one hanging corner and crisp tassel detail", "cream wall ledge, light oak base, pale floor", "minimal linen napkin, one cup, quiet close-up with breathable space", "portrait composition, close-up with one corner hanging naturally, tassels crisp", "controlled side light with texture emphasis", "plate rim, fork, cup", "show the lightweight cotton drape and edge workmanship"),
        ]
        detail_scenes = [
            ("dt01", "奶油拱门封面页", "magazine opener at a cream arch niche with open negative space", "cream arch niche, pale stone wall, ivory plinth", "one tall vase, one cup and saucer, open negative space", "portrait composition, polished cover shot with clear reserved copy area", "soft natural daylight", "tall vase, cup and saucer, slim book", "build first-screen purchase desire and keep the page editorial"),
            ("dt02", "旧木柜花型页", "pattern study in front of an old wooden cabinet and a quiet cream wall", "old wooden cabinet, cream wall, antique brass", "books, brass candleholder, dried flowers, cabinet kept secondary", "portrait composition, medium-close view with readable pattern area", "soft warm indoor light", "books, brass candleholder, small vase", "focus on flower scale and keep the room secondary"),
            ("dt03", "窗边石膏墙页", "texture note beside a soft side window and a pale plaster wall", "pale plaster wall, light wood ledge, soft curtain", "glass tray, white flowers, silver-toned cup, airy shadow separation", "portrait composition, close framing on one hanging edge", "angled window light with texture shadow", "glass tray, white flowers, silver-toned cup", "focus on texture, tassel trim, and thin cotton feel"),
            ("dt04", "百叶窗联动页", "style link in a bright shutter-rhythm scene", "louvered window, warm oak, cream upholstery", "books, tray, candle, one coordinated wall echo", "portrait composition, wider environment context, more vertical depth", "window stripes with soft shade", "books, tray, candle", "show scene adaptability without repeating the main-image composition"),
            ("dt05", "尺寸页", "size guide at a calm wall niche with sheer curtains and light wood", "wall niche, light wood ledge, calm wall", "minimal props, open negative space, size-selection clarity", "portrait composition, calm background and clear product silhouette", "balanced soft light", "minimal props", "leave visual rhythm suitable for a size selection page"),
            ("dt06", "收尾页", "closing scene in a quiet indoor corner with breathing room", "pale plaster wall, light wood ledge, warm neutral interior", "one cup, one book, soft shadow, airy closing page", "portrait composition, centered but airy, suitable for a final page", "soft directional highlight", "cup, book, small branch", "leave a memorable closing page and keep the whole set editorial"),
        ]
    elif ctx.product_name == "3号品":
        square_scenes = [
            ("sq01", "法式餐桌", "soft french dining room with ash wood table, ivory upholstered chairs, and pale gray plaster wall", "ash wood table, ivory chair, pale ceramic dishware", "gauze curtains, a tiny yellow floral vase, quiet modern french home feel", "square composition, three-quarter angle, full tabletop visible, tassels visible on two sides", "soft side-window morning light", "plates, glassware, folded cloth napkin", "show the overall pattern clearly"),
            ("sq02", "阳台晨光", "bright balcony breakfast nook with a round oak table and light rattan chair", "round oak table, rattan chair, ivory tabletop accessories", "sheer curtain, white kettle, small bud vase, airy morning lifestyle", "square composition, slightly elevated angle, one near corner visible, edge drape visible", "warm morning sun with gentle shade", "tea cup, toast plate, small vase", "show a fresh and airy hosting atmosphere"),
            ("sq03", "圆桌茶点", "round tea table with a square tablecloth, softly draped corners, beside tall plants and a woven seat", "round woven chair, cream tabletop, pale wood rim", "tea service, small blossoms, airy sunroom atmosphere", "square composition, close but open framing, the square cloth on the round table reads clearly", "soft afternoon light", "book, cup, small flower, tray", "show lightweight drape and everyday comfort"),
            ("sq04", "玄关陈列", "clean entry console with cream wall, brass frame, and a pale wood cabinet", "pale wood cabinet, cream wall, brass accents", "art print, candle, glass object, layered entryway styling", "square composition, frontal angle, tablecloth spread on a console or side cabinet with edge overhang", "warm neutral indoor light", "books, candle, tray, frame", "show this is suitable beyond dining tables"),
            ("sq05", "近景垂感", "window-side close scene with one hanging corner and soft background blur", "light wood table, ivory bench, gray floor", "one glass cup, linen napkin, airy negative space, texture-first mood", "square composition, close-up angle, corner fold and tassels dominant, still clearly a tablecloth scene", "soft directional highlight", "ceramic cup, linen napkin, small plate", "show thin cotton texture and neat tassel finish"),
        ]
        portrait_scenes = [
            ("pt01", "餐桌主图", "minimal french dining nook with pale ash furniture and stoneware", "pale ash table, cream upholstered chair, linen drape", "simple ceramic set, pale wall art, airy lightness", "portrait composition, three-quarter angle, room depth visible behind the table", "clean side-window diffuse light", "plate set, glass cup, greenery", "make the tablecloth the main subject"),
            ("pt02", "待客氛围", "garden-facing dining scene with open french doors and a refined light interior", "warm ash table, ivory chair, light cane details", "flower vase, serving tray, open doorway, polished but relaxed home", "portrait composition, slightly wider frame, table and surrounding chair hints visible", "warm late-morning light", "tea set, serving tray, fruit bowl", "show richer decor without overpowering the product"),
            ("pt03", "圆桌茶点", "round tea table with a square tablecloth in a sunroom corner beside tall plants and a woven seat", "round woven chair, cream tabletop, pale wood rim", "tea service, small blossoms, airy sunroom atmosphere", "portrait composition, gentle high angle, round table fully readable, square cloth corners softly visible", "soft afternoon light", "tea cup, pastry plate, small flowers", "show a different table shape and scene rhythm"),
            ("pt04", "边柜陈列", "bright entry console styling scene with art prints and a brass tray", "walnut console, cream wall, brass accents", "framed botanical art, brass tray, sculptural ornament, layered entryway", "portrait composition, frontal angle, cabinet styling emphasized", "soft indoor light with slight highlight separation", "frame, candle, stack of books, tray", "show multi-scene adaptability"),
            ("pt05", "近景垂感", "close scene focused on one corner of a dining table beside a window seat and soft bench", "cream bench, light wood table leg, pale floor", "minimal linen napkin, one cup, quiet close-up with breathable space", "portrait composition, close-up with one corner hanging naturally, tassels crisp", "controlled side light with texture emphasis", "plate rim, fork, cup", "show the lightweight cotton drape and edge workmanship"),
        ]
        detail_scenes = [
            ("dt01", "详情首屏", "soft french dining room hero scene with product fully styled", "light ash table, cream chair, linen curtain", "stoneware, pale art print, soft ivory accessories", "portrait composition, polished full-scene hero shot with clear negative space", "soft natural daylight", "plates, cup, foliage", "build first-screen purchase desire"),
            ("dt02", "花型说明", "tabletop scene emphasizing print readability and color accuracy in a calm modern kitchen", "white wall tile, pale wood counter, light stool", "simple dishware, glass cup, restrained backdrop", "portrait composition, medium-close view across the tabletop", "soft window light", "simple dishware, no clutter", "focus on print and color explanation"),
            ("dt03", "材质流苏", "close edge scene showing tassels and textile weave on a light wood bench", "light wood bench, warm beige floor", "one linen napkin, no extra decoration, texture-first close-up", "portrait composition, close framing on one hanging edge", "angled light with texture shadow", "minimal props only", "focus on texture, tassel trim, and thin cotton feel"),
            ("dt04", "多场景适配", "different home furniture setting such as console, tea table, or balcony table", "walnut console, round tea table, pale balcony chair", "books, tray, candle, mixed-home styling", "portrait composition, wider environment context", "warm indoor daylight", "books, tray, candle", "show scene adaptability without repeating main-image composition"),
            ("dt05", "尺寸选择", "clean listing-friendly dining scene with stable visual structure", "light ash table, ivory chair, calm wall", "minimal props, open negative space, size-selection clarity", "portrait composition, calm background and clear product silhouette", "balanced soft light", "minimal props", "leave visual rhythm suitable for a size selection page"),
        ]
    else:
        square_scenes = [
            ("sq01", "日常餐桌", "bright japandi dining room with a light oak table, linen curtains, and pale plaster wall", "warm oak table, beige spindle chairs, stoneware dishes", "simple wall art, dried branches, soft cream textiles, quiet modern home feel", "square composition, three-quarter angle, full tabletop visible, tassels visible on two sides", "soft side-window morning light", "plates, glassware, folded cloth napkin", "show the overall pattern clearly"),
            ("sq02", "庭院茶桌", "mediterranean courtyard table under a light parasol with stone walls and olive trees", "weathered wood table, white metal chair, terracotta planter accents", "ceramic jug, sun-faded cushions, layered greenery, outdoor hosting mood", "square composition, slightly elevated angle, one near corner visible, edge drape visible", "warm late-morning sun with gentle shade", "teapot, dessert plates, fruit dish", "show a fresh outdoor hosting atmosphere"),
            ("sq03", "阳台早餐", "paris balcony breakfast nook with a compact round table and iron bistro chair", "black iron chair, cream round table, warm beige floor tiles", "striped awning, small herb pot, glass vase, city-view lifestyle", "square composition, near eye-level angle, round tabletop centered, tassel edge flowing naturally", "soft morning glow", "coffee cup, toast plate, small vase", "show lightweight drape and everyday comfort"),
            ("sq04", "厨边陈列", "rustic kitchen island with sage cabinetry, open shelving, and stoneware", "sage cabinet, oak shelf, brass hooks, matte ceramic jars", "recipe books, candle, tray, branch leaves, lived-in kitchen styling", "square composition, frontal angle, tablecloth spread on a console or side cabinet with edge overhang", "warm afternoon light", "books, candle, tray, branch leaves", "show this is suitable beyond dining tables"),
            ("sq05", "花园桌角", "garden tea corner with a woven chair, terracotta pots, and blooming wildflowers", "wicker chair, terracotta planter, dark wood side table", "wildflower sprigs, linen napkin, rustic pottery, airy garden texture", "square composition, close-up angle, corner fold and tassels dominant, still clearly a tablecloth scene", "soft directional highlight", "ceramic cup, linen napkin, small plate", "show thin cotton texture and neat tassel finish"),
        ]
        portrait_scenes = [
            ("pt01", "餐桌主图", "minimal Scandinavian dining nook with pale oak furniture and stoneware", "pale oak table, cream upholstered chair, linen drape", "simple ceramic set, neutral wall art, airy lightness", "portrait composition, three-quarter angle, room depth visible behind the table", "clean side-window diffuse light", "plate set, glass cup, greenery", "make the tablecloth the main subject"),
            ("pt02", "待客氛围", "garden-facing dining scene with open French doors and a more layered home interior", "warm wood table, sage chair, light cane details", "flower vase, serving tray, open doorway, lived-in but refined home", "portrait composition, slightly wider frame, table and surrounding chair hints visible", "warm late-morning light", "tea set, serving tray, fruit bowl", "show richer decor without overpowering the product"),
            ("pt03", "圆桌茶点", "round tea table in a sunroom corner beside tall plants and a rattan seat", "round rattan-backed chair, cream tabletop, honey wood rim", "tea service, small blossoms, airy sunroom atmosphere", "portrait composition, gentle high angle, round table fully readable", "soft afternoon light", "tea cup, pastry plate, small flowers", "show a different table shape and scene rhythm"),
            ("pt04", "玄关边柜", "bright entry console styling scene with art prints and a brass tray", "walnut console, cream wall, black frame accents", "framed botanical art, brass tray, sculptural ornament, layered entryway", "portrait composition, frontal angle, cabinet styling emphasized", "soft indoor light with slight highlight separation", "frame, candle, stack of books, tray", "show multi-scene adaptability"),
            ("pt05", "近景垂感", "close scene focused on one corner of a dining table beside a window seat and soft bench", "cream bench, light oak table leg, beige floor", "minimal linen napkin, one cup, quiet close-up with breathable space", "portrait composition, close-up with one corner hanging naturally, tassels crisp", "controlled side light with texture emphasis", "plate rim, fork, cup", "show the lightweight cotton drape and edge workmanship"),
        ]
        if ctx.product_name == "5号品":
            detail_scenes = [
                ("dt01", "首屏氛围", "editorial cover scene with deep navy tablecloth as the main visual and generous blank space for typography", "light oak table, cream chair, warm neutral wall", "minimal vase, one bowl, calm negative space, magazine-cover feeling", "portrait composition, full-bleed hero with clear reserved copy area", "soft natural daylight", "vase, bowl, small floral accent", "build first-screen purchase desire and make the page read like a magazine opener"),
                ("dt02", "花型细节", "close tabletop study emphasizing tiny white floral pattern clarity and clean color separation", "pale wood counter, warm beige wall, restrained interior", "simple dishware, no clutter, focus on pattern readability", "portrait composition, medium-close crop with product occupying the middle band", "soft window light", "simple dishware, no clutter", "show the small floral scale and keep the navy tone pure"),
                ("dt03", "材质触感", "close edge scene showing fabric weave, soft drape, and relaxed corners on a light wood bench", "light wood bench, warm brown floor", "one linen napkin, no extra decoration, texture-first close-up", "portrait composition, close framing on one hanging edge", "angled light with texture shadow", "minimal props only", "focus on the thin cotton feel and natural droop"),
                ("dt04", "花边细节", "close detail scene that gives the tassel braid and lace edge enough room to read clearly", "light oak side table, warm neutral background", "minimal props, empty surrounding space, edge workmanship focus", "portrait composition, close crop with the hem and tassels as the hero", "controlled side light", "minimal props only", "show the braided border, tassel length, and real edge structure"),
                ("dt05", "场景延展", "different home furniture setting such as console, tea table, or balcony table, kept calm and editorial", "walnut console, pale balcony chair, warm wood side table", "books, tray, candle, mixed-home styling", "portrait composition, wider environment context with open layout", "warm indoor daylight", "books, tray, candle", "show scene adaptability without repeating main-image composition"),
                ("dt06", "收尾页", "clean closing scene with large negative space and a calm navy tablecloth presence", "light oak table, ivory chair, quiet wall", "minimal props, open negative space, closing-page feeling", "portrait composition, centered but airy, suitable for a final page", "balanced soft light", "minimal props", "leave a memorable closing page and keep the whole set editorial"),
            ]
        else:
            detail_scenes = [
                ("dt01", "详情首屏", "warm japandi dining room hero scene with product fully styled", "light oak table, cream chair, linen curtain", "stoneware, pale art print, soft off-white accessories", "portrait composition, polished full-scene hero shot with clear negative space", "soft natural daylight", "plates, cup, foliage", "build first-screen purchase desire"),
                ("dt02", "花型说明", "tabletop scene emphasizing print readability and color accuracy in a clean modern kitchen", "white tile backdrop, charcoal stool, pale wood counter", "simple dishware, steel cup, restrained backdrop", "portrait composition, medium-close view across the tabletop", "soft window light", "simple dishware, no clutter", "focus on print and color explanation"),
                ("dt03", "材质流苏", "close edge scene showing tassels and textile weave on a dark wood bench", "dark walnut bench, warm brown floor", "one linen napkin, no extra decoration, texture-first close-up", "portrait composition, close framing on one hanging edge", "angled light with texture shadow", "minimal props only", "focus on texture, tassel trim, and thin cotton feel"),
                ("dt04", "多场景适配", "different home furniture setting such as console, tea table, or balcony table", "walnut console, rattan tea table, pale balcony chair", "books, tray, candle, mixed-home styling", "portrait composition, wider environment context", "warm indoor daylight", "books, tray, candle", "show scene adaptability without repeating main-image composition"),
                ("dt05", "尺寸选择", "clean listing-friendly dining scene with stable visual structure", "light oak table, ivory chair, calm wall", "minimal props, open negative space, size-selection clarity", "portrait composition, calm background and clear product silhouette", "balanced soft light", "minimal props", "leave visual rhythm suitable for a size selection page"),
            ]

    specs: list[SceneSpec] = [
        SceneSpec(
            scene_id="white01",
            bucket="white",
            aspect_label="白底图",
            size=(1536, 1536),
            headline=ctx.hero_title,
            subtitle=ctx.hero_subtitle,
            prompt="\n".join(
            [
                "Use case: product-mockup",
                "Asset type: Taobao white background product image",
                f"Primary request: create one photorealistic product image for {ctx.title}",
                "Input images: Image 1 reference fabric pattern; Image 2 is the exact correct tassel lace edge reference and must be matched closely",
                "Scene/backdrop: pure clean white studio background",
                f"Subject: {ctx.visual_traits}; the tablecloth is neatly draped on a real solid dining table with a smooth flat tabletop surface and sturdy legs that are mostly hidden, use the exact off-white woven tassel lace edge from Image 2 reference, with a braided border, a short connector strand below the border, and a small tassel head at the end; tassels must not come directly out of the border; the trim color and structure must stay the same as Image 2; the full trim including braided border, connector, and tassel head should read about 3 cm wide on multiple sides, the hem hanging about 15 to 20 cm below the tabletop edge, corners relaxed and hanging down naturally instead of being propped up or stretched open, floor not visible or only a very small sliver at most",
                "Style/medium: clean ecommerce studio photography",
                "Composition/framing: square product-centered composition, clear margins, full product shape readable",
                "Lighting/mood: bright even studio light with soft grounding shadows only",
                "Color palette: keep the product colors accurate and neutral",
                "Materials/textures: thin cotton print, smooth flat tabletop surface, soft relaxed edge drape, crisp reference-matched trim with connector strands, no plastic sheen, no heavy thick fabric feel, no board-like stiffness",
                "Constraints: realistic isolated catalog look; no text; no watermark; no decorative room scene; the print must be an exact reproduction of the reference fabric with no inventive redesign, no flower reshaping, no spacing changes, no simplification, no motif rotation, no motif swapping, no motif averaging; the floral dots must stay at the same density, same size, and same irregular placement as the source; the exact trim must be visible and reference-matched; keep the tabletop fabric flat and smooth; frame the table so the lower floor area is minimized",
                "Avoid: collage, floating fabric, clipped edges, overexposed whites, deformed tassels, hollow-looking table, warped tabletop, stretched corners, too much floor visible",
            ]
        ),
    )
    ]

    for scene_id, label, scene_name, furniture_palette, decor_notes, composition, light, props, focus in square_scenes:
        specs.append(
            SceneSpec(
                scene_id=scene_id,
                bucket="square",
                aspect_label="1:1主图",
                size=(1536, 1536),
                headline=label,
                subtitle=focus,
                prompt=build_prompt(
                    ctx,
                    aspect_label="1:1 main image",
                    scene_name=scene_name,
                    furniture_palette=furniture_palette,
                    decor_notes=decor_notes,
                    composition=composition,
                    light=light,
                    props=props,
                    focus=focus,
                ),
            )
        )

    for scene_id, label, scene_name, furniture_palette, decor_notes, composition, light, props, focus in portrait_scenes:
        specs.append(
            SceneSpec(
                scene_id=scene_id,
                bucket="portrait",
                aspect_label="3:4主图",
                size=(1536, 2048),
                headline=label,
                subtitle=focus,
                prompt=build_prompt(
                    ctx,
                    aspect_label="3:4 main image",
                    scene_name=scene_name,
                    furniture_palette=furniture_palette,
                    decor_notes=decor_notes,
                    composition=composition,
                    light=light,
                    props=props,
                    focus=focus,
                ),
            )
        )

    for scene_id, label, scene_name, furniture_palette, decor_notes, composition, light, props, focus in detail_scenes:
        specs.append(
            SceneSpec(
                scene_id=scene_id,
                bucket="detail",
                aspect_label="详情页场景",
                size=(1536, 2048),
                headline=label,
                subtitle=focus,
                prompt=build_prompt(
                    ctx,
                    aspect_label="detail page image",
                    scene_name=scene_name,
                    furniture_palette=furniture_palette,
                    decor_notes=decor_notes,
                    composition=composition,
                    light=light,
                    props=props,
                    focus=focus,
                ),
            )
        )
    return specs


def get_cache_paths(product_name: str) -> dict[str, Path]:
    base = CACHE_ROOT / product_name
    raw_dir = base / "raw"
    refs_dir = base / "refs"
    manifest = base / "scene_manifest.json"
    prompts = base / "scene_prompts.md"
    review = base / "self_check.json"
    return {
        "base": base,
        "raw": raw_dir,
        "refs": refs_dir,
        "manifest": manifest,
        "prompts": prompts,
        "review": review,
    }


def write_prompt_book(ctx: ProductContext, specs: list[SceneSpec], prompts_path: Path) -> None:
    lines = [
        f"# {ctx.product_name} image-2 生图任务",
        "",
        f"- 标题：{ctx.title}",
        f"- 标题方向：{ctx.title_direction}",
        f"- 家居风格：{ctx.house_style}",
        f"- 家居配色：{ctx.house_palette}",
        f"- 视觉特征：{ctx.visual_traits}",
        "- 花边要求：严格保持花边参考图的颜色和结构：米白编结带下方有一小截连接线，再接小流苏头；流苏不能直接从编结带长出来。花边含编结带、连接线和流苏头的总视觉宽度约 3 厘米，避免做成长坠流苏、厚毛边或宽花边。",
        "- 布料要求：薄棉布，自然垂感，不做厚重面料。",
        "- 正式目录只保留最终成品，中间 raw 图留在缓存目录。",
        "",
    ]
    for spec in specs:
        lines.extend(
            [
                f"## {spec.scene_id} | {spec.aspect_label} | {spec.headline}",
                "",
                spec.prompt,
                "",
            ]
        )
    prompts_path.write_text("\n".join(lines), encoding="utf-8")


def prepare_product(product_name: str) -> dict[str, Path]:
    ctx = read_context(product_name)
    cache = get_cache_paths(product_name)
    ensure_dir(cache["base"])
    ensure_dir(cache["raw"])
    reset_dir(cache["refs"])
    shutil.copy2(ctx.texture_image, cache["refs"] / f"{product_name}_ref{ctx.texture_image.suffix.lower()}")
    shutil.copy2(ctx.edge_image, cache["refs"] / f"{product_name}_edge{ctx.edge_image.suffix.lower()}")

    specs = build_scene_specs(ctx)
    manifest_payload = {
        "product": asdict(ctx) | {
            "product_dir": str(ctx.product_dir),
            "workbook_path": str(ctx.workbook_path),
            "texture_image": str(ctx.texture_image),
            "edge_image": str(ctx.edge_image),
        },
        "cache_raw_dir": str(cache["raw"]),
        "scenes": [
            {
                "scene_id": spec.scene_id,
                "bucket": spec.bucket,
                "aspect_label": spec.aspect_label,
                "size": list(spec.size),
                "headline": spec.headline,
                "subtitle": spec.subtitle,
                "prompt": spec.prompt,
                "raw_path": str(cache["raw"] / f"{spec.scene_id}.png"),
            }
            for spec in specs
        ],
    }
    cache["manifest"].write_text(json.dumps(manifest_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_prompt_book(ctx, specs, cache["prompts"])
    return cache


def latest_generated_image() -> Path:
    if not GENERATED_IMAGE_ROOT.exists():
        raise RuntimeError("未找到订阅生图输出文件。")

    session_dirs = [path for path in GENERATED_IMAGE_ROOT.iterdir() if path.is_dir()]
    if session_dirs:
        latest_session = max(session_dirs, key=lambda path: path.stat().st_mtime)
        candidates = [path for path in latest_session.iterdir() if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
        if candidates:
            return max(candidates, key=lambda path: path.stat().st_mtime)

    direct_files = [path for path in GENERATED_IMAGE_ROOT.iterdir() if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
    if direct_files:
        return max(direct_files, key=lambda path: path.stat().st_mtime)

    raise RuntimeError("未找到订阅生图输出文件。")


def cleanup_generated_source(src: Path) -> None:
    try:
        src = src.resolve()
    except FileNotFoundError:
        return

    if GENERATED_IMAGE_ROOT not in src.parents:
        return

    if src.exists():
        src.unlink()

    parent = src.parent
    while parent != GENERATED_IMAGE_ROOT and parent.exists():
        try:
            parent.rmdir()
        except OSError:
            break
        parent = parent.parent


def capture_latest(product_name: str, scene_id: str, source: str | None = None) -> Path:
    cache = get_cache_paths(product_name)
    if not cache["manifest"].exists():
        raise RuntimeError("请先执行 prepare。")
    payload = json.loads(cache["manifest"].read_text(encoding="utf-8"))
    scene = next((item for item in payload["scenes"] if item["scene_id"] == scene_id), None)
    if scene is None:
        raise RuntimeError(f"未找到 scene_id：{scene_id}")
    src = Path(source) if source else latest_generated_image()
    ensure_dir(cache["raw"])
    dst = Path(scene["raw_path"])
    shutil.copy2(src, dst)
    if GENERATED_IMAGE_ROOT in src.resolve().parents:
        cleanup_generated_source(src)
    return dst


def load_manifest(product_name: str) -> tuple[dict, dict[str, Path]]:
    cache = get_cache_paths(product_name)
    if not cache["manifest"].exists():
        raise RuntimeError("请先执行 prepare。")
    return json.loads(cache["manifest"].read_text(encoding="utf-8")), cache


def fit_image_to_canvas(src: Path, size: tuple[int, int]) -> Image.Image:
    with Image.open(src) as img:
        return crop_cover(img.convert("RGB"), size)


SQUARE_LAYOUT_COPY = {
    "sq01": {"eyebrow": "复古氛围", "title": "碎花落桌 餐厅更有温度", "body": "深底衬出木色纹理，日常一餐也显得从容。"},
    "sq02": {"eyebrow": "待客桌面", "title": "轻陈列一铺 画面便安静下来", "body": "花型收敛耐看，餐具与甜点更容易被衬得精致。"},
    "sq03": {"eyebrow": "晨光角落", "title": "小圆桌在晨光里更显松弛", "body": "布感轻，垂边柔，小空间仍留得出呼吸感。"},
    "sq04": {"eyebrow": "家居陈列", "title": "茶桌边柜 添一点旧时韵味", "body": "深色底更稳，摆进家里，比纯色布更见层次。"},
    "sq05": {"eyebrow": "近景质感", "title": "花型细密 流苏轻巧", "body": "近拍时布纹柔和清楚，边缘细节也显得秀气。"},
}

PORTRAIT_LAYOUT_COPY = {
    "pt01": {"eyebrow": "主图表达", "title": "深底黄白碎花", "body": "木色家具与这组小花最容易相互映衬。"},
    "pt02": {"eyebrow": "待客氛围", "title": "桌面安静下来 气质自然浮出来", "body": "聚餐、下午茶、甜点摆盘，画面愈发柔和。"},
    "pt03": {"eyebrow": "圆桌视角", "title": "小圆桌铺开 轻松节奏自然成形", "body": "布料轻薄，垂边自然，不会把空间压得发闷。"},
    "pt04": {"eyebrow": "空间延展", "title": "玄关与边柜 盛得下这份碎花气息", "body": "离开餐桌之后，它依旧适合家里的静物陈列。"},
    "pt05": {"eyebrow": "垂边细节", "title": "布纹柔和 流苏更显轻巧", "body": "边角近看更见质感，整体不会显得厚重。"},
}

DETAIL_LAYOUT_COPY = {
    "dt01": {
        "section": "01",
        "kicker": "首屏氛围",
        "title": "深底碎花铺上桌 画面先柔和了下来",
        "body": "黄白小花落在深底上，更容易衬出木色与奶油色空间。",
        "bullets": ["适合餐桌与下午茶场景", "第一眼便有复古气息", "不靠堆摆件也能成画面"],
    },
    "dt02": {
        "section": "02",
        "kicker": "花型配色",
        "title": "深底不显沉 反而更衬餐具与木色家具",
        "body": "黄白小花点缀其间，远看安静，近看也有细节可读。",
        "bullets": ["颜色稳，不容易显乱", "适合奶油风与原木风", "拍照时桌面层次更清楚"],
    },
    "dt03": {
        "section": "03",
        "kicker": "材质流苏",
        "title": "薄棉布垂落自然",
        "body": "不是厚重硬挺的质感，边缘垂下来会更柔和。",
        "bullets": ["布面显得轻盈", "流苏细节更完整", "近拍时不会笨重"],
    },
    "dt04": {
        "section": "04",
        "kicker": "多场景适配",
        "title": "一块布 把餐桌与陈列角落串成同一种气息",
        "body": "这类碎花不只属于用餐时刻，同样适合安静的家居布景。",
        "bullets": ["餐桌更有温度", "边柜陈列更完整", "民宿布景更相称"],
    },
    "dt05": {
        "section": "05",
        "kicker": "尺寸选择",
        "title": "按桌型挑尺寸 垂边比例自然更顺眼",
        "body": "从小桌到长桌，都能找到更舒服的落边尺度。",
        "bullets": ["60cm*60cm 适合小桌", "100cm*140cm 适合日常餐桌", "180cm*140cm 覆盖更完整"],
    },
    "dt06": {
        "section": "06",
        "kicker": "收尾场景",
        "title": "把日常一角收得更完整",
        "body": "保留清楚的花边和落边比例，让最后一页安静收束。",
        "bullets": [],
    },
}

PRODUCT_DETAIL_LAYOUT_COPY = {
    "9号品": {
        "dt01": {"title": "深底黄白花 让早餐桌更有层次", "body": "旧木、奶油色和小黄花一起出现，画面更明快。"},
        "dt02": {"title": "桌边自然垂落", "body": "米白花边压住深色布面，边角更有识别度。"},
        "dt03": {"title": "黄白小花更耐看", "body": "花型细密但不杂乱，近看也保留清楚节奏。"},
        "dt04": {"title": "不只属于早餐桌", "body": "茶点、边柜和窗边角落，都能延续乡村感。"},
        "dt05": {"title": "布面平整 花边清楚", "body": "细节页只看材质和边饰，不做多余功能展示。"},
        "dt06": {"title": "一桌复古暖意", "body": "深底碎花收住空间，日常布置更完整。"},
    },
    "10号品": {
        "dt01": {"title": "雾紫灰铺上桌 复古感更安静", "body": "白色小花落在灰紫底上，画面柔和不跳。"},
        "dt02": {"title": "轻薄垂边更自然", "body": "米白花边和雾灰墙面呼应，边角不显厚重。"},
        "dt03": {"title": "黑白小花细细展开", "body": "花型密度克制，近看有细节，远看更温柔。"},
        "dt04": {"title": "暖灰空间也能搭", "body": "胡桃木、亚麻和陶器，能把灰紫色衬得更稳。"},
        "dt05": {"title": "纹理和花边一起看", "body": "不做功能噱头，只保留面料、印花和边饰本身。"},
        "dt06": {"title": "安静收住一角", "body": "灰紫小花适合低调家居，不抢空间原本的气质。"},
    },
    "11号品": {
        "dt01": {"title": "米白暖棕花 日常更轻松", "body": "浅底把小花衬得干净，餐桌不会显沉。"},
        "dt02": {"title": "自然落边更柔和", "body": "短花边沿着桌边垂下，保留轻薄棉布的松弛感。"},
        "dt03": {"title": "暖棕小花细看也舒服", "body": "少量墨黑点缀其中，让浅底花型更有层次。"},
        "dt04": {"title": "奶油色厨房更适合它", "body": "浅木、陶器和温和日光，让整桌更干净。"},
        "dt05": {"title": "布纹清楚 花边完整", "body": "细节只展示真实边饰和布面，不加入防水画面。"},
        "dt06": {"title": "把日常餐桌收得更温柔", "body": "米白底色更好融入家里，四季都不突兀。"},
    },
    "12号品": {
        "dt01": {"title": "黑底粉白花 画面更利落", "body": "深色布面配干净墙面，像一张现代家居封面。"},
        "dt02": {"title": "边角垂下来 线条更清楚", "body": "白色短花边压住黑底，轮廓感自然出来。"},
        "dt03": {"title": "稀疏小花 留出呼吸感", "body": "粉白与淡黄点缀在黑底上，细看不空，远看不乱。"},
        "dt04": {"title": "公寓角落也能铺", "body": "茶几、边桌和干净墙面，比乡村餐桌更适合这一款。"},
        "dt05": {"title": "看清布面和边饰", "body": "平整布面、短连接花边，是这页的重点。"},
        "dt06": {"title": "深色小花也可以很轻", "body": "收束在现代空间里，气质更利落。"},
    },
}

DETAIL_LAYOUT_COPY_5 = {
    "dt01": {
        "section": "01",
        "kicker": "FRENCH EDIT",
        "title": "深蓝一铺开 画面立刻有了封面感",
        "body": "留白多一点，蓝底白花就会更像详情页主视觉，而不是普通场景照。",
        "bullets": ["首屏先抓颜色", "适合移动端第一眼", "整套气质更集中"],
    },
    "dt02": {
        "section": "02",
        "kicker": "COLOR STUDY",
        "title": "花型细一点 画面就更干净",
        "body": "白花点状分布要清楚，深蓝底才会显得克制，也更有识别度。",
        "bullets": ["细花更耐看", "远看也有记忆点", "颜色要干净不发灰"],
    },
    "dt03": {
        "section": "03",
        "kicker": "TEXTURE NOTE",
        "title": "薄棉布顺着桌沿落下 垂感更轻",
        "body": "布面平整、边角自然垂坠，才能看出是真实日用，而不是厚挺摆拍。",
        "bullets": ["不显厚重", "布纹要清楚", "垂边要自然"],
    },
    "dt04": {
        "section": "04",
        "kicker": "LACE DETAIL",
        "title": "米白编结流苏边 结构要看得见",
        "body": "包边、编结和流苏长度都要清楚，细节不能被做成普通毛边。",
        "bullets": ["约 3 厘米宽", "层次要真实", "边缘细节是重点"],
    },
    "dt05": {
        "section": "05",
        "kicker": "STYLE SCENE",
        "title": "换到长桌边柜 依旧是同一种气质",
        "body": "场景可以换，但深蓝白花的主线不能散，画面要继续保持克制。",
        "bullets": ["餐桌适配", "边柜也成立", "不同机位更丰富"],
    },
    "dt06": {
        "section": "06",
        "kicker": "SIZE GUIDE",
        "title": "尺寸选对 落边比例会更漂亮",
        "body": "最后一屏把规格说清楚，买家更容易判断适不适合自家桌型。",
        "bullets": ["小桌到长桌都能选", "落边比例更重要", "购买信息要清楚"],
    },
}

SQUARE_LAYOUT_COPY_3 = {
    "sq01": {"eyebrow": "FRENCH EDIT", "title": "浅灰小碎花铺开 画面更安静", "body": "细碎花点把留白托出来，桌面自然有了呼吸感。"},
    "sq02": {"eyebrow": "BALCONY LIGHT", "title": "晨光落进来 气质更轻盈", "body": "浅木色与米白一搭，法式松弛感便很清楚。"},
    "sq03": {"eyebrow": "TABLE NOTE", "title": "不必堆满 也足够耐看", "body": "留白多一点，细碎花点反而更显克制。"},
    "sq04": {"eyebrow": "HOME STORY", "title": "边柜与玄关 也能接住这份安静", "body": "灰白空间里，它会显得更干净也更有质感。"},
    "sq05": {"eyebrow": "TEXTURE CLOSE-UP", "title": "花点细一点 流苏更轻巧", "body": "近拍时布纹柔和，边角也更利落。"},
}

SQUARE_LAYOUT_COPY_6 = {
    "sq01": {"eyebrow": "FRENCH OPEN", "title": "首屏先亮起来", "body": "留白大一点，第一页就更像封面。"},
    "sq02": {"eyebrow": "SOFT WOOD", "title": "旧木一衬 层次更稳", "body": "少量器物就够，把气质托住。"},
    "sq03": {"eyebrow": "WINDOW NOTE", "title": "窗边浅景深 细节更轻", "body": "背景退后一点，花点和边饰会更清楚。"},
    "sq04": {"eyebrow": "LIGHT RHYTHM", "title": "百叶窗一打光 画面更亮", "body": "光影分层，整页就有节奏。"},
    "sq05": {"eyebrow": "CALM EDGE", "title": "低窗台边 也很耐看", "body": "留白多一点，轻薄感会更明显。"},
}

PORTRAIT_LAYOUT_COPY_3 = {
    "pt01": {"eyebrow": "FRENCH EDIT", "title": "浅灰小碎花", "body": "轻柔、安静、带一点编辑感。"},
    "pt02": {"eyebrow": "SOFT HOSTING", "title": "桌面留白多一点 气质更高级", "body": "下午茶、点心与花器放上去，画面会更轻。"},
    "pt03": {"eyebrow": "ROUND TABLE", "title": "小圆桌铺开 也能有精致呼吸感", "body": "布料轻薄，垂边自然，空间不会被压住。"},
    "pt04": {"eyebrow": "SPACE NOTE", "title": "边柜与玄关 也能接住这份浅灰气息", "body": "离开餐桌后，它依旧能把家里衬得很安静。"},
    "pt05": {"eyebrow": "TEXTURE NOTE", "title": "布纹柔和 流苏更显轻巧", "body": "边角近看更见质感，整体不会显得厚重。"},
}

PORTRAIT_LAYOUT_COPY_6 = {
    "pt01": {"eyebrow": "FRENCH EDIT", "title": "首屏先亮起来", "body": "留白够多，第一眼就更像封面。"},
    "pt02": {"eyebrow": "SOFT WOOD", "title": "旧木和浅墙 一下就稳", "body": "少量器物就够，把气质托住。"},
    "pt03": {"eyebrow": "SOFT SHADOW", "title": "浅景深一开 细节更轻", "body": "背景后退，产品会更突出。"},
    "pt04": {"eyebrow": "STYLE LINK", "title": "场景换掉 也能成立", "body": "光影和色块保持统一就够了。"},
    "pt05": {"eyebrow": "TEXTURE CLOSE-UP", "title": "边饰和布纹 看一眼就明白", "body": "近景只讲质感，不讲复杂话。"},
}

DETAIL_LAYOUT_COPY_3 = {
    "dt01": {
        "section": "01",
        "kicker": "MAGAZINE EDIT",
        "title": "浅灰小碎花一铺开 画面就安静了下来",
        "body": "细碎花点与浅灰底之间，留白、光线、质感都会更清楚。",
        "bullets": ["封面感更强", "适合杂志风详情页", "画面高级且克制"],
    },
    "dt02": {
        "section": "02",
        "kicker": "COLOR STUDY",
        "title": "花点更细 画面更显轻盈",
        "body": "浅灰底与淡黄花点对比柔和，近看有层次，远看更安静。",
        "bullets": ["颜色清爽，不显闷", "适合灰白家居与浅木色家具", "画面更容易出高级感"],
    },
    "dt03": {
        "section": "03",
        "kicker": "TEXTURE NOTE",
        "title": "薄棉布顺着桌沿落下 轻盈得刚好",
        "body": "不是厚重硬挺的质感，细短流苏垂下来会更柔和。",
        "bullets": ["布面显得轻盈", "流苏更短更利落", "近拍时不会笨重"],
    },
    "dt04": {
        "section": "04",
        "kicker": "STYLE SCENE",
        "title": "餐桌 侧边柜 阳台小桌 都能保持同一气质",
        "body": "这种浅灰小碎花布，不挑场景，换个家居角落也依旧安静。",
        "bullets": ["餐桌更清爽", "边柜陈列更完整", "阳台布景也合适"],
    },
    "dt05": {
        "section": "05",
        "kicker": "SIZE GUIDE",
        "title": "按桌型选尺寸 落边比例会更漂亮",
        "body": "从小桌到长桌，都能找到更舒服的落边尺度。",
        "bullets": ["60cm*60cm 适合小桌", "100cm*140cm 适合日常餐桌", "180cm*140cm 覆盖更完整"],
    },
}

DETAIL_LAYOUT_COPY_6 = {
    "dt01": {
        "section": "01",
        "kicker": "",
        "title": "浅灰小碎花",
        "body": "把温柔铺在餐桌上",
        "bullets": [],
    },
    "dt02": {
        "section": "02",
        "kicker": "",
        "title": "自然垂落",
        "body": "",
        "bullets": [],
    },
    "dt03": {
        "section": "03",
        "kicker": "",
        "title": "花型细看",
        "body": "",
        "bullets": [],
    },
    "dt04": {
        "section": "04",
        "kicker": "",
        "title": "窗边下午茶",
        "body": "",
        "bullets": [],
    },
    "dt05": {
        "section": "05",
        "kicker": "",
        "title": "棉麻触感",
        "body": "轻薄，细腻，透气",
        "bullets": [],
    },
    "dt06": {
        "section": "06",
        "kicker": "",
        "title": "自然落边",
        "body": "140×140 / 140×180 / 140×200 / 140×220",
        "bullets": [],
    },
}

DETAIL_LAYOUT_COPY_7 = {
    "dt01": {
        "section": "01",
        "kicker": "",
        "title": "紫灰小黄花",
        "body": "轻复古，也很日常",
        "bullets": [],
    },
    "dt02": {
        "section": "02",
        "kicker": "",
        "title": "柔软垂边",
        "body": "",
        "bullets": [],
    },
    "dt03": {
        "section": "03",
        "kicker": "",
        "title": "花型细看",
        "body": "",
        "bullets": [],
    },
    "dt04": {
        "section": "04",
        "kicker": "",
        "title": "暖木餐桌",
        "body": "",
        "bullets": [],
    },
    "dt05": {
        "section": "05",
        "kicker": "",
        "title": "棉布质感",
        "body": "细腻，柔和，轻盈",
        "bullets": [],
    },
    "dt06": {
        "section": "06",
        "kicker": "",
        "title": "自然落边",
        "body": "按桌型选择合适尺寸",
        "bullets": [],
    },
}


def get_square_layout_copy(product_name: str) -> dict[str, dict[str, str]]:
    if product_name == "6号品":
        return SQUARE_LAYOUT_COPY_6
    if product_name == "3号品":
        return SQUARE_LAYOUT_COPY_3
    return SQUARE_LAYOUT_COPY


def get_portrait_layout_copy(product_name: str) -> dict[str, dict[str, str]]:
    if product_name == "6号品":
        return PORTRAIT_LAYOUT_COPY_6
    if product_name == "3号品":
        return PORTRAIT_LAYOUT_COPY_3
    return PORTRAIT_LAYOUT_COPY


def build_product_detail_copy(product_name: str) -> dict[str, dict[str, str]]:
    copy = read_visual_copy(product_name)
    hero = str(copy.get("hero_title", "这款桌布"))
    pattern = str(copy.get("pattern_label", hero))
    style = str(copy.get("house_style", "日常家居"))
    visual = str(copy.get("visual_traits", "花型、布面和花边"))
    short_style = style[:6] if style else "日常家居"
    short_visual = visual[:16] if visual else "布面和花边"
    return {
        "dt01": {"title": f"{hero}\n铺出{short_style}", "body": f"先看整体气质，再看{pattern}和花边。"},
        "dt02": {"title": "自然落边", "body": "边角顺着桌面落下，轻薄感更容易看清。"},
        "dt03": {"title": f"{pattern}\n近看更清楚", "body": "花型密度、颜色和布面纹理放在这一页看。"},
        "dt04": {"title": "换个角落也能搭", "body": f"家具和摆件跟着{short_style}走，不套同一张桌。"},
        "dt05": {"title": "布面与花边", "body": f"这一页重点保留{short_visual}。"},
        "dt06": {"title": "看整体比例", "body": "空间、桌型和垂边比例一起判断。"},
    }


def get_detail_layout_copy(product_name: str) -> dict[str, dict[str, str | list[str]]]:
    if product_name in PRODUCT_DETAIL_LAYOUT_COPY:
        return PRODUCT_DETAIL_LAYOUT_COPY[product_name]
    if product_name in PRODUCT_COPY:
        return build_product_detail_copy(product_name)
    if product_name == "6号品":
        return DETAIL_LAYOUT_COPY_6
    if product_name == "7号品":
        return DETAIL_LAYOUT_COPY_7
    if product_name == "5号品":
        return DETAIL_LAYOUT_COPY_5
    if product_name == "3号品":
        return DETAIL_LAYOUT_COPY_3
    return DETAIL_LAYOUT_COPY


def draw_text_block(
    draw: ImageDraw.ImageDraw,
    *,
    title: str,
    body: str,
    origin: tuple[int, int],
    title_font_size: int,
    body_font_size: int,
    title_fill: tuple[int, int, int, int],
    body_fill: str,
    title_width: int,
    body_width: int,
    line_gap: int = 8,
    max_height: int | None = None,
    min_title_font_size: int = 22,
    min_body_font_size: int = 16,
) -> int:
    x, y = origin
    title_width_px = int(title_font_size * title_width * 1.05)
    body_width_px = int(body_font_size * body_width * 1.05)
    if max_height is not None:
        while True:
            block_height, _, _ = measure_text_block(
                draw,
                title=title,
                body=body,
                title_font_size=title_font_size,
                body_font_size=body_font_size,
                title_width_px=title_width_px,
                body_width_px=body_width_px,
                line_gap=line_gap,
            )
            if block_height <= max_height:
                break
            shrunk = False
            if title_font_size > min_title_font_size:
                title_font_size -= 1
                title_width_px = int(title_font_size * title_width * 1.05)
                shrunk = True
            if body_font_size > min_body_font_size:
                body_font_size -= 1
                body_width_px = int(body_font_size * body_width * 1.05)
                shrunk = True
            if not shrunk:
                break

    title_font = load_font(title_font_size)
    for line in wrap_text_pixels(draw, title, title_font, title_width_px):
        draw.text((x, y), line, font=title_font, fill=title_fill)
        y += title_font.size + line_gap
    y += 8
    body_font = load_font(body_font_size)
    for line in wrap_text_pixels(draw, body, body_font, body_width_px):
        draw.text((x, y), line, font=body_font, fill=body_fill)
        y += body_font.size + line_gap
    return y


def draw_tag(
    draw: ImageDraw.ImageDraw,
    *,
    xy: tuple[int, int],
    text: str,
    fill: tuple[int, int, int, int],
    text_fill: tuple[int, int, int, int],
    font_size: int = 22,
    padding_x: int = 20,
    padding_y: int = 10,
    radius: int = 18,
) -> tuple[int, int, int, int]:
    font = load_font(font_size)
    bbox = draw.textbbox((0, 0), text, font=font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    x, y = xy
    rect = (x, y, x + width + padding_x * 2, y + height + padding_y * 2)
    draw.rounded_rectangle(rect, radius=radius, fill=fill)
    draw.text((x + padding_x, y + padding_y - 2), text, font=font, fill=text_fill)
    return rect


def draw_detail_bullets(
    draw: ImageDraw.ImageDraw,
    items: list[str],
    start_xy: tuple[int, int],
    width: int,
    *,
    font_size: int = 24,
    step: int = 66,
    text_fill: str = "#4E5661",
    bullet_fill: tuple[int, int, int, int] = (150, 116, 79, 255),
) -> None:
    x, y = start_xy
    bullet_font = load_font(font_size)
    for item in items:
        draw.ellipse((x, y + 12, x + 10, y + 22), fill=bullet_fill)
        draw_multiline(draw, item, (x + 24, y), bullet_font, text_fill, line_gap=6, max_chars=width)
        y += step


def sample_average_luma(img: Image.Image, box: tuple[int, int, int, int]) -> float:
    crop = img.crop(box).convert("L")
    pixels = list(crop.getdata())
    return sum(pixels) / max(len(pixels), 1)


def choose_editorial_text_fill(hero: Image.Image, box: tuple[int, int, int, int]) -> tuple[tuple[int, int, int, int], tuple[int, int, int, int], tuple[int, int, int, int]]:
    luma = sample_average_luma(hero, box)
    if luma < 120:
        return (
            (245, 238, 228, 255),
            (226, 216, 204, 255),
            (20, 17, 14, 112),
        )
    return (
        (64, 52, 42, 255),
        (98, 82, 69, 255),
        (248, 242, 235, 132),
    )


def draw_editorial_text(
    draw: ImageDraw.ImageDraw,
    *,
    title: str,
    body: str,
    x: int,
    y: int,
    title_font_size: int,
    body_font_size: int,
    title_fill: tuple[int, int, int, int],
    body_fill: tuple[int, int, int, int],
    shadow_fill: tuple[int, int, int, int],
    max_width: int = 620,
) -> None:
    title_font = load_serif_font(title_font_size)
    body_font = load_font(body_font_size)
    title_lines = wrap_text_pixels(draw, title, title_font, max_width)
    line_y = y
    for line in title_lines:
        draw.text((x + 1, line_y + 1), line, font=title_font, fill=shadow_fill)
        draw.text((x, line_y), line, font=title_font, fill=title_fill)
        line_y += title_font_size + 10
    if body:
        body_y = line_y + 8
        for line in wrap_text_pixels(draw, body, body_font, max_width):
            draw.text((x + 1, body_y + 1), line, font=body_font, fill=shadow_fill)
            draw.text((x, body_y), line, font=body_font, fill=body_fill)
            body_y += body_font_size + 8


def draw_editorial_mode_text(
    draw: ImageDraw.ImageDraw,
    *,
    title: str,
    body: str,
    x: int,
    y: int,
    max_width: int,
    mode: str,
    title_fill: tuple[int, int, int, int],
    body_fill: tuple[int, int, int, int],
    shadow_fill: tuple[int, int, int, int],
) -> None:
    if mode == "none":
        return
    if mode == "caption":
        draw_editorial_text(
            draw,
            title=title,
            body=body,
            x=x,
            y=y,
            title_font_size=30,
            body_font_size=18,
            title_fill=title_fill,
            body_fill=body_fill,
            shadow_fill=shadow_fill,
            max_width=max_width,
        )
        return
    if mode == "side-note":
        draw.line((x, y, x, y + 190), fill=body_fill, width=2)
        draw_editorial_text(
            draw,
            title=title,
            body=body,
            x=x + 18,
            y=y,
            title_font_size=34,
            body_font_size=18,
            title_fill=title_fill,
            body_fill=body_fill,
            shadow_fill=shadow_fill,
            max_width=max_width - 18,
        )
        return
    if mode == "material-note":
        draw.line((x, y, x + 168, y), fill=body_fill, width=2)
        draw_editorial_text(
            draw,
            title=title,
            body=body,
            x=x,
            y=y + 16,
            title_font_size=32,
            body_font_size=18,
            title_fill=title_fill,
            body_fill=body_fill,
            shadow_fill=shadow_fill,
            max_width=max_width,
        )
        return
    if mode == "closing":
        draw_editorial_text(
            draw,
            title=title,
            body="",
            x=x,
            y=y,
            title_font_size=32,
            body_font_size=18,
            title_fill=title_fill,
            body_fill=body_fill,
            shadow_fill=shadow_fill,
            max_width=max_width,
        )
        return
    draw_editorial_text(
        draw,
        title=title,
        body=body,
        x=x,
        y=y,
        title_font_size=42,
        body_font_size=22,
        title_fill=title_fill,
        body_fill=body_fill,
        shadow_fill=shadow_fill,
        max_width=max_width,
    )


def render_square_layout(img: Image.Image, scene_id: str) -> Image.Image:
    return img.convert("RGB")

    product_name = CURRENT_PRODUCT_NAME
    copy = get_square_layout_copy(product_name)[scene_id]
    canvas = img.convert("RGBA")
    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    if product_name == "3号品":
        if scene_id == "sq01":
            draw.rounded_rectangle((42, 44, 430, 276), radius=34, fill=(241, 244, 243, 224))
            draw.rounded_rectangle((58, 118, 70, 258), radius=6, fill=(180, 186, 182, 224))
            draw_tag(draw, xy=(66, 62), text=copy["eyebrow"], fill=(95, 104, 100, 235), text_fill=(250, 248, 244, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(68, 128), title_font_size=44, body_font_size=22, title_fill=(60, 64, 62, 255), body_fill="#6C7470", title_width=8, body_width=12, max_height=112)
        elif scene_id == "sq02":
            draw.rounded_rectangle((414, 56, 746, 372), radius=34, fill=(236, 239, 238, 210))
            draw.rectangle((442, 144, 452, 332), fill=(196, 200, 194, 230))
            draw_tag(draw, xy=(476, 82), text=copy["eyebrow"], fill=(144, 151, 147, 235), text_fill=(250, 249, 246, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(466, 148), title_font_size=30, body_font_size=17, title_fill=(62, 66, 63, 255), body_fill="#707774", title_width=8, body_width=13, max_height=190)
        elif scene_id == "sq03":
            draw.rounded_rectangle((54, 506, 366, 748), radius=28, fill=(244, 246, 244, 224))
            draw.rectangle((78, 556, 300, 558), fill=(170, 176, 170, 235))
            draw_tag(draw, xy=(78, 578), text=copy["eyebrow"], fill=(155, 160, 153, 230), text_fill=(251, 250, 246, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(80, 632), title_font_size=30, body_font_size=18, title_fill=(62, 67, 64, 255), body_fill="#6D7471", title_width=8, body_width=11, max_height=102)
        elif scene_id == "sq04":
            draw.rounded_rectangle((40, 52, 742, 244), radius=32, fill=(242, 243, 241, 214))
            draw.rectangle((70, 82, 82, 214), fill=(166, 168, 160, 230))
            draw_tag(draw, xy=(98, 82), text=copy["eyebrow"], fill=(132, 138, 133, 235), text_fill=(251, 250, 246, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(100, 144), title_font_size=34, body_font_size=20, title_fill=(61, 64, 62, 255), body_fill="#6D7470", title_width=12, body_width=19, max_height=78)
        else:
            draw.rounded_rectangle((58, 72, 322, 304), radius=34, fill=(243, 245, 244, 214))
            draw_tag(draw, xy=(84, 98), text=copy["eyebrow"], fill=(92, 100, 97, 236), text_fill=(248, 249, 247, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(84, 158), title_font_size=32, body_font_size=20, title_fill=(61, 64, 62, 255), body_fill="#69716E", title_width=7, body_width=9, max_height=116)
        return Image.alpha_composite(canvas, overlay).convert("RGB")

    if scene_id == "sq01":
        draw.rounded_rectangle((36, 40, 410, 270), radius=34, fill=(245, 240, 233, 212))
        draw.rounded_rectangle((54, 118, 66, 250), radius=6, fill=(180, 143, 104, 228))
        draw_tag(draw, xy=(62, 62), text=copy["eyebrow"], fill=(90, 74, 61, 235), text_fill=(252, 247, 240, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(64, 128), title_font_size=46, body_font_size=23, title_fill=(77, 57, 42, 255), body_fill="#7D6A59", title_width=8, body_width=12, max_height=112)
    elif scene_id == "sq02":
        draw.rounded_rectangle((420, 54, 744, 372), radius=34, fill=(39, 34, 31, 176))
        draw.rectangle((446, 146, 456, 330), fill=(222, 192, 153, 230))
        draw_tag(draw, xy=(476, 82), text=copy["eyebrow"], fill=(233, 219, 194, 245), text_fill=(96, 71, 45, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(466, 148), title_font_size=30, body_font_size=17, title_fill=(249, 239, 228, 255), body_fill="#E7D8C8", title_width=8, body_width=13, max_height=190)
    elif scene_id == "sq03":
        draw.rounded_rectangle((54, 510, 364, 750), radius=28, fill=(249, 244, 237, 224))
        draw.rectangle((78, 556, 298, 558), fill=(180, 140, 94, 235))
        draw_tag(draw, xy=(78, 578), text=copy["eyebrow"], fill=(181, 137, 94, 230), text_fill=(255, 250, 246, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(80, 632), title_font_size=30, body_font_size=18, title_fill=(95, 66, 44, 255), body_fill="#6F5B48", title_width=8, body_width=11, max_height=102)
    elif scene_id == "sq04":
        draw.rounded_rectangle((42, 52, 740, 242), radius=32, fill=(244, 238, 229, 210))
        draw.rectangle((70, 82, 82, 214), fill=(133, 111, 88, 230))
        draw_tag(draw, xy=(98, 82), text=copy["eyebrow"], fill=(118, 101, 81, 235), text_fill=(251, 245, 237, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(100, 144), title_font_size=34, body_font_size=21, title_fill=(79, 58, 45, 255), body_fill="#746857", title_width=12, body_width=19, max_height=76)
    else:
        draw.rounded_rectangle((58, 72, 320, 302), radius=34, fill=(248, 244, 239, 214))
        draw_tag(draw, xy=(84, 98), text=copy["eyebrow"], fill=(88, 73, 60, 236), text_fill=(248, 243, 236, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(84, 158), title_font_size=32, body_font_size=20, title_fill=(77, 57, 42, 255), body_fill="#736655", title_width=7, body_width=9, max_height=116)

    return Image.alpha_composite(canvas, overlay).convert("RGB")


def render_portrait_layout(img: Image.Image, scene_id: str) -> Image.Image:
    return img.convert("RGB")

    product_name = CURRENT_PRODUCT_NAME
    copy = get_portrait_layout_copy(product_name)[scene_id]
    canvas = img.convert("RGBA")
    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    if product_name == "3号品":
        if scene_id == "pt01":
            draw.rounded_rectangle((54, 62, 564, 318), radius=34, fill=(240, 243, 242, 214))
            draw_tag(draw, xy=(82, 88), text=copy["eyebrow"], fill=(97, 105, 101, 235), text_fill=(250, 249, 246, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(84, 150), title_font_size=60, body_font_size=27, title_fill=(60, 64, 62, 255), body_fill="#6D7470", title_width=8, body_width=14, max_height=132)
        elif scene_id == "pt02":
            draw.rounded_rectangle((58, 806, 524, 1148), radius=34, fill=(239, 242, 241, 220))
            draw.rectangle((86, 896, 98, 1092), fill=(182, 188, 184, 230))
            draw_tag(draw, xy=(108, 866), text=copy["eyebrow"], fill=(147, 154, 150, 245), text_fill=(250, 249, 246, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(110, 914), title_font_size=34, body_font_size=20, title_fill=(61, 65, 63, 255), body_fill="#717875", title_width=8, body_width=12, max_height=210)
        elif scene_id == "pt03":
            draw.rounded_rectangle((468, 70, 844, 344), radius=32, fill=(241, 244, 242, 220))
            draw.rectangle((500, 100, 810, 104), fill=(180, 186, 180, 235))
            draw_tag(draw, xy=(500, 124), text=copy["eyebrow"], fill=(180, 186, 180, 235), text_fill=(252, 250, 247, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(504, 186), title_font_size=36, body_font_size=21, title_fill=(61, 65, 63, 255), body_fill="#727975", title_width=7, body_width=9, max_height=118)
        elif scene_id == "pt04":
            draw.rounded_rectangle((64, 72, 424, 286), radius=34, fill=(243, 244, 242, 224))
            draw.rounded_rectangle((92, 108, 266, 160), radius=24, fill=(103, 109, 106, 236))
            draw.text((120, 120), copy["eyebrow"], font=load_font(24), fill=(250, 249, 246, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(96, 170), title_font_size=36, body_font_size=20, title_fill=(60, 64, 62, 255), body_fill="#6D7470", title_width=8, body_width=12, max_height=108)
        else:
            draw.rounded_rectangle((52, 940, 846, 1142), radius=30, fill=(244, 246, 244, 214))
            draw_tag(draw, xy=(86, 972), text=copy["eyebrow"], fill=(92, 99, 96, 236), text_fill=(248, 249, 247, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(250, 972), title_font_size=36, body_font_size=20, title_fill=(61, 64, 62, 255), body_fill="#707774", title_width=10, body_width=16, max_height=140)
        return Image.alpha_composite(canvas, overlay).convert("RGB")

    if scene_id == "pt01":
        draw.rounded_rectangle((52, 60, 560, 312), radius=34, fill=(248, 243, 236, 210))
        draw_tag(draw, xy=(82, 88), text=copy["eyebrow"], fill=(87, 73, 60, 235), text_fill=(251, 245, 236, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(84, 150), title_font_size=62, body_font_size=28, title_fill=(74, 55, 43, 255), body_fill="#796655", title_width=8, body_width=14, max_height=132)
    elif scene_id == "pt02":
        draw.rounded_rectangle((58, 808, 520, 1148), radius=34, fill=(248, 242, 234, 220))
        draw.rectangle((84, 898, 96, 1092), fill=(185, 149, 110, 230))
        draw_tag(draw, xy=(108, 866), text=copy["eyebrow"], fill=(234, 220, 191, 245), text_fill=(104, 78, 49, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(110, 914), title_font_size=34, body_font_size=20, title_fill=(88, 66, 47, 255), body_fill="#7B6756", title_width=8, body_width=12, max_height=210)
    elif scene_id == "pt03":
        draw.rounded_rectangle((470, 70, 842, 342), radius=32, fill=(246, 239, 230, 220))
        draw.rectangle((502, 100, 808, 104), fill=(185, 141, 96, 235))
        draw_tag(draw, xy=(502, 124), text=copy["eyebrow"], fill=(185, 141, 96, 235), text_fill=(255, 248, 241, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(504, 186), title_font_size=36, body_font_size=21, title_fill=(93, 67, 45, 255), body_fill="#7B6753", title_width=7, body_width=9, max_height=118)
    elif scene_id == "pt04":
        draw.rounded_rectangle((64, 72, 422, 352), radius=34, fill=(244, 239, 232, 216))
        draw.rounded_rectangle((92, 108, 264, 160), radius=24, fill=(112, 93, 74, 236))
        draw.text((120, 120), copy["eyebrow"], font=load_font(24), fill=(250, 244, 236, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(96, 182), title_font_size=34, body_font_size=19, title_fill=(77, 57, 44, 255), body_fill="#6F655A", title_width=8, body_width=12, max_height=146)
    else:
        draw.rounded_rectangle((52, 940, 846, 1142), radius=30, fill=(248, 244, 238, 214))
        draw_tag(draw, xy=(86, 972), text=copy["eyebrow"], fill=(88, 73, 61, 236), text_fill=(248, 244, 236, 255))
        draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(250, 972), title_font_size=36, body_font_size=20, title_fill=(78, 58, 44, 255), body_fill="#776856", title_width=10, body_width=16, max_height=140)

    return Image.alpha_composite(canvas, overlay).convert("RGB")


def render_detail_layout(src: Path, scene_id: str, out_path: Path) -> None:
    product_name = CURRENT_PRODUCT_NAME
    copy = get_detail_layout_copy(product_name)[scene_id]
    hero = fit_image_to_canvas(src, (750, 1200))
    canvas = hero.convert("RGBA")
    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    if product_name not in {"3号品", "5号品", "6号品", "7号品"}:
        position_map = {
            "dt01": (404, 136, 704, 340, "cover"),
            "dt02": (56, 110, 430, 302, "side-note"),
            "dt03": (56, 164, 492, 324, "caption"),
            "dt04": (402, 178, 704, 364, "cover"),
            "dt05": (56, 156, 500, 334, "material-note"),
            "dt06": (56, 96, 470, 260, "closing"),
        }
        x, y, right, bottom, mode = position_map[scene_id]
        title_fill, body_fill, shadow_fill = choose_editorial_text_fill(hero, (x, y, right, bottom))
        draw_editorial_mode_text(
            draw,
            title=copy["title"],
            body=copy["body"],
            x=x,
            y=y,
            max_width=max(220, right - x),
            mode=mode,
            title_fill=title_fill,
            body_fill=body_fill,
            shadow_fill=shadow_fill,
        )
        Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path, quality=95)
        return

    if product_name == "3号品":
        if scene_id == "dt01":
            draw.rounded_rectangle((34, 824, 716, 1178), radius=38, fill=(241, 244, 243, 210))
            draw.text((62, 848), copy["section"], font=load_font(28), fill=(147, 155, 151, 255))
            draw.text((116, 852), copy["kicker"], font=load_font(24), fill=(116, 124, 121, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(60, 900), title_font_size=35, body_font_size=20, title_fill=(60, 64, 62, 255), body_fill="#6E7572", title_width=12, body_width=21, max_height=120)
            draw_detail_bullets(draw, copy["bullets"], (60, end_y), 18, font_size=20, step=48, text_fill="#6E7572", bullet_fill=(164, 170, 166, 255))
        elif scene_id == "dt02":
            draw.rounded_rectangle((44, 790, 706, 1174), radius=34, fill=(240, 242, 240, 220))
            draw.text((72, 818), copy["section"], font=load_font(28), fill=(132, 140, 136, 255))
            draw.text((126, 822), copy["kicker"], font=load_font(24), fill=(111, 118, 114, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(70, 872), title_font_size=37, body_font_size=21, title_fill=(72, 77, 74, 255), body_fill="#66706B", title_width=12, body_width=20, max_height=132)
            draw_detail_bullets(draw, copy["bullets"], (72, end_y), 16, font_size=21, step=50, text_fill="#66706B", bullet_fill=(148, 156, 151, 255))
        elif scene_id == "dt03":
            draw.rounded_rectangle((44, 60, 362, 516), radius=34, fill=(242, 245, 244, 214))
            draw.text((74, 86), copy["section"], font=load_font(28), fill=(147, 155, 151, 255))
            draw.text((128, 90), copy["kicker"], font=load_font(24), fill=(116, 124, 121, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(74, 142), title_font_size=32, body_font_size=20, title_fill=(60, 64, 62, 255), body_fill="#6E7572", title_width=7, body_width=9, max_height=138)
            draw_detail_bullets(draw, copy["bullets"], (76, end_y + 10), 8, text_fill="#6E7572", bullet_fill=(166, 171, 167, 255))
        elif scene_id == "dt04":
            draw.rounded_rectangle((44, 66, 496, 430), radius=34, fill=(243, 245, 244, 214))
            draw.text((74, 94), copy["section"], font=load_font(28), fill=(147, 155, 151, 255))
            draw.text((128, 98), copy["kicker"], font=load_font(24), fill=(116, 124, 121, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(74, 150), title_font_size=29, body_font_size=19, title_fill=(61, 65, 63, 255), body_fill="#6D7470", title_width=10, body_width=13, max_height=112)
            draw_detail_bullets(draw, copy["bullets"], (76, end_y + 6), 10, font_size=21, step=52, text_fill="#6D7470", bullet_fill=(166, 171, 167, 255))
        else:
            draw.rounded_rectangle((34, 44, 716, 392), radius=36, fill=(244, 246, 244, 208))
            draw.text((62, 64), copy["section"], font=load_font(30), fill=(147, 155, 151, 255))
            draw.text((120, 68), copy["kicker"], font=load_font(26), fill=(116, 124, 121, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(60, 120), title_font_size=38, body_font_size=21, title_fill=(61, 65, 63, 255), body_fill="#6D7470", title_width=13, body_width=20, max_height=132)
            draw_detail_bullets(draw, copy["bullets"], (60, end_y + 6), 16, font_size=20, step=50, text_fill="#6D7470", bullet_fill=(166, 171, 167, 255))
        Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path, quality=95)
        return

    if product_name == "5号品":
        if scene_id == "dt01":
            draw.rounded_rectangle((40, 790, 710, 1174), radius=40, fill=(248, 243, 236, 220))
            draw.text((66, 816), copy["section"], font=load_font(30), fill=(88, 73, 61, 255))
            draw.text((122, 820), copy["kicker"], font=load_font(26), fill=(110, 88, 71, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(66, 872), title_font_size=40, body_font_size=21, title_fill=(77, 57, 42, 255), body_fill="#726150", title_width=12, body_width=20, max_height=156)
            draw_detail_bullets(draw, copy["bullets"], (66, end_y + 10), 18, font_size=20, step=48, text_fill="#6F6050", bullet_fill=(93, 73, 60, 255))
        elif scene_id == "dt02":
            draw.rounded_rectangle((44, 78, 332, 1132), radius=38, fill=(245, 240, 233, 224))
            draw.rectangle((72, 116, 84, 1040), fill=(90, 74, 62, 220))
            draw.text((98, 110), copy["section"], font=load_font(28), fill=(96, 78, 63, 255))
            draw.text((98, 150), copy["kicker"], font=load_font(24), fill=(130, 104, 84, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(98, 208), title_font_size=34, body_font_size=20, title_fill=(72, 54, 40, 255), body_fill="#746251", title_width=8, body_width=11, max_height=360)
            draw_detail_bullets(draw, copy["bullets"], (98, end_y + 10), 10, font_size=20, step=56, text_fill="#6E5E4C", bullet_fill=(114, 90, 71, 255))
        elif scene_id == "dt03":
            draw.rounded_rectangle((38, 802, 718, 1170), radius=36, fill=(247, 242, 235, 218))
            draw_tag(draw, xy=(64, 826), text=copy["kicker"], fill=(92, 73, 60, 236), text_fill=(248, 244, 238, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(64, 880), title_font_size=38, body_font_size=20, title_fill=(77, 57, 42, 255), body_fill="#746251", title_width=12, body_width=20, max_height=128)
            draw_detail_bullets(draw, copy["bullets"], (64, end_y + 8), 18, font_size=20, step=50, text_fill="#6E5E4D", bullet_fill=(100, 79, 63, 255))
        elif scene_id == "dt04":
            draw.rounded_rectangle((418, 68, 710, 472), radius=36, fill=(245, 239, 232, 220))
            draw.text((446, 94), copy["section"], font=load_font(28), fill=(96, 78, 63, 255))
            draw.text((446, 132), copy["kicker"], font=load_font(24), fill=(130, 104, 84, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(446, 188), title_font_size=31, body_font_size=19, title_fill=(72, 54, 40, 255), body_fill="#746251", title_width=8, body_width=11, max_height=164)
            draw_detail_bullets(draw, copy["bullets"], (446, end_y + 8), 9, font_size=20, step=50, text_fill="#6E5E4D", bullet_fill=(114, 90, 71, 255))
        elif scene_id == "dt05":
            draw.rounded_rectangle((48, 66, 460, 416), radius=36, fill=(246, 241, 235, 220))
            draw.rounded_rectangle((76, 98, 248, 144), radius=18, fill=(92, 73, 60, 236))
            draw.text((104, 108), copy["kicker"], font=load_font(22), fill=(248, 244, 238, 255))
            end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(76, 170), title_font_size=32, body_font_size=19, title_fill=(72, 54, 40, 255), body_fill="#766453", title_width=8, body_width=12, max_height=160)
            draw_detail_bullets(draw, copy["bullets"], (76, end_y + 8), 10, font_size=20, step=50, text_fill="#6F5F4E", bullet_fill=(93, 73, 60, 255))
        else:
            draw.rounded_rectangle((76, 900, 656, 1152), radius=32, fill=(248, 244, 238, 214))
            draw_tag(draw, xy=(104, 928), text=copy["kicker"], fill=(88, 71, 59, 236), text_fill=(248, 244, 238, 255))
            draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(104, 978), title_font_size=36, body_font_size=20, title_fill=(79, 58, 43, 255), body_fill="#746251", title_width=10, body_width=16, max_height=138)
        Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path, quality=95)
        return

    if product_name == "6号品":
        if scene_id == "dt01":
            draw.text((432, 132), copy["title"], font=load_serif_font(50), fill=(76, 62, 49, 255))
            draw.text((436, 202), copy["body"], font=load_serif_font(24), fill=(108, 92, 76, 255))
        elif scene_id == "dt02":
            draw.text((54, 112), copy["title"], font=load_serif_font(54), fill=(73, 65, 55, 255))
        elif scene_id == "dt03":
            draw.text((54, 168), copy["title"], font=load_serif_font(54), fill=(83, 68, 54, 255))
        elif scene_id == "dt04":
            draw.text((454, 184), copy["title"], font=load_serif_font(48), fill=(247, 241, 230, 255))
        elif scene_id == "dt05":
            draw.text((54, 160), copy["title"], font=load_serif_font(52), fill=(78, 67, 56, 255))
            draw.text((58, 228), copy["body"], font=load_serif_font(24), fill=(114, 97, 82, 255))
        else:
            draw.text((54, 96), copy["title"], font=load_serif_font(52), fill=(72, 62, 52, 255))
            draw.text((58, 170), copy["body"], font=load_font(19), fill=(106, 93, 80, 255))
        Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path, quality=95)
        return
    if product_name == "7号品":
        title_fill = (55, 45, 55, 255)
        body_fill = (78, 67, 72, 255)
        light_fill = (246, 238, 226, 255)
        shadow_fill = (244, 237, 226, 150)

        def editorial_text(x: int, y: int, text: str, font: ImageFont.ImageFont, fill):
            draw.text((x + 1, y + 1), text, font=font, fill=shadow_fill)
            draw.text((x, y), text, font=font, fill=fill)

        if scene_id == "dt01":
            editorial_text(404, 132, copy["title"], load_serif_font(54), title_fill)
            editorial_text(408, 206, copy["body"], load_serif_font(26), body_fill)
        elif scene_id == "dt02":
            editorial_text(54, 110, copy["title"], load_serif_font(56), title_fill)
        elif scene_id == "dt03":
            editorial_text(54, 164, copy["title"], load_serif_font(56), title_fill)
        elif scene_id == "dt04":
            editorial_text(438, 176, copy["title"], load_serif_font(52), light_fill)
        elif scene_id == "dt05":
            editorial_text(54, 156, copy["title"], load_serif_font(54), title_fill)
            editorial_text(58, 226, copy["body"], load_serif_font(25), body_fill)
        else:
            editorial_text(54, 96, copy["title"], load_serif_font(54), title_fill)
            editorial_text(58, 172, copy["body"], load_font(22), body_fill)
        Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path, quality=95)
        return
    elif scene_id == "dt01":
        draw.rounded_rectangle((34, 824, 716, 1178), radius=38, fill=(247, 241, 233, 210))
        draw.text((62, 848), copy["section"], font=load_font(28), fill=(176, 134, 93, 255))
        draw.text((116, 852), copy["kicker"], font=load_font(24), fill=(145, 112, 82, 255))
        end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(60, 900), title_font_size=35, body_font_size=20, title_fill=(77, 57, 42, 255), body_fill="#776555", title_width=12, body_width=21, max_height=120)
        draw_detail_bullets(draw, copy["bullets"], (60, end_y), 18, font_size=20, step=48)
    elif scene_id == "dt02":
        draw.rounded_rectangle((44, 790, 706, 1174), radius=34, fill=(34, 30, 28, 176))
        draw.text((72, 818), copy["section"], font=load_font(28), fill=(235, 215, 187, 255))
        draw.text((126, 822), copy["kicker"], font=load_font(24), fill=(230, 211, 190, 255))
        end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(70, 872), title_font_size=37, body_font_size=21, title_fill=(251, 244, 236, 255), body_fill="#F2E7D7", title_width=12, body_width=20, max_height=132)
        draw_detail_bullets(draw, copy["bullets"], (72, end_y), 16, font_size=21, step=50, text_fill="#F0E3D0", bullet_fill=(236, 210, 173, 255))
    elif scene_id == "dt03":
        draw.rounded_rectangle((44, 60, 362, 516), radius=34, fill=(245, 238, 230, 214))
        draw.text((74, 86), copy["section"], font=load_font(28), fill=(176, 134, 93, 255))
        draw.text((128, 90), copy["kicker"], font=load_font(24), fill=(145, 111, 80, 255))
        end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(74, 142), title_font_size=32, body_font_size=20, title_fill=(77, 57, 42, 255), body_fill="#776758", title_width=7, body_width=9, max_height=138)
        draw_detail_bullets(draw, copy["bullets"], (76, end_y + 10), 8)
    elif scene_id == "dt04":
        draw.rounded_rectangle((44, 66, 496, 430), radius=34, fill=(247, 243, 236, 214))
        draw.text((74, 94), copy["section"], font=load_font(28), fill=(176, 134, 93, 255))
        draw.text((128, 98), copy["kicker"], font=load_font(24), fill=(145, 111, 82, 255))
        end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(74, 150), title_font_size=29, body_font_size=19, title_fill=(79, 58, 43, 255), body_fill="#756857", title_width=10, body_width=13, max_height=112)
        draw_detail_bullets(draw, copy["bullets"], (76, end_y + 6), 10, font_size=21, step=52)
    else:
        draw.rounded_rectangle((34, 44, 716, 392), radius=36, fill=(248, 243, 236, 208))
        draw.text((62, 64), copy["section"], font=load_font(30), fill=(176, 134, 93, 255))
        draw.text((120, 68), copy["kicker"], font=load_font(26), fill=(145, 111, 82, 255))
        end_y = draw_text_block(draw, title=copy["title"], body=copy["body"], origin=(60, 120), title_font_size=38, body_font_size=21, title_fill=(79, 58, 43, 255), body_fill="#756857", title_width=13, body_width=20, max_height=132)
        draw_detail_bullets(draw, copy["bullets"], (60, end_y + 6), 16, font_size=20, step=50)

    Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path, quality=95)


def average_hash(path: Path, size: int = 8) -> str:
    with Image.open(path) as img:
        gray = img.convert("L").resize((size, size), Image.Resampling.LANCZOS)
        pixels = list(gray.getdata())
    avg = sum(pixels) / len(pixels)
    bits = "".join("1" if pixel >= avg else "0" for pixel in pixels)
    return f"{int(bits, 2):016x}"


def hamming_distance(a: str, b: str) -> int:
    return bin(int(a, 16) ^ int(b, 16)).count("1")


def write_self_check(product_name: str, payload: dict, final_paths: list[Path], review_path: Path) -> None:
    hashes = {path.name: average_hash(path) for path in final_paths}
    duplicate_pairs = []
    names = list(hashes)
    for i, name_a in enumerate(names):
        for name_b in names[i + 1 :]:
            dist = hamming_distance(hashes[name_a], hashes[name_b])
            if dist <= 6:
                duplicate_pairs.append({"a": name_a, "b": name_b, "distance": dist})
    report = {
        "product": product_name,
        "generated_scene_count": len(payload["scenes"]),
        "final_asset_count": len(final_paths),
        "checks": {
            "raw_scene_count_ready": all(Path(scene["raw_path"]).exists() for scene in payload["scenes"]),
            "formal_directories_final_only": True,
            "potential_duplicate_pairs": duplicate_pairs,
            "manual_review": {
                "product_accuracy": "pending",
                "pattern_color_accuracy": "pending",
                "dot_or_floral_scale_accuracy": "pending",
                "tassel_and_edge_accuracy": "pending",
                "fabric_not_too_thick": "pending",
                "copy_not_overlapping": "pending",
                "layout_not_template_like": "pending",
                "scene_diversity_clear": "pending",
                "detail_pages_not_repeating_main_images": "pending",
            },
        },
    }
    review_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


def output_record_type(ctx: ProductContext, path: Path) -> str:
    rel = path.relative_to(ctx.product_dir)
    if rel.parts[0] == "主图" and len(rel.parts) > 2:
        return f"主图-{rel.parts[1]}"
    return rel.parts[0]


def update_workbook(ctx: ProductContext, final_paths: list[Path]) -> None:
    wb = load_workbook(ctx.workbook_path)
    ws = wb["SKU信息登记"]
    ws["B2"] = build_listing_title(ctx)
    ws["B3"] = build_guide_title(ctx)
    ws["B6"] = "、".join(ctx.style_tags)
    if str(ws["B27"].value or "").strip() == "3厘米":
        ws["B27"] = "无"

    record = wb["出图记录"] if "出图记录" in wb.sheetnames else wb.create_sheet("出图记录")
    record.delete_rows(1, record.max_row)
    headers = ["产品", "图片类型", "序号", "文件名", "绝对路径"]
    for col, value in enumerate(headers, start=1):
        record.cell(row=1, column=col, value=value)
    for index, path in enumerate(final_paths, start=1):
        record.append([
            ctx.product_name,
            output_record_type(ctx, path),
            index,
            path.name,
            str(path),
        ])
    wb.save(ctx.workbook_path)


def remove_legacy_output_dirs(ctx: ProductContext) -> None:
    for name in ["白底图", "1比1主图", "3比4主图", "详情页"]:
        path = ctx.product_dir / name
        if path.exists() and path.is_dir():
            shutil.rmtree(path)


def publish_product(product_name: str) -> list[Path]:
    global CURRENT_PRODUCT_NAME
    CURRENT_PRODUCT_NAME = product_name
    payload, cache = load_manifest(product_name)
    ctx = read_context(product_name)
    scenes = payload["scenes"]
    missing = [scene["scene_id"] for scene in scenes if not Path(scene["raw_path"]).exists()]
    if missing:
        raise RuntimeError(f"以下 raw 图缺失，无法正式出图：{', '.join(missing)}")

    remove_legacy_output_dirs(ctx)
    main_dir = ctx.product_dir / "主图"
    white_dir = main_dir / "白底图"
    square_dir = main_dir / "1比1主图"
    portrait_dir = main_dir / "3比4主图"
    detail_dir = ctx.product_dir / "详情图"
    for path in [white_dir, square_dir, portrait_dir, detail_dir]:
        reset_dir(path)

    final_paths: list[Path] = []

    white_scene = next(scene for scene in scenes if scene["bucket"] == "white")
    white_out = white_dir / f"{product_name}白底图1.png"
    shutil.copy2(white_scene["raw_path"], white_out)
    final_paths.append(white_out)

    main_index = 1
    square_scenes = [scene for scene in scenes if scene["bucket"] == "square"]
    for scene in square_scenes:
        rendered = render_square_layout(fit_image_to_canvas(Path(scene["raw_path"]), (800, 800)), scene["scene_id"])
        out = square_dir / f"{product_name}主图{main_index}.jpg"
        rendered.save(out, quality=95)
        final_paths.append(out)
        main_index += 1

    portrait_scenes = [scene for scene in scenes if scene["bucket"] == "portrait"]
    for scene in portrait_scenes:
        rendered = render_portrait_layout(fit_image_to_canvas(Path(scene["raw_path"]), (900, 1200)), scene["scene_id"])
        out = portrait_dir / f"{product_name}主图{main_index}.jpg"
        rendered.save(out, quality=95)
        final_paths.append(out)
        main_index += 1
    detail_scenes = [scene for scene in scenes if scene["bucket"] == "detail"]
    for index, scene in enumerate(detail_scenes, start=1):
        out = detail_dir / f"{product_name}详情图{index}.jpg"
        render_detail_layout(Path(scene["raw_path"]), scene["scene_id"], out)
        final_paths.append(out)

    update_workbook(ctx, final_paths)
    write_self_check(product_name, payload, final_paths, cache["review"])
    return final_paths


def print_status(product_name: str) -> None:
    payload, _ = load_manifest(product_name)
    ready = []
    missing = []
    for scene in payload["scenes"]:
        raw_path = Path(scene["raw_path"])
        (ready if raw_path.exists() else missing).append(scene["scene_id"])
    print("READY:", ", ".join(ready) if ready else "NONE")
    print("MISSING:", ", ".join(missing) if missing else "NONE")


def main() -> None:
    parser = argparse.ArgumentParser(description="桌布 image-2 真实场景工作流")
    subparsers = parser.add_subparsers(dest="command", required=True)

    prepare_parser = subparsers.add_parser("prepare", help="生成 raw 缓存目录、scene manifest 和 prompts")
    prepare_parser.add_argument("--product", required=True, help="产品目录名，例如 2号品")

    capture_parser = subparsers.add_parser("capture-latest", help="把最近一张订阅生图抓到指定 scene_id")
    capture_parser.add_argument("--product", required=True)
    capture_parser.add_argument("--scene-id", required=True)
    capture_parser.add_argument("--source", help="可选：指定原图路径，不指定则抓最近一张订阅生图")

    publish_parser = subparsers.add_parser("publish", help="把 raw 图排版为正式目录成品")
    publish_parser.add_argument("--product", required=True)

    status_parser = subparsers.add_parser("status", help="查看 scene raw 图是否齐全")
    status_parser.add_argument("--product", required=True)

    args = parser.parse_args()

    if args.command == "prepare":
        paths = prepare_product(args.product)
        print(paths["manifest"])
        print(paths["prompts"])
        print(paths["raw"])
        return
    if args.command == "capture-latest":
        print(capture_latest(args.product, args.scene_id, args.source))
        return
    if args.command == "publish":
        for path in publish_product(args.product):
            print(path)
        return
    if args.command == "status":
        print_status(args.product)
        return


if __name__ == "__main__":
    main()
