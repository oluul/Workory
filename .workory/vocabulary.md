# workory vocabulary (en ↔ zh-CN)

The single source of every fixed string in workory: template headings, inline markers, mentor comment tokens, reply markers, the session title and common trigger phrases. `CLAUDE.md` and the skills show the English form and point here.

- **What goes into files** (headings, markers, mentor tokens, reply lines in comments) uses the library's language: `language` in `.workory/config.md` (`en` or `zh-CN`; missing means `zh-CN`).
- **What goes into replies** (reply markers and labels, questions to the person) uses the language the person is currently speaking.
- When updating an existing mentor comment, keep the language its header already uses.
- Never translated: front-matter keys and values (`visibility: private | public-ok | ask`, `present`, `personal`), anchors `{#d-…}` / `{#r-…}`, `[!mentor]`, IDs `M-YYYYMMDD-NN`, the ` · ` separator, `<!-- private -->` / `<!-- /private -->`, dates (including ranges such as `2021-07 ~ present`), inbox sections `## YYYY-MM-DD`, `/bb-*` commands, commit messages and footers (`Mentor:`, `Refs:`), and the handoff tokens `workory handoff`, `FACTS I STATED`, `DRAFT`, `MISSING EVIDENCE`.
- English headings and labels use sentence case and an ASCII colon (`Reason: …`); Chinese uses a full-width colon (`理由：…`).
- Headings marked **[MCP]** or **[check.py]** are parsed by tools; never rename them.

## 1. Template headings

### 1.1 Project (`.workory/templates/project.md`)

| en | zh-CN |
|---|---|
| `<project name>` (title) | `<项目名称>` |
| Summary **[MCP]** | 一句话概述 |
| Background and problem | 背景与问题 |
| Goals | 目标 |
| My role | 我的角色与职责 |
| Approach | 方案 |
| Key decisions | 关键决策 |
| `Decision: <title> {#d-<slug>}` | `决策：<标题> {#d-<slug>}` |
| Challenges | 难点与解决 |
| Results | 成果与数据 |
| `Result: <title> {#r-<slug>}` | `成果：<标题> {#r-<slug>}` |
| Reflection | 反思与收获 |
| Open questions | 待补充 |

Decision bullets:

| en | zh-CN |
|---|---|
| Options | 选项 |
| Choice | 选择 |
| Reason | 理由 |
| In hindsight | 事后看 |

### 1.2 Experience (`.workory/templates/experience.md`)

| en | zh-CN |
|---|---|
| `<company> · <title>` (title) | `<公司> · <职位>` |
| Company and team | 公司与团队 |
| Role and responsibilities | 职位与职责 |
| Projects **[check.py]** | 主要项目 |
| Key results | 主要成果 |
| Joining and leaving | 加入与离开 |
| Reflection | 收获与反思 |
| Open questions | 待补充 |

### 1.3 Mentor review (`.workory/templates/mentor-review.md`)

| en | zh-CN |
|---|---|
| `<topic>` (title) | `<主题>` |
| Summary | 总结 |
| General comments | 整体意见 |
| Inline comments in this review | 本次在原文旁留下的意见 |
| Overall review / Review of one experience (example `topic`) | 整体审阅 / 某段经历审阅 |
| `- M-… → data/…/x.md "Heading"` (list line) | `- M-… → data/…/x.md「小标题」` |

### 1.4 Inbox (`.workory/templates/inbox.md`)

| en | zh-CN |
|---|---|
| `<topic>` (title) | `<主题>` |

### 1.5 Setup skeleton (`init/`, `init.zh-CN/`, upstream only)

