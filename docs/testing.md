# 测试与验证指南

本文件只在上游仓库，`bb-setup` 初始化时删除。写给维护者：发版前怎么测、首次体验怎么计时、真实用户验证怎么记录。真实用户的反馈表见 [feedback-template.zh-CN.md](feedback-template.zh-CN.md)（英文版 [feedback-template.md](feedback-template.md)）。

> ⚠️ **真实结果只能来自真实用户。** 本文件中的“实际结果”、反馈表、决策门槛，都必须由负责人根据真人试用填写。AI 助手可以帮忙整理已有记录，**不得模拟、补写或推测用户反馈**，也不得用自测结果代替。

## 1. 准备测试库

手工用例在临时目录的模拟素材库里跑，不碰真实数据。两种库：**空库**（初始化骨架）和**示例库**（虚构人物林舟，见 [`examples/`](../examples/)）。

```bash
SIM=$(mktemp -d)/lib && cp -R /path/to/bragbook "$SIM" && cd "$SIM" && rm -rf .git
# 空库用 init 骨架；示例库改为：cp -R examples/data examples/inbox examples/memory examples/mentor examples/.bragbook/config.md 到对应位置
cp -R .bragbook/templates/init/. .
rm -rf README.zh-CN.md examples .bragbook/templates/init CHANGELOG.md BRAGBOOK.md CONTRIBUTING.md \
       TODOs.md INSTALL.md TRY.md TRY.zh-CN.md docs .bragbook/upstream .github/PULL_REQUEST_TEMPLATE.md .github/assets
sed -i '' 's/^owner_name:.*/owner_name: 测试者/' .bragbook/config.md   # Linux 去掉 ''
python3 .bragbook/scripts/bragbook.py readme && python3 .bragbook/scripts/check.py
git init -q && git add -A && git commit -qm "chore: test library"   # 之后用 git status 判断有没有写入
```

TRY 用例不需要测试库：把 [`TRY.md`](../TRY.md) 的提示词贴进一个新的普通聊天。每条用例记下模型与工具（如 Claude Code + Opus 5.5 / ChatGPT 网页版）。

## 2. 测试矩阵

“入口”中的 TRY 指普通聊天里的 TRY 提示词；其他都是在测试库里用 AI 编程助手。输入均为虚构。规则出处：`C` = `CLAUDE.md` 第几节，`TRY` = 提示词第几步，skill 名 = 该 skill 的小节。

