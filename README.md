# Workory

**English** · [简体中文](README.zh-CN.md)

**Your AI forgets. Your career shouldn't.**

Turn everyday work into resume bullets, performance self-reviews, and a career library you own.

Open source · Works with your AI assistant · Private by default

**[Try in 2 minutes →](TRY.md)** · **[Get started →](#get-started)**

## See it in action

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/workflow.en.dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/workflow.en.light.svg">
  <img src=".github/assets/workflow.en.light.svg" alt="Fictional shipment-tracking example: describe work, answer interview questions, draft a resume bullet, and reuse confirmed facts in a private career library.">
</picture>

Fictional example. [Read the full walkthrough](examples/en/before-after.md).

<details>
<summary>Read the text example</summary>

**Before**: the user types one casual line: "I worked on moving our shipment tracking from nightly batches to real time."

**Interview**: the assistant asks two follow-up questions.

> **What were you personally responsible for, and what did the rest of the team do?** Backend engineer, team of five, Jan–Sep 2023; I designed the event schema, built the ingestion service and made the consumer handle duplicate and out-of-order updates (Python, Kafka).
>
> **What changed after launch, and how do you know?** The ops dashboard shows the median delay to customer-visible status fell from about 18 hours to under 5 minutes; an internal support report gives a ticket figure too.

**After**: a draft resume bullet.

> Designed the event schema and built the ingestion service for real-time shipment tracking, helping the team cut median customer-visible status delay from about 18 hours to under 5 minutes.

Only what the user said: the latency result is credited to the pipeline, and the internal ticket figure is flagged and left out.

**Missing evidence**: how many carriers send updates; whether the ticket figure can be shared outside the company.

</details>

## Try in 2 minutes

Copy [the prompt](TRY.md) into any AI chat and describe one piece of work. You get a draft bullet, the facts you stated and the evidence still missing. Nothing to install, and nothing is saved until you choose to. Avoid confidential details; your AI provider handles the chat under its own data policy.

## What you can do

| You say | Workory does |
|---|---|
| "Note this down: …" | Captures an achievement after one confirmation |
| "Interview me about project X" | Asks one question at a time about your contribution, decisions and impact |
| "Import my old resume" | Builds your career library from facts you already have |
| "Write resume bullets for project X" | Drafts 1–3 bullets from confirmed facts, each with its source |
| "Write my self-review for this year" | Reuses the same facts for a performance self-review |
| "What's still missing?" | Lists the few details and evidence worth adding |

A trial result is saved by pasting its `workory handoff` block into your library. Planned, not available yet: STAR interview stories, job-description tailoring, PDF resumes ([roadmap](TODOs.md)).

## Why Workory

- **Interview, not just rewriting.** It asks what you did, why it mattered and what changed.
- **Facts, not fiction.** Drafts use only facts you stated or confirmed; missing evidence is flagged, never filled in.
- **Capture once, reuse everywhere.** The same records feed resume bullets and self-reviews.
- **Your career, your data.** Plain Markdown in a Git repository you own, maintained by the AI coding assistant you already use. No separate app or account.

Best for developers with a few years of work behind them who use Claude Code, Codex or a similar assistant. [Who it's for, and how it compares](workory.md#10-questions-and-answers).

## Get started

**A. Try without installing**: [TRY.md](TRY.md).

**B. Create your career library.** Open an AI coding assistant (Claude Code or Codex, on your computer or on the web) and send:

```text
Set up my private Workory career library by following: https://raw.githubusercontent.com/oluul/Workory/main/INSTALL.md
First check read-only whether you are local or cloud Codex / Claude Code and what GitHub access really works; never ask me for a token. If GitHub access is missing or unverified, first show me this platform's GitHub App link here and wait for "done": Codex cloud https://github.com/apps/chatgpt-codex-connector/installations/select_target ; Claude Code on the web https://github.com/apps/claude/installations/new . Only if GitHub is connected and you cannot create a private repository, show me https://github.com/new?template_owner=oluul&template_name=Workory&owner=@me&name=career-library&visibility=private .
```

It checks your tools, creates a **private** repository under your GitHub account, and asks you to confirm the account, the repository name, what to call you and whether to keep records in English or Chinese.

On the web (Codex cloud or Claude Code on the web), first authorize the [Codex](https://github.com/apps/chatgpt-codex-connector/installations/select_target) or [Claude](https://github.com/apps/claude/installations/new) GitHub App for only the repositories you need. If the assistant then can't create the repository, [create it from the template](https://github.com/new?template_owner=oluul&template_name=Workory&owner=@me&name=career-library&visibility=private) with visibility **Private** (don't fork: a fork of a public repository is public), add it to the App, open it in a new session, and send the sentence above. Setup still stops if the session can't verify that the repository is private.

Then say "Import my old resume" or "Interview me about a project".

## Privacy & ownership

- Your records are Markdown files in your own repository. Workory has no server or database and collects nothing.
- Your AI provider and your Git host (such as GitHub) still process the content under their own policies, and your employer's confidentiality rules still apply.
- Everything is private by default (`visibility: private`); generated materials flag what needs checking before you share them. These markers are labels, not access control: anyone you give access to the repository can read all of it, including its Git history.

## Documentation

- [User guide](workory.md): recording, generating, privacy, mentor review, updates, FAQ.
- Advanced: [mentor review](workory.md#5-for-mentors) · [updating and customizing the workflow](workory.md#7-updating-and-sharing-improvements) · [commands](workory.md#4-for-users) · MCP access (planned, [status](workory.md#6-letting-other-ai-tools-read-it-workory-mcp)).
- Examples: [English sample library](examples/en/README.md) · [Chinese sample library](examples/zh-CN/README.md).
- [Contributing](CONTRIBUTING.md) · [Roadmap](TODOs.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE).
