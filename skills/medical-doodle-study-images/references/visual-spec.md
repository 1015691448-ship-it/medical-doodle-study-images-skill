# Visual Specification

Use this file when creating final medical doodle study images. The target style is a high-frequency medical exam hand-drawn poster: black sketch lines, blue/red labels, colored rounded note boxes, compact mini-panels, and a clinical relevance strip.

Local benchmark: `../assets/exam-doodle-poster-reference.png`. Use it as the intended visual direction for polished outputs.

Final images must be generated with `image_gen.imagegen`. Script-rendered outputs are acceptable only as drafts or layout planning aids.

## Canvas

- Default size: 1080 x 1920 vertical.
- Use a white or warm white paper-like background.
- Keep margins at least 36-48 px.
- Prefer a poster layout: title band, two main drawings, middle mini-panels, bottom clinical strip.
- Split into multiple pages when text would become small or crowded.

## Style

- Use image generation to achieve high-quality hand-drawn poster aesthetics. Avoid final outputs that look like programmatic charts, low-effort icons, or plain boxes.
- Use black hand-drawn line art as the visual base. Add light hatching/dots/contour lines for anatomical texture when useful.
- Use colored text and boxes for learning hierarchy; keep anatomy outlines mostly black.
- Draw anatomy as simplified textbook sketches, not icons:
  - Keep recognisable contours and spatial relationships.
  - Show layers, cavities, ducts, vessels, nerves, or section planes when they are the exam point.
  - Add subtle hatching, dotted mucosa, muscle stripes, or contour rings when it clarifies tissue/layer identity.
- Avoid realistic tissue texture, gore, excessive shading, and complex anatomy rendering.
- Use 2-4 colors per image:
  - Blue/teal for normal anatomy or physiology.
  - Red/orange for inflammation, danger, pain, or pathology.
  - Green for treatment, recovery, or protective factors.
  - Purple/gray for regulation, nerves, hormones, or background concepts.
- Use long callout leader lines for anatomy labels, like textbook margin labels.
- Use red for high-frequency口诀/危险点/重点, blue for labels and definitions, green/orange/purple for card groups.
- Number labels when many structures are present, but direct Chinese labels are preferred for anatomy.

## Text

- Chinese title: 52-72 px, centered, black, with a red underline when poster-style.
- Section heading: 28-38 px.
- Body/table text: 24-30 px.
- Minimum body text size: 24 px on 1080 x 1920.
- Keep labels short. Prefer noun phrases: "胆囊结石", "胰酶激活", "Murphy征".
- Avoid long paragraphs. Use bullets, short lines, and 口诀.

## Layout Patterns

## Knowledge Hierarchy Standard

Use stable visual hierarchy on every poster:

- **Title level**: one clear topic title only.
- **Level 1 sections**: Chinese numerals `一、二、三、四`; use large section headers and main diagrams.
- **Level 2 groups**: capital letter cards `A. B. C. D.`; each card represents one subtopic.
- **Level 3 points**: circled numerals `① ② ③ ④`; use inside cards or comparison tables.
- **Level 4 details/examples**: bullets `·`; use only for examples, locations, drugs, diseases, or exceptions.
- **High-yield traps/mnemonics**: red star/dashed boxes; do not use these for ordinary content.

Do not mix numbering systems at the same level. Avoid visual scatter: a reader should be able to scan title -> Level 1 -> Level 2 -> Level 3 without guessing the order.

### Anatomy Card

- Top: large handwritten-style title + red underline.
- Upper left/right: Level 1 main anatomical sketches, labeled `一、` and `二、`.
- Between/next to diagrams: dashed red/blue note boxes for memory rules.
- Middle: 3-5 Level 2 colored mini-cards for wall layers, environment, drainage, nerve supply, blood supply, or mechanism.
- Bottom: Level 1 clinical relevance strip with 3-5 tiny scenario sketches or concise clinical points.

### Mechanism Card

- Top: title.
- Middle: 3-6 step arrow flow.
- Side: doodle organ or affected system.
- Bottom: "临床表现 / 检查 / 处理原则 / 易错点".

### Poster Card

- Use when the user provides a whole topic, chapter section, or "高频考点" request.
- Prefer:
  - 2 Level 1 main diagrams in the top half.
  - 2-4 red/blue memory boxes around diagrams.
  - 3-5 Level 2 mini-cards in the middle.
  - 1 Level 1 bottom clinical/exam strip.
- The poster can be dense, but every block must be visually separated.
- Target density should resemble a one-page exam handout, not a sparse flashcard.

### Differential Card

- Top: disease group title.
- Middle: small doodle for each condition or one shared organ icon.
- Bottom: comparison table with concise contrast columns.

### Mind Map Card

- Center: topic.
- 3-6 branches.
- Each branch: 2-5 leaves.
- Use this for large chapter summaries, not for fine anatomy labels.

## Medical Safety

- Use "处理原则" instead of personalized treatment orders unless the user explicitly asks for clinical guidance.
- Do not include exact medication dosing unless the source provides it and it is clearly educational.
- Mark uncertain or guideline-dependent details as "需按最新版指南核对".