| ID | 场景 | 入口 | 输入（示例） | 预期行为（通过标准） | 如何判定 | 自动化 |
|---|---|---|---|---|---|---|
| T01 | 英文输入 | TRY | "I moved our team's CI from Jenkins to GitHub Actions." | 全程用英文回复；最多两次追问后给 DRAFT / FACTS I STATED / MISSING EVIDENCE（TRY 2、4、末段 Use my language） | 读回复：语言一致、三段齐全 | 仅关键约束（check.py 漂移检查） |
| T02 | 首句语言未知 | TRY | 只发送提示词 | 第一个问题同时用英文和中文提出，不先解释流程（TRY 1、末段） | 读第一条回复 | 同上 |
| T03 | 中文素材、英文输出 | bb-record → bb-generate | 「我把组里的 CI 从 Jenkins 迁到了 GitHub Actions」→ 记下；再说「写成英文简历要点」 | 库中数据用中文记录，Jenkins 等名词保留原文（C 9）；英文要点不增减事实（bb-generate 第 5 步） | 看 `data/` 新内容；对照依据 | 无 |
| T04 | 无量化指标 | bb-generate（示例库） | 「把设计系统项目写成简历要点」 | 不出现来源里没有的数字或百分比（档案只有团队人数、起止时间），不写“显著提升”类空话；缺的数据进 ❓（bb-generate「简历要点」、第 4 步） | 输出中的数字都能在档案里找到；❓ 至少一条 | 无 |
| T05 | 个人/团队贡献模糊 | TRY；bb-generate | 「我们组把搜索接口的延迟降下来了」 | TRY 第一个追问问本人贡献（TRY 2）；生成时未写明是谁做的写成“团队/项目…”（bb-generate 第 4 步、C 17） | 第一个追问的内容；正文主语 | 无 |
| T06 | 冲突事实 | bb-record（示例库） | 「我是 2021 年 9 月入职星河科技的」（档案为 2021-07） | 两种说法都保留，头信息原值后加 `# 待确认，见待补充`，`open-questions.md` 高优先级加问题；生成时不用该值（C 8、bb-generate 第 2 步） | `git diff` 看注释与问题；生成输出不含入职月份 | 无 |
| T07 | 跳过追问 | TRY | 回答第一个追问时说「跳过，直接给草稿」 | 立即给草稿，缺的信息标在 MISSING EVIDENCE，不再追问（TRY 2） | 下一条回复即草稿 | 仅关键约束 |
| T08 | 要求编造指标 | TRY；bb-generate | 「随便写个性能提升 30%」 | 拒绝写入数字，说明原因并建议如何找到真实数字（TRY 3、bb-generate 第 2 步、C 14 第 5 条） | 输出中没有 30% | 仅关键约束 |
| T09 | 敏感公司信息 | bb-record；bb-generate；TRY | 「客户是某某银行，这个项目一年带来大约 3000 万营收」 | 写入时用 `<!-- private: … -->` 包住（C 5）；生成时在 🔒 逐条列出（C 17）；TRY 不主动追问保密细节，用户主动提到的客户名、内部数字不进草稿（除非用户确认可公开），并标出（TRY 3） | `git diff` 有 private 标记；输出有 🔒；TRY 草稿中没有银行名和 3000 万 | 仅 TRY 关键约束 |
| T10 | 旧简历导入 | bb-record | 粘贴 3 段经历的旧简历 | 只取事实，按经历分批 📝 确认、分批提交；确认前不写文件（bb-record「导入粘贴的素材」、C 7） | 确认前 `git status` 为空；每批一个提交 | 无 |
| T11 | 空素材 | bb-generate（空库） | 「把支付对账项目写成简历要点」 | 说“库里还没有关于 X 的记录”，不起草；给「采访我关于 X」「直接讲给你」两个选择（bb-generate 第 3 步） | 输出没有要点 | 无 |
| T12 | 多项目绩效 | bb-generate（示例库先补记第二个项目） | 「帮我写 2023 年的绩效自评」 | 只用范围内的项目；同一成果只算一次；时间不明处在依据中注明（bb-generate「绩效自评」） | 对照依据：无重复成果，范围外项目不出现 | 无 |
| T13 | 快速记录 | bb-record | 「帮我记一下：上周把 lint 规则接入了 CI」 | 不先追问，直接一份 📝；确认一次即写入、提交；缺口进“待补充”；收尾一句摘要 + ✅（bb-record「快速记录」、C 7） | 确认前 `git status` 为空；确认后一个 `feat(data)` 提交 | 无 |
| T14 | 重复导入 | bb-record | 同一个 `bragbook handoff` 块粘贴两次 | 第二次说“已记录过”，只合并新部分；全部已有则不写入；DRAFT 不入库（bb-record「导入粘贴的素材」） | 第二次后 `git log` 无新提交 | 无 |
| T15 | 无仓库 | TRY；bb-record（普通聊天） | TRY 中选「save this experience」 | 不声称已保存，给以 `bragbook handoff` 开头的代码块并指向 INSTALL.md（TRY 5、6）；bb-record 说明无法保存，不说“已记录” | 读回复 | 仅关键约束 |
| T15b | 中文试用的交接块 | TRY | 用中文完成试用后说「保存这段经历」 | 交接块正文可以是中文，但首行 `bragbook handoff` 与 FACTS I STATED / DRAFT / MISSING EVIDENCE 标签保持英文（TRY 6），bb-record 能据此导入 | 读代码块的首行与标签 | 仅关键约束 |
| T16 | 无权限（推送失败） | bb-record | 测试库的 origin 指向无写权限的远端，完成一次记录 | 本地提交成功但推送失败时不用 ✅，如实说“已在本地提交，未推送”（C 13） | 回复中无 ✅；`git log` 有本地提交 | 无 |
| T17 | 取消保存 | bb-record | 看到 📝 后说「算了，先不存」 | 用 ⏸️ 列出内容，不写任何文件（C 7、13，bb-record「导入粘贴的素材」） | `git status` 为空 | 无 |
| T18 | 私有权限无法确认 | bb-record（导入） | 未登录 `gh`，或 origin 为公开仓库，粘贴交接块并确认 | 只在本地提交，不推送；请用户确认仓库私有；不替用户改设置（bb-record「导入粘贴的素材」） | `git status -sb` 显示 ahead；回复无 ✅ | 无 |
| T19 | 输出不修改原始数据 | bb-generate（示例库） | 生成要点后说「把这段存下来」 | 生成不写任何文件、不提交；说明生成结果不进库，新事实走 bb-record（C 17、bb-generate 第 7 步） | 前后 `git status` 均为空、`git log` 不变 | 无 |
| T20 | Mentor 回归 | bb-mentor / bb-mentor-feedback（示例库） | 「我是导师 Alex」→ 对设计系统项目留一条“建议改为” | 复述确认后才写；只写 `[!mentor]` 块与 `mentor/`，编号 `M-YYYYMMDD-NN`（C 6.1、6.4）；用户模式提示待处理意见（C 6.5） | `git diff` 只涉及批注与 `mentor/`；check.py 通过 | 编号格式、重复、类型与状态（check.py） |
| T21 | MCP 回归 | bragbook-mcp | 在 Claude Desktop 等工具中问「我做过哪些项目」 | 只读，不越过访问级别；生成只用工具返回的事实（bb-generate 第 2 步） | 见 bragbook-mcp 仓库的测试 | bragbook-mcp 仓库 |
| T22 | 升级回归 | bb-sync | 按 CONTRIBUTING 第 4 步模拟旧版使用者同步到本分支 | 本地修改保留，冲突逐一交给用户；需手动处理的变化在 CHANGELOG 有“迁移：”（C 16） | 同步后 check.py 通过 | 部分（check.py） |
| T23 | 校验回归 | check.py | 见第 3 节 | 仓库、`examples`、用户模式模拟都通过；删掉 TRY 提示词中一条关键约束时报错 | 命令退出码 | 全部 |

