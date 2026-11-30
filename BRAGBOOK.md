# bragbook guide

**English** · [简体中文](BRAGBOOK.zh-CN.md)

bragbook is a workflow for keeping a **private career library** with an AI assistant: you describe your work, the assistant organizes it into structured Markdown, a career mentor can read, ask questions and leave comments, and at any time you can turn it into resume bullets and a performance self-review. Full resumes and a personal website are planned.

The `README.md` of every career library is a one-page quick guide (quick start, commands, rules at a glance, for mentors, FAQ) maintained by bragbook; this file is the fuller reference.

This file is maintained only in bragbook upstream and is not copied into career libraries; each library's README links with ↗ to the version of this guide that matches it. The full rules are in [`CLAUDE.md`](CLAUDE.md) (one English copy shared by every library), every fixed string in English and Chinese is in [`.bragbook/vocabulary.md`](.bragbook/vocabulary.md), the library's language is explained in section 8, and personal settings live in each library's `.bragbook/config.md`.

---

## At a glance

### How it fits together

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="How bragbook works: you talk, the AI assistant organizes it and saves it to your private repository after you confirm; a mentor can leave comments; bragbook provides the rules and templates, gets updates and shares improvements" width="860"></picture></p>

### The journey of one note

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/journey-dark.svg"><img src=".github/assets/journey.svg" alt="The journey of one note: you record, a mentor suggests, you decide" width="860"></picture></p>

### Who does what

| | 🧑‍💻 User | 🎓 Mentor | 🤖 AI assistant |
|---|---|---|---|
| **Does** | Describes the work, answers follow-up questions, confirms content, decides whether to accept mentor comments | Reads, asks questions, suggests changes, advises on resume direction | Organizes, asks follow-ups, writes after confirmation; puts the mentor's ideas into clear comments |
| **Records** | Updated only after confirmation | Takes part through comments; records change after the user confirms | Writes only after confirmation |
| **First sentence** | Just start talking | **"I'm mentor + your name"** (or 「我是导师 + 名字」) | — |

**How it works together: you describe and confirm your own experience, your mentor's experience helps you see it more clearly and write it better, and the assistant records both sides accurately.**

---

## 1. What's in the repository

```
README.md      home page: quick guide + your own content
data/          organized records: jobs, projects, skills, timeline… (start with data/timeline.md)
inbox/         the confirmed notes from each session
memory/        your preferences (not resume content)
mentor/        your mentor's comments
CLAUDE.md      rules for the AI assistant (English); AGENTS.md for other AI tools
.bragbook/     bragbook's scripts, templates (in English and Chinese), vocabulary and your personal config; no need to open it
```

`visibility` at the top of a file says whether it can be made public: `private` (default), `public-ok`, or `ask` (decide later). Passages wrapped in `<!-- private: note -->` … `<!-- /private -->` are private too.

## 2. Getting started

**One-line install**: in an AI coding assistant on your computer (Claude Code, Codex and so on), send "BragBook: please follow https://raw.githubusercontent.com/oluul/bragbook/main/INSTALL.md to set up my career data source." The assistant follows [`INSTALL.md`](INSTALL.md) to create a private repository and initialize it; you only log in to GitHub, confirm and answer a few questions.

**Manual install** (for example, if you only use the web):

