# bragbook

> **English:** bragbook is a workflow for keeping a private, AI-maintained career library (your "brag document"). You talk; an AI assistant (Claude Code, Codex, …) turns it into structured Markdown, asks follow-up questions, and keeps facts, preferences and mentor feedback apart — raw material for résumés, personal websites and interview prep. Docs are in Chinese for now.

bragbook 帮你用 AI 助手维护一个**私有的职业素材库**（career library）。名字来自职场里的 “brag document”：平时随手记下自己做成的事，写简历、做绩效、准备面试时直接拿来用。

- 🗣️ **随口讲就行**：零散、口语化地讲经历，AI 助手帮你整理成清楚的档案，有不清楚的会问你。
- ✍️ **你确认了才保存**：助手不会编造，也不会记录和简历无关的内容。
- 🎓 **可以邀请导师**：导师能阅读、提问、留建议，采纳与否由你决定。
- 🔒 **默认私密**：仓库是私有的；将来做简历、网站时，再决定公开哪些内容。
- 🔄 **持续改进**：bragbook 有新版本时一条命令就能更新，你的改进也可以分享回来。

> **先试试 / Try it without installing**：不用建仓库、不用安装，把 [TRY.md](TRY.md) 里的提示词复制到你常用的 AI 助手，讲一个项目，就能拿到一条简历要点草稿。

## 为什么要用它

简历和 brag document 是两样东西：

| | 简历 | brag document |
|---|---|---|
| 是什么 | 成品：一两页纸，只留最亮眼的几条 | 原料：做过的事都记下来，连同背景、数据和当时的决策理由 |
| 什么时候写 | 要用的时候，凭记忆临时写 | 平时，事情刚做完、记得最清楚的时候 |
| 换个场景 | 得重新改，甚至重写 | 从里面重新挑、重新组织 |

只有简历的话，麻烦往往出在“改简历”的时候：

- **投一个特定岗位**：JD 很看重某项经验，可上一版简历为了篇幅早把那段删了，当时的规模、数据也想不起来了。
- **晋升答辩、写绩效**：要讲清楚这段时间做成了什么、影响有多大，半年前解决的难题却只剩一个模糊的印象。
- **面试被追问**：“当时为什么这么设计？还考虑过别的方案吗？”简历上的一行字答不了这些。

经历越丰富，忘掉的细节越多，每改一次简历都要重新回忆一遍。brag document 的做法反过来：平时把原料攒全，到时候按场景挑着用。bragbook 让这件事更省力：你随口讲，AI 助手负责整理，并追问缺的细节。

## 适合谁

- 有几年工作经验、做过不少项目，已经开始记不清早期细节的人。
- 近期要换工作、晋升答辩或写绩效的人。
- 有导师或职业教练愿意帮你看材料、提建议的人。
- 能接受用 GitHub 和 AI 编程助手（如 Claude Code）的人。开发者用起来最顺手；不写代码的人用网页版 Claude Code 也可以，但第一次需要花点时间熟悉 GitHub。

**常见用法**：项目上线、解决了一个难题、拿到一个好结果时，随手跟助手讲两句；换工作前请助手「采访」你，把某段经历挖完整；请导师看一遍，帮你理清定位和写法。

**不太适合**：

- 只想马上得到一份排好版的简历：bragbook 目前能把素材写成简历要点和绩效自评（复制到你自己的简历里），“按岗位描述生成整份简历”和 PDF 排版还在计划中（见 [`TODOs.md`](TODOs.md)）。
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

## 它是怎么工作的

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="bragbook 是怎么工作的：你讲经历，AI 助手整理并在你确认后写进私有仓库；导师可以留意见；bragbook 提供规则与模板，可以获取新版本、分享改进" width="860"></picture></p>

打个比方：**AI 助手是你的助理，GitHub 上的私有仓库是你的数据库（career library），bragbook 是这位助理的工作手册。**

很多人讲自己的经历时说不清楚，这很正常。助理会像一位有经验的职业顾问，顺着你的话一步步追问：当时是什么背景、你具体做了什么、结果怎样、为什么这么做。哪怕一开始讲得稀里糊涂，也会被慢慢引导到讲清楚为止，再整理成档案存进仓库。

更多图示（一条信息从讲出来到写进档案的完整过程、角色分工、升级与分享）见 [`BRAGBOOK.md`](BRAGBOOK.md)。

### 为什么这样设计

| 选择 | 理由 |
|---|---|
| 用 GitHub 私有仓库存资料 | 免费、私有，只有你和你邀请的人（比如导师）能看到；每次修改都有记录，改错了可以退回 |
| 用现成的 AI 编程助手（Claude Code、Codex 等） | 它们本来就能读写仓库，bragbook 不需要单独的 App；不绑定某一家，换个助手也能接着用。整理的质量取决于你用的 AI 工具 |
| 资料全部用 Markdown | 你和 AI 都能直接读，不依赖任何软件，随时可以带走 |
| 脚本只用 Python 标准库 | 不用安装任何依赖，也少了第三方代码带来的风险 |

