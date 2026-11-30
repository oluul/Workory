> 本文件是同目录 `SKILL.md` 的中文译文，仅供阅读，不作为 skill 加载；两者不一致时以 `SKILL.md` 为准。

# bb-setup：初始化

**用途**（对应 `SKILL.md` 的 description）：第一次使用 Workory 时初始化私有素材库：选定素材库语言、填写称呼与导师、建立目录骨架、移除仅属于上游的文件、连接上游。当用户刚从 Workory 模板创建仓库，或（用任何语言）要求初始化、设置、开始使用时使用。

规则来源：仓库根目录 `CLAUDE.md`（第 3、9、16 节）。

固定用语（小标题、标记、意见类型与状态、回复标识）在 `SKILL.md` 中以英文给出，本译文写中文形式，对照见 `.workory/vocabulary.md`；写入文件时用素材库的语言，回复用对方正在使用的语言（CLAUDE.md 第 9、13 节）。

## 步骤

1. **确认环境**：
   - 仓库应是**私有**的（职业资料包含隐私）。若无法确认，提醒用户到 GitHub 设置中检查；如果是 fork 的公开仓库，建议改用 “Use this template” 新建私有仓库。
   - 若已存在 `.workory/config.md` 且 `owner_name` 已填写，说明已初始化过，停止并告知。

2. **确认素材库语言**：根据对话所用的语言建议一个值（`en` 或 `zh-CN`），请用户确认，例如“你的素材库用中文记录，对吗？”。一个库只用一种语言（CLAUDE.md 第 9 节），初始化后没有切换命令，所以这一步必须等用户明确确认。

3. **询问个人设置**（一次一问）：称呼（`owner_name`）、英文名（`owner_name_en`，可空）、是否已有导师及其称呼（`mentors`，可空）。

4. **建立骨架**：按上一步确认的语言，把 `.workory/templates/init/`（`en`）或 `.workory/templates/init.zh-CN/`（`zh-CN`）下的文件复制到仓库根目录（`README.md`、`.workory/config.md`、`data/`、`memory/`；`inbox/`、`mentor/` 不预先创建，第一次用到时再建），填入第 2、3 步的设置（`.workory/config.md` 的 `language:` 写确认的语言）；`README.md` 中的称呼占位符（`<owner_name>`，中文骨架里是它的中文形式，见 `.workory/vocabulary.md`）替换为称呼；各 `data/` 文件的 `updated` 填当天日期。

5. **移除仅属于上游的文件**：`README.zh-CN.md`、`examples/`、`.workory/templates/init/` 与 `.workory/templates/init.zh-CN/`（两个骨架都删，上一步已用完）、`CHANGELOG.md`、`workory.md`、`workory.zh-CN.md`、`CONTRIBUTING.md`、`TODOs.md`、`INSTALL.md`、`TRY.md`、`TRY.zh-CN.md`、`.workory/upstream`、`.github/PULL_REQUEST_TEMPLATE.md`、`.github/assets/`（保留 `LICENSE`）。保留 `.claude/skills/` 下的 `SKILL.zh-CN.md`：它们属于工作流（各 skill 的中文译文，供阅读）。

6. **连接上游**：
   - `git remote add upstream https://github.com/<.workory/config.md 中的 upstream>.git`（已存在则跳过）；`git fetch upstream`。
   - 运行 `python3 .workory/scripts/workory.py baseline --write`：在上游历史中找出与本地工作流完全一致的提交，写入 `upstream_synced` 与 `workflow_version`。**不要**直接填 `upstream/main`——模板创建之后上游可能已经更新，填错会导致以后永远同步不到新版本。若输出的差异文件数不为 0，向用户说明并确认。

7. **生成 README**：运行 `python3 .workory/scripts/workory.py readme`（按 `language` 选用 `managed.md` 或 `managed.zh-CN.md`），填充 README 中自动维护的部分（快速上手、命令、规则速览、给导师、FAQ）。

8. **检查与提交**：运行 `python3 .workory/scripts/check.py`，通过后提交 `chore: initialize workory`，推送。

9. **会话标题**：拿到称呼后，如果所用工具允许设置会话标题，按 `CLAUDE.md` 第 12 节设置（用素材库的语言：英文库为 `Workory · <name>'s career library`，中文形式见 `.workory/vocabulary.md`）。

10. **收尾**：✅ 块收尾，简要介绍怎么开始（README 中的“快速上手”，以及链接到上游的完整使用说明），用一句话说明每次确认的记录都会提交并推送到这个私有仓库（说「不要推送」就只在本地提交），并给出 👉 接下来可以说，例如「先帮我把所有工作经历按时间列一遍」「我有一份旧简历，帮我导入」。