1. Open the [bragbook](https://github.com/oluul/bragbook) repository, click **Use this template** and create a **private** repository. (Don't fork: a fork of a public repository is public too.)
2. Open the new repository with an AI assistant and say "set up" (or 「初始化」). The assistant first confirms whether your library will be in English or Chinese, then asks what to call you, creates the folders and connects to bragbook.
3. Start describing your work, or say "I have an old resume, import it for me".

## 3. Opening the repository

**Preparation (once)**: the repository owner invites the mentor under **Settings → Collaborators** in the GitHub repository, and installs the Claude app for this repository at <https://github.com/apps/claude>.

| Way | How |
|---|---|
| **Claude Code on the web (recommended)** | Log in at <https://claude.ai>, connect GitHub at <https://claude.ai/connect-github>, then open <https://claude.ai/code> and pick your repository for a new session. Nothing to download. |
| Claude Code on your computer | `git clone` your repository, change into it and run `claude`. |
| Other AI tools (Codex, Cursor and so on) | Clone and open it; the tool reads `AGENTS.md`. In Codex, commands are written `$bb-record`. |
| GitHub website only | You can read everything; **editing by hand is not recommended**: it easily breaks the format and skips confirmation. |

Claude Code on the web pushes changes to a temporary branch by default. The rules tell it to push straight to `main`; if it doesn't, remind it.

## 4. For users

Just talk, for example:

- "I want to talk about my time at <company>…", "I have an old resume, import it for me"
- "Interview me about <project>": one question at a time, to help you remember the details
- "What's still missing?": lists missing information, each with a question you can answer directly
- "Turn <project> into resume bullets", "Write my self-review for this year": uses only confirmed content, cites the source of every sentence, and lists missing evidence and private content to check before sharing; the result appears only in the chat and your records are not changed
- "Show me my mentor's comments": decide on each one: accept, partly accept, decline or answer

Each time, the assistant first shows you what it put together; it saves only after you say "confirm", and tells you what it left out and why.

**Commands** (optional; the prefix `bb` is short for bragbook): `/bb-record` record and interview · `/bb-gaps` find gaps · `/bb-generate` resume bullets and self-reviews · `/bb-mentor-feedback` handle mentor comments.

**Advanced**: `/bb-workflow` change the rules · `/bb-sync` get new versions · `/bb-contribute` share your improvements. Each of these three must be sent as its own message starting with the command, so chatting never triggers them by accident.

## 5. For mentors

1. Start the session with: **"I'm mentor + your name"**. The name signs your comments.
2. Say "Give me an overview" for a summary, or "Let me look at <experience>" to start reviewing (command: `/bb-mentor`).
3. Speak freely; the assistant restates each comment for you to confirm, and writes it only once it is clear what it is about, what you want the user to do and why.

Comments are recorded next to the text they are about (general comments go into `mentor/`), like this:

```markdown
> [!mentor] M-20261201-01 · rewrite · pending · Alex
> Suggested rewrite: "Led the design and rollout of the performance monitoring module, …"
> Reason: the current wording doesn't show their own contribution.
```

Types are question / suggestion / rewrite / note; statuses are pending / accepted / partial / declined / answered. In a Chinese library they are written 提问 / 建议 / 建议改为 / 注意 and 待处理 / 已采纳 / 部分采纳 / 未采纳 / 已回复; you can write a comment in whichever language you prefer, and its header follows the library's language. After the user handles a comment, a reply is added below it; the comment itself is never deleted. Facts you mention (such as "they actually led a team") are recorded as a question for the user to confirm.

## 6. Letting other AI tools read it (bragbook-mcp)

To let Claude Desktop, Cursor or a resume tool query your records, use the companion read-only server [bragbook-mcp ↗](https://github.com/oluul/bragbook-mcp):

1. Run `npx bragbook-mcp setup` in a terminal on your computer: log in with GitHub, choose your career library and an access level (`full` for everything, `public` for `public-ok` content only).
2. Paste the configuration it prints into your AI tool.

It reads only the records under `data/`; `inbox/`, `memory/`, `mentor/` and mentor comments are never read. At the `public` level, private passages and links to non-public records are removed too. When it's for someone else or a third-party tool, give them `public` only, never access to the repository.

## 7. Updating and sharing improvements

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/sync-dark.svg"><img src=".github/assets/sync.svg" alt="Getting new versions and sharing improvements" width="860"></picture></p>

- Only bragbook's own files are synced or shared (listed in `.bragbook/workflow-paths`); your records, preferences and mentor comments always stay in your private repository.
- Syncing keeps your local changes to the rules; any conflict is put to you one at a time.

## 8. Your library's language

- **Chosen at setup**: `en` (English) or `zh-CN` (Chinese), stored as `language` in `.bragbook/config.md`. A missing value means `zh-CN`, so Chinese libraries created before 0.3.0 need no change. There is no command to switch later.
- **Records are written in the library's language**: headings, markers, and mentor comment types and statuses. Templates come in both languages, English `X.md` and Chinese `X.zh-CN.md` (for example `.bragbook/templates/project.zh-CN.md`); the setup skeletons are `init/` and `init.zh-CN/`. Every fixed string in both languages is listed in [`.bragbook/vocabulary.md`](.bragbook/vocabulary.md).
- **One English copy of the rules and commands**: `CLAUDE.md`, `AGENTS.md` and each skill's `SKILL.md` are shared by every library. Next to each skill is a Chinese translation, `SKILL.zh-CN.md`, for reading only; the assistant does not load it. Requests in Chinese such as 「记一下」 or 「我是导师 Alex」 still lead to the right command.
- **Replies follow the language you speak**, whatever the library's language. You can ask for generated material in the other language (for example "write these as English resume bullets"); translation adds and drops no facts.
- **Examples**: an English sample library in [examples/en/](examples/en/README.md) (the fictional Robin Vale) and a Chinese one in [examples/zh-CN/](examples/zh-CN/README.md) (a different fictional person, 林舟 / Lin Zhou).

## 9. Why it's built this way

| Choice | Reason |
|---|---|
| A private GitHub repository for storage | Free and private: only you and the people you invite (such as a mentor) can see it; every change is recorded and can be rolled back |
| Existing AI coding assistants (Claude Code, Codex, …) | They can already read and write repositories, so bragbook needs no app of its own and isn't tied to one vendor. The quality of the results depends on the AI tool you use |
| Everything in Markdown | You and the AI can both read it directly, with no special software; take it anywhere |
| Scripts use only the Python standard library | Nothing to install, and no risk from third-party code |

**Small on purpose**: to keep your data as safe as possible, bragbook does only the core job and keeps features few.