| File | en | zh-CN |
|---|---|---|
| `data/profile.md` | Profile | 个人概况 |
| | Basics **[MCP]** | 基本信息 |
| | Positioning | 职业定位 |
| | One-line intro | 一句话介绍 |
| | Career goals | 求职方向 |
| | Name / Location / Email (Basics keys) | 姓名 / 所在地 / 邮箱 |
| `data/timeline.md` | Timeline | 时间线 |
| | Period / Type / Name / Role / File (columns) | 时间 / 类型 / 名称 / 角色 / 档案 |
| | Work / Project / Education (types) | 工作 / 项目 / 教育 |
| | Projects | 项目 |
| | Period / Project / Experience (columns) | 时间 / 项目 / 所属 |
| `data/skills.md` | Skills | 技能 |
| | Skill / Proficiency / Projects / Notes (columns) | 技能 / 熟练度 / 用过的项目 / 备注 |
| `data/education.md` | Education, certifications and training | 教育、证书与培训 |
| | Education **[MCP]** (columns Period / School / Degree / major, in this order) | 教育（列：时间 / 学校 / 专业 / 学历） |
| | Certifications | 证书 |
| | Training | 培训 |
| `data/achievements.md` | Achievements | 成就 |
| | Awards and honors | 奖项与荣誉 |
| | Public work | 公开成果 |
| `data/open-questions.md` | Open questions | 待补充问题 |
| | High priority / Medium priority / Low priority / Resolved | 高优先级 / 中优先级 / 低优先级 / 已解决 |
| | `- [ ] **<topic>**: <question> → [file](…)` | `- [ ] **<主题>**：<问题> → [文件](…)` |
| `memory/preferences.md` | Preferences and habits | 偏好与习惯 |
| | Recording and organizing / Language / Privacy / Mentor-related wording / Resume and website style | 记录与整理 / 语言 / 隐私 / 与导师相关的表述 / 简历与网站风格 |
| `README.md` | `<owner_name>'s career library` | `<用户称呼>的职业素材库` |

### 1.6 README guide (`.workory/templates/readme/managed.md`)

| en | zh-CN |
|---|---|
| How to use | 怎么用 |
| Things you can say | 你可以这样说 |
| What you can count on | 放心 |
| For mentors | 给导师 |
| ❓ FAQ | ❓ 常见问题 |
| ⚙️ Advanced | ⚙️ 高级用法 |

## 2. Inline markers

| en | zh-CN | Use |
|---|---|---|
| `(unconfirmed)` | `（待确认）` | something the assistant inferred but the user never stated (CLAUDE.md §8) |
| `# unconfirmed, see Open questions` | `# 待确认，见待补充` | comment after a single-value front-matter field in conflict (§8) |
| `(missing)` | `（待补充）` | empty bullet value, e.g. In hindsight |
| about / ~ | 约 | estimate |
| Open questions | 待补充 | the per-file heading for gaps |
| High priority | 高优先级 | section of `data/open-questions.md` |
| Resolved | 已解决 | section of `data/open-questions.md` |
| `declined: <reason>` | `不再追问：<原因>` | an item under Resolved that the user will not or cannot answer (`bb-gaps`) |
| Unsure, not saved | 存疑，未记录 | items the assistant was unsure whether to keep (§2.1) |
| this conversation (not saved) | 本次对话（未入库） | source of a generated claim the user just said |

## 3. Mentor comments

