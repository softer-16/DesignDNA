# Personal Design Skill V1.0

自包含 Agent Skill（SKILL.md 含 name/description YAML front matter），适用于 Codex 或能读取本地文件的其他 Agent。

## 使用

复制完整 personal-design/ 文件夹到 Agent 有读取权限的目录，然后要求：读取 personal-design/SKILL.md 和当前任务相关的 references/、assets/，将其作为可选审美配置，保留功能，不机械套用，实际渲染检查并报告未验证项。

如果当前 Codex 支持 Skills 自动发现，按实际版本支持的用户级/项目级安装方式配置完整目录，不要猜测固定目录或覆盖已有配置。支持时尝试 $personal-design；新会话验证可读取。实际安装尚未验证。

## 任务示例
- UI：核对功能，区分新建配置与启动任务，提供功能图标与主题，实际截图验收。
- PPT：依据讲稿和真实素材逐页组织，不重复卡片，不用无意义英文装饰。
- 科研图：阅读真实项目代码与实验数据，生成高密度、有技术逻辑的综合矢量图。
- 作品集：真实项目截图、层次、技术和贡献，不用纯色卡片替代内容。

## 文件导航
SKILL.md 为入口；references/PERSONAL_AESTHETICS.md 为档案；feedback-log.md 为八轮记录；其余 references 文件为专项规范、反例、来源和验收。assets/ 为颜色角色和 CSS tokens；scripts/check_package.py 为结构与颜色检查，不是审美评分。原版 PPT 预览尚未迁移。
