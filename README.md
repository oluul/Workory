# bragbook

**English** · [简体中文](README.zh-CN.md)

**Your AI forgets. Your career shouldn't.**

An open-source career memory for AI agents. Turn everyday work into meaningful career achievements and keep a private, reusable record of your experience.

## Before / After

A fictional example from [examples/en/before-after.md](examples/en/before-after.md): one casual description, two follow-up questions, one draft bullet.

| Before: what the user typed | After: draft resume bullet |
|---|---|
| "I worked on moving our shipment tracking from nightly batches to real time." | Designed the event schema and built the ingestion service for a real-time shipment-tracking pipeline (Python, Kafka; 5-person team, 2023), handling duplicate and out-of-order carrier updates; the pipeline cut the median delay for customer-visible status from about 18 hours to under 5 minutes. |

The follow-up questions found what this person built and kept the pipeline's result apart from their own work. The only numbers are the ones the user gave; an internal support figure was flagged and left out. The person, company and facts are made up.

## Try in 2 minutes

No bragbook install and no repository needed, only an AI assistant you already use (Claude, ChatGPT, Gemini, …). Copy the prompt in **[TRY.md](TRY.md)** into a new chat and describe one piece of your work. You get a draft resume bullet, the facts you stated and the evidence still missing. Two minutes is the aim, not a guarantee: it depends on the model and how much you write.

## How it works

1. **Capture**: describe your work in your own words, however rough, or paste an old resume.
2. **Explore**: the assistant asks the follow-up questions that matter: what you personally did, key decisions, impact, evidence.
3. **Generate**: it writes resume bullets or a performance self-review from the facts you confirmed, citing where each claim comes from.
4. **Remember**: confirmed facts are saved as Markdown in your own private Git repository, ready to reuse next time.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="How bragbook works: you talk, the AI assistant organizes it and saves it to your private repository after you confirm; a mentor can leave comments; bragbook provides the rules and templates, gets updates and shares improvements" width="860"></picture></p>

Think of it this way: **the AI assistant is your assistant, a private GitHub repository is your database (your career library), and bragbook is the assistant's handbook.** Many people struggle to describe their own work, and that is normal. The assistant asks like an experienced career coach would, one step at a time: what was the context, what did you do, what happened, why did you do it that way. Even a muddled start gets guided to a clear account, which is then saved to your repository.

## What you can do today

| You say | What happens |
|---|---|
| "Note this down: …" | **Quick capture**: one draft, one confirmation, saved; missing details stay as open questions |
| "Interview me about project X" | **Interview**: one question at a time on contribution, decisions, challenges, impact and evidence |
| "Import my old resume" / paste a `bragbook handoff` block from TRY | **Import**: only the facts are taken, shown once for confirmation, re-imports merge |
| "Write resume bullets for project X" | **Resume bullets**: 1–3 bullets from confirmed facts, each claim with its source |
| "Write my self-review for this year" | **Performance self-review** for one project or a time range |
| "What's still missing?" | **Gap check**: lists missing details, each with a question you can answer |
| A mentor opens with "I'm mentor <name>" (in English or Chinese) | **Mentor review**: the mentor reads and leaves comments; you decide what to accept |
| Run `npx bragbook-mcp setup` | **Read-only MCP access** for Claude Desktop, Cursor and similar tools |
| `/bb-sync` | **Sync**: get new bragbook versions while keeping your own rule edits |

Generated text appears only in the chat; nothing is written to your records until you confirm.

**Planned, not available yet** (see [TODOs.md](TODOs.md)): resumes tailored to a job description, PDF layout with Typst templates, tracking resume link clicks, a personal website, STAR interview stories, a Claude Code plugin, and remote MCP access for claude.ai, ChatGPT and other hosted tools.

## What makes it different

- **Interview, not just rewriting**: it asks what you did, why and what changed, instead of polishing whatever you typed.
- **Facts, not fiction**: nothing is saved until you confirm it, and it is instructed not to invent numbers, technologies or results. Missing evidence is marked as missing, and it skips anything irrelevant, telling you what it left out.
- **Capture once, reuse everywhere**: one record feeds resume bullets, self-reviews and, later, other outputs.
- **User-owned data**: plain Markdown in a Git repository you own. Take it with you when you change jobs.
- **Agent-native**: works inside the AI coding assistants you already use (Claude Code, Codex and others); no separate app.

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
<summary><b>Who it's for</b></summary>

- People with a few years of experience and many projects, who have started to forget early details.
- People changing jobs soon, preparing a promotion case or writing a performance review.
- People with a mentor or career coach willing to review their material.
- People comfortable with GitHub and an AI coding assistant such as Claude Code. Developers will find it easiest; non-developers can use Claude Code on the web, but the first time needs some getting used to GitHub.

**Typical use**: when a project ships, a hard problem is solved or a good result comes in, tell the assistant in a sentence or two; before a job change, have it interview you to fill in one role; ask a mentor to review it and help with positioning and wording.

**Not a good fit if you**:

