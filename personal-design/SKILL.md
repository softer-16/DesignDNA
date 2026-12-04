---
name: personal-design
description: Apply the included author profile as an opt-in design reference and context-aware design workflow when creating or redesigning UI, websites, personal portfolios, presentations, posters, scientific figures, data visualizations, or other visual artifacts. Use when asked for 高级拼色、去AI感、审美优化、个人设计规范 or visual review; avoid overriding explicit task requirements or applying personal taste to unrelated code tasks.
---

# Personal Design Skill V1.0

## Core rules

Read `references/PERSONAL_AESTHETICS.md` first. The included author profile is an opt-in starting point, not a universal standard or evidence of a new user's preferences. Explicit current task requirements override personal defaults. Do not force one template across media. Distinguish confirmed feedback from design recommendations. Use the user's language; for Chinese body text prefer Microsoft YaHei when available, with a legible fallback. Never bundle font files. Do not invent real screenshots, experimental results, architectures, citations, awards or credentials. Do not upload private assets or publish without authorization.

## Route by deliverable

- UI/web/software: `references/ui-design.md`, `assets/design-tokens.css`, `assets/palettes.json`.
- Personal site/portfolio: also `references/personal-brand.md`.
- PPT/slides: `references/presentation.md`.
- Scientific figures/plots: `references/scientific-figures.md`.
- Poster/visual art: `references/poster-design.md`.
- All design tasks: `references/anti-patterns.md`, `references/quality-checklist.md`.
- For user feedback history, read `references/feedback-log.md`; references and provenance: `references/reference-index.md`.

## Execution workflow

1. Inspect actual project files, requirements, audience, assets, existing brand and delivery medium; identify unknowns. Preserve functioning behavior during redesign. Do not change content or scope unasked.
2. State the design direction briefly. For an open design problem compare 2–3 genuinely different composition strategies; choose a justified default and implement directly unless the user asks to choose. Distinguish aesthetic experimentation from production features. Use the existing stack and design system where sensible.
3. Define semantic roles and hierarchy before drawing. Map real content to layout, define a palette and contrast-tested text colors, typography, spacing, and responsive behavior. Use available assets with known provenance. Choose reference examples for structure, not imitation.
4. Implement using editable components/vector objects wherever possible. Create diagrams from verified source, not generic boxes; use photography only where useful. Use functional icons with text labels. Distinguish creation, configuration, navigation and normal actions. Offer appropriate theme/mode choices for real products.
5. Render and inspect the actual output, not merely source code: screenshot real UI at desktop/tablet/mobile widths where relevant; inspect all slides or figures at final output size; check truncation, visual rhythm, contrast, keyboard/focus and theme consistency. Verify charts against source. Fix observed issues and rerender. If tooling is unavailable, disclose which checks could not be executed; never claim a visual test passed without evidence.
6. Deliver artifact/source, concise changes, chosen design rationale, screenshots/preview if available, and limitations. Use `references/quality-checklist.md` as a gate. Record approved feedback in the log only when requested; distinguish explicit user choices from proposals.

## Non-negotiable design review

Reject repeated identical card layouts, unnecessary English micro-labels/numbering, and generic non-original composition. Reject fake technical depth, simulated data presented as actual, and layout that hides the task. Maintain semantic visual hierarchy. Prefer real evidence and content-rich layouts where appropriate; minimal art posters may be correct. Design for the intended users, not just the owner's taste.

## Use examples

- “使用 personal-design skill 重做此页面，保留功能，输出实际截图及自检结果。”
- “使用 personal-design skill 制作竞赛PPT，根据讲稿设计信息丰富且不拥挤的逐页版式。”
- “使用 personal-design skill 绘制论文图，先核对真实模型代码和实验数据，不使用假占位结构作为最终图。”
