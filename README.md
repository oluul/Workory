# bragbook

**English** · [简体中文](README.zh-CN.md)

**Your AI forgets. Your career shouldn't.**

Turn everyday work into resume bullets, performance self-reviews, and a career library you own.

Open source · Works with your AI assistant · Private by default

**[Try in 2 minutes →](TRY.md)** · **[Get started →](#get-started)**

## See it in action

A fictional example: the person, company and facts are made up. Full walkthrough: [examples/en/before-after.md](examples/en/before-after.md).

<!-- Demo GIF (45–60 s, recorded from a real run) goes here; see TODOs.md. -->

**Before**: the user types one casual line: "I worked on moving our shipment tracking from nightly batches to real time."

**Interview**: the assistant asks two follow-up questions.

> **What were you personally responsible for, and what did the rest of the team do?**
> Backend engineer, five of us, January to September 2023. I designed the event schema and built the ingestion service that turns carrier updates into events, and made the consumer handle duplicates and out-of-order updates. Python and Kafka.
>
> **What changed after launch, and how do you know?**
> On our ops dashboard, the median delay to what customers see went from about 18 hours to under 5 minutes in the first month. An internal support report says "where is my shipment" tickets fell by about 30% the next quarter.

**After**: a draft resume bullet.

> Designed the event schema and built the ingestion service for a real-time shipment-tracking pipeline (Python, Kafka; 5-person team, 2023), handling duplicate and out-of-order carrier updates; the pipeline cut the median delay for customer-visible status from about 18 hours to under 5 minutes.

No invented metrics: only what the user said. The latency result is credited to the pipeline, not to the user alone, and the internal ticket figure is flagged and left out until the user says it can be shared.

**Missing evidence**: how many carriers send updates through the pipeline; whether the support-ticket figure can be used outside the company.

## Try in 2 minutes

No install and no repository, only an AI assistant you already use (Claude, ChatGPT, Gemini, …). Copy the prompt in **[TRY.md](TRY.md)** into a new chat and describe one piece of your work. You get a draft resume bullet, the facts you stated and the evidence still missing. Two minutes is the aim, not a guarantee: it depends on the model and how much you write.

## What you can do

| You say | What happens |
|---|---|
| "Note this down: …" | **Quick capture**: one draft, one confirmation, saved; missing details stay as open questions |
| "Interview me about project X" | **Interview**: one question at a time on contribution, decisions, challenges, impact and evidence |
| "Import my old resume" / paste a `bragbook handoff` block from TRY | **Import**: only the facts are taken, shown once for confirmation, re-imports merge |
| "Write resume bullets for project X" | **Resume bullets**: 1–3 bullets from confirmed facts, each claim with its source |
| "Write my self-review for this year" | **Performance self-review** for one project or a time range |
| "What's still missing?" | **Gap check**: lists missing details, each with a question you can answer |

Generated text appears only in the chat; nothing is written to your records until you confirm. Mentor review, sync and MCP access are under [Advanced](#advanced).

**Planned, not available yet** (see [TODOs.md](TODOs.md)): resumes tailored to a job description, PDF layout, a personal website, STAR interview stories and more.

## How it works

1. **Capture**: describe your work in your own words, however rough, or paste an old resume.
2. **Explore**: the assistant asks the follow-up questions that matter: what you personally did, key decisions, impact, evidence.
3. **Generate**: it writes resume bullets or a performance self-review from the facts you confirmed, citing where each claim comes from.
4. **Remember**: confirmed facts are saved as Markdown in your own private Git repository, ready to reuse next time.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="How bragbook works: you talk, the AI assistant organizes it and saves it to your private repository after you confirm; a mentor can leave comments; bragbook provides the rules and templates, gets updates and shares improvements" width="860"></picture></p>

The AI assistant is your assistant, a private GitHub repository is your career library, and bragbook is the assistant's handbook. It asks the way an experienced career coach would, one step at a time, so even a muddled start ends up as a clear account.

## Why bragbook

- **Interview first, not rewriting**: it asks what you did, why and what changed, instead of polishing whatever you typed.
- **Facts, not fiction**: nothing is saved until you confirm it, and it is instructed not to invent numbers, technologies or results. Missing evidence is marked as missing, and it tells you what it left out.
- **Capture once, reuse everywhere**: one record feeds resume bullets, self-reviews and, later, other outputs.
- **You own the data**: plain Markdown in a Git repository you own. Take it with you when you change jobs.
- **Agent-native**: works inside the AI coding assistants you already use; no separate app.

<details>
<summary><b>Why a brag document, not just a resume?</b></summary>

bragbook is named after the "brag document": a running record of what you got done, ready for resumes, reviews and interviews.

| | Resume | Brag document |
|---|---|---|
| What it is | A finished product: one or two pages with only the best points | Raw material: everything you did, with context, data and the reasons behind decisions |
| When you write it | When you need it, from memory | Along the way, right after the work, while you remember it best |
| For a new situation | Rewrite it, sometimes from scratch | Pick and reorganize from it |

With only a resume, the trouble comes when you need to change it:

- **Applying for a specific role**: the job description stresses experience you cut from the last version to save space, and you no longer remember the scale or the numbers.
- **Promotion case or performance review**: you need to show what you achieved and its impact, but the hard problem you solved six months ago is now a vague memory.
- **Interview follow-ups**: "Why did you design it that way? What else did you consider?" One line on a resume can't answer that.

The more experience you have, the more detail you forget, and every resume rewrite means remembering it all again. A brag document reverses this: collect the raw material along the way, then pick what fits each occasion. bragbook makes it easier: you talk, and the assistant organizes and asks about what's missing.

</details>

<details>
<summary><b>Compared with other tools</b></summary>

bragbook doesn't replace these tools; it is more like the source material behind them.

| Tool | Good at | How bragbook differs |
|---|---|---|
| Resume templates, online resume builders | A good-looking resume, fast | Handles what to write, not layout: built up over time, so there's no last-minute recall |
| Notes / knowledge bases (Notion, Obsidian, …) | Anything, in any form | Career content only; the assistant asks for details, keeps a fixed structure, and flags gaps and content not to make public. The cost: less freedom than a notes app |
| Asking an AI chat to write your resume | One-off and quick | Content lives in your own private repository and builds up; a new session doesn't need the story again; saved only after you confirm; the assistant is instructed not to invent anything |
| Profiles on job sites and professional networks | Public, easy to be found | A private, complete source that can go into detail; decide later, item by item, what to make public |
| Your company's performance system, weekly reports | Fit the company's process | Belongs to you and goes with you when you change jobs |

</details>

<details>
<summary><b>Who it's for</b></summary>

- People with a few years of experience and many projects who have started to forget early details, especially before a job change, a promotion case or a performance review.
- People comfortable with GitHub and an AI coding assistant. Developers will find it easiest; non-developers can use Claude Code on the web, though GitHub takes some getting used to.

**Not a good fit** if you want a formatted resume right now (today it writes bullets and self-reviews to copy into your own resume), don't want to use GitHub, or need several people editing the same material.

</details>

## Get started

To keep a long-term record, set up your own private career library ([INSTALL.md](INSTALL.md)).

### Easiest: hand it to your AI assistant

Open an AI coding assistant on your computer (Claude Code, Codex, …) and send:

```text
BragBook: please follow https://raw.githubusercontent.com/oluul/bragbook/main/INSTALL.md to set up my career data source.
```

It does the rest: checks your tools, creates a **private** repository under your GitHub account and initializes it. You only need to authorize GitHub in the browser if you aren't logged in, confirm the account and repository name, and answer a few questions (such as what to call you). The assistant replies in your language; during setup you choose whether your library is stored in English or Chinese.

### On the web: nothing to install

1. Open [create a repository from the template](https://github.com/new?template_name=bragbook&template_owner=oluul), set visibility to **Private**, and click **Create repository**.
   > ⚠️ Don't fork: a fork of a public repository is public too.
2. Open Claude Code on the web (<https://claude.ai/code>) and pick the new repository.
3. Say "set up": the assistant confirms your library's language (English or Chinese), asks what to call you and creates the folders.

Once set up, start describing your work, or say "I have an old resume, import it for me".

## Compatible AI assistants

- **To keep a library**: an AI coding assistant that can read and write files in your repository, such as Claude Code or Codex.
- **To try it**: a plain chat window (ChatGPT, Claude, Gemini, …) can run the [TRY](TRY.md) interview, but it can't maintain the library: it can't write to your repository or run the check script.
- Output quality depends on the model you use.

## Your data. Your repository. Your AI.

- Your records are plain Markdown files in a Git repository you own (a private GitHub repository is recommended). Every change is in the history and can be undone.
- bragbook has no server or hosted database of its own and collects no data. It is rules, templates and scripts that use only the Python standard library.
- The AI assistant you choose and the place you store the repository (such as GitHub) process your content under their own data policies. Check them; bragbook can't promise absolute privacy.
- Your employer's confidentiality rules still apply. The assistant marks likely-sensitive content (internal figures, client names, colleagues' names) as private, but you decide what is safe to record.
- Everything defaults to private (`visibility: private`); you decide item by item what can be made public later.

Why it's built this way: see [the guide](BRAGBOOK.md#9-why-its-built-this-way).

## Advanced

<details>
<summary><b>Mentor review</b></summary>

A mentor or career coach you invite to your private repository opens a session with "I'm mentor <name>" (in English or Chinese). The assistant gives them an overview, and they read your records and leave comments next to the text: questions, suggestions, rewrites, notes. Comments are never deleted, and your records change only after you accept. Say "show me my mentor's comments" to go through them one by one. Details: [the guide, section 5](BRAGBOOK.md#5-for-mentors).

</details>

<details>
<summary><b>Sync: get new bragbook versions</b></summary>

Send `/bb-sync` as its own message to get new bragbook versions while keeping your own rule edits; any conflict is put to you one at a time. `/bb-workflow` changes the rules in your library, and `/bb-contribute` shares a general improvement back as a pull request. Only bragbook's own files are synced or shared; your records stay in your repository. Details: [the guide, section 7](BRAGBOOK.md#7-updating-and-sharing-improvements).

</details>

<details>
<summary><b>Commands</b></summary>

Plain language works; type a command when you want to be explicit. `bb` is short for bragbook.

| Command | Purpose |
|---|---|
| `/bb-record` · `/bb-gaps` | Record (including interviews), gap check |
| `/bb-generate` | Resume bullets, performance self-review |
| `/bb-mentor` · `/bb-mentor-feedback` | Mentor overview and review; handle mentor comments |
| `/bb-setup` | Initialize |
| `/bb-workflow` · `/bb-sync` · `/bb-contribute` | Change the rules, get new versions, share improvements (send each as its own message starting with the command) |

</details>

<details>
<summary><b>Let other AI tools read your library (bragbook-mcp)</b></summary>

[bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp) is a companion read-only MCP[^mcp] server. It lets Claude Desktop, Cursor and similar tools query your records (timeline, projects, full-text search) straight from GitHub, without copying files into the chat; it never changes your repository. Run `npx bragbook-mcp setup` once in a terminal, log in with GitHub, choose your library and an access level (`full` for everything, `public` for `public-ok` content only), then paste the configuration it prints into your AI tool. Details: [the guide, section 6](BRAGBOOK.md#6-letting-other-ai-tools-read-it-bragbook-mcp).

</details>

## Docs

- [BRAGBOOK.md](BRAGBOOK.md): the full user guide: diagrams, what's in the repository, what to say, mentors, MCP, updates, your library's language.
- Examples: [examples/en/](examples/en/README.md), a fictional sample library in English, with the [before / after walkthrough](examples/en/before-after.md); a Chinese sample with a different fictional person in [examples/zh-CN/](examples/zh-CN/README.md).
- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute and how the workflow files, sync and contribution work.
- Roadmap: [TODOs.md](TODOs.md). Version history: [CHANGELOG.md](CHANGELOG.md).
- License: [MIT](LICENSE).

[^mcp]: Model Context Protocol: <https://modelcontextprotocol.io>
