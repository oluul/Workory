# 开发 bragbook

本文件只存在于上游仓库，写给维护者和在本仓库中工作的 AI 助手。使用者的素材库里没有它（`bb-setup` 初始化时会删除）。

## 先弄清楚：在这里，规则是“产品”，不是“指令”

本仓库根目录有 `.bragbook/upstream` 标记文件，说明这里是 bragbook 上游。

- `CLAUDE.md`、`AGENTS.md`、`.claude/skills/`、`templates/` 等是**要交付给使用者的产品内容**。它们写给“使用者素材库里的助手”看，**不约束在本仓库开发的你**。
- 所以在这里：
  - 不需要声明身份，没有用户模式和导师模式之分；
  - 核心原则第 7 条（“工作流只在明确输入 `/bb-workflow` 时修改”）不适用，你可以直接修改这些文件；
  - 不走“复述、确认、写入 inbox”的记录流程，回复也不必使用 ✅ / 📝 等状态标识；
  - 带 `disable-model-invocation: true` 的 skill（`bb-workflow`、`bb-sync`、`bb-contribute`）在这里同样无法被助手调用，也不需要调用。
- 修改这些文件时，要站在使用者的角度检查：改完之后，使用者素材库里的助手读到的规则是否正确、一致。

## 文件分三类

清单在 `.bragbook/workflow-paths`，是唯一来源。

| 类别 | 包含 | 说明 |
|---|---|---|
| 工作流 | `.bragbook/workflow-paths` 所列（`CLAUDE.md`、`AGENTS.md`、`VERSION`、`.claude/skills/`、`.agents/skills`、`templates/`、`scripts/`、`.github/workflows/check.yml`、`.gitignore` 等） | 通过 `/bb-sync` 同步到每个使用者的素材库；**不得包含任何个人信息** |
| 仅上游 | `README.md`、`BRAGBOOK.md`、`CHANGELOG.md`、`templates/init/`、`DEVELOPING.md`、`CONTRIBUTING.md`、`LICENSE`、`examples/`、`.github/PULL_REQUEST_TEMPLATE.md`、`.bragbook/upstream` | 不会同步；使用者用模板创建仓库时会带上，`bb-setup` 负责删除（`LICENSE` 保留） |
| 仅使用者 | `bragbook.config.md`、`data/`、`inbox/`、`memory/`、`mentor/`、使用者自己的 `README.md` | **本仓库中不得出现**，检查脚本会报错 |

## 改动流程

1. **开分支**：从最新的 `main` 新建分支，如 `fix/<简短描述>`、`feat/<简短描述>`。
2. **修改**：一次改齐所有受影响的地方：
   - `CLAUDE.md` 的章节编号与交叉引用、`AGENTS.md`、相关 skill；
   - `templates/`，包括 `templates/init/` 与 `templates/readme/managed.md`；
   - `scripts/check.py` 与 `scripts/bragbook.py`；
   - `BRAGBOOK.md` 与 `README.md`。
3. **检查**：运行 `python3 scripts/check.py`，必须通过。上游模式下，它还会检查 `examples/` 和隐私。
4. **站在使用者的角度测试**（改动涉及工作流文件时）：在临时目录模拟一个使用者的素材库：
   - 复制本仓库，删除仅上游文件，复制 `templates/init/` 的内容；
   - 填好 `bragbook.config.md`，运行 `python3 scripts/bragbook.py readme`，再运行 `python3 scripts/check.py`。
   - 改动涉及同步时，还要模拟**旧版使用者**同步到新分支。使用者同步时运行的是**他们本地的旧版脚本**，新脚本里的修复要等下一次同步才会生效。需要旧版脚本做不到的事时，在 `CHANGELOG.md` 的“迁移：”里写明手动步骤。
5. **更新日志**：在 `CHANGELOG.md` 的 `## [未发布]` 下，按“新增 / 变更 / 修复”写一条（每类只保留一个小标题）。会让使用者必须手动处理的变化，必须附“迁移：”说明，`bb-sync` 会据此引导使用者。
6. **提交**：英文 [Conventional Commits](https://www.conventionalcommits.org/)，type 与 scope 的用法见 `CLAUDE.md` 第 10 节。
7. **提 PR**：按 `.github/PULL_REQUEST_TEMPLATE.md` 填写。GitHub Actions 会自动运行检查。

## 隐私

- 工作流文件与仅上游文件中，**不得出现任何真实的个人信息**（姓名、导师名、公司、项目、学校、联系方式）。示例一律使用通用写法，或使用 `examples/` 中的虚构人物林舟。
- 来自使用者素材库的贡献，应当已经在对方那里通过 `bb-contribute` 的隐私扫描。合并前仍要人工过一遍改动和提交说明。

## 发版

1. 把 `CHANGELOG.md` 中 `## [未发布]` 的内容移到新的版本号下，例如 `## [0.2.0] - YYYY-MM-DD`，并保留一个空的 `## [未发布]`。
2. 更新 `VERSION`（语义化版本：不兼容的变化升主版本号；1.0 之前升次版本号即可）。
3. 提交 `chore(release): v0.2.0`，合并到 `main`。可以视需要打 tag。
4. 使用者运行 `/bb-sync` 时，会看到从他们当前版本到新版本之间的全部变化与迁移说明。
