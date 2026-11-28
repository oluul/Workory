# 参与贡献

感谢你愿意改进 bragbook！

## 最简单的方式：在自己的素材库里用 `/bb-contribute`

如果你是通过模板创建了自己的私有素材库，在那里改进工作流（`/bb-workflow`）之后，运行 `/bb-contribute`。助手会：

1. 判断这次改动是通用的还是只属于你个人的；
2. 只导出工作流文件的改动（清单见 [`.bragbook/workflow-paths`](.bragbook/workflow-paths)）；
3. 做隐私扫描，确保不含你的姓名、导师、公司、联系方式等；
4. 在本仓库最新版本上准备分支、更新 [`CHANGELOG.md`](CHANGELOG.md)、运行检查；
5. 生成 PR 文案，你确认后提交。

## 手动贡献

维护者与 AI 助手在本仓库中的工作方式（文件分类、测试方法、发版）见 [`DEVELOPING.md`](DEVELOPING.md)。

1. Fork 本仓库（本仓库只有工作流，没有任何个人数据，公开 fork 是安全的）。**不要在 fork 里存放你的个人资料**。
2. 新建分支，修改后运行 `python3 scripts/check.py`。
3. 在 `CHANGELOG.md` 的 `## [未发布]` 下加一条；不兼容的变化写明“迁移：”步骤。
4. 提交说明使用英文 [Conventional Commits](https://www.conventionalcommits.org/)，详见 [`CLAUDE.md`](CLAUDE.md) 第 10 节。
5. 按 PR 模板填写说明。

## 约定

- 工作流文件中不得出现任何个人信息；示例使用 [`examples/`](examples/) 中的虚构人物或通用写法。
- 规则只有一个来源：[`CLAUDE.md`](CLAUDE.md)。改规则时同步更新相关 skill、模板、[`BRAGBOOK.md`](BRAGBOOK.md) 与检查脚本。
- 核心原则（`CLAUDE.md` 第 14 节）的改动需要特别说明理由。
