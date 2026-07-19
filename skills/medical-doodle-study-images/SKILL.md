---
name: medical-doodle-study-images
description: Generate Chinese medical exam study posters with hand-drawn-style anatomy/机制简笔画, dense but clear labels, colored note boxes, comparison tables, mind maps, and clinical relevance panels for 执业医师, 西医综合, 医学考研, 规培, 主治医师, and general medical learning. Use when the user asks to turn any medical knowledge point into a high-frequency exam doodle poster, annotated anatomy sketch, mechanism diagram, clinical pathway, differential table, memory card, or visual summary, including anatomy, physiology, pathology, pharmacology, diagnostics, internal medicine, surgery, OB-GYN, pediatrics, and preventive medicine.
---

# Medical Doodle Study Images

## Overview

Create exam-focused medical visual notes from any supplied medical topic, paragraph, outline, image OCR text, or user prompt. The preferred final artifact is a hand-drawn-style high-frequency exam poster: one or two clear anatomical/机制 sketches, direct callout labels, colored memory boxes, small comparison panels, and a bottom strip for clinical/exam relevance.

Use `assets/exam-doodle-poster-reference.png` as the local style benchmark when the user asks for "这样的简笔画", "高频考点简笔画", "医学手绘图", or wants a polished poster. Match its spirit: black hand-drawn anatomy lines, blue anatomical labels, red emphasis/口诀, colored bordered mini-cards, dense but separated information blocks, and a clinical relevance strip.

Final deliverable rule: final study images must be generated with the image generation tool (`image_gen.imagegen`). Do not deliver script-rendered/Pillow/HTML/SVG output as the final image unless the user explicitly asks for a rough draft, vector source, or deterministic text layout.

## Core Rules

- Prioritize medical accuracy and exam value over artistic detail.
- Keep each drawing simple enough that a student could redraw the core shape by hand, but include enough anatomical contour/detail to look like a useful medical sketch rather than a generic icon.
- Use clear Chinese labels. Preserve fixed medical terms, disease names, drug names, anatomy names, diagnostic criteria, thresholds, and abbreviations.
- Do not create realistic, graphic, or disturbing medical imagery. Use schematic hand-drawn linework, labels, arrows, color boxes, simplified organs, and clean section dividers.
- Convert text into exam logic: definition -> anatomy/机制 -> clinical signs -> diagnosis/tests -> treatment -> traps/differential.
- If the topic is too dense, split into multiple images. A poster may be information-rich, but it must not become unreadable.
- Mark uncertain content as "待核对" instead of guessing.
- If current guidelines, drug indications, or diagnostic thresholds may have changed, verify with authoritative sources before finalizing.
- Do not settle for generic icons when the request is anatomy-heavy. Draw organ contours, layers, ducts, vessels, nerves, compartments, or section views as simplified line art.
- Use image generation for the final visual quality. Script renderers may help plan content, but they are not acceptable final outputs for this skill.
- Make the knowledge hierarchy explicit. Do not scatter facts randomly. Every poster must show a clear learning order with distinct numbering styles for different levels.

## Workflow

1. Parse the user's topic and identify the learning goal:
   - Anatomy/structure recognition
   - Pathophysiology/mechanism
   - Clinical diagnosis pathway
   - Differential comparison
   - Drug mechanism/adverse effects
   - Exam memory card
2. Build a concise knowledge outline before drawing.
   - Use `references/content-planning.md` for what to include by subject type.
   - Keep 3-8 major chunks. Main anatomical drawings may use 8-16 labels if they remain readable.
   - Build a hierarchy before prompting imagegen:
     - Level 1: major sections.
     - Level 2: subtopics/cards.
     - Level 3: exam points inside each card.
     - Level 4: examples, formulas, exceptions, or short mnemonics.
3. Choose a visual form:
   - Anatomy: poster layout with a large labeled structure drawing, a second section/cross-section drawing if useful, plus memory boxes and clinical panels.
   - Mechanism: flow arrows, cause-effect chain, feedback loop, or path diagram.
   - Differential diagnosis: simple central sketch + comparison table.
   - Drug/pharmacology: receptor/organ icon + mechanism arrows + adverse effect table.
   - Large chapter: mind map or multiple pages.
4. Read `references/visual-spec.md` before rendering final images.
5. Create a concise image-generation prompt:
   - Include the exact title and short Chinese labels.
   - Include only the most important labels; avoid asking imagegen to render long paragraphs.
   - Specify the benchmark style: medical exam hand-drawn poster, black line drawings, blue anatomy labels, red memory points, colored bordered mini-cards, clinical strip.
   - Explicitly specify the hierarchy and numbering scheme.
   - Reference `assets/exam-doodle-poster-reference.png` whenever possible as the style target.
6. Call `image_gen.imagegen` for the final image.
7. Inspect the image for readability, wrong Chinese characters, hallucinated anatomy, misplaced labels, overlap, or missing exam points.
8. If imagegen text quality is imperfect, either regenerate with shorter labels or overlay corrected text with a deterministic editor. The final must still visually be imagegen-based.

## Imagegen Prompt Contract

Use this prompt structure for polished outputs:

```text
Create a 1080x1920 vertical Chinese medical exam high-frequency study poster in a clean hand-drawn notebook style, matching the provided reference poster style.

Topic: <topic>
Title text: <exact Chinese title>
Style: black pen anatomical doodle linework, blue structure labels with leader lines, red high-yield memory notes, colored rounded mini-cards, warm white paper background, dense but readable, no realistic gore.

Layout:
Top: large Chinese title with red underline.
Knowledge hierarchy:
- Level 1 sections use Chinese numerals: 一、二、三、四.
- Level 2 cards use capital letters: A. B. C. D.
- Level 3 points use circled numerals: ① ② ③ ④.
- Level 4 examples/details use bullets: ·
- Red star boxes are only for mnemonics or high-yield traps.

Layout:
Top: large Chinese title with red underline.
Upper half: Level 1 sections as main diagrams, clearly labeled 一、二.
Middle: Level 2 cards A-D, each card has 2-4 Level 3 points using ①②③.
Bottom: Level 1 clinical/exam summary section 三/四 with small doodles and red high-yield mnemonics.

Must include these exact short labels: <label list>
Must include these short memory points: <points>
Avoid long paragraphs. Keep all Chinese text large, clean, legible, and accurate. Preserve hierarchy; do not mix unrelated points in the same card.
```

When the content is text-heavy, generate one page per subtopic rather than cramming everything into a single image.

## Draft Renderer

`scripts/render_medical_doodle.py` is only for rough layout drafts, JSON planning, or deterministic text placement prototypes. It must not be used as the final image for this skill unless the user explicitly requests a non-imagegen draft.

Use it only when needed:

```bash
python3 scripts/render_medical_doodle.py \
  input.json output.png
```

If the default Python lacks Pillow, install Pillow or use an available Python runtime with Pillow:

```bash
python3 -m pip install pillow
python3 scripts/render_medical_doodle.py input.json output.png
```

Draft poster JSON:

```json
{
  "mode": "poster",
  "title": "外阴与阴道解剖高频考点简笔画",
  "subtitle": "执业医师 / 西综",
  "main_panels": [
    {
      "title": "外阴（正面观）",
      "body": "uterus",
      "labels": ["阴阜", "大阴唇", "小阴唇", "阴蒂", "尿道外口", "阴道口", "会阴"]
    },
    {
      "title": "阴道矢状切面图",
      "body": "pelvis",
      "labels": ["子宫", "宫颈", "膀胱", "尿道", "阴道", "直肠", "Douglas腔"]
    }
  ],
  "note_boxes": [
    {"title": "前庭内结构（自前向后）", "items": ["阴蒂", "尿道外口", "阴道口"], "color": "red"},
    {"title": "位置关系（重点）", "items": ["前方：尿道、膀胱", "后方：直肠", "上接宫颈形成穹隆"], "color": "blue"}
  ],
  "mini_cards": [
    {"title": "A. 阴道壁结构", "items": ["黏膜：复层鳞状上皮", "肌层", "外膜", "阴道本身无腺体"], "color": "green"},
    {"title": "B. 阴道酸性环境", "items": ["雌激素→糖原", "乳酸杆菌→乳酸", "pH 4-5"], "color": "blue"}
  ],
  "clinical": [
    {"title": "① 前庭大腺囊肿/脓肿", "body": "大腺阻塞感染形成肿痛"},
    {"title": "② 后穹隆穿刺", "body": "可用于腹腔积液、盆腔积血"},
    {"title": "③ 会阴切开", "body": "分娩撕裂与切开常见部位"}
  ]
}
```

Compact JSON:

```json
{
  "title": "急性胰腺炎：核心考点",
  "subtitle": "执业医师 / 西综简笔画",
  "diagram_title": "机制简图",
  "body": "pancreas",
  "labels": [
    {"text": "胰酶激活", "x": 330, "y": 505},
    {"text": "上腹痛向背部放射", "x": 250, "y": 650}
  ],
  "flows": [
    ["胆石/酒精", "胰管阻塞或腺泡损伤", "胰酶自身消化", "炎症/坏死"]
  ],
  "table": {
    "headers": ["考点", "关键词"],
    "rows": [
      ["诊断", "腹痛 + 淀粉酶/脂肪酶升高 + 影像"],
      ["治疗", "禁食、补液、镇痛、处理病因"],
      ["易错", "脂肪酶更特异，重症看器官衰竭"]
    ]
  },
  "mindmap": [
    {"title": "病因", "items": ["胆石", "酒精", "高脂血症"]},
    {"title": "并发症", "items": ["休克", "ARDS", "假性囊肿"]}
  ]
}
```

Supported `body` values include `body`, `heart`, `lung`, `brain`, `kidney`, `liver`, `stomach`, `pancreas`, `uterus`, `pelvis`, `bone`, `neuron`, and `generic`.

## Output Contract

For each task, provide:

1. A concise hierarchical knowledge outline used for the image.
2. One or more final PNG/JPEG image files generated with `image_gen.imagegen`.
3. A short note listing any uncertain medical points or guideline-dependent statements.
4. If multiple pages are generated, keep consistent titles and page numbering.

## Quality Checks

- The main drawing resembles a useful hand-drawn medical sketch, not a tiny icon.
- The final image was produced with `image_gen.imagegen`, not a low-quality script renderer.
- Labels point to the correct structure or mechanism step.
- Body text is readable on a phone screen.
- The poster has clear hierarchy: title -> main diagrams -> memory/comparison cards -> clinical relevance.
- Numbering hierarchy is consistent: 一/二/三 for sections, A/B/C for cards, ①②③ for internal points, bullets only for examples/details.
- Each colored card has one clear parent topic and does not mix unrelated concepts.
- The result visually resembles the benchmark style in `assets/exam-doodle-poster-reference.png` when the user requests that style.
- No unsupported medical advice is presented as personalized diagnosis or treatment.
- For emergency symptoms, dangerous conditions, pregnancy, pediatrics, or drug dosing, include appropriate caution and recommend clinician evaluation.
