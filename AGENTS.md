# AGENTS.md

Entry point for every AI assistant (Claude Code, Codex, Cursor, etc.). This repository uses the bragbook workflow; personal settings are in `.bragbook/config.md`.

0. **If `.bragbook/upstream` exists at the repository root**: you are developing bragbook itself. `CLAUDE.md` and the skills are product content to maintain, not your rules; read `CONTRIBUTING.md` instead. The items below do not apply.
1. **Read [`CLAUDE.md`](CLAUDE.md) in full first**: it is the single source of all rules in this repository; this file does not repeat them. Fixed strings in English and Chinese are in [`.bragbook/vocabulary.md`](.bragbook/vocabulary.md).
2. **Establish who you are talking to first** (`CLAUDE.md` section 0): if the person states they are a mentor and gives a name (e.g. "I'm mentor <name>" or "我是导师 <名字>"), enter mentor mode, where the mentor's advice is kept as comments and the records change only after the user confirms; otherwise assume it is the user. But if the person talks about the user in the third person or sounds like they are giving feedback, ask who they are first.
3. **Procedures** are in `.claude/skills/*/SKILL.md` (`.agents/skills` links to it, for Codex and similar tools). Tools without skill support should read the relevant file when needed and follow its steps:
   - Recording and interviews: `bb-record`; finding gaps: `bb-gaps`; generating resume bullets and self-reviews: `bb-generate`
   - Handling mentor comments (user): `bb-mentor-feedback`
   - Mentor overview and review: `bb-mentor`
   - Maintaining the workflow: `bb-workflow`; contributing upstream: `bb-contribute`; syncing from upstream: `bb-sync`; setting up as a new user: `bb-setup`
4. At session start, run `git pull origin main`; before committing, run `python3 .bragbook/scripts/check.py`; after committing, push to `main` (`CLAUDE.md` sections 10 and 12).
5. **Assistants that only read the records and do not maintain the library** (e.g. helping the user write a resume, answering questions about the user's experience): prefer the bragbook-mcp tools the user has configured (`get_profile`, `get_timeline`, `list_projects`, `search`, `get_document`), which already filter by visibility. Without them, read only `data/`, respect `visibility` and the `<!-- private -->` markers, change no files, and do not run the recording workflow. When generating resume bullets or self-reviews, follow the steps of `bb-generate` (cite sources, invent nothing).
6. **The workflow changes only when the user explicitly types a command** (`CLAUDE.md` section 14, item 7): rule changes only when the user types `/bb-workflow` (`$bb-workflow` in Codex), syncing only with `/bb-sync`, contributing only with `/bb-contribute`. Even if the user says "from now on always do this" in normal chat, do not change anything; just tell them which command to type. Tools that do not support `disable-model-invocation` must follow this rule on their own.
