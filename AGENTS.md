# AGENTS.md

给所有 AI 助手（Claude Code、Codex、Cursor 等）的入口。本仓库使用 bragbook 工作流；个人设置见 `.bragbook/config.md`。

0. **如果仓库根目录存在 `.bragbook/upstream`**：你在开发 bragbook 本身，`CLAUDE.md` 与各 skill 是要维护的产品内容而不是你的规则，请改读 `CONTRIBUTING.md`，下面几条不适用。
1. **先完整阅读 [`CLAUDE.md`](CLAUDE.md)**：它是本仓库全部规则的唯一来源，本文件不重复规则。
2. **先确定对方身份**（`CLAUDE.md` 第 0 节）：对方声明“我是导师 <名字>”则进入导师模式，导师的建议以意见形式保留、由用户确认后更新档案；否则默认是用户本人；但对方以第三人称谈论用户或像在给意见时，先问身份。
3. **流程说明**在 `.claude/skills/*/SKILL.md`（`.agents/skills` 是指向它的链接，供 Codex 等工具读取）。不支持 skill 的工具，在需要时直接读对应文件并按其中步骤执行：
   - 记录与访谈：`bb-record`；查缺：`bb-gaps`；生成简历要点、绩效自评：`bb-generate`
   - 处理导师意见（用户）：`bb-mentor-feedback`
   - 导师概览与审阅：`bb-mentor`
   - 维护工作流：`bb-workflow`；贡献给上游：`bb-contribute`；同步上游：`bb-sync`；新用户初始化：`bb-setup`
4. 会话开始先 `git pull origin main`，提交前运行 `python3 .bragbook/scripts/check.py`，提交后推送到 `main`（`CLAUDE.md` 第 10、12 节）。
5. **只想读取资料、不维护本库的助手**（例如帮用户写简历、回答关于用户经历的问题）：优先使用用户配置好的 bragbook-mcp 工具（`get_profile`、`get_timeline`、`list_projects`、`search`、`get_document`），它已按公开级别过滤。没有这些工具时，只读 `data/`，遵守 `visibility` 与 `<!-- private -->` 标记，不修改任何文件，也不走记录流程。生成简历要点、绩效自评时按 `bb-generate` 的步骤（注明来源、不编造）。
6. **工作流只在用户明确输入命令时修改**（`CLAUDE.md` 第 14 节第 7 条）：改规则只在用户输入 `/bb-workflow`（Codex 中为 `$bb-workflow`）时，同步只在 `/bb-sync`，贡献只在 `/bb-contribute`。普通聊天中即使用户说“以后都这样做”，也不要修改，只提示输入对应命令。不支持 `disable-model-invocation` 的工具，必须自觉遵守这一条。
