---
name: bb-contribute
description: 把本库对工作流的通用改进以 PR 贡献给上游 bragbook：判断改动是通用还是个人、只导出工作流文件、隐私扫描、生成 PR 文案并在用户确认后提交。只在用户明确输入 /bb-contribute 时执行；仅限用户模式。
disable-model-invocation: true
---

# bb-contribute：贡献给上游

规则来源：仓库根目录 `CLAUDE.md`（第 15、16 节）。**只在用户明确输入 `/bb-contribute` 时执行**（第 14 节第 7 条）；**仅限用户模式。** 任何一步发现个人信息，立即停止。

## 步骤

1. **确定要贡献的改动**：通常是刚完成的 `bb-workflow` 提交。和用户确认提交范围（`<BASE>..<HEAD>`）。

2. **判断通用还是个人**（由助手判断，用户确认；**倾向于认定为通用**）：
   - **通用**：对所有使用者都有用，如修复规则漏洞、新增 skill、增强检查、改进模板与说明。
   - **个人**：只关乎本库主人自己的措辞风格、个人化默认值等，对别人没有帮助 → 说明理由，不贡献，结束。凡是能为别人修复问题、补上缺口、让流程更稳健的，都不算个人。
   - **混合**（拿不准时也按混合处理）：说明哪些部分通用、哪些是个人的；主动提出只贡献通用部分（必要时在上游分支上手动去掉个人部分）。
   向用户说明判断和理由，确认后继续。

3. **预览改动范围**：`python3 .bragbook/scripts/bragbook.py export <BASE> <HEAD>` 查看会贡献哪些工作流文件；它会提示被排除的个人文件。

4. **在上游最新版本上准备分支**（在仓库之外的临时目录操作，不影响本库）：
   - 克隆上游（或在已有克隆中 `git fetch` 并切到最新 `main`），新建分支 `contrib/<简短英文描述>`。
   - 在**本库**运行 `python3 .bragbook/scripts/bragbook.py apply-to <上游克隆目录> <BASE> <HEAD>`：按文件内容三方合并并暂存，已存在于上游的改动自动跳过；退出码 2 表示有冲突，逐一向用户说明并在上游克隆中处理。
   - 在 `CHANGELOG.md` 的 `## [Unreleased]` 下按 Added / Changed / Fixed 用英文加一条；不兼容的变化必须附 **Migration:** 说明。
   - 在上游克隆中运行 `python3 .bragbook/scripts/check.py`，必须通过。

5. **隐私扫描**：`git -C <上游克隆目录> add -A && git -C <上游克隆目录> diff --cached HEAD | python3 .bragbook/scripts/bragbook.py privacy -`（必须用 `--cached`，否则新增文件不会被扫描）（在本库执行，词表来自本库的配置与资料）。命中即停止，向用户说明命中内容（若确认是误报，例如通用词恰好与个人信息重名，可在 `.bragbook/config.md` 的 `privacy_allow` 中加入该词），回到本库把工作流文件改成通用写法（走 `bb-workflow`），再从第 3 步开始。通过后在上游克隆中提交：英文 Conventional Commits（第 10 节），提交说明中不出现个人信息。

6. **生成 PR 文案**（按上游 `.github/PULL_REQUEST_TEMPLATE.md`）：动机（遇到了什么问题，不涉及个人资料）/ 改动 / 对现有用户的影响（是否不兼容、如何迁移）/ 验证（检查通过、怎么测的）/ 隐私确认。📝 把标题和正文给用户确认，按用户意见修改。

7. **推送并创建 PR**（用户确认后）：
   - 有上游写权限：推送分支到上游，向 `main` 创建 PR。
   - 没有写权限：在 GitHub 上 fork 上游 bragbook（公开 fork 只含工作流，不含个人数据），推送到 fork，再向上游创建 PR。
   - 创建 PR 使用可用的工具：`gh pr create`，或助手环境中的 GitHub 集成；都不可用时，给出比较链接与完整文案，请用户在网页上创建。

8. **收尾**：✅ 块收尾，附 PR 链接；说明上游合并并发版后，可用 `bb-sync` 同步回来。
