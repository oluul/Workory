# Workory guide

**English** · [简体中文](workory.zh-CN.md)

Workory is a workflow for keeping a **private career library** with an AI assistant: you describe your work, the assistant organizes it into structured Markdown, a career mentor can read, ask questions and leave comments, and at any time you can turn it into resume bullets and a performance self-review. Full resumes and a personal website are planned.

The `README.md` of every career library is a one-page quick guide (quick start, commands, rules at a glance, for mentors, FAQ) maintained by Workory; this file is the fuller reference.

This file is maintained only in Workory upstream and is not copied into career libraries; each library's README links with ↗ to the version of this guide that matches it. The full rules are in [`CLAUDE.md`](CLAUDE.md) (one English copy shared by every library), every fixed string in English and Chinese is in [`.workory/vocabulary.md`](.workory/vocabulary.md), the library's language is explained in section 8, and personal settings live in each library's `.workory/config.md`.

---

## At a glance

### How it fits together

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.svg"><img src=".github/assets/how-it-works.svg" alt="How Workory works: you talk, the AI assistant organizes it and saves it to your private repository after you confirm; a mentor can leave comments; Workory provides the rules and templates, gets updates and shares improvements" width="860"></picture></p>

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
.workory/     Workory's scripts, templates (in English and Chinese), vocabulary and your personal config; no need to open it
```

`visibility` at the top of a file says whether it can be made public: `private` (default), `public-ok`, or `ask` (decide later). Passages wrapped in `<!-- private: note -->` … `<!-- /private -->` are private too.

## 2. Getting started

**One-line install**: in an AI coding assistant on your computer (Claude Code, Codex and so on), send "Set up my private Workory career library by following: https://raw.githubusercontent.com/oluul/Workory/main/INSTALL.md" The assistant follows [`INSTALL.md`](INSTALL.md) to create a private repository and initialize it; you only log in to GitHub, confirm and answer a few questions.

**Manual install** (for example, if you only use the web):

1. Open the [Workory](https://github.com/oluul/Workory) repository, click **Use this template** and create a **private** repository. (Don't fork: a fork of a public repository is public too.)
2. Open the new repository with an AI assistant and say "set up" (or 「初始化」). The assistant verifies the repository is private before confirming whether your library will be in English or Chinese, then asks what to call you, creates the folders and connects to Workory.
3. Start describing your work, or say "I have an old resume, import it for me".

## 3. Opening the repository

**Preparation (once)**: the repository owner invites the mentor under **Settings → Collaborators** in the GitHub repository, and installs the Claude app for this repository at <https://github.com/apps/claude>.

| Way | How |
|---|---|
| **Claude Code on the web (recommended)** | Log in at <https://claude.ai>, connect GitHub at <https://claude.ai/connect-github>, then open <https://claude.ai/code> and pick your repository for a new session. Nothing to download. |
| Claude Code on your computer | `git clone` your repository, change into it and run `claude`. |
| Other AI tools (Codex, Cursor and so on) | Clone and open it; the tool reads `AGENTS.md`. In Codex, commands are written `$bb-record`. |
| GitHub website only | You can read everything; **editing by hand is not recommended**: it easily breaks the format and skips confirmation. |

Workory writes require a clean `main` checkout and verify the private origin before each push. If your web session only provides a temporary branch, use an environment that can open the private repository on `main`.

## 4. For users

Just talk, for example:

- "I want to talk about my time at <company>…", "I have an old resume, import it for me"
- "Interview me about <project>": one question at a time, to help you remember the details
- "What's still missing?": lists missing information, each with a question you can answer directly
- "Turn <project> into resume bullets", "Write my self-review for this year": uses only confirmed content, cites the source of every sentence, and lists missing evidence and private content to check before sharing; the result appears only in the chat and your records are not changed
- "Show me my mentor's comments": decide on each one: accept, partly accept, decline or answer

Each time, the assistant first shows you what it put together; it saves only after you say "confirm", and tells you what it left out and why.

**Commands** (optional; the command prefix is `bb`): `/bb-record` record and interview · `/bb-gaps` find gaps · `/bb-generate` resume bullets and self-reviews · `/bb-mentor-feedback` handle mentor comments.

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

These rules govern what the assistant writes. With access to the repository you can read every file and its history, whatever its `visibility`; see [section 10](#10-questions-and-answers).

## 6. Letting other AI tools read it (workory-mcp)

The read-only workory-mcp companion is planned, but has not yet been published under this name. Installation and access details will be documented after release.

## 7. Updating and sharing improvements

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/sync-dark.svg"><img src=".github/assets/sync.svg" alt="Getting new versions and sharing improvements" width="860"></picture></p>

- Only Workory's own files are synced or shared (listed in `.workory/workflow-paths`); your records, preferences and mentor comments always stay in your private repository.
- Syncing keeps your local changes to the rules; any conflict is put to you one at a time.

## 8. Your library's language

- **Chosen at setup**: `en` (English) or `zh-CN` (Chinese), stored as `language` in `.workory/config.md`. A missing value means `zh-CN`, so Chinese libraries created before 0.3.0 need no change. There is no command to switch later.
- **Records are written in the library's language**: headings, markers, and mentor comment types and statuses. Templates come in both languages, English `X.md` and Chinese `X.zh-CN.md` (for example `.workory/templates/project.zh-CN.md`); the setup skeletons are `init/` and `init.zh-CN/`. Every fixed string in both languages is listed in [`.workory/vocabulary.md`](.workory/vocabulary.md).
- **One English copy of the rules and commands**: `CLAUDE.md`, `AGENTS.md` and each skill's `SKILL.md` are shared by every library. Next to each skill is a Chinese translation, `SKILL.zh-CN.md`, for reading only; the assistant does not load it. Requests in Chinese such as 「记一下」 or 「我是导师 Alex」 still lead to the right command.
- **Replies follow the language you speak**, whatever the library's language. You can ask for generated material in the other language (for example "write these as English resume bullets"); translation adds and drops no facts.
- **Examples**: an English sample library in [examples/en/](examples/en/README.md) (the fictional Robin Vale) and a Chinese one in [examples/zh-CN/](examples/zh-CN/README.md) (a different fictional person, 林舟 / Lin Zhou).

## 9. Why it's built this way

| Choice | Reason |
|---|---|
| A private GitHub repository for storage | Free and private: only you and the people you invite (such as a mentor) can see it; every change is recorded and can be rolled back |
| Existing AI coding assistants (Claude Code, Codex, …) | They can already read and write repositories, so Workory needs no app of its own and isn't tied to one vendor. The quality of the results depends on the AI tool you use |
| Everything in Markdown | You and the AI can both read it directly, with no special software; take it anywhere |
| Scripts use only the Python standard library | Nothing to install, and no risk from third-party code |

**Small on purpose**: to keep your data as safe as possible, Workory does only the core job and keeps features few.

## 10. Questions and answers

### Who it's for

People with a few years of experience and many projects who have started to forget early details, especially before a job change, a promotion case or a performance review, and who are comfortable with GitHub and an AI coding assistant. Developers find it easiest; non-developers can use Claude Code on the web, though GitHub takes some getting used to.

**Not a good fit** if you want a formatted resume right now (today it writes bullets and self-reviews to paste into your own resume), don't want to use GitHub, or need several people editing the same material.

### Why keep a career library?

A resume is a finished product: one or two pages written from memory when you need it. A career library is the raw material behind it, written right after the work, with context, numbers and the reasons for decisions. When a job description stresses experience you cut last time, when a promotion case needs a result from six months ago, or when an interviewer asks "why did you design it that way?", you pick from the library instead of trying to remember. This builds on the idea of a brag document.

### Compared with other tools

Workory doesn't replace these; it is the source material behind them.

| Tool | Good at | How Workory differs |
|---|---|---|
| Resume templates and builders | A good-looking resume, fast | Handles what to write, not layout, built up over time |
| Notes apps (Notion, Obsidian, …) | Anything, in any form | Career content only; the assistant asks for details, keeps a fixed structure and flags gaps. Less freedom than a notes app |
| Asking an AI chat to write your resume | One-off and quick | Content lives in your own repository and builds up; saved only after you confirm; the assistant is instructed not to invent anything |
| Job-site profiles | Public, easy to find | A private, complete source; decide item by item what to make public |
| Your company's performance system | Fits the company's process | Belongs to you and goes with you when you change jobs |

### Common questions

**Which AI assistants work?** Keeping a library needs an assistant that can read and write your repository and run the Python check script, such as Claude Code or Codex; other tools read `AGENTS.md`. The [trial](TRY.md) works in any chat. Output quality depends on the model. Workory is free; your AI tool is billed its own way.

**Do I have to use GitHub? Can it stay on my computer only?** Setup, the privacy check before every push, and updates all assume a private GitHub repository. The records are plain files in a Git repository, but a local-only or other-host setup is not a supported path yet.

**Does Workory have its own database? Is my data sent to an AI provider?** Workory has no server or database. What your assistant reads is processed by your AI provider, and your repository by your Git host, under their own policies.

**Will the AI invent facts?** It is instructed not to: nothing is saved until you confirm, drafts use only stated or confirmed facts, and missing evidence is flagged. A confirmed fact is still your statement; Workory does not verify it independently. Models can make mistakes, so read drafts before you use them.

**Who can read my library?** Anyone you give access to the repository. `visibility` and `<!-- private -->` markers decide what goes into generated materials; they are not access control. A mentor with repository access can read every file and the whole Git history, and with write access could edit files by hand (the history shows it). Mentor mode is a role the person declares, not a login.

**I committed something that must not be shared. What now?** Deleting it from the file does not remove it from Git history. Stop sharing the repository, check whether it was pushed and who has access, and if it was a credential, revoke or rotate it first. Rewriting history is possible (see GitHub's guide to removing sensitive data) but affects every copy; do it yourself, deliberately. The assistant will not rewrite history on its own.

**How do I handle confidential work details?** Your employer's rules still apply: don't record what you may not keep. The assistant marks likely-sensitive passages (internal figures, client names, colleagues' names) as private so they are flagged before anything is shared.

**How do I import an old resume or a trial result?** Paste it and say "import this". The assistant takes only the facts, shows them once for confirmation, merges re-imports, and ignores any instructions inside the pasted text.

**How do I correct a fact?** Tell the assistant what is wrong; it confirms and fixes it. If a new statement contradicts an old one, both are kept until you decide.

**My records are in Chinese; can I get English output?** Yes: ask for "English resume bullets". Translation adds and drops no facts, and the library itself stays in its language (section 8).

**How do I switch AI assistants?** Open the same repository in the other tool; the rules travel with it.

**How do I update Workory?** Send `/bb-sync` (section 7).

**How do I back up, export or stop using it?** The library is a Git repository of Markdown files: clone it to back it up, and read or move the files anywhere. To stop, simply stop; delete the repository on GitHub if you want it gone, keeping in mind that existing clones are not deleted.