**小而精**：为了让你的资料尽量安全，bragbook 只做核心的事，功能宁少勿多。它没有自己的服务器和数据库，不收集任何数据；你的资料只存在你自己的私有仓库里，除了你、你邀请的人和你选用的 AI 工具，谁也看不到。

## 开始使用

### 最省事：一句话交给 AI 助手

在电脑上打开 AI 编程助手（Claude Code、Codex 等），把这句话发给它：

```text
BragBook：请按 https://raw.githubusercontent.com/oluul/bragbook/main/INSTALL.md 的说明，帮我建好我的职业数据源。
```

剩下的它来办：检查环境、在你的 GitHub 账号下建一个**私有**仓库、完成初始化。你只需要做三件事：还没登录 GitHub 的话，按提示在浏览器里点一下授权；确认账号和仓库名；回答几个问题（比如怎么称呼你）。

### 网页版：什么都不用装

1. 打开 [从模板新建仓库](https://github.com/new?template_name=bragbook&template_owner=oluul)，可见性选 **Private**，点 **Create repository**。
   > ⚠️ 不要直接 fork：公开仓库的 fork 也是公开的。
2. 打开网页版 Claude Code（<https://claude.ai/code>），选中刚建的仓库。
3. 说「初始化」：助手会问你的称呼，建好目录。

装好以后，开始讲你的经历，或者说「我有一份旧简历，帮我导入」。

之后你可以这样说：「采访我关于某某项目」「还差哪些？」「把某某项目写成简历要点」「帮我写今年的绩效自评」「看看导师的意见」。完整说明见 [`BRAGBOOK.md`](BRAGBOOK.md)，示例见 [`examples/`](examples/)。

### 选哪个 AI 助手？

没啥硬性限制，能读写 GitHub 仓库的 AI 编程助手都行，比如 Claude Code、Codex。

只用 ChatGPT 聊天窗口不行：它基本只能读仓库，没法写入和跑检查脚本。不过 ChatGPT 付费账号自带 Codex，用它就行。

另外，建议挑个聪明点的模型。它得听懂你东一句西一句的碎碎念，追问到点子上，还得老老实实不编造。这可是你自己的职业，别心疼那俩子儿：多花的也就半顿饭钱，少点一次外卖就省出来了。

目前（2026 年 11 月）推荐 **Claude Opus 5.5**，推理强度（effort）选 **medium** 就够；用 Codex 的话，选同等水平的模型即可。

<details>
<summary><b>命令列表（可选）</b></summary>

直接说话就能用；想更明确时可以输入命令。前缀 `bb` 是 bragbook 的缩写。

| 命令 | 用途 |
|---|---|
| `/bb-record` · `/bb-gaps` | 记录（含访谈）、查缺 |
| `/bb-generate` | 生成简历要点、绩效自评 |
| `/bb-mentor` · `/bb-mentor-feedback` | 导师了解情况与审阅、处理导师意见 |
| `/bb-setup` | 初始化 |
| `/bb-workflow` · `/bb-sync` · `/bb-contribute` | 修改规则、获取新版本、分享改进（需单独发一条以命令开头的消息） |

</details>

## 让其他 AI 读取你的资料

[bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp) 是配套的只读 MCP[^mcp] 服务。它可以让 Claude Desktop、Cursor 等工具直接查询你的档案，比如时间线、项目和全文搜索，不用再把文件复制进对话。它只读、不写，也不会改动你的仓库。

在电脑终端运行一次：

```bash
npx bragbook-mcp setup
```

按提示用 GitHub 登录，选择你的素材库，再选访问级别：
- `full`：全部内容，给你自己的助手用。
- `public`：只含标为 `public-ok` 的内容，私密段落会被去掉。

最后把它给出的配置粘贴到 AI 工具里，例如 Claude Code：`claude mcp add bragbook -- npx -y bragbook-mcp`。

它直接从 GitHub 读取，所以不需要把素材库克隆到本地，读到的总是最新内容。网页版 claude.ai、ChatGPT 等远程使用的方式还在计划中。

[^mcp]: Model Context Protocol：<https://modelcontextprotocol.io>

## 参与贡献

见 [`CONTRIBUTING.md`](CONTRIBUTING.md)（包括维护者与 AI 助手在本仓库中的开发方式）。版本变化见 [`CHANGELOG.md`](CHANGELOG.md)，后续计划见 [`TODOs.md`](TODOs.md)。

## 许可证

[MIT](LICENSE)
