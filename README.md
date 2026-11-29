# bragbook

> **English:** bragbook is a workflow for keeping a private, AI-maintained career record ("brag document"). You talk; an AI assistant (Claude Code, Codex, …) turns it into structured Markdown, asks follow-up questions, and keeps facts, preferences and mentor feedback apart — raw material for résumés, personal websites and interview prep. Docs are in Chinese for now.

bragbook 帮你用 AI 助手维护一个**私有的职业素材库**。名字来自职场里的 “brag document”：平时随手记下自己做成的事，写简历、做绩效、准备面试时直接拿来用。

- 🗣️ **随口讲就行**：零散、口语化地讲经历，AI 助手帮你整理成清楚的档案，有不清楚的会问你。
- ✍️ **你确认了才保存**：助手不会编造，也不会记录和简历无关的内容。
- 🎓 **可以邀请导师**：导师能阅读、提问、留建议，采纳与否由你决定。
- 🔒 **默认私密**：仓库是私有的；将来做简历、网站时，再决定公开哪些内容。
- 🔄 **持续改进**：bragbook 有新版本时一条命令就能更新，你的改进也可以分享回来。

## 适合谁

- 有几年工作经验、做过不少项目，担心时间一长细节（背景、数据、当时为什么这么决策）就忘了的人。
- 准备换工作、晋升答辩、写绩效，需要把经历讲清楚的人。
- 有导师或职业教练愿意帮你看材料、提建议的人。
- 能接受用 GitHub 和 AI 编程助手（如 Claude Code）的人。开发者用起来最顺手；不写代码的人用网页版 Claude Code 也可以，但第一次需要花点时间熟悉 GitHub。

**常见用法**：项目上线、解决了一个难题、拿到一个好结果时，随手跟助手讲两句；换工作前请助手「采访」你，把某段经历挖完整；请导师看一遍，帮你理清定位和写法。

**不太适合**：

- 只想马上得到一份排好版的简历：bragbook 目前只负责积累和整理素材，“按岗位描述生成简历”还在计划中（见下方“后续计划”）。
- 不想使用 GitHub，或身边没有可用的 AI 编程助手。
- 需要多人同时编辑同一份资料的团队场景。
- 以英文为主：目前规则和文档都是中文。

## 和其他工具有什么不同

bragbook 不替代下面这些工具，它更像是它们的“素材底稿”。

| 工具类型 | 它们擅长 | bragbook 的不同 |
|---|---|---|
| 简历模板、在线简历工具 | 很快排出一份好看的简历 | 不管排版，管“写什么”：平时持续积累，写简历时不用临时回忆 |
| 笔记 / 知识库（Notion、Obsidian 等） | 什么都能记，形式自由 | 只记职业相关的内容；助手会追问细节、按固定结构整理、标出缺口和不宜公开的信息。代价是不如笔记软件自由 |
| 直接让 AI 聊天帮你写简历 | 一次性、很快 | 内容存在你自己的私有仓库里，长期累积，换个会话不用重新讲；你确认了才保存，不编造 |
| 招聘网站、职业社交平台上的资料 | 公开展示，方便被找到 | 是私有的完整底稿，可以写得很细；哪些内容公开，以后再逐条决定 |
| 公司内部的绩效系统、周报 | 贴合公司流程 | 属于你自己，换工作也带得走 |

需要说明的是：bragbook 本身不包含 AI，它是一套规则和模板，靠你选用的 AI 助手执行；整理的质量取决于所用的 AI 工具。

## 它是怎么工作的

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="bragbook 是怎么工作的：你讲经历，AI 助手整理并在你确认后写进私有仓库；导师可以留意见；bragbook 提供规则与模板，可以获取新版本、分享改进" width="860"></picture></p>

更多图示（一条信息从讲出来到写进档案的完整过程、角色分工、升级与分享）见 [`BRAGBOOK.md`](BRAGBOOK.md)。

## 开始使用

1. 点击本仓库右上角的 **Use this template**，创建一个**私有**仓库。
   > ⚠️ 不要直接 fork：公开仓库的 fork 也是公开的。
2. 用 AI 助手打开新仓库。推荐网页版 Claude Code（<https://claude.ai/code>），不用下载任何东西。
3. 说「初始化」：助手会问你的称呼，建好目录。
4. 开始讲你的经历，或者说「我有一份旧简历，帮我导入」。

之后你可以这样说：「采访我关于某某项目」「还差哪些？」「看看导师的意见」。完整说明见 [`BRAGBOOK.md`](BRAGBOOK.md)，示例见 [`examples/`](examples/)。

<details>
<summary><b>命令列表（可选）</b></summary>

直接说话就能用；想更明确时可以输入命令。前缀 `bb` 是 bragbook 的缩写。

| 命令 | 用途 |
|---|---|
| `/bb-record` · `/bb-gaps` | 记录（含访谈）、查缺 |
| `/bb-mentor` · `/bb-mentor-feedback` | 导师了解情况与审阅、处理导师意见 |
| `/bb-setup` | 初始化 |
| `/bb-workflow` · `/bb-sync` · `/bb-contribute` | 修改规则、获取新版本、分享改进（需单独发一条以命令开头的消息） |

</details>

## 让其他 AI 读取你的资料

[bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp) 是配套的只读 [MCP](https://modelcontextprotocol.io) 服务。它可以让 Claude Desktop、Cursor 等工具直接查询你的档案，比如时间线、项目和全文搜索，不用再把文件复制进对话。它只读、不写，也不会改动你的仓库。

在电脑终端运行一次：

```bash
npx bragbook-mcp setup
```

按提示用 GitHub 登录，选择你的素材库，再选访问级别：
- `full`：全部内容，给你自己的助手用。
- `public`：只含标为 `public-ok` 的内容，私密段落会被去掉。

最后把它给出的配置粘贴到 AI 工具里，例如 Claude Code：`claude mcp add bragbook -- npx -y bragbook-mcp`。

它直接从 GitHub 读取，所以不需要把素材库克隆到本地，读到的总是最新内容。网页版 claude.ai、ChatGPT 等远程使用的方式还在计划中。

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

见 [`CONTRIBUTING.md`](CONTRIBUTING.md)（包括维护者与 AI 助手在本仓库中的开发方式）。版本变化见 [`CHANGELOG.md`](CHANGELOG.md)。

## 许可证

[MIT](LICENSE)
