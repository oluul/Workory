# bragbook 使用说明

bragbook 是一套用 AI 助手维护**私有职业素材库**的工作流：用户口述经历，助手整理成结构化 Markdown；职业导师阅读、提问、留意见；将来据此生成简历和个人网站。

每个素材库的 `README.md` 是一页上手手册（快速上手、命令、规则速览、给导师、FAQ），由 bragbook 自动维护；本文件是更完整的参考。

本文件只在 bragbook 上游维护，不会复制到各素材库；各素材库的 README 以 ↗ 链接指向与其版本一致的这份说明。规则全文见 [`CLAUDE.md`](CLAUDE.md)，个人设置见各素材库的 `bragbook.config.md`。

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

    subgraph REPO["📦 <你的仓库> 仓库"]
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

> 命令前缀 **`bb`** 是 **bragbook** 的缩写。

| | 🧑‍💻 用户（用户） | 🎓 导师 | 🤖 AI 助手 |
|---|---|---|---|
| **定位** | 素材的主人 | 经验丰富的顾问 | 整理与记录的帮手 |
| **主要职责** | 讲经历、回答追问、确认内容、决定是否采纳导师意见 | 梳理经历、提问反问、提修改建议、指导简历方向、提醒注意事项 | 先认身份；过滤、复述、追问、确认后写入；整理导师意见；提醒待处理事项；提交到 `main` |
| **档案内容** | ✍️ 确认并更新自己的经历 | 💬 以意见形式参与，用户确认后更新进档案 | 📝 经用户确认后代为写入 |
| **意见** | 回应导师的每条意见 | 💡 写在原文旁或 `mentor/` | 📝 与导师确认意图后代为写入 |
| **第一句话** | 直接讲 | **“我是导师 + 您的名字”** | — |
| **常用命令** | `/bb-record` 记录<br/>`/bb-gaps` 查缺<br/>`/bb-interview` 访谈<br/>`/bb-mentor-feedback` 处理导师意见<br/>`/bb-workflow` 维护工作流<br/>`/bb-sync` 同步上游 · `/bb-contribute` 贡献改进 | `/bb-mentor-brief` 概览<br/>`/bb-mentor-review` 审阅留意见 | — |

**协作方式：用户讲述并确认自己的经历，导师用经验帮他看得更清楚、写得更好，助手负责把双方的想法准确地记下来。**

---

## 一、怎么读

- **从 `data/timeline.md` 开始**：全部经历和项目的时间线，点进去看详情。
- `data/profile.md`：个人概况与职业方向。
- `data/experiences/`：每段工作经历。
- `data/projects/`：每个项目的背景、方案、关键决策、成果与反思。
- `data/skills.md`、`data/education.md`、`data/achievements.md`。
- `data/open-questions.md`：还没补全的信息。
- `mentor/`：导师每次审阅的记录与整体意见。
- `inbox/`：每次记录的整理稿，按日期排列。
- `memory/`：用户的偏好和习惯（不是简历内容）。

文件头部的 `visibility` 表示能否对外公开：`private` 不公开（默认），`public-ok` 可公开，`ask` 待定。正文里被以下标记包住的段落同样不公开：

```markdown
<!-- private: 说明 -->
……敏感内容……
<!-- /private -->
```

---

## 二、怎么接入（用户和导师都适用）

### 准备（只需一次）

1. **仓库访问权**：仓库所有者（用户）在 GitHub 仓库的 **Settings → Collaborators** 里邀请导师的 GitHub 账号，导师接受邀请。
2. **Claude GitHub App**：仓库所有者在 <https://github.com/apps/claude> 把 App 安装到本仓库（装过一次即可）。

### 方式 A：网页版 Claude Code（推荐，不需要 clone）

1. 登录 <https://claude.ai>（需要可使用 Claude Code 的账号）。
2. 打开 <https://claude.ai/connect-github> 连接自己的 GitHub 账号。
3. 打开 <https://claude.ai/code>，新建会话时选择仓库 `<你的仓库>`。
4. 第一句话说明身份（导师必须说，见下文），然后正常对话。
5. 网页版默认把改动推到一个临时分支。本库约定**直接推送到 `main`**，`CLAUDE.md` 已写明，助手会照做；如果它没推到 `main`，提醒它一句即可。

手机或桌面 Claude App 中的 Claude Code 同理。

### 方式 B：本地 Claude Code

```bash
git clone https://github.com/<你>/<你的仓库>.git
```

```bash
cd <你的仓库> && claude
```

### 方式 C：其他 AI 工具（Codex、Cursor 等）

clone 仓库后打开，工具会读取 [`AGENTS.md`](AGENTS.md)，它会把助手指向 `CLAUDE.md` 的全部规则。

### 方式 D：只用 GitHub 网页（不建议用来修改）

直接在 GitHub 上浏览、阅读全部内容是没问题的。**但不建议在网页上手动编辑文件**，修改请尽量通过 AI 助手完成，原因：

- 手动编辑容易漏掉格式约定（头信息、编号、状态、私密标记等），之后助手读取和统计时会出错；
- 助手会自动完成复述确认、编号查重、同步更新时间线与待补充问题等配套工作，手动改不会；
- 手动改动没有经过确认环节，事实和意见容易混在一起。

### 不同工具怎么唤起命令

