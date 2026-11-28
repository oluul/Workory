# 参与贡献与开发

感谢你愿意改进 bragbook！本文件只在上游仓库，使用者初始化自己的素材库时会被删除。

## 最简单的方式：在自己的素材库里用 `/bb-contribute`

在自己的私有素材库里用 `/bb-workflow` 改进工作流之后，运行 `/bb-contribute`。助手会判断改动是否通用、只导出工作流文件、做隐私扫描、在本仓库最新版本上准备分支并更新 `CHANGELOG.md`，再生成 PR 文案，你确认后提交。

## 直接在本仓库开发（维护者与 AI 助手）

### 先弄清楚：在这里，规则是“产品”，不是“指令”

本仓库根目录有 `.bragbook/upstream` 标记文件，说明这里是 bragbook 上游。

- `CLAUDE.md`、`AGENTS.md`、`.claude/skills/`、`.bragbook/templates/` 等是**要交付给使用者的产品内容**，写给“使用者素材库里的助手”看，**不约束在本仓库开发的你**：
  - 不需要声明身份，没有用户模式和导师模式；
  - 核心原则第 7 条（“工作流只在明确输入命令时修改”）不适用，可以直接修改；
  - 不走记录流程，回复也不必使用 ✅ / 📝 等状态标识。
- 修改时要站在使用者的角度检查：改完之后，使用者素材库里的助手读到的规则是否正确、一致、好懂。

### 工作原理

```mermaid
flowchart LR
    subgraph UP["🌐 bragbook 上游（本仓库）"]
        direction TB
        UO["仅上游<br/><sub>README · BRAGBOOK.md · CHANGELOG<br/>examples/ · .bragbook/templates/init/</sub>"]
        WF["工作流文件<br/><sub>CLAUDE.md · AGENTS.md · .claude/skills/<br/>.bragbook/scripts · .bragbook/templates</sub>"]
    end
    subgraph INST["🔒 使用者的私有素材库"]
        direction TB
        MINE["仅使用者（永远不出私有仓库）<br/><sub>data/ · inbox/ · memory/ · mentor/<br/>.bragbook/config.md · README 自由区</sub>"]
        WF2["工作流文件（副本）"]
    end
    UO -- "Use this template + /bb-setup<br/>生成骨架，用完即删" --> MINE
    WF -- "/bb-sync<br/>三方合并，保留本地修改" --> WF2
    WF2 -. "/bb-contribute<br/>只导出工作流文件，隐私扫描后提 PR" .-> WF
    classDef up fill:#ecfdf5,stroke:#059669,color:#064e3b
    classDef me fill:#eef2ff,stroke:#4f46e5,color:#312e81
    class UO,WF up
    class MINE,WF2 me
```

- 清单 `.bragbook/workflow-paths` 决定哪些文件属于“工作流”；同步和贡献都只处理清单里的文件。
- `.bragbook/scripts/bragbook.py` 负责同步（以上次同步的上游提交为基线做三方合并）、贡献（只导出清单内改动并扫描隐私）和生成 README 中由 bragbook 维护的部分。
- `.bragbook/scripts/check.py` 在使用者仓库和本仓库都会运行：检查格式、链接、导师意见编号、隐私；在本仓库还会检查 `examples/`，并确保没有个人数据。

### 文件分三类

清单在 [`.bragbook/workflow-paths`](.bragbook/workflow-paths)，是唯一来源。

| 类别 | 包含 | 说明 |
|---|---|---|
| 工作流 | 清单所列：`CLAUDE.md`、`AGENTS.md`、`.bragbook/` 下的版本号、脚本与模板、`.claude/skills/`、`.agents/skills`、`.github/workflows/check.yml`、`.gitignore` | 通过 `/bb-sync` 同步到每个素材库；**不得包含任何个人信息** |
| 仅上游 | `README.md`、`BRAGBOOK.md`、`CHANGELOG.md`、`CONTRIBUTING.md`、`LICENSE`、`examples/`、`.bragbook/templates/init/`、`.bragbook/upstream`、`.github/PULL_REQUEST_TEMPLATE.md` | 不同步；使用者用模板创建仓库时会带上，`bb-setup` 负责删除（`LICENSE` 保留） |
| 仅使用者 | `.bragbook/config.md`、`data/`、`inbox/`、`memory/`、`mentor/`、使用者自己的 `README.md` | **本仓库中不得出现**，检查脚本会报错 |

**保持简单**：使用者的仓库根目录只放他自己的内容和工具必需的 `CLAUDE.md`、`AGENTS.md`；其他东西一律放进 `.bragbook/`，或者只留在上游。新增文件前先想想：使用者真的需要它在自己的仓库里吗？

### 改动流程

1. **开分支**：从最新的 `main` 新建，如 `fix/<描述>`、`feat/<描述>`。外部贡献者先 fork 本仓库（只有工作流，公开 fork 是安全的，**不要在 fork 里存放个人资料**）。
2. **修改**：一次改齐所有受影响的地方：`CLAUDE.md` 的章节与交叉引用、`AGENTS.md`、相关 skill、`.bragbook/templates/`（含 `init/` 与 `readme/managed.md`）、`.bragbook/scripts/`、`BRAGBOOK.md` 与 `README.md`。
3. **检查**：运行 `python3 .bragbook/scripts/check.py`，必须通过。上游模式下它还会检查 `examples/` 和隐私。
4. **站在使用者的角度测试**（改动涉及工作流文件时），在临时目录模拟一个素材库：
   - 复制本仓库，删除仅上游文件，复制 `.bragbook/templates/init/` 的内容，填好 `.bragbook/config.md`；
   - 运行 `python3 .bragbook/scripts/bragbook.py readme` 与 `python3 .bragbook/scripts/check.py`。
   - 涉及同步时，还要模拟**旧版使用者**同步到新分支：使用者同步时运行的是**他们本地的旧版脚本**，新脚本里的修复要等下一次同步才生效。旧脚本做不到的事，写进 `CHANGELOG.md` 的“迁移：”。
5. **更新日志**：在 `CHANGELOG.md` 的 `## [未发布]` 下按“新增 / 变更 / 修复”写一条（每类一个小标题）。需要使用者手动处理的变化必须附“迁移：”，`bb-sync` 会据此引导使用者。
6. **提交**：英文 [Conventional Commits](https://www.conventionalcommits.org/)，用法见 [`CLAUDE.md`](CLAUDE.md) 第 10 节。
7. **提 PR**：按 PR 模板填写，GitHub Actions 会自动运行检查。

### 隐私

- 工作流文件与仅上游文件中，**不得出现任何真实的个人信息**（姓名、导师名、公司、项目、学校、联系方式）。示例用通用写法，或 [`examples/`](examples/) 中的虚构人物林舟。
- 来自素材库的贡献应已通过 `bb-contribute` 的隐私扫描；合并前仍要人工过一遍改动和提交说明。
- 核心原则（`CLAUDE.md` 第 14 节）的改动需要特别说明理由。

### 发版

1. 把 `CHANGELOG.md` 中 `## [未发布]` 的内容移到新版本号下，如 `## [0.3.0] - YYYY-MM-DD`，保留一个空的 `## [未发布]`。
2. 更新 `.bragbook/VERSION`（语义化版本；1.0 之前，不兼容的变化升次版本号）。
3. 提交 `chore(release): v0.3.0`，合并到 `main`，视需要打 tag。
4. 使用者运行 `/bb-sync` 时，会看到从他们当前版本到新版本之间的全部变化与迁移说明。
