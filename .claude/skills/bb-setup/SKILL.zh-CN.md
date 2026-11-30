> 本文件是同目录 `SKILL.md` 的中文译文，仅供阅读，不作为 skill 加载；两者不一致时以 `SKILL.md` 为准。

# bb-setup：初始化

**用途**（对应 `SKILL.md` 的 description）：第一次使用 Workory 时初始化私有素材库：选定素材库语言、填写称呼与导师、建立目录骨架、移除仅属于上游的文件、连接上游。当用户刚从 Workory 模板创建仓库，或（用任何语言）要求初始化、设置、开始使用时使用。

规则来源：仓库根目录 `CLAUDE.md`（第 3、9、16 节）。

固定用语（小标题、标记、意见类型与状态、回复标识）在 `SKILL.md` 中以英文给出，本译文写中文形式，对照见 `.workory/vocabulary.md`；写入文件时用素材库的语言，回复用对方正在使用的语言（CLAUDE.md 第 9、13 节）。

## 步骤

1. **确认环境**：
   - 若存在 `.bragbook/`，停止且不改动文件。说明不支持自动迁移，并按 CLAUDE.md 第 12 节建议备份整个旧素材库。
   - 如已有个人文件，检查 Git 状态和历史、配置的上游基线，以及上次是否推送成功。不要重新复制骨架覆盖个人文件。已完成则停止；如中途失败，先运行 `python3 .workory/scripts/career_git.py recover OWNER/REPO` 核实目标仓库私有，再与用户核对改动范围。发现无关改动先停止；只继续未完成的步骤，不重建已有文件。如初始化已提交，核对后仅在需要时安全推送。推送被拒后先查明原因，再决定是否重试。
   - 确认目标 GitHub 仓库 `OWNER/REPO`，运行 `python3 .workory/scripts/career_git.py private OWNER/REPO`，按 CLAUDE.md 第 12 节仅快进更新。任何一步失败都停止。公开、内部、fork 或无法验证私有状态的仓库不能初始化。只有用户可以更改可见性。如果是 fork，建议通过 “Use this template” 新建独立的私有仓库。
   - 核实这是刚从模板创建的工作副本。如有需要保留的个人文件或本地提交，先停止。更新后重新核对初始化规则，确认素材库尚未初始化。

2. **确认素材库语言**：根据对话所用的语言建议一个值（`en` 或 `zh-CN`），请用户确认，例如“你的素材库用中文记录，对吗？”。一个库只用一种语言（CLAUDE.md 第 9 节），初始化后没有切换命令，所以这一步必须等用户明确确认。

3. **询问个人设置**（一次一问）：称呼（`owner_name`）、英文名（`owner_name_en`，可空）、是否已有导师及其称呼（`mentors`，可空）。

   复制或写入文件前立即再做一次私有校验。校验失败就停止。

4. **建立骨架**：按上一步确认的语言，把 `.workory/templates/init/`（`en`）或 `.workory/templates/init.zh-CN/`（`zh-CN`）下的文件复制到仓库根目录（`README.md`、`.workory/config.md`、`data/`、`memory/`；`inbox/`、`mentor/` 不预先创建，第一次用到时再建），填入第 2、3 步的设置（`.workory/config.md` 的 `language:` 写确认的语言）；`README.md` 中的称呼占位符（`<owner_name>`，中文骨架里是它的中文形式，见 `.workory/vocabulary.md`）替换为称呼；各 `data/` 文件的 `updated` 填当天日期。

5. **移除仅属于上游的文件**：`README.zh-CN.md`、`examples/`、`.workory/templates/init/` 与 `.workory/templates/init.zh-CN/`（两个骨架都删，上一步已用完）、`CHANGELOG.md`、`workory.md`、`workory.zh-CN.md`、`CONTRIBUTING.md`、`TODOs.md`、`INSTALL.md`、`TRY.md`、`TRY.zh-CN.md`、`.workory/upstream`、`.github/PULL_REQUEST_TEMPLATE.md`、`.github/assets/`以及上游专用的 `tests/` 目录（保留 `LICENSE`）。只移除已核对的模板文件，发现意外内容先停止。保留 `.claude/skills/` 下的 `SKILL.zh-CN.md`：它们属于工作流（各 skill 的中文译文，供阅读）。

6. **连接上游**：
   - 核对 upstream 唯一的拉取地址与配置中的 Workory 上游一致。缺少时用 `git remote add upstream https://github.com/<.workory/config.md 中的 upstream>.git` 添加。地址不符先停止，否则运行 `git fetch upstream`。
   - 先运行 `python3 .workory/scripts/workory.py baseline` 预览。工作流文件没有差异时用同一脚本运行 `baseline --write`。否则说明差异，等用户确认具体的上游提交，再运行 `baseline --write <提交>`。不要假定最新的上游提交与模板一致。

7. **生成 README**：运行 `python3 .workory/scripts/workory.py readme`（按 `language` 选用 `managed.md` 或 `managed.zh-CN.md`），填充 README 中自动维护的部分（快速上手、命令、规则速览、给导师、FAQ）。

8. **检查与提交**：运行 `python3 .workory/scripts/check.py`。通过后只暂存已核对的初始化改动，提交 `chore: initialize workory`。按 CLAUDE.md 第 12 节安全推送，如实说明失败。

9. **会话标题**：拿到称呼后，如果所用工具允许设置会话标题，按 `CLAUDE.md` 第 12 节设置（用素材库的语言：英文库为 `Workory · <name>'s career library`，中文形式见 `.workory/vocabulary.md`）。

10. **收尾**：按第 13 节在流程完成时用 ✅ 块收尾，简要介绍怎么开始（README 中的“快速上手”，以及链接到上游的完整使用说明），用一句话说明每次确认的记录都会提交，并且只有在核实仓库私有后才推送（说「不要推送」就只在本地提交），并给出 👉 接下来可以说，例如「先帮我把所有工作经历按时间列一遍」「我有一份旧简历，帮我导入」。
