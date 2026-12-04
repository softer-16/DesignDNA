# DesignDNA

**将人类审美转化为 AI 可执行的设计规范。**  
**Human taste, better AI design.**

源于八轮真实审美探索的可复用、场景化设计 Skill，适用于网页、软件 UI、PPT、海报、科研插图及个人作品集。  
A reusable, context-aware design skill for AI agents, built from eight rounds of human aesthetic exploration.

[English README](README.en.md) · [审美档案 / Aesthetic profile](docs/aesthetics.md) · [设计色库 / Palettes](personal-design/assets/palettes.json)

## 为什么做这个项目？ / Why DesignDNA?

设计不应该只是给通用模板换色。作者亲自完成审美选择、反馈及验收原则制定，AI 协助整理和实现。个人审美是一种可选配置，不是适用于所有人的标准。

Design should be more than recoloring generic templates. The author selected examples, gave feedback and defined acceptance criteria; AI helped organize and implement the resources. The author profile is opt-in, not a universal standard.

## 已有内容 / What's included

- [Personal Design Skill](personal-design/SKILL.md)：Agent 执行入口 / Agent instructions.
- [审美档案](docs/aesthetics.md)及[八轮记录](personal-design/references/feedback-log.md)：Profile and feedback history.
- [配色色库](personal-design/assets/palettes.json)及[CSS tokens](personal-design/assets/design-tokens.css)：Reusable color roles and tokens.
- [场景规范与验收清单](personal-design/references/quality-checklist.md)：Context-specific guidance and review checklist.
- [开发交接](HANDOFF.md)：Development handoff.

## 快速使用 / Quick start

复制完整 `personal-design/` 文件夹到 Agent 可读取的位置，按 [使用说明](personal-design/README.md) 安装或直接要求读取 `SKILL.md`。在支持显式调用的 Codex 版本中可尝试 `$personal-design`。

Copy the complete skill directory to an accessible location, follow the usage guide, and ask your agent to read the skill. Check your installed version's skill discovery mechanism before using explicit invocation.

## 项目状态 / Status

V1.0 发布准备版：已有设计规范、反馈记录和配色资源。实际 Codex 安装、效果对照测试、公开网站部署及自动审美测试工具尚未完成。本次 GitHub 文本版未包含原发布包的大型 HTML 和 PPT 预览图片；后续从原包补齐。

Release-preparation snapshot; agent installation, comparative tests and site deployment are not yet verified. Original HTML and PPT preview assets remain to be imported.

## 贡献与许可 / Contributions & license

欢迎提供有出处和授权的案例、配色与可验证反例。正式许可待维护者确认，见 [LICENSE-PENDING.md](LICENSE-PENDING.md)。第三方作品仅保留参考链接，不授予其使用权。

Contributions with provenance and permission are welcome. Licensing is pending maintainer confirmation; third-party works are excluded.
