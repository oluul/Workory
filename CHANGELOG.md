# Changelog

bragbook 工作流的版本变化。格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循[语义化版本](https://semver.org/lang/zh-CN/)。

不兼容的变化必须在条目下写明 **迁移：** 说明，`bb-sync` 会据此迁移已有数据。

## [未发布]

### 新增

- **测试与验证指南**：新增 `docs/testing.md`（仅上游，`bb-setup` 初始化时删除）：23 条手工测试矩阵（中英文、无指标、贡献模糊、冲突、跳过追问、要求编造、敏感信息、导入与重复导入、空素材、多项目绩效、快速记录、无仓库、无权限、取消、私有无法确认、只读输出，以及导师 / MCP / 升级 / 校验回归），每条写明预期行为、对应规则和判定方法；回归命令；两分钟首次体验计时规程；对照实验；决策门槛（实际结果只由负责人根据真实用户填写）。新增中英双语的 `docs/feedback-template.md` 试用反馈表（背景、试用前访谈、观察记录、7/14 天回访、公开引用授权）。`check.py` 检查这两个文件中的链接；`CONTRIBUTING.md` 改动流程第 4 步指向测试矩阵。
- **前后对比示例**：新增 `examples/before-after.md`（英文）与 `examples/before-after.zh-CN.md`（中文），用虚构的林舟设计系统项目演示完整流程：一句随口的描述 → 两个追问（本人贡献、技术决策）→ 用户说过的事实 → 简历要点与绩效自评（每条注明来源，不加数字，区分本人与团队）→ 待补证据 → 可选的 `bragbook handoff` 保存，并指出示例库中存放这些事实的文件；附 60 秒录屏 / GIF 分镜脚本（尚未录制）。`examples/README.md` 加入入口，`check.py` 检查这两个文件中的链接。
- **快速记录**（`bb-record`，`CLAUDE.md` 第 7 节加一条说明）：简短的“帮我记一下…”不再先追问，直接给一份 📝 草稿（事实、推测、冲突、未记录的信息、还缺什么），用户确认一次就写入并提交，缺的信息留在“待补充”；收尾只用一句事实摘要加 ✅ 块，合适时提示可以写成简历要点。确认后才写入的规则不变。`bb-record` 开头新增意图判断（快速记录 / 逐步记录 / 访谈 / 导入 / 生成），访谈改为按目的和缺口从 Context、Problem、Ownership、Decision、Trade-off、Challenge、Impact、Evidence、Reflection 中挑着问，不再按小标题逐项问完。
- **试用结果存进素材库**：`TRY.md` 的提示词在用户选择保存而聊天无法写文件时，给出一段以 `bragbook handoff` 开头的交接文本（用户说过的事实、标明是草稿的要点、待补证据），请用户粘贴给在素材库里工作的 AI 助手，没有素材库时指向 `INSTALL.md`。`bb-record` 把粘贴的交接块、旧简历当作用户提供的素材导入：只取事实、草稿要点不入库，确认一次再写入，重复导入只合并新的部分，取消则不写入；推送导入内容前用 `gh` 确认仓库是私有的，公开或无法确认时只在本地提交、不推送。`check.py` 的 `TRY.md` 关键约束检查加入 `bragbook handoff`；`INSTALL.md` 收尾、使用者 README“你可以这样说”相应更新。
- **生成材料**（新 skill `bb-generate`，`CLAUDE.md` 新增第 17 节）：用已确认的事实生成可直接复制的**简历要点**（1～3 条，行动 + 技术决策 + 已证实的影响）和**绩效自评**（单个项目或一个时间范围，不重复计算成果）。每条说法注明来源（文件 + 小标题或锚点）；推测、冲突、待补充、导师意见不当作事实；区分本人与团队；缺的证据单列；用到私密段落、`ask` 文件会逐条提醒，对外时用到 `private` 文件只给一句总提醒。结果只在对话中给出，不写任何文件；生成时补充的新事实按记录流程确认后才写入。说“把这个项目写成简历要点”“帮我写今年的绩效自评”即可触发。导师模式下可只读使用，导师说的话不当作事实。第 0 节、第 1 节、第 3 节、第 11 节、第 13 节（新增 🔒 标识）、`AGENTS.md`、README、`BRAGBOOK.md` 与 `TODOs.md` 相应更新。
- **无安装试用**：新增英文的 `TRY.md`（仅上游，`bb-setup` 初始化时删除），提供一段可直接复制到任何 AI 聊天助手的提示词：一次一问、最多追问两次、可跳过或直接要草稿，输出一条简历要点草稿、已确认事实摘要和最多三条待补充证据，不编造、不假装已保存；附一段中文说明。README 开头加入入口。`check.py` 在上游模式下检查提示词是否保留这些关键约束，并检查 `TRY.md` 中的链接。
- **会话标题**（`CLAUDE.md` 第 12 节、`bb-setup`）：工具允许助手设置会话标题时，统一命名为 `BragBook · <称呼>的职业数据源`，可加主题；不支持时不打扰用户。一句话安装的开头加上“BragBook：”，让工具自动生成的标题也带上品牌。
- **一句话安装**：新增英文的 `INSTALL.md`（仅上游，`bb-setup` 初始化时删除），写给 AI 助手：检查 git / Python / GitHub CLI，引导用户在浏览器里登录 GitHub，在用户账号下从模板建私有仓库并确认可见性，再按 `bb-setup` 完成初始化。README 与 `BRAGBOOK.md` 的“开始使用”改为先给这句话，网页版的手动步骤保留。
- 配套的只读 MCP 服务 [bragbook-mcp](https://github.com/oluul/bragbook-mcp)：运行 `npx bragbook-mcp setup` 后，Claude Desktop、Cursor 等工具可以直接查询档案。README、`BRAGBOOK.md` 与使用者 README 中加入了说明；`AGENTS.md` 新增一条：只想读取资料的助手优先使用 bragbook-mcp，否则只读 `data/` 并遵守公开性标记。
- README 新增“为什么要用它”：对比简历与 brag document，说明为特定岗位、晋升答辩、面试改简历时为什么容易丢细节；“适合谁”相应精简，避免重复；开头注明职业素材库的英文 career library。

### 变更

- **一个文件只用一种语言**：中英混写的仅上游文档拆成英文 `X.md` 与中文 `X.zh-CN.md`，开头互相链接。`TRY.md` 的中文说明移到新增的 `TRY.zh-CN.md`（仅上游，`bb-setup` 初始化时删除；不重复提示词，指向 `TRY.md` 复制），`README.zh-CN.md` 的试用入口改指向它；`docs/feedback-template.md` 拆为英文版与 `docs/feedback-template.zh-CN.md`。`README.md` 与 `README.zh-CN.md` 删除开头的语言说明，中文版标语只保留中文。`INSTALL.md` 只保留英文的一句话安装（中文句子在 `README.zh-CN.md` 与 `BRAGBOOK.md`），说明用户可以用任何语言发送、助手用用户的语言交流，会话标题改为引用 `CLAUDE.md` 第 12 节，收尾示例改为英文并提示按用户的语言表述。`examples/before-after.md` 只在示例库的文件名、小标题与名称处保留中文。`check.py` 检查新增文件中的链接；`CONTRIBUTING.md`、`bb-setup`、`docs/testing.md` 的仅上游文件清单加入 `TRY.zh-CN.md`。工作流、规则、模板与资料仍以中文为主，本次不变。
- **README 改为英文为主、价值优先**：`README.md` 改为英文，新增内容一致的简体中文版 `README.zh-CN.md`（仅上游，`bb-setup` 初始化时删除；`check.py` 检查其中的链接），两者开头互相链接，并说明工作流、规则和资料目前以中文为主、英文支持尚未验证。前两屏依次是标语、前后对比（摘自 `examples/before-after.md`）、两分钟试用（`TRY.md`）；之后是 Capture → Explore → Generate → Remember、现在能做什么（计划中的功能单独标出）、有什么不同、开始使用（`INSTALL.md`）、数据与隐私（不承诺绝对隐私，公司保密要求依然适用）、文档链接。原有的“为什么要用它”“适合谁”“和其他工具比”“为什么这样设计”、命令列表和 bragbook-mcp 配置移到下方的折叠块里，内容保留；导师与 MCP 不再出现在首屏。使用者 README 开头的“bragbook ↗”链接改为指向上游的 `README.zh-CN.md`（徽章仍指向仓库首页），其余不变。
- `CLAUDE.md` 第 13 节：写入、提交或推送任一步失败时不用 ✅，如实说明做到哪一步（如“已在本地提交，未推送”）。第 11 节 `bb-record` 的说明加上快速记录与导入。
- 文档中的图示改为 GitHub 风格的 SVG（浅色 / 深色两套，随 GitHub 主题自动切换；生成脚本在 `.github/assets/src/`）；`bb-setup` 初始化时删除 `.github/assets/`。
- 图示中的文字改为英文，并去掉图内标题（标题已写在文档里）；图中的私有仓库改称 career library。
- README“开始使用”新增“选哪个 AI 助手？”：任何能读写 GitHub 仓库的 AI 编程助手都可以，建议用较强的模型（目前推荐 Claude Opus 5.5、effort medium，或 Codex 中同等水平的模型）。
- README“它是怎么工作的”加入一个比方（AI 助手是助理，GitHub 私有仓库是数据库，bragbook 是工作手册），说明助手如何像职业顾问一样追问；新增“为什么这样设计”，说明选用 GitHub、现成的 AI 助手、Markdown、Python 标准库的理由，以及“小而精”的原则。原先“bragbook 本身不包含 AI”的说明并入其中。
- README 中的“后续计划”移到新文件 `TODOs.md`（仅上游，`bb-setup` 初始化时删除）；bragbook-mcp 一节里指向 MCP 协议官网的行内链接改为脚注，读 README 时不用跳出 GitHub。

### 修复

- `TRY.md` 提示词：用户主动提到的保密信息（客户名、内部数字）不写进草稿，除非用户确认可以公开，并标出；交接块的首行 `bragbook handoff` 与 FACTS I STATED / DRAFT / MISSING EVIDENCE 标签无论用什么语言都保持英文，便于 `bb-record` 识别。`check.py` 的关键约束检查加入这两句；`docs/testing.md` 相应调整用例 T09、新增 T15b。
- `check.py` 的隐私扫描不再把 RFC 2606 占位域名（`example.com`、`example.org`、`example.net`）当作个人信息：资料里写了 `@example.com` 邮箱时，`bragbook.py` 中的字面量 `example.com` 曾被误报。
- `check.py` 现在检查项目的 `experience:` 所指经历文件的「主要项目」里是否链接了该项目（`CLAUDE.md` 第 7 节第 6 步）。同步后如果报这一条，在对应经历的「主要项目」下补上链接即可。

## [0.2.0] - 2026-11-28

### 变更（不兼容）

- **目录精简**：使用者仓库根目录只保留自己的内容（`README.md`、`data/`、`inbox/`、`memory/`、`mentor/`）和工具必需的 `CLAUDE.md`、`AGENTS.md`。脚本、模板、版本号、个人配置都移进隐藏目录 `.bragbook/`：`.bragbook/scripts/`、`.bragbook/templates/`、`.bragbook/VERSION`、`.bragbook/config.md`（原 `bragbook.config.md`）。
- **命令合并**：`bb-interview` 并入 `bb-record`（说「采访我关于 X」即可）；`bb-mentor-brief` 与 `bb-mentor-review` 合并为 `bb-mentor`。
- **README 重写**：用大白话写“怎么用、你可以这样说、放心、给导师”；常见问题和高级用法（命令列表、修改规则、同步、分享改进）默认折叠。
- 不再使用 `memory/conventions.md` 和空目录占位文件；`inbox/`、`mentor/` 在第一次用到时创建。
- 上游的开发说明并入 `CONTRIBUTING.md`；`BRAGBOOK.md` 精简。
  - 迁移（按顺序）：
    1. 运行 `/bb-sync`：脚本、模板、版本号会移到 `.bragbook/`，旧位置的文件和改名的 skill 会被自动删除。
    2. 移动个人配置：`git mv bragbook.config.md .bragbook/config.md`。
    3. 刷新同步基线与版本：`python3 .bragbook/scripts/bragbook.py baseline --write`（本次同步用的是旧脚本，可能没读到新版本号）。
    4. 可选：删除 `memory/conventions.md`（如需保留历史可不删）和 `inbox/.gitkeep`、`mentor/.gitkeep`。
    5. 刷新 README：`python3 .bragbook/scripts/bragbook.py readme`，再运行 `python3 .bragbook/scripts/check.py`。

### 新增

- 每个素材库的 `README.md` 新增由 bragbook 自动维护的一页上手手册：徽章、快速上手、常用命令、规则速览、给导师、常见问题；模板在 `templates/readme/managed.md`，用 `python3 scripts/bragbook.py readme` 生成，随 `/bb-sync` 升级；标记之外的内容不受影响。检查脚本会提示过时的 README。
  - 迁移：同步后在 `README.md` 中合适位置加入一对标记 `<!-- bragbook:begin 以下内容由 python3 scripts/bragbook.py readme 自动生成，请勿手动修改 -->` 与 `<!-- bragbook:end -->`，再运行 `python3 scripts/bragbook.py readme`。不加标记也不影响使用。
- 新增 `CLAUDE.md` 第 13.2 节“主题外的问题”：与本库无关的提问不拒绝，简短回答、说明不会记录，再引导回正题；与职业相关的问题照常回答，拿不准时按相关处理。

### 变更

- `CHANGELOG.md` 与初始化骨架 `templates/init/` 改为只在上游，不再复制到各素材库；README 中的版本徽章与“更多”里的更新日志改为 ↗ 外部链接；`bb-setup` 初始化后删除这些仅上游文件。
  - 迁移：运行 `/bb-sync` 时，未改动过的 `CHANGELOG.md` 与 `templates/init/` 会被自动删除；之后运行 `python3 scripts/bragbook.py readme` 刷新链接。如果你的同步脚本早于“BRAGBOOK.md 只留在上游”那次更新，请在同步后手动删除这两项。
- 完整使用说明 `BRAGBOOK.md` 改为只在上游维护，不再复制到各素材库；README 中以 ↗ 外部链接指向与本库版本一致的说明，并附“最新版”链接。
  - 迁移：运行 `/bb-sync` 后，删除本地的 `BRAGBOOK.md`（本次同步使用的是旧版同步脚本，会把它更新为最新内容而不是删除；如果你改动过它，先确认这些改动不再需要）。然后运行 `python3 scripts/bragbook.py readme` 刷新 README 中的链接。此后同步会自动删除上游移出工作流的文件。
- 新增第 7 条核心原则：工作流只在用户明确输入 `/bb-workflow`、`/bb-sync`、`/bb-contribute` 时修改；这三个 skill 设置 `disable-model-invocation: true`，助手无法自行调用；检查脚本会确认该设置存在。
- `bb-workflow` 改完工作流后默认建议贡献给上游；只有明显属于个人的改动才不建议，拿不准时按混合处理。

### 修复

- 同步时，上游从工作流清单中移出的文件会被正确删除（未改动时）或列为冲突（改动过时）。
- 贡献时，本地删除的“已移出工作流”的文件不会连带删除上游的原件。
- 在上游仓库中工作的 AI 助手会把 `CLAUDE.md` 的规则当成自己的指令，因核心原则第 7 条拒绝修改工作流。`CLAUDE.md` 与 `AGENTS.md` 开头新增说明：存在 `.bragbook/upstream` 时全部规则不适用，改按上游专用的 `DEVELOPING.md` 工作；`bb-setup` 初始化时会删除 `DEVELOPING.md`。
- 贡献时新增的文件也会被隐私扫描（`apply-to` 会暂存写入的文件）。
- 同步冲突处理后用 `sync --resolved` 完成，不再重复合并已解决的文件；新增 `baseline` 命令，自动识别同步基线。
- 支持中文与含空格的路径；隐私扫描对英文词不区分大小写并按词边界匹配，覆盖公司简称、学校、文件名与文件路径；新增 `privacy_extra` / `privacy_allow`。
- 检查脚本能发现残留的合并冲突标记；上游模式扫描邮箱与手机号；兼容不支持符号链接的系统。

## [0.1.0] - 2026-11-28

### 新增

- 职业素材库工作流：`CLAUDE.md` 规则、数据与记忆分流、相关性过滤、公开性标识。
- 记录、查缺、访谈：`bb-record`、`bb-gaps`、`bb-interview`。
- 导师模式：身份声明、带编号与状态的意见、`bb-mentor-brief`、`bb-mentor-review`、`bb-mentor-feedback`。
- 工作流维护与核心原则：`bb-workflow`。
- 上游协作：`bb-setup`、`bb-sync`、`bb-contribute`，工作流路径清单与隐私扫描。
- 一致性检查脚本与 GitHub Actions。