- want a formatted resume right now: today bragbook writes resume bullets and self-reviews for you to copy into your own resume; full resumes from a job description and PDF layout are planned (see [TODOs.md](TODOs.md));
- don't want to use GitHub, or have no AI coding assistant available;
- need several people editing the same material as a team.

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

## Get started

The [no-install try](TRY.md) gives you a draft in one chat. To keep a long-term record, set up your own private career library with [INSTALL.md](INSTALL.md).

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

Once set up, start describing your work, or say "I have an old resume, import it for me". After that you can say: "interview me about project X", "what's still missing?", "write resume bullets for project X", "write my self-review for this year", "show me my mentor's comments". The full guide is [BRAGBOOK.md](BRAGBOOK.md); examples are in [examples/](examples/).

### Which AI assistant?

No hard requirement: any AI coding assistant that can read and write a GitHub repository works, such as Claude Code or Codex.

A ChatGPT chat window alone isn't enough: it can mostly only read a repository, and can't write to it or run the check script. Paid ChatGPT accounts include Codex, which works.

Pick a strong model. It has to make sense of scattered remarks, ask the right follow-ups and refuse to make things up. It's your career; the stronger model is worth the small extra cost.

Recommended as of November 2026: **Claude Opus 5.5** with reasoning effort **medium**; in Codex, a model of the same level.

<details>
<summary><b>Commands (optional)</b></summary>

Plain language works; type a command when you want to be explicit. `bb` is short for bragbook.

| Command | Purpose |
|---|---|
| `/bb-record` · `/bb-gaps` | Record (including interviews), gap check |
| `/bb-generate` | Resume bullets, performance self-review |
| `/bb-mentor` · `/bb-mentor-feedback` | Mentor overview and review; handle mentor comments |
| `/bb-setup` | Initialize |
| `/bb-workflow` · `/bb-sync` · `/bb-contribute` | Change the rules, get new versions, share improvements (send each as its own message starting with the command) |

</details>

## Your data. Your repository. Your AI.

- Your records are plain Markdown files in a Git repository you own (a private GitHub repository is recommended). Every change is in the history and can be undone.
- bragbook has no server or hosted database of its own and collects no data. It is rules, templates and scripts that use only the Python standard library.
- The AI assistant you choose and the place you store the repository (such as GitHub) process your content under their own data policies. Check them; bragbook can't promise absolute privacy.
- Your employer's confidentiality rules still apply. The assistant marks likely-sensitive content (internal figures, client names, colleagues' names) as private, but you decide what is safe to record.
- Everything defaults to private (`visibility: private`); you decide item by item what can be made public later.

<details>
<summary><b>Why it's built this way</b></summary>

| Choice | Reason |
|---|---|
| A private GitHub repository for storage | Free and private: only you and the people you invite (such as a mentor) can see it; every change is recorded and can be rolled back |
| Existing AI coding assistants (Claude Code, Codex, …) | They can already read and write repositories, so bragbook needs no app of its own and isn't tied to one vendor. The quality of the results depends on the AI tool you use |
| Everything in Markdown | You and the AI can both read it directly, with no special software; take it anywhere |
| Scripts use only the Python standard library | Nothing to install, and no risk from third-party code |

**Small on purpose**: to keep your data as safe as possible, bragbook does only the core job and keeps features few.

</details>

## Docs

- [BRAGBOOK.md](BRAGBOOK.md): the full guide: more diagrams (how one note becomes a record, roles, updates and sharing), opening your repository, what to say, mentors, MCP, updates, your library's language.
- Data structure: [BRAGBOOK.md](BRAGBOOK.md), first section (what's in the repository) and [CLAUDE.md](CLAUDE.md) sections 3–5 (folder map, file format, visibility).
- Architecture: [CONTRIBUTING.md](CONTRIBUTING.md) (how the workflow files, sync and contribution work).
- Examples: [examples/en/](examples/en/README.md), a fictional sample library in English; [before / after walkthrough](examples/en/before-after.md). A Chinese sample with a different fictional person is in [examples/zh-CN/](examples/zh-CN/README.md).
- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute, including how maintainers and AI assistants work in this repository.
- [CHANGELOG.md](CHANGELOG.md): version history. [TODOs.md](TODOs.md): plans.

<details>
<summary><b>Let other AI tools read your library (bragbook-mcp)</b></summary>

[bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp) is a companion read-only MCP[^mcp] server. It lets Claude Desktop, Cursor and similar tools query your records directly (timeline, projects, full-text search) without copying files into the chat. It only reads; it never changes your repository.

Run once in a terminal:

```bash
npx bragbook-mcp setup
```

Log in with GitHub, choose your career library, then choose an access level:
- `full`: everything, for your own assistant.
- `public`: only content marked `public-ok`, with private passages removed.

Then paste the configuration it prints into your AI tool, for example in Claude Code: `claude mcp add bragbook -- npx -y bragbook-mcp`.

It reads straight from GitHub, so you don't need a local clone, and it always sees the latest content. Remote use from claude.ai on the web, ChatGPT and similar is planned.

</details>

## License

[MIT](LICENSE)

[^mcp]: Model Context Protocol: <https://modelcontextprotocol.io>
