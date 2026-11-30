# bragbook 使用说明

[English](BRAGBOOK.md) · **简体中文**

bragbook 是一套用 AI 助手维护**私有职业素材库**的工作流：用户口述经历，助手整理成结构化 Markdown；职业导师阅读、提问、留意见；随时可以据此生成简历要点和绩效自评，将来还会生成完整简历和个人网站。

每个素材库的 `README.md` 是一页上手手册（快速上手、命令、规则速览、给导师、FAQ），由 bragbook 自动维护；本文件是更完整的参考。

本文件只在 bragbook 上游维护，不会复制到各素材库；各素材库的 README 以 ↗ 链接指向与其版本一致的这份说明。规则全文见 [`CLAUDE.md`](CLAUDE.md)（英文，所有素材库共用一份），固定词的中英对照见 [`.bragbook/vocabulary.md`](.bragbook/vocabulary.md)，素材库的语言见第八节，个人设置见各素材库的 `.bragbook/config.md`。

---

## 一图看懂

### 整体架构

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="bragbook 是怎么工作的：你讲经历，AI 助手整理并在你确认后写进私有仓库；导师可以留意见；bragbook 提供规则与模板，可以获取新版本、分享改进" width="860"></picture></p>

### 一条信息的旅程

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/journey-dark.svg"><img src=".github/assets/journey.svg" alt="一条信息的旅程：你来记录、导师提建议、你来决定" width="860"></picture></p>

### 角色分工

| | 🧑‍💻 用户 | 🎓 导师 | 🤖 AI 助手 |
|---|---|---|---|
| **做什么** | 讲经历、回答追问、确认内容、决定是否采纳导师意见 | 阅读、提问、提修改建议、指导简历方向 | 整理、追问、经确认后写入；把导师的意见整理清楚 |
| **档案内容** | 确认后才会更新 | 以意见形式参与，用户确认后更新 | 只在确认后代为写入 |
| **第一句话** | 直接讲 | **「我是导师 + 您的名字」**（或英文 “I'm mentor + 名字”） | — |

**协作方式：用户讲述并确认自己的经历，导师用经验帮他看得更清楚、写得更好，助手负责把双方的想法准确地记下来。**

---

## 一、仓库里有什么

```
README.md      首页：使用说明 + 你自己的内容
data/          整理好的档案：经历、项目、技能、时间线……（从 data/timeline.md 开始看）
inbox/         每次记录的整理稿
memory/        你的偏好（不是简历内容）
mentor/        导师的意见
CLAUDE.md      给 AI 助手的规则（英文）；AGENTS.md 给其他 AI 工具
.bragbook/     bragbook 的脚本、模板（中英各一份）、中英对照表和个人配置，平时不用打开
```

文件头部的 `visibility` 表示能否对外公开：`private` 不公开（默认），`public-ok` 可公开，`ask` 待定。正文里用 `<!-- private: 说明 -->` … `<!-- /private -->` 包住的段落同样不公开。

## 二、开始使用

**一句话安装**：在电脑上的 AI 编程助手（Claude Code、Codex 等）里发送「BragBook：请按 https://raw.githubusercontent.com/oluul/bragbook/main/INSTALL.md 的说明，帮我建好我的职业数据源。」助手会按 [`INSTALL.md`](INSTALL.md) 建好私有仓库并完成初始化，你只需要登录 GitHub、确认和回答几个问题。

**手动安装**（例如只用网页版）：

