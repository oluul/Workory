[![Built with Workory](https://img.shields.io/badge/built%20with-workory-4f46e5)](https://github.com/{{upstream}}) [![Workory version](https://img.shields.io/badge/workory-v{{version}}-059669)](https://github.com/{{upstream}}/blob/main/CHANGELOG.md)

> 📒 This career library was created with **[Workory ↗](https://github.com/{{upstream}}/blob/main/README.md)**: you talk about your work however it comes out, and an AI assistant turns it into clear records you can turn into resume bullets or a self-review at any time, and later use for a personal website or interview prep.

## How to use

1. **Open this repository with an AI assistant**: Claude Code on the web (<https://claude.ai/code>, nothing to install) is recommended; just select this repository.
2. **Just talk**: for example "At company A I worked on a payments project…". Scattered and casual is fine.
3. **Confirm**: the assistant shows you what it put together and asks about anything unclear. Nothing is saved until you reply "confirm".

Your records live in [`data/`](data/); [`data/timeline.md`](data/timeline.md) is the easiest place to start reading.

## Things you can say

- "I have an old resume, import it"
- "Note this: …": one short thing, saved after a single confirmation
- "I want to talk about my time at <company>…"
- "Interview me about <project>": the assistant asks one question at a time to help you remember the details
- "What's missing?": see which information is still missing
- "Turn <project> into resume bullets", "Write my self-review for this year": generated from confirmed records, each line with its source
- "Show my mentor's comments": go through your mentor's suggestions one by one

## What you can count on

- ✍️ **Nothing is saved until you confirm**, and the assistant never invents numbers or results you did not state.
- 🔒 **Private by default**. When you build a resume or website later, you decide what to make public.
- 🧹 **Off-topic details are not saved**, and the assistant tells you each time what it left out.

## For mentors

1. Ask the owner of this repository to invite you under **Settings → Collaborators** on GitHub.
2. Open this repository with an AI assistant and start with: **"I'm mentor <your name>"**.
3. Then you can say "Give me an overview" or "Let me look at <experience>". Your comments are kept, signed, where they apply; the owner confirms them before the records change.

<details>
<summary><b>❓ FAQ</b></summary>

**Who can see my records?**
The repository is private: only you and the people you invite (such as a mentor) can see it. Anyone you invite can read every file and its Git history; `visibility` and private markers only decide what goes into generated materials. Deleting text later does not remove it from history.

**Does it cost anything?**
Workory itself is free and open source. You need a GitHub account (private repositories are free) and an AI assistant such as Claude Code; AI tools are billed their own way.

**What if the assistant gets something wrong?**
Tell it what is wrong and what it should be; it confirms with you and fixes it.

**Can my mentor change my records directly?**
Not through the assistant: a mentor's suggestions stay as comments where they apply, and the records change only after you accept. Someone with write access could still edit files by hand; the history shows every change.

**Can I read it without an AI tool?**
Yes. Everything is plain Markdown that you can read directly on GitHub.

**Can I use another language?**
English and Chinese are supported; a library uses one language, chosen at setup.

</details>

<details>
<summary><b>⚙️ Advanced</b></summary>

**Commands**: you don't need to remember them, plain talk triggers them too; type a command when you want to be explicit. The command prefix is `bb`.

| Command | Purpose |
|---|---|
| `/bb-record` | Record, or "interview me" one question at a time |
| `/bb-gaps` | Find gaps |
| `/bb-generate` | Generate resume bullets or a self-review (only in the chat; records are not changed) |
| `/bb-mentor-feedback` | Go through mentor comments |
| `/bb-mentor` | For mentors: get an overview, review and leave comments |
| `/bb-workflow` | Change the workflow itself: rules, templates and so on |
| `/bb-sync` | Get a new version of Workory |
| `/bb-contribute` | Share your workflow improvements with Workory |

**Changing rules, syncing, sharing improvements**: `/bb-workflow`, `/bb-sync` and `/bb-contribute` only run when you send a message that starts with the command, so chatting never triggers them by accident. Syncing only updates Workory's own files; your records and the rules you changed are kept, and any conflict is put to you one at a time.

**Other AI tools**: in Codex, use `$` instead of `/`; other tools read [`AGENTS.md`](AGENTS.md).

**Let other AI tools read your records**: the read-only workory-mcp companion is not yet published under its new name.

**Folders**: your content is in `data/` (records), `inbox/` (the confirmed notes from each session), `memory/` (preferences) and `mentor/` (mentor comments). `.workory/` holds Workory's scripts and templates; you don't need to open it.

**More**: [Full guide ↗](https://github.com/{{upstream}}/blob/{{synced}}/workory.md) (matches your version; [latest ↗](https://github.com/{{upstream}}/blob/main/workory.md)) · [All rules](CLAUDE.md) · [Changelog ↗](https://github.com/{{upstream}}/blob/main/CHANGELOG.md)

</details>
