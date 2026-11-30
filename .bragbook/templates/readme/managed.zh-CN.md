[![Built with bragbook](https://img.shields.io/badge/built%20with-bragbook-4f46e5)](https://github.com/{{upstream}}) [![bragbook version](https://img.shields.io/badge/bragbook-v{{version}}-059669)](https://github.com/{{upstream}}/blob/main/CHANGELOG.md)

> 📒 这个素材库用 **[bragbook ↗](https://github.com/{{upstream}}/blob/main/README.zh-CN.md)** 创建：你随口讲经历，AI 助手帮你整理成清楚的档案，随时可以写成简历要点、绩效自评，将来做个人网站、准备面试也能直接用。

## 怎么用

1. **用 AI 助手打开这个仓库**：推荐网页版 Claude Code（<https://claude.ai/code>，不用下载任何东西），选中这个仓库就行。
2. **直接说**：比如「我在 A 公司做过一个支付项目……」。说得零散、口语化都没关系。
3. **确认**：助手会整理好给你看，有不清楚的地方会问你。你回复「确认」后才会保存。

整理好的内容都在 [`data/`](data/) 里，从 [`data/timeline.md`](data/timeline.md) 开始看最方便。

## 你可以这样说

- 「我有一份旧简历，帮我导入」
- 「帮我记一下：……」：简短的一件事，确认一次就存好
- 「我想说说在某某公司的经历……」
- 「采访我关于某某项目」：助手一次问一个问题，帮你把细节想起来
- 「还差哪些？」：看看哪些信息还没补
- 「把某某项目写成简历要点」「帮我写今年的绩效自评」：用已确认的内容生成，每句都注明出处
- 「看看导师的意见」：逐条处理导师留下的建议

## 放心

- ✍️ **你确认了才保存**，助手也不会编造你没说过的数字和成果。
- 🔒 **默认不公开**。以后做简历、网站时，再由你决定公开哪些内容。
- 🧹 **与简历无关的内容不会记录**，助手每次都会告诉你哪些没记。

## 给导师

1. 请仓库主人在 GitHub 仓库的 **Settings → Collaborators** 中邀请您。
2. 用 AI 助手打开这个仓库，第一句话说：**「我是导师 + 您的名字」**。
3. 然后可以说「先讲讲他的情况」或「我来看看某某经历」。您的意见会带上署名保留在相应位置，由仓库主人确认后再更新进档案。

<details>
<summary><b>❓ 常见问题</b></summary>

**谁能看到我的资料？**
仓库是私有的，只有你和你邀请的人（比如导师）能看到。

**需要花钱吗？**
bragbook 本身免费、开源。你需要一个 GitHub 账号（私有仓库免费）和一个 AI 助手，例如 Claude Code；AI 工具按各自的方式计费。

**助手记错了怎么办？**
直接告诉它哪里不对、应该是什么，它会确认后改过来。

**导师能直接改我的资料吗？**
不会。导师的建议会以意见的形式留在相应位置，采纳与否由你决定，采纳后才会更新。

**不用 AI 工具还能看吗？**
能。所有内容都是普通的 Markdown 文件，在 GitHub 网页上就能直接阅读。

**能用英文吗？**
支持中文和英文；一个素材库只用一种语言，在初始化时选定。规则文件 `CLAUDE.md` 是英文的，但助手照样用你说的语言回复，档案也按素材库的语言写；各命令的中文说明见 `.claude/skills/*/SKILL.zh-CN.md`。

</details>

<details>
<summary><b>⚙️ 高级用法</b></summary>

**命令**：不用记，直接说话也能触发；想更明确时可以输入命令。前缀 `bb` 是 bragbook 的缩写。

| 命令 | 用途 |
|---|---|
| `/bb-record` | 记录，或「采访我」一问一答地挖细节 |
| `/bb-gaps` | 查缺 |
| `/bb-generate` | 生成简历要点、绩效自评（只在对话里给出，不改档案） |
| `/bb-mentor-feedback` | 处理导师意见 |
| `/bb-mentor` | 导师使用：了解情况、审阅并留下意见 |
| `/bb-workflow` | 修改规则、模板等工作流本身 |
| `/bb-sync` | 获取 bragbook 的新版本 |
| `/bb-contribute` | 把你对工作流的改进分享给 bragbook |

**修改规则、同步新版本、分享改进**：`/bb-workflow`、`/bb-sync`、`/bb-contribute` 必须单独发一条以命令开头的消息才会执行，这样聊天时不会被误触发。同步只更新 bragbook 自己的文件，你的资料和你改过的规则都会保留，有冲突会逐个问你。

**其他 AI 工具**：Codex 中把 `/` 换成 `$`；其他工具会读取 [`AGENTS.md`](AGENTS.md)。

**让其他 AI 读取你的资料**：想让 Claude Desktop、Cursor 或简历工具只读地查询你的档案，在电脑终端运行 `npx bragbook-mcp setup`（[bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp)），按提示登录 GitHub、选择这个仓库即可，不需要把仓库克隆到本地。

**目录**：你的内容在 `data/`（档案）、`inbox/`（每次记录的整理稿）、`memory/`（偏好）、`mentor/`（导师意见）。`.bragbook/` 是 bragbook 的脚本和模板，不用打开。

**更多**：[完整使用说明 ↗](https://github.com/{{upstream}}/blob/{{synced}}/BRAGBOOK.zh-CN.md)（与你的版本一致；[最新版 ↗](https://github.com/{{upstream}}/blob/main/BRAGBOOK.zh-CN.md)）· [全部规则](CLAUDE.md) · [更新日志 ↗](https://github.com/{{upstream}}/blob/main/CHANGELOG.md)

</details>
