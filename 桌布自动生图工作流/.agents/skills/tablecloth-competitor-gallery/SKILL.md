---
name: tablecloth-competitor-gallery
description: Analyze tablecloth competitor images placed in the project competitor gallery, then classify main-image and detail-page styles, extract composition and furniture cues, and reverse-engineer reusable prompt ideas. Use when the user asks to inspect images, sort a competitor gallery, or turn saved tablecloth images into style and prompt references.
---

# Tablecloth Competitor Gallery

## Overview

Use this skill to inspect tablecloth competitor images that the user has saved into the project gallery and turn them into reusable design direction. Focus on visual analysis first, then grouping, then prompt reverse-engineering.

## Default Gallery

Use this directory unless the user points to another batch:

- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\竞品图库\待识别`

Supporting folders:

- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\竞品图库\已识别`
- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\竞品图库\重点参考`

## Workflow

1. Read the newest images in `待识别` first.
1. Group images by product, prefix, or obvious batch.
1. Inspect each image visually; treat the pixels as the primary source, not the filename.
1. Decide whether each image is mainly:
   - main image
   - detail page
   - lifestyle scene
   - product-only study
   - collage or mixed layout
1. Extract:
   - furniture theme
   - color palette
   - lighting style
   - composition
   - prop density
   - copy tone
   - page purpose
1. Map the image to the closest existing style card in `版式风格知识库\风格卡`.
1. If it does not fit cleanly, mark it as a candidate for a new style card.
1. Reverse-engineer reusable prompt fragments for:
   - main image
   - detail page
   - style-consistent variants
1. Return a batch summary and per-image notes.

## What To Look For

### Main Image

- Strong first-glance product recognition
- Scene balance between product and furniture
- Main prop placement
- Whether the image is product-led or atmosphere-led
- Any short title or promotional line style

### Detail Page

- Open page structure
- Pattern close-up page
- Material or lace detail page
- Scene extension page
- Size or closing page
- Whether the page is editorial, magazine-like, or selling-page-like

### Style Signals

- Furniture identity: French, cream, wood, wabi-sabi, Nordic, British, hotel, Japanese, Mediterranean, farmhouse, or similar
- Palette: light, warm, high-contrast, muted, blue-white, cream, natural wood, etc.
- Light: window light, soft daylight, warm indoor, crisp side light, low-contrast editorial light
- Copy: short, emotional, buyer-facing, magazine-like, or explanatory

## Classification Output

For each batch, output these sections:

1. Batch overview
1. Main-image creative classification
1. Detail-page creative classification
1. Style-card mapping
1. Notes and reuse risks

## Classification Rules

- Separate main-image ideas from detail-page ideas.
- If the same batch contains multiple styles, split them instead of forcing one label.
- Prefer the strongest visual signal over the most generic one.
- Do not overfit to copy text; let composition and furniture drive the classification.
- Mark standout samples as `重点参考`.
- Mark clean but ordinary samples as `已识别`.
- Mark unclear or mixed samples as `待复核`.

## References

Read these when you need more detail:

- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\竞品图库\README.md`
- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\竞品图库\输出模板.md`
- `E:\AI工具\淘宝店运营流\桌布自动生图工作流\电商图文生成技能\版式风格知识库\风格卡\`

## If The User Wants Archiving

Only move images between folders when the user explicitly asks for sorting or archiving.

- `待识别` for new images
- `已识别` for analyzed images
- `重点参考` for the best reusable samples

