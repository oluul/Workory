# bragbook 使用说明

bragbook 是一套用 AI 助手维护**私有职业素材库**的工作流：用户口述经历，助手整理成结构化 Markdown；职业导师阅读、提问、留意见；将来据此生成简历和个人网站。

每个素材库的 `README.md` 是一页上手手册（快速上手、命令、规则速览、给导师、FAQ），由 bragbook 自动维护；本文件是更完整的参考。

本文件只在 bragbook 上游维护，不会复制到各素材库；各素材库的 README 以 ↗ 链接指向与其版本一致的这份说明。规则全文见 [`CLAUDE.md`](CLAUDE.md)，个人设置见各素材库的 `.bragbook/config.md`。

---

## 一图看懂

### 整体架构

```mermaid
flowchart LR
    U(["🧑‍💻 用户<br/><sub>记录事实 · 处理意见</sub>"])
    M(["🎓 导师<br/><sub>阅读 · 提问 · 提建议</sub>"])
    AI{{"🤖 AI 助手<br/><sub>先认身份，再按 CLAUDE.md 办事</sub>"}}

    U -- "随口讲" --> AI
    M -- "先说「我是导师 + 名字」" --> AI

    subgraph REPO["📦 你的私有仓库"]
        direction TB
        RULES["📜 CLAUDE.md / AGENTS.md<br/><sub>规则</sub>"]
        INBOX["📥 inbox/<br/><sub>每次记录的确认稿</sub>"]
        DATA["🗂️ data/<br/><sub>经历 · 项目 · 技能 · 时间线</sub>"]
        MEM["🧠 memory/<br/><sub>偏好与约定</sub>"]
        MENTOR["💬 mentor/ + 原文旁批注<br/><sub>导师意见</sub>"]
    end

    AI -. "每次先读规则" .-> RULES
    AI -- "用户模式：确认后写入" --> INBOX --> DATA
    AI -- "偏好、习惯" --> MEM
    AI -. "导师模式：只留意见" .-> MENTOR
    MENTOR -. "用户决定采纳与否" .-> DATA
    DATA ==> OUT(["✨ 简历 / 个人网站<br/><sub>将来的产物</sub>"])

    classDef user fill:#4f46e5,stroke:#312e81,color:#fff
    classDef mentor fill:#d97706,stroke:#78350f,color:#fff
    classDef ai fill:#0f172a,stroke:#38bdf8,color:#e0f2fe
    classDef store fill:#f1f5f9,stroke:#64748b,color:#0f172a
    classDef out fill:#059669,stroke:#064e3b,color:#fff
    class U user
    class M mentor
    class AI ai
    class RULES,INBOX,DATA,MEM,MENTOR store
    class OUT out
```

### 一条信息的旅程

```mermaid
sequenceDiagram
    autonumber
    actor U as 🧑‍💻 用户
    participant AI as 🤖 助手
    participant R as 📦 仓库
    actor M as 🎓 导师

    U->>AI: 随口讲一段经历
    AI->>AI: 过滤无关信息
    AI->>U: 复述 + 追问 + 列出丢弃项
    U->>AI: 确认 ✅
    AI->>R: 写入 inbox → data / memory，提交到 main

    M->>AI: 我是导师 Alex，看看上一段经历
    AI->>M: 概览 + 复述意见、澄清意图
    M->>AI: 确认 ✅
    AI->>R: 留下批注（编号 · 类型 · 待处理 · 署名）

    U->>AI: 开新会话
    AI->>U: 🔔 导师留了 N 条意见
    U->>AI: 采纳 / 不采纳 / 回答
    AI->>R: 更新正文、状态与回复
```

### 角色分工

| | 🧑‍💻 用户 | 🎓 导师 | 🤖 AI 助手 |
|---|---|---|---|
| **做什么** | 讲经历、回答追问、确认内容、决定是否采纳导师意见 | 阅读、提问、提修改建议、指导简历方向 | 整理、追问、经确认后写入；把导师的意见整理清楚 |
| **档案内容** | 确认后才会更新 | 以意见形式参与，用户确认后更新 | 只在确认后代为写入 |
| **第一句话** | 直接讲 | **「我是导师 + 您的名字」** | — |