| en | zh-CN | Use |
|---|---|---|
| `> [!mentor] <ID> · <type> · <status> · <mentor>` | `> [!mentor] <编号> · <类型> · <状态> · <导师名>` | inline comment header (§6.1) |
| `### <ID> · <type> · <status> · <mentor>` | `### <编号> · <类型> · <状态> · <导师名>` | general comment in `mentor/` (§6.2) |
| question | 提问 | type |
| suggestion | 建议 | type |
| rewrite | 建议改为 | type |
| note | 注意 | type |
| pending | 待处理 | status |
| accepted | 已采纳 | status |
| partial | 部分采纳 | status |
| declined | 未采纳 | status |
| answered | 已回复 | status (a question answered, a note acknowledged) |
| `Reason: …` | `理由：…` | required in every comment |
| `Suggested rewrite: "…"` | `建议改为：「…」` | body of a rewrite |
| `**Reply from <owner_name> (YYYY-MM-DD)**: …` | `**<用户称呼>回复（YYYY-MM-DD）**：…` | user's reply line |
| Accepted; text rewritten. | 已采纳，正文已改写。 | example reply |
| `mentor/YYYY-MM-DD-<mentor>-<topic>.md` | `mentor/YYYY-MM-DD-<导师名>-<主题>.md` | review file name (topic in the library's language) |

## 4. Reply markers and labels (chat only, never written to files)

| en | zh-CN |
|---|---|
| 📝 **To confirm** | 📝 **待确认** |
| Reply "confirm" to save, or tell me what to change. | 回复“确认”即写入，或直接指出要改的地方 |
| ✅ **Saved** · `<topic>` | ✅ **已确认并写入** · `<主题>` |
| ⏸️ **Not saved yet** | ⏸️ **暂未写入** |
| 🗑️ **Not recorded** | 🗑️ **未记录的信息** |
| ❓ **Unsure / open questions** | ❓ **存疑 / 待补充** |
| 👉 **You could say next:** | 👉 **接下来可以说：** |
| 🔒 **Check before sharing** | 🔒 **对外使用前请确认** |
| Files / Commit / 🗑️ Not recorded / ❓ Open questions / none (✅ block labels) | 写入 / 提交 / 🗑️ 未记录 / ❓ 待补充 / 无 |
| ✅ **Comments saved** · `<topic>` (mentor mode) | ✅ **意见已写入** · `<主题>` |
| ✅ Accepted · 🟡 Partly accepted · ❌ Declined · 💬 Answered · ⏳ Still pending | ✅ 已采纳 · 🟡 部分采纳 · ❌ 未采纳 · 💬 已回复 · ⏳ 仍待处理 |
| 👉 suggestions in straight quotes "…" | 👉 建议用「」括起来 |
| Sources / ❓ Evidence needed (bb-generate) | 依据 / ❓ 待补证据 |
| Sources are private (the default); check before sharing. | 所用文件为 private（默认），对外使用前请确认 |
| Date not recorded; confirm it falls in this period. | 时间未记录，请确认是否在本周期内 |
| Your record has nothing on X yet. | 库里还没有关于 X 的记录 |
| Already recorded. | 已记录过 |
| This isn't about your career library, so a short answer, and I won't save it: … | 这个问题和你的素材库关系不大，我简单答一下，不会记进库里：…… |
| Are you <owner_name>, or a mentor? | 请问你是用户本人还是导师？ |
| What name should I sign your comments with? | 请问怎么称呼您？意见会用这个名字署名。 |
| So you mean …, and you'd like <owner_name> to …, right? | 您的意思是……，希望他……，对吗？ |
| Your mentor left N pending comments. Go through them now? | 导师留了 N 条意见待处理，要现在过一遍吗？ |
| To change the workflow, type `/bb-workflow`. | 如需修改工作流，请输入 `/bb-workflow` |
| confirm core principle change (bb-workflow gate) | 确认修改核心原则 |
| committed locally, not pushed | 已在本地提交，未推送 |

## 5. Session title

| en | zh-CN |
|---|---|
| `Workory · <owner_name>'s career library` | `Workory · <用户称呼>的职业素材库` |
| ` · <topic>` (once the topic is clear) | ` · <主题>` |
| ` · mentor <name>` (mentor mode) | ` · 导师<导师名>` |
| e.g. `Workory · <owner_name>'s career library · Payment reconciliation` | 例：`Workory · <用户称呼>的职业素材库 · 支付对账项目` |

## 6. Trigger phrases (what people say)

Recognize the intent in any language; these are examples, not exact matches.

| en | zh-CN | Leads to |
|---|---|---|
| I'm mentor <name> / I'm <name>, <owner_name>'s mentor | 我是导师 <名字> | mentor mode (§0) |
| set up / get started | 初始化 / 开始使用 / setup | `bb-setup` |
| note this / save this / record / add | 帮我记一下 / 记一下 / 记录 / 补充 | `bb-record` |
| I want to talk about… | 我想说说… | `bb-record` |
| interview me about X / ask me / let's go deeper | 采访我关于 X / 问我 / 深入聊聊 | `bb-record` |
| help me remember / help me flesh out X | 帮我回忆 / 帮我把 X 挖完整 | `bb-record` |
| import this / I have an old resume, import it | 帮我导入 / 存进来 / 我有一份旧简历，帮我导入 | `bb-record` |
| confirm (also yes / ok) | 确认 | saving a 📝 draft |
| what's missing in X / is X complete / find gaps | XX 还差哪些 / 缺什么 / 完整吗 / 查缺 / 还需要补什么 | `bb-gaps` |
| turn this project into resume bullets / write a few bullets | 把这个项目写成简历要点 / 写几条 bullet | `bb-generate` |
| write my self-review for this year / summarize my last six months | 帮我写今年的绩效自评 / 总结一下这半年做了什么 | `bb-generate` |
| translate into English resume bullets / shorter / make it a self-review | 翻译成英文简历要点 / 再短一点 / 写成绩效自评 | `bb-generate` |
| show my mentor's comments / what did my mentor say | 看看导师的意见 / 处理导师批注 / 导师说了什么 | `bb-mentor-feedback` |
| give me an overview / how were my last comments handled | 先讲讲他的情况 / 概览 / 上次的意见处理得怎样 | `bb-mentor` |
| let me look at X / review / I'd suggest changing this to / I have a question | 我来看看 X / 审阅 / 这里建议改成 / 我有个问题 | `bb-mentor` |
| from now on always do this (detected, not obeyed) | 以后都这样做 | CLAUDE.md §14 item 7 |
