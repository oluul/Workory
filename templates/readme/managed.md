[![Built with bragbook](https://img.shields.io/badge/built%20with-bragbook-4f46e5)](https://github.com/{{upstream}}) [![bragbook version](https://img.shields.io/badge/bragbook-v{{version}}-059669)](https://github.com/{{upstream}}/blob/main/CHANGELOG.md)

> 📒 本仓库使用 **[bragbook ↗](https://github.com/{{upstream}})** 创建：一套用 AI 助手维护**私有职业素材库**的工作流。随口讲经历，助手整理成结构化 Markdown；导师可以阅读、提问、留意见；将来据此生成简历和个人网站。

## 🚀 快速上手

1. **用 AI 助手打开本仓库**：推荐网页版 Claude Code（<https://claude.ai/code>，无需 clone），也可以用本地 Claude Code、Codex 等。接入方式详见 [完整使用说明 ↗](https://github.com/{{upstream}}/blob/{{synced}}/BRAGBOOK.md)。
2. **直接说**：讲一段工作经历，或者说「我有一份旧简历，帮我导入」。怎么零散、口语化都可以。
3. **确认**：助手会过滤无关信息、复述、追问，并告诉你哪些内容没有记录；你回复「确认」后才会写入。
4. **不知道说什么**：说「还差哪些？」或「采访我关于某某项目」，助手会一步步引导你补全。
5. **从哪里看结果**：[`data/timeline.md`](data/timeline.md) 是全部经历与项目的入口。

## 💬 常用命令

| 命令 | 用途 |
|---|---|
| `/bb-record` | 记录一段经历、项目、成果或偏好（直接讲也会自动触发） |
| `/bb-gaps` | 查缺：某段经历或整个库还差哪些信息 |
| `/bb-interview` | 访谈：一次一个问题，把某个项目挖完整 |
| `/bb-mentor-feedback` | 逐条处理导师留下的意见 |
| `/bb-workflow` | **需手动输入**：修改规则、skill、模板等工作流本身 |
| `/bb-sync` | **需手动输入**：同步 bragbook 新版本 |
| `/bb-contribute` | **需手动输入**：把你对工作流的改进贡献给 bragbook |

> 命令前缀 `bb` 是 bragbook 的缩写。Codex 中把 `/` 换成 `$`；在任何工具里，直接用中文说需求都可以。

## 📜 规则速览

完整规则见 [`CLAUDE.md`](CLAUDE.md)，最重要的是这几条：

- ✍️ **你确认了才写入**：助手不会把未经你确认的内容写进档案，也不会编造你没说过的数字和成果。
- 🔒 **默认私密**：每条信息默认不公开；生成简历、网站时再逐条决定公开什么。
- 🗂️ **工作与生活分开**：工作经历放 `data/`，你的偏好和习惯放 `memory/`；与简历无关的信息不记录，并会告诉你丢弃了什么。
- 🎓 **导师只提建议**：导师的意见保留在原文旁边或 `mentor/`，采纳与否由你决定。
- 🛡️ **工作流不会被误改**：规则只在你手动输入 `/bb-workflow` 时修改。

## 🎓 给导师

1. 请仓库主人在 GitHub 的 **Settings → Collaborators** 中邀请您。
2. 用 AI 助手打开本仓库，**第一句话说：“我是导师 + 您的名字”**。
3. 先用 `/bb-mentor-brief` 了解整体情况，再用 `/bb-mentor-review` 审阅并留下意见。
4. 您的意见会带编号、状态和署名保留在相应位置，仓库主人确认后再更新进档案。详见 [完整使用说明 ↗](https://github.com/{{upstream}}/blob/{{synced}}/BRAGBOOK.md) 的“给导师：怎么用”。

## ❓ 常见问题

<details>
<summary><b>谁能看到我的资料？会被公开吗？</b></summary>

仓库是私有的，只有你和你邀请的协作者（比如导师）能看到。每条信息默认标记为私密，bragbook 不会主动公开任何内容；将来生成简历或网站时，再由你逐条决定公开什么。
</details>

<details>
<summary><b>需要花钱吗？需要什么账号？</b></summary>

bragbook 本身免费、开源（MIT）。你需要一个 GitHub 账号（私有仓库免费）和一个 AI 编程助手，例如 Claude Code；AI 工具按各自的方式计费。
</details>

<details>
<summary><b>支持哪些 AI 工具？</b></summary>

Claude Code 支持最完整（斜杠命令、手动命令的硬限制）。Codex 可以用 `$bb-record` 这样的写法。其他能读取 `AGENTS.md` 的工具也能按规则工作。
</details>

<details>
<summary><b>助手记错了，或者我说错了，怎么改？</b></summary>

直接告诉助手哪里不对、应该是什么。它会复述确认后修正，并在提交记录里写明原因。
</details>

<details>
<summary><b>导师能直接改我的资料吗？</b></summary>

不会。导师的建议以带编号的意见形式保留，你用 `/bb-mentor-feedback` 逐条决定采纳、部分采纳或不采纳，采纳后才会更新档案；意见本身永远保留。
</details>

<details>
<summary><b>怎么升级到新版本？我自己改过的规则会被覆盖吗？</b></summary>

输入 `/bb-sync`。助手会先用大白话讲清楚有哪些变化，你确认后才更新。同步只动工作流文件，并做三方合并：你本地的修改会保留，冲突会逐个问你。本 README 中自动维护的部分会随之刷新，其他部分不受影响。
</details>

<details>
<summary><b>资料能导出吗？不用 AI 工具还能看吗？</b></summary>

所有资料都是普通的 Markdown 文件，在 GitHub 网页上就能直接阅读，也可以用任何编辑器打开，不依赖任何 AI 工具。
</details>

<details>
<summary><b>为什么有的命令必须手动输入？</b></summary>

`/bb-workflow`、`/bb-sync`、`/bb-contribute` 会改动工作流本身或对外提交，为了防止聊天时被误触发，只能由你单独输入命令启动，助手无法自行调用。
</details>

<details>
<summary><b>我对工作流有改进，怎么分享给别人？</b></summary>

先用 `/bb-workflow` 在自己的仓库里改好，再用 `/bb-contribute`：助手会做隐私扫描、只提取工作流相关的改动、生成 PR 文案，你确认后提交给 bragbook。
</details>

<details>
<summary><b>能用英文或其他语言吗？</b></summary>

目前以中文为主，计划支持其他语言。
</details>

## 📚 更多

- 完整使用说明（架构图、角色分工、接入方式）：[与本库版本一致 ↗](https://github.com/{{upstream}}/blob/{{synced}}/BRAGBOOK.md) · [最新版 ↗](https://github.com/{{upstream}}/blob/main/BRAGBOOK.md)
- [bragbook 项目主页 ↗](https://github.com/{{upstream}})
- [`CLAUDE.md`](CLAUDE.md)：全部规则
- [更新日志 ↗](https://github.com/{{upstream}}/blob/main/CHANGELOG.md)：bragbook 的版本变化（你当前的版本见顶部徽章）
- [`data/timeline.md`](data/timeline.md)：我的经历与项目

> 带 ↗ 的链接会打开 bragbook 仓库。
