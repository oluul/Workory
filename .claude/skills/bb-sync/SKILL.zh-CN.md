> 本文件是同目录 `SKILL.md` 的中文译文，仅供阅读，不作为 skill 加载；两者不一致时以 `SKILL.md` 为准。

# bb-sync：同步上游

**用途**（对应 `SKILL.md` 的 description）：把上游 bragbook 的新版本同步到本库：用大白话讲清楚变化，用户确认后三方合并工作流文件，保留本地修改，处理冲突与数据迁移。只在用户明确输入 /bb-sync 时执行；仅限用户模式。

规则来源：仓库根目录 `CLAUDE.md`（第 15、16 节）。**只在用户明确输入 `/bb-sync` 时执行**（第 14 节第 7 条）；**仅限用户模式。**

固定用语（小标题、标记、意见类型与状态、回复标识）在 `SKILL.md` 中以英文给出，本译文写中文形式，对照见 `.bragbook/vocabulary.md`；写入文件时用素材库的语言，回复用对方正在使用的语言（CLAUDE.md 第 9、13 节）。

## 步骤

1. **准备**：若 `.bragbook/config.md` 的 `upstream_synced` 为空，`sync` 会自动识别与本地一致的上游提交作为基线；识别不到时先运行 `python3 .bragbook/scripts/bragbook.py baseline` 查看差异最少的候选，与用户确认后用 `baseline --write <提交>` 写入。
   `git pull origin main`；工作区必须干净（有未提交改动先处理）。确认存在 `upstream` 远程（没有则按 `.bragbook/config.md` 的 `upstream` 添加），然后 `git fetch upstream`。

2. **看有什么变化**：
   - 比较 `.bragbook/config.md` 的 `workflow_version` 与 `upstream/main` 的 `.bragbook/VERSION`；相同且 `python3 .bragbook/scripts/bragbook.py sync` 显示无变化 → 告知已是最新，结束。
   - 读取 `upstream/main` 的 `CHANGELOG.md` 中比本地版本新的条目，用大白话总结：新增了什么、改了什么、对用户有什么影响；**不兼容的变化**单独标出，并说明其迁移步骤。迁移说明标为“Migration:”（旧条目写作“迁移：”，两者都认）。

3. **预览**：运行 `python3 .bragbook/scripts/bragbook.py sync`，把将要更新（Updated）/ 新增（Added）/ 删除（Removed）/ 合并（Merged）/ 冲突（Conflicts）的文件列给用户；“保留本地”（Kept local）表示上游没改、保留你的本地修改（旧版脚本用中文输出这些标签）。📝 请用户确认。

4. **执行**：`python3 .bragbook/scripts/bragbook.py sync --apply`。
   - 退出码 2 表示有冲突：逐个打开冲突文件，向用户解释冲突标记中的 `local`（本地）、`base`（上次同步）、`upstream`（上游）分别是什么（旧版脚本用中文写这些标记），按用户决定解决（编辑掉冲突标记；或决定保留 / 删除整个文件）。上游整体重写过的文件改按第 5 步处理。全部处理完后运行 `python3 .bragbook/scripts/bragbook.py sync --resolved`，它会确认没有残留冲突标记并更新同步基线。**不要**为了“再试一次”重新运行 `sync --apply`。

5. **整文件重写**（CHANGELOG 的迁移说明指出上游整体重写了你改过的文件时，例如文件被翻译成另一种语言）：不要保留冲突中你这一侧的内容，否则会得到一个两种语言混杂的文件。改为在 `sync --resolved` 之前：
   - 列出你自己的改动：`git diff <upstream_synced> HEAD -- <文件>`（此时 `.bragbook/config.md` 的 `upstream_synced` 仍是旧基线）。
   - 整个文件取上游版本：`git show upstream/main:<文件> > <文件>`。
   - 逐条重新加回你的改动：规则与 skill 用文件现在所用的语言写；模板则改在对应素材库语言的版本里（例如中文库改 `.bragbook/templates/project.zh-CN.md`）。每条改动由用户确认。
   - 然后按第 4 步继续运行 `sync --resolved`。

6. **迁移数据**（如有不兼容变化）：按 CHANGELOG 的迁移说明逐项执行，单独提交 `refactor(data): ...`，只改格式不改事实。

7. **刷新 README**：运行 `python3 .bragbook/scripts/bragbook.py readme`，让 README 中自动维护的部分随新版本更新（标记之外的内容不动）。

8. **检查与提交**：`python3 .bragbook/scripts/check.py` 通过后，提交 `chore(sync): update workflow to v<版本>`（正文列出主要变化），推送到 `main`。

9. **收尾**：✅ 块收尾；如果本地有对工作流的修改被保留，提醒用户这些修改可以考虑用 `bb-contribute` 贡献给上游。