| 工具 | 写法 | 说明 |
|---|---|---|
| Claude Code（网页 / 桌面 / 命令行） | `/bb-record` | 读取 `.claude/skills/` |
| Codex（命令行 / IDE） | `$bb-record` | 读取 `.agents/skills/`（已链接到同一批 skill） |
| ChatGPT | `@` 选择 skill | 不会读取仓库里的 skill，需要另行安装，且仅部分账号类型可用 |
| 任何工具 | **直接用中文说需求** | 如“还差哪些？”“采访我关于支付对账项目”，助手会按规则执行，最通用 |

---

## 三、给用户：怎么用

> 命令前缀 **`bb`** 是 **bragbook** 的缩写。

直接说就行，也可以用这些命令：

| 命令 | 用途 |
|---|---|
| `/bb-record` | 记录一段新内容。助手会过滤无关信息、复述、追问，等你确认后再写入，并告诉你丢弃了什么。 |
| `/bb-gaps` | 问“XX 还差哪些？”，列出缺失信息。 |
| `/bb-interview` | 让助手采访你，一次问一个问题，把某个项目挖完整。 |
| `/bb-mentor-feedback` | 逐条处理导师意见：采纳、部分采纳、不采纳或回答提问。 |
| `/bb-workflow` | **需手动输入。** 修改规则、skill、模板等工作流本身。会先做影响检查和核心原则检查，确认后一次改齐并自动校验。 |
| `/bb-contribute` | **需手动输入。** 把通用的工作流改进以 PR 贡献给上游 bragbook：自动判断是否通用、隐私扫描、生成 PR 文案，你确认后提交。 |
| `/bb-sync` | **需手动输入。** 把上游 bragbook 的新版本同步进来：先用大白话讲清楚变化，你确认后只更新工作流文件，保留你的本地修改。 |
| `/bb-setup` | 第一次使用时初始化：填写称呼与导师、建立目录骨架、连接上游。 |

开新会话时，如果导师留了待处理的意见，助手会主动提醒你。

问和工作无关的问题也可以：助手会简短回答，说明不会记进库里，再引导你回到正题。

---

## 四、给导师：怎么用

### 1. 先声明身份

**会话的第一句话请说：“我是导师 + 您的名字”**，例如“我是导师 Alex”。

名字用于给您的意见署名；以后如果有多位导师，也能分清每条意见出自哪位。

助手默认对面是用户本人，会把听到的内容当作他的经历记下来。您声明身份后，助手会进入**导师模式**：您可以阅读全部内容（包括私密内容）；您的修改建议和提问会以意见的形式保留在相应位置，用户确认后再更新进档案。这样每一处修改都同时保留了您的建议和他的确认。

### 2. 常用命令

> 命令前缀 **`bb`** 是 **bragbook** 的缩写。

| 命令 | 用途 |
|---|---|
| `/bb-mentor-brief` | 快速了解用户：经历主线、亮点、明显缺口，以及你上次的意见处理得怎样。建议每次先用它。 |
| `/bb-mentor-review` | 审阅某部分并留意见。你随便说，助手会整理成规范的意见，确认后写入。 |

也可以直接说，例如：“我看看最近那段经历”、“性能优化那条成果建议改成……”、“他的空档期打算怎么解释？”。

### 3. 意见会怎样被记录

- **针对某一段的意见**，写在那段旁边：

  ```markdown
  > [!mentor] M-20261201-01 · 建议改为 · 待处理 · Alex
  > 建议改为：「主导性能监控模块的设计与落地，……」
  > 理由：现在的写法看不出他本人的贡献。
  ```

- **整体性意见**（定位、简历策略等）和每次审阅的总结，写进 `mentor/` 下的一份记录。
- 每条意见有编号（`M-日期-序号`）、类型（提问 / 建议 / 建议改为 / 注意）、状态和导师署名。状态含义：

  | 状态 | 含义 |
  |---|---|
  | 待处理 | 用户还没看 |
  | 已采纳 / 部分采纳 / 未采纳 | 用户对建议的决定 |
  | 已回复 | 用户已回答提问或知悉注意事项 |

- 用户处理后会在意见末尾追加 `**用户回复（日期）**：……`。意见本身不会被删除。
- 你提到的事实性信息（如“他其实带过人”）会记成一条提问，由用户确认。

### 4. 手工留意见（不建议，仅备用）

建议尽量通过 AI 助手留意见（原因见“方式 D”）。确实需要手工添加时：在要评论的段落下方加一个上面格式的批注块，编号用当天日期加序号（先在 `data/` 和 `mentor/` 里搜一下当天已用到几号），状态写“待处理”。

---

## 五、工作流的升级与贡献

```mermaid
flowchart LR
    UP[("🌐 bragbook 上游<br/><sub>只有工作流，没有个人数据</sub>")]
    A[("🔒 你的私有素材库")]
    B[("🔒 其他人的私有素材库")]
    UP -- "/bb-sync 同步新版本" --> A
    UP -- "/bb-sync" --> B
    A -. "/bb-contribute 贡献通用改进（隐私扫描后提 PR）" .-> UP
    B -. "/bb-contribute" .-> UP
    classDef up fill:#059669,stroke:#064e3b,color:#fff
    classDef me fill:#4f46e5,stroke:#312e81,color:#fff
    class UP up
    class A,B me
```

- **只有工作流文件会被同步或贡献**（清单见 `.bragbook/workflow-paths`），你的资料、记忆、导师意见永远留在你的私有仓库里。
- 不要直接 fork 公开的 bragbook 来存放个人资料：公开仓库的 fork 也是公开的。请用 “Use this template” 创建**私有**仓库，再运行 `/bb-setup`。