1. 打开 [bragbook](https://github.com/oluul/bragbook) 仓库，点击 **Use this template**，创建一个**私有**仓库。（不要直接 fork：公开仓库的 fork 也是公开的。）
2. 用 AI 助手打开新仓库，说「初始化」（或 “set up”）。助手会先和你确认素材库用中文还是英文，再问你的称呼，建好目录，连接 bragbook。
3. 开始讲你的经历，或者说「我有一份旧简历，帮我导入」。

## 三、怎么打开仓库

**准备（只需一次）**：仓库主人在 GitHub 仓库的 **Settings → Collaborators** 里邀请导师；并在 <https://github.com/apps/claude> 把 Claude 应用安装到这个仓库。

| 方式 | 怎么做 |
|---|---|
| **网页版 Claude Code（推荐）** | 登录 <https://claude.ai>，在 <https://claude.ai/connect-github> 连接 GitHub，再打开 <https://claude.ai/code>，新建会话时选择你的仓库。不用下载任何东西。 |
| 本地 Claude Code | `git clone` 你的仓库，进入目录后运行 `claude`。 |
| 其他 AI 工具（Codex、Cursor 等） | clone 后打开，工具会读取 `AGENTS.md`。Codex 中命令写作 `$bb-record`。 |
| 只用 GitHub 网页 | 可以阅读全部内容；**不建议手动修改**，容易破坏格式，也跳过了确认环节。 |

网页版 Claude Code 默认会把改动推到一个临时分支；规则已要求直接推送到 `main`，如果没有，提醒助手一句即可。

## 四、给用户

直接说就行，例如：

- 「我想说说在某某公司的经历……」「我有一份旧简历，帮我导入」
- 「采访我关于某某项目」：一次一个问题，帮你把细节想起来
- 「还差哪些？」：列出还缺的信息，每条附一个可以直接回答的问题
- 「把某某项目写成简历要点」「帮我写今年的绩效自评」：只用已确认的内容，每句注明出处，并列出还缺的证据和对外使用前要检查的私密内容；结果只在对话里给出，不改动档案
- 「看看导师的意见」：逐条决定采纳、部分采纳、不采纳或回答

每次助手都会先把整理好的内容给你看，你说「确认」才保存，并告诉你哪些信息没有记录、为什么。

**命令**（可选，前缀 `bb` 是 bragbook 的缩写）：`/bb-record` 记录与访谈 · `/bb-gaps` 查缺 · `/bb-generate` 生成简历要点与绩效自评 · `/bb-mentor-feedback` 处理导师意见。

**高级**：`/bb-workflow` 修改规则 · `/bb-sync` 获取新版本 · `/bb-contribute` 分享你的改进。这三个命令必须单独发一条以命令开头的消息，聊天时不会被误触发。

## 五、给导师

1. 会话的第一句话请说：**「我是导师 + 您的名字」**（英文 “I'm mentor + 名字” 也可以）。名字用于给您的意见署名。
2. 可以说「先讲讲他的情况」看概览，或「我来看看某某经历」开始审阅（命令：`/bb-mentor`）。
3. 您随便说，助手会把每条意见复述给您确认，弄清楚“针对什么、希望他怎么做、为什么”后再写入。

意见会这样记录在原文旁边（整体性的意见写进 `mentor/`）：

```markdown
> [!mentor] M-20261201-01 · 建议改为 · 待处理 · Alex
> 建议改为：「主导性能监控模块的设计与落地，……」
> 理由：现在的写法看不出他本人的贡献。
```

类型有 提问 / 建议 / 建议改为 / 注意；状态有 待处理 / 已采纳 / 部分采纳 / 未采纳 / 已回复。英文素材库里对应写作 `question` / `suggestion` / `rewrite` / `note` 和 `pending` / `accepted` / `partial` / `declined` / `answered`；意见可以用您习惯的语言写，批注头跟随素材库的语言。用户处理后会在下面追加回复，意见本身不会被删除。您提到的事实性信息（如“他其实带过人”）会记成一条提问，由用户确认。

## 六、让其他 AI 读取（bragbook-mcp）

想让 Claude Desktop、Cursor 或简历工具查询你的资料时，可以用配套的只读服务 [bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp)：

1. 在电脑终端运行 `npx bragbook-mcp setup`：用 GitHub 登录，选择你的素材库，选择访问级别（`full` 全部内容 / `public` 只含 `public-ok`）。
2. 把它给出的配置粘贴到 AI 工具里。

它只读 `data/` 下的档案；`inbox/`、`memory/`、`mentor/` 和导师批注永远不会被读到。`public` 级别下，私密段落和指向不公开档案的链接也会被去掉。给别人或第三方工具用时，只给 `public`，不要给仓库权限。

## 七、升级与分享改进

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/sync-dark.svg"><img src=".github/assets/sync.svg" alt="获取新版本与分享改进" width="860"></picture></p>

- 只有 bragbook 自己的文件会被同步或分享（清单见 `.bragbook/workflow-paths`）；你的资料、偏好、导师意见永远留在你的私有仓库里。
- 同步会保留你对规则的本地修改，有冲突会逐个问你。

## 八、素材库的语言

- **初始化时选定**：`en`（英文）或 `zh-CN`（中文），写在 `.bragbook/config.md` 的 `language` 里。没有这一项按 `zh-CN` 处理，所以 0.3.0 之前建的中文素材库什么都不用改。之后不提供切换命令。
- **档案按素材库的语言写**：小标题、标记、导师意见的类型和状态都用这种语言。模板中英各一份：英文 `X.md`，中文 `X.zh-CN.md`（如 `.bragbook/templates/project.zh-CN.md`）；初始化骨架分别是 `init/` 和 `init.zh-CN/`。全部固定词的中英对照见 [`.bragbook/vocabulary.md`](.bragbook/vocabulary.md)。
- **规则和命令只有一份，用英文写**：`CLAUDE.md`、`AGENTS.md` 和各 skill 的 `SKILL.md` 所有素材库共用。每个 skill 旁有一份中文译文 `SKILL.zh-CN.md`，只供阅读，助手不加载。用中文说「记一下」「采访我关于某某项目」「我是导师 Alex」，照样会用到对应的命令。
- **回复跟着你说的语言走**，与素材库的语言无关。生成材料时可以直接要另一种语言（例如「写成英文简历要点」），翻译不增删事实。
- **示例**：中文示例库 [examples/zh-CN/](examples/zh-CN/README.md)（虚构人物林舟），英文示例库 [examples/en/](examples/en/README.md)（另一位虚构人物 Robin Vale）。

## 九、为什么这样设计

| 选择 | 理由 |
|---|---|
| 用 GitHub 私有仓库存资料 | 免费、私有，只有你和你邀请的人（比如导师）能看到；每次修改都有记录，改错了可以退回 |
| 用现成的 AI 编程助手（Claude Code、Codex 等） | 它们本来就能读写仓库，bragbook 不需要单独的 App；不绑定某一家，换个助手也能接着用。整理的质量取决于你用的 AI 工具 |
| 资料全部用 Markdown | 你和 AI 都能直接读，不依赖任何软件，随时可以带走 |
| 脚本只用 Python 标准库 | 不用安装任何依赖，也少了第三方代码带来的风险 |

**小而精**：为了让你的资料尽量安全，bragbook 只做核心的事，功能宁少勿多。
