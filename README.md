# Medical Doodle Study Images Skill

一个用于 Codex / ChatGPT Agent 的医学考试手绘考点图 skill。

它会把医学知识点、章节资料、OCR 内容或考试笔记，重构成层级清晰的中文医学学习海报：解剖/机制简笔画、重点标注、口诀、表格、思维导图和临床考点。

## What It Does

- 生成适合执业医师、西医综合、医学考研、规培、主治医师复习的中文考点图。
- 强制使用清晰知识层级：
  - 一级：`一、二、三、四`
  - 二级：`A. B. C. D.`
  - 三级：`① ② ③ ④`
  - 细节：`·`
  - 高频陷阱/口诀：红星框
- 优先调用 `image_gen.imagegen` 生成高质量手绘风格图片。
- 提供一个 Python 草稿渲染器，仅用于布局草图和内容规划，不作为最终高质量图片输出。

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── examples/
│   └── prompts.md
└── skills/
    └── medical-doodle-study-images/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── assets/exam-doodle-poster-reference.png
        ├── references/
        │   ├── content-planning.md
        │   └── visual-spec.md
        └── scripts/render_medical_doodle.py
```

## Install

Copy the skill folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/medical-doodle-study-images ~/.codex/skills/
```

Restart Codex / reload skills if needed.

## Example Use

```text
把“急性胰腺炎”做成一张执业医/西综高频考点简笔画。
要求：调用 imagegen，1080x1920，中文标注，知识层级清晰，包含病因、机制、临床表现、诊断、治疗原则和易错点。
```

More examples are in [examples/prompts.md](examples/prompts.md).

## Notes

- This skill is for medical education and exam review. It is not a substitute for clinical judgment, diagnosis, or treatment.
- Medical guideline-dependent content should be checked against current authoritative guidelines.
- The bundled reference image is a style benchmark for poster composition. Replace it with your own open-license sample if you publish broadly and want a fully original visual identity.

## License

MIT License. See [LICENSE](LICENSE).