**协作方式：用户讲述并确认自己的经历，导师用经验帮他看得更清楚、写得更好，助手负责把双方的想法准确地记下来。**

---

## 一、仓库里有什么

```
README.md      首页：使用说明 + 你自己的内容
data/          整理好的档案：经历、项目、技能、时间线……（从 data/timeline.md 开始看）
inbox/         每次记录的整理稿
memory/        你的偏好（不是简历内容）
mentor/        导师的意见
CLAUDE.md      给 AI 助手的规则；AGENTS.md 给其他 AI 工具
.bragbook/     bragbook 的脚本、模板和个人配置，平时不用打开
```

文件头部的 `visibility` 表示能否对外公开：`private` 不公开（默认），`public-ok` 可公开，`ask` 待定。正文里用 `<!-- private: 说明 -->` … `<!-- /private -->` 包住的段落同样不公开。

## 二、开始使用

1. 打开 [bragbook](https://github.com/oluul/bragbook) 仓库，点击 **Use this template**，创建一个**私有**仓库。（不要直接 fork：公开仓库的 fork 也是公开的。）
2. 用 AI 助手打开新仓库，说「初始化」。助手会问你的称呼，建好目录，连接 bragbook。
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
- 「看看导师的意见」：逐条决定采纳、部分采纳、不采纳或回答

每次助手都会先把整理好的内容给你看，你说「确认」才保存，并告诉你哪些信息没有记录、为什么。

**命令**（可选，前缀 `bb` 是 bragbook 的缩写）：`/bb-record` 记录与访谈 · `/bb-gaps` 查缺 · `/bb-mentor-feedback` 处理导师意见。

**高级**：`/bb-workflow` 修改规则 · `/bb-sync` 获取新版本 · `/bb-contribute` 分享你的改进。这三个命令必须单独发一条以命令开头的消息，聊天时不会被误触发。

## 五、给导师

1. 会话的第一句话请说：**「我是导师 + 您的名字」**。名字用于给您的意见署名。
2. 可以说「先讲讲他的情况」看概览，或「我来看看某某经历」开始审阅（命令：`/bb-mentor`）。
3. 您随便说，助手会把每条意见复述给您确认，弄清楚“针对什么、希望他怎么做、为什么”后再写入。

意见会这样记录在原文旁边（整体性的意见写进 `mentor/`）：

```markdown
> [!mentor] M-20261201-01 · 建议改为 · 待处理 · Alex
> 建议改为：「主导性能监控模块的设计与落地，……」
> 理由：现在的写法看不出他本人的贡献。
```

类型有 提问 / 建议 / 建议改为 / 注意；状态有 待处理 / 已采纳 / 部分采纳 / 未采纳 / 已回复。用户处理后会在下面追加回复，意见本身不会被删除。您提到的事实性信息（如“他其实带过人”）会记成一条提问，由用户确认。

## 六、升级与分享改进

```mermaid
flowchart LR
    UP[("🌐 bragbook<br/><sub>只有工作流，没有个人数据</sub>")]
    A[("🔒 你的私有素材库")]
    B[("🔒 其他人的私有素材库")]
    UP -- "/bb-sync 获取新版本" --> A
    UP -- "/bb-sync" --> B
    A -. "/bb-contribute 分享改进（隐私扫描后提 PR）" .-> UP
    B -. "/bb-contribute" .-> UP
    classDef up fill:#059669,stroke:#064e3b,color:#fff
    classDef me fill:#4f46e5,stroke:#312e81,color:#fff
    class UP up
    class A,B me
```

- 只有 bragbook 自己的文件会被同步或分享（清单见 `.bragbook/workflow-paths`）；你的资料、偏好、导师意见永远留在你的私有仓库里。
- 同步会保留你对规则的本地修改，有冲突会逐个问你。