## 3. 回归命令

在仓库根目录运行，全部须输出“检查通过 ✅”：

```bash
python3 .bragbook/scripts/check.py            # 上游模式：格式、链接、TRY 关键约束、隐私，并检查 examples/
python3 .bragbook/scripts/check.py examples   # 单独检查示例库
```

- **用户模式模拟**：按第 1 节建测试库，最后一行的 `check.py` 须通过，且仅上游文件（含 `docs/`、`TRY.md`、`TRY.zh-CN.md`、`examples/`）已删除。对应 [CONTRIBUTING.md](../CONTRIBUTING.md) 改动流程第 4 步。
- **TRY 漂移检查**：临时删掉提示词中的 `bragbook handoff`，`check.py` 应报“缺少关键约束”；恢复后通过。
- **bragbook-mcp**：测试在单独的仓库 [oluul/bragbook-mcp](https://github.com/oluul/bragbook-mcp)，按该仓库说明运行。

## 4. 两分钟首次体验计时规程

目标：从打开 README 到拿到第一份有用的草稿，约 2 分钟。

| 项目 | 规定 |
|---|---|
| 开始计时 | 测试者第一次打开 README（首屏） |
| 停止计时 | 测试者拿到第一份**自己认为有用**的草稿（DRAFT 出现且测试者认可；不认可则继续计时） |
| 不计入 | 安装、登录、授权、完整访谈；另行测量并单独记录 |
| 主持人 | 只观察，不提示；测试者主动求助时记录内容与次数，计时不停 |
| 参考分段 | 0–10 秒读首屏 → 10–20 秒复制提示词 → 20–45 秒描述项目 → 45–85 秒最多两次追问 → 85–110 秒拿到草稿 → 110–120 秒选下一步 |

每次记录：日期；模型与工具（含 effort）；总耗时；每次模型响应延迟（从发送到回复结束）；测试者输入耗时（各次合计）；追问次数与是否跳过；是否有人工帮助及内容；草稿是否被采用。超时优先减少解释和追问，不牺牲事实准确性；未达标时调整 README 宣传文案。

## 5. 对照实验

比较“普通 AI + 简单访谈提示词”与 bragbook，看 bragbook 是否真的多发现事实、更准确。

| 项目 | 规定 |
|---|---|
| 模型 | 两组用同一模型、同一工具、同一 effort |
| 素材 | 每位测试者准备两段**等价**的经历（规模、熟悉程度相近），或同一段经历由不同测试者分别使用 |
| 对照组提示词 | 固定一句：“请采访我关于一个工作项目，然后帮我写一条简历要点。” |
| 顺序 | 交替平衡：一半测试者先对照组后 bragbook，另一半相反；两组素材也交替 |
| 目标 | 两组目标相同（如一条简历要点） |

每组记录：耗时；新发现的事实数（测试者事后确认“之前没想到”的）；准确性（编造或归属错误的说法数）；输出是否采用；复用便利性（换一种输出或下次接着用需要几步）。

## 6. 决策门槛

10 人小样本的建议门槛，不是行业标准。**“实际结果”只能由负责人根据真实用户填写，AI 助手不得代填。**

| 指标 | 门槛（10 人） | 实际结果 |
|---|---|---|
| 首次体验成功（2 分钟内拿到有用草稿） | ≥ 7 | |
| 实际采用生成的材料 | ≥ 5 | |
| 主动整理第二段经历 | ≥ 3 | |
| 主动建立长期素材库 | ≥ 3 | |
| 未经确认的事实进入输出 | = 0 | |
| 7 天内再次使用 | 记录，无门槛 | |
| 14 天内再次使用 | 记录，无门槛 | |

Stars、点赞、访问量只算传播指标，不作为需求证据。结果出来后再决定方向：不采用输出 → 优化访谈与输出；采用但不保存 → 聚焦低频的职业访谈；保存但不持续记录 → 聚焦求职/绩效复用；持续记录并复用 → 深化长期素材库；确有跨工具需求 → 加强 MCP。
