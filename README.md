# bragbook

> **English:** bragbook is a workflow for keeping a private, AI-maintained career record ("brag document"). You talk; an AI assistant (Claude Code, Codex, …) turns it into structured Markdown, asks follow-up questions, and keeps facts, preferences and mentor feedback apart — raw material for résumés, personal websites and interview prep. Docs are in Chinese for now.

bragbook 是一套用 AI 助手维护**私有职业素材库**的工作流。名字来自职场中的 “brag document”：平时随手记下自己做成的事，写简历、做绩效、准备面试时直接拿来用。

- 🗣️ **随口讲，助手整理**：零散、口语化地讲经历，助手过滤无关信息、复述、追问，经你确认后写成结构化 Markdown。
- 🎓 **导师协作**：职业导师声明身份后可以阅读、提问、留意见；意见带编号与状态，由你决定是否采纳。
- 🔒 **默认私密**：每条信息带公开性标识，生成简历和网站时再决定公开什么。
- 🧰 **不容易被玩坏**：核心原则、工作流维护流程、一致性检查与 GitHub Actions。
- 🔄 **持续进化**：`/bb-sync` 获取新版本，`/bb-contribute` 把你的改进贡献回来。

## 快速开始

1. 点击本仓库的 **Use this template** → 创建一个**私有**仓库。
   > ⚠️ 不要直接 fork 来存放个人资料：公开仓库的 fork 也是公开的。
2. 用 Claude Code（网页版 <https://claude.ai/code>、桌面或命令行）或其他 AI 编程助手打开你的新仓库。
3. 说「初始化」或运行 `/bb-setup`：填写称呼与导师，建立目录骨架，连接上游。
4. 开始讲你的经历，或说「我有一份旧简历，帮我导入」。

完整说明（架构图、角色分工、命令、导师用法、接入方式）见 [`BRAGBOOK.md`](BRAGBOOK.md)；规则见 [`CLAUDE.md`](CLAUDE.md)；示例见 [`examples/`](examples/)。

## 常用命令

| 命令 | 用途 |
|---|---|
| `/bb-record` · `/bb-interview` · `/bb-gaps` | 记录、访谈、查缺 |
| `/bb-mentor-brief` · `/bb-mentor-review` · `/bb-mentor-feedback` | 导师概览、导师审阅、处理导师意见 |
| `/bb-workflow` · `/bb-sync` · `/bb-contribute` · `/bb-setup` | 维护工作流、同步上游、贡献改进、初始化 |

## 后续计划

### 1. 按 JD 生成简历

- 输入一份 JD（岗位描述），助手从素材库中挑选最匹配的经历、项目与成果，调整侧重点与措辞，生成针对该岗位的简历内容。
- 使用 [Typst](https://typst.app/) 排版，提供几套可选模板，输出 PDF。
- 每份生成的简历记录下来：对应哪个 JD、用了哪些素材、生成日期，便于复盘。只用 `public-ok` 的内容，`ask` 的内容生成前逐条确认。

### 2. 简历打开情况追踪

- **指向个人网站的链接**：为每份简历附带唯一参数（如 `?ref=<JD 编号>`），个人网站可以统计每份简历带来的访问。
- **其他链接**（GitHub、作品等）：使用带统计功能的短链接服务，为每份简历生成独立短链。
- 注意：PDF 本身被打开的次数无法直接统计，只能统计链接被点击。

### 3. 个人网站

- 从素材库生成个人网站内容（经历时间线、项目详情、技术决策文章），与简历共用同一份素材。

### 4. 面试准备

- 从各项目的“关键决策”“难点与解决”整理出 STAR 格式的面试故事，对应常见的行为面试问题。

### 5. Claude Code 插件

- 把 skill 打包成 Claude Code 插件，命令可以写成 `/bragbook:record` 这样的形式，安装与升级更方便。
- 插件只对 Claude Code 生效，其他 AI 工具用不了，因此模板仓库仍是主线，插件作为可选方式。

## 参与贡献

见 [`CONTRIBUTING.md`](CONTRIBUTING.md)；维护者与 AI 助手在本仓库中的开发方式见 [`DEVELOPING.md`](DEVELOPING.md)。版本变化见 [`CHANGELOG.md`](CHANGELOG.md)。

## 许可证

[MIT](LICENSE)
