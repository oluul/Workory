# Workory

[English](README.md) · **简体中文**

**AI 会忘，你的职业经历不该被忘。**

把日常工作变成简历要点、绩效自评，和一份属于你自己的职业素材库。

开源 · 配合你在用的 AI 助手 · 默认私有

**[两分钟试用 →](TRY.zh-CN.md)** · **[开始使用 →](#开始使用)**

## 看看效果

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/workflow.zh-CN.dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/workflow.zh-CN.light.svg">
  <img src=".github/assets/workflow.zh-CN.light.svg" alt="虚构物流追踪案例：讲述工作、回答访谈问题、生成简历草稿，并在私有职业素材库中复用确认后的事实。">
</picture>

虚构案例。[阅读物流案例的英文完整过程](examples/en/before-after.md)。

<details>
<summary>阅读另一则独立的中文文字案例</summary>

下面的组件库案例与上方物流案例彼此独立。[阅读中文完整过程](examples/zh-CN/before-after.md)。

**之前**：用户随口说了一句：“我做过一个 React 组件库，支持主题切换。”

**追问**：助手问了两个问题。

> **你本人具体负责什么？团队其他人做了什么？** 前端工程师，4 人团队，2023 年 3 月到 12 月；我是核心开发之一，负责表单、表格组件和主题定制方案，用 React 和 TypeScript。
>
> **主题切换背后最关键的决定是什么？为什么？** 选了 CSS 变量而不是 CSS-in-JS 主题对象，因为运行时切换不用重新渲染。

**之后**：一条简历要点草稿。

> 在 4 人设计系统团队中担任核心开发（2023-03 至 2023-12），负责 React + TypeScript 组件库中的表单、表格组件与主题定制方案；团队选用 CSS 变量而非 CSS-in-JS 主题对象实现主题，运行时切换无需重新渲染。

草稿只用了用户给出的团队人数和项目时间，未补造量化成果；“选 CSS 变量”是团队决策，不算到用户一个人头上。

**还缺的证据**：有多少条产品线或团队接入了组件库；有没有效率数据，比如页面开发时间前后对比。

</details>

## 两分钟试用

把[试用提示词](TRY.zh-CN.md)复制到任意 AI 对话，讲一件做过的工作。你会拿到一条简历要点草稿、你说过的事实和还缺的证据。不用安装，你决定保存之前什么都不会保存。请避免输入保密细节；AI 服务商会按它自己的数据政策处理对话。

## 能做什么

| 你说 | Workory 会 |
|---|---|
| 「帮我记一下：……」 | 确认一次，就把这项成果记下来 |
| 「采访我关于某某项目」 | 一次一个问题，问你的贡献、决策和影响 |
| 「我有一份旧简历，帮我导入」 | 用你已有的事实建起职业素材库 |
| 「把某某项目写成简历要点」 | 用已确认的事实写 1～3 条，每条注明来源 |
| 「帮我写今年的绩效自评」 | 用同一份事实写绩效自评 |
| 「还差哪些？」 | 列出最值得补的几条细节和证据 |

试用的结果可以把 `workory handoff` 交接块粘贴进素材库来保存。计划中、尚未提供：STAR 面试故事、按岗位描述定制、PDF 简历（[路线图](TODOs.md)）。

## 为什么用 Workory

- **先访谈，不只是改写。** 它会问你做了什么、为什么重要、带来了什么变化。
- **只写事实。** 草稿只用你说过或确认过的事实；缺的证据会标出来，绝不编造。
- **记一次，到处用。** 同一份记录用来写简历要点和绩效自评。
- **数据归你。** 普通的 Markdown，存在你自己的 Git 仓库里，由你已经在用的 AI 编程助手维护。不需要单独的 App 或账号。

最适合有几年工作经验、在用 Claude Code、Codex 等助手的开发者。[适合谁，和其他工具比](workory.zh-CN.md#十常见问题)。

## 开始使用

**A. 不安装，先试用**：[TRY.zh-CN.md](TRY.zh-CN.md)。

**B. 建自己的职业素材库。** 打开 AI 编程助手，发送：

```text
按这个说明帮我建好私有的 Workory 职业素材库：https://raw.githubusercontent.com/oluul/Workory/main/INSTALL.md
```

它会先只读检查自己实际有哪些 GitHub 工具，不会向你要 token；然后在你的 GitHub 账号下建一个**私有**仓库，并请你确认账号、仓库名、怎么称呼你，以及素材库用中文还是英文记录。

- **在电脑上**（Codex 或 Claude Code）：用电脑上已经能用的方式，通常是 GitHub CLI 登录；不需要 GitHub App。
- **[网页版 Codex](https://chatgpt.com/codex)**：新建任务时选 **Work in › Cloud › Select environment › Create environment**，按提示 **Connect GitHub**。看不到你的仓库时，先核对连接的是哪个 GitHub 账号，刷新，并选对环境和仓库；还没有仓库就先不选仓库开始。只有确认 Codex 的 GitHub App 没覆盖这个仓库时，才给它[授权这个 App](https://github.com/apps/chatgpt-codex-connector/installations/select_target)，再回到 Codex。
- **[网页版 Claude Code](https://claude.ai/code)**：打开后 **Sign in with GitHub**。看不到你的仓库时，先核对连接的是哪个 GitHub 账号，新开会话刷新，并选对仓库；还没有仓库就选 **No repository**。只有确认 Claude 的 GitHub App 没覆盖这个仓库时，才给它[安装这个 App](https://github.com/apps/claude/installations/new)，再回到 claude.ai/code。

需要先有仓库、助手又建不了时，[从模板新建仓库](https://github.com/new?template_owner=oluul&template_name=Workory&owner=@me&name=career-library&visibility=private)，可见性选 **Private**（不要 fork：公开仓库的 fork 也是公开的）。在网页版里，会话无法核实仓库是私有时，初始化会在写入前停下；网页版 Claude Code 目前还核实不了，请回到电脑上完成初始化。

之后就可以说「我有一份旧简历，帮我导入」或「采访我关于某个项目」。

## 隐私与数据归属

- 你的资料是存在你自己仓库里的 Markdown 文件。Workory 没有服务器或数据库，不收集任何数据。
- 你选用的 AI 服务商和 Git 托管服务（如 GitHub）仍会按各自的政策处理内容；公司的保密要求同样适用。
- 一切默认不公开（`visibility: private`），生成材料时会标出对外使用前要检查的内容。这些标记只是标签，不是访问控制：你给了仓库权限的人能看到全部内容，包括 Git 历史。

## 文档

- [使用说明](workory.zh-CN.md)：记录、生成、隐私、导师审阅、升级、常见问题。
- 进阶：[导师审阅](workory.zh-CN.md#五给导师) · [升级与自定义工作流](workory.zh-CN.md#七升级与分享改进) · [命令](workory.zh-CN.md#四给用户) · MCP 读取（计划中，[状态](workory.zh-CN.md#六让其他-ai-读取workory-mcp)）。
- 示例：[中文示例库](examples/zh-CN/README.md) · [英文示例库](examples/en/README.md)。
- [参与贡献](CONTRIBUTING.md) · [路线图](TODOs.md) · [版本变化](CHANGELOG.md) · [MIT 许可证](LICENSE)。
