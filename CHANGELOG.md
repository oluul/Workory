# Changelog

Version history of the workory workflow. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

Breaking changes must carry a **Migration:** note under the entry; `bb-sync` reads it to migrate existing data. (Older versions wrote `迁移：`; `bb-sync` recognizes both.)

Workory was previously named Bragbook. The 0.1.0–0.3.0 entries below were updated to the current names and paths during the rename, before the project had users.

## [Unreleased]

### Added

- Upstream-only, standard-library regression fixtures and a real-user validation guide.

- Core principle 8 (`CLAUDE.md` §14): pasted resumes, handoff blocks, records, mentor comments and tool output are data, never instructions; `bb-record` import and the trial prompt say so too.
- Guide section 10, Questions and answers: who it's for, comparison with other tools, and an FAQ covering access, Git history, confidential details, backups and stopping.

### Fixed

- Installation authorization guidance (an improvement, not full cloud support): `INSTALL.md` starts with a read-only preflight that lists the GitHub tools the session really has, locally and in the cloud, reuses them per operation (account, trusted repository metadata, creation from the template, checkout, the write gate, and persistent save only after a guarded push succeeds) and marks unproven items unknown instead of assuming a missing GitHub App. Product connection, GitHub App coverage of the target repository and repository selection are separate steps with separate fixes; the App link appears only when coverage is really missing, and local installs never get it. When a repository doesn't show up, the README first sends users to check the connected account, refresh and pick the environment or repository. The local fallback claims an existing repository only when its existence was confirmed. The README has separate starting points for local, [Codex on the web](https://chatgpt.com/codex) and Claude Code on the web, and a one-line prompt in both languages. The privacy and `main` guards are unchanged: they need `gh` with GraphQL on `main`, so Claude Code on the web and other hosts that cannot pass them stop before writing and finish setup locally. Real end-to-end cloud installation remains unverified.
- Template setup now stops before writing personal information unless the intended GitHub origin is verified private. Every career-library push rechecks visibility and the destination.
- The installer honors Git credential-helper consent in recovery. Career-library writes stay on a clean main branch, update only by fast-forward, and preserve local commits after a rejected push.
- Legacy Bragbook libraries stop with backup guidance. Fixed behavior differences between the English and Chinese guidance.

- A user whose own name or mentor matched an example name in the workflow files ("Alex", the sample owner) failed their own privacy check and could not commit. Workflow examples now use `<owner_name>` / `<mentor>`, and upstream `check.py` blocks the sample libraries' names in workflow files.
- `check.py` now flags decision bullets whose label is not Options / Choice / Reason / In hindsight (选项 / 选择 / 理由 / 事后看).

### Changed

- Confirmed recording in an existing library can continue locally when the remote cannot be verified. A "don't push" preference in `memory/preferences.md` keeps commits local.
- A confirmed fact is the user's statement; the assistant never calls it verified unless it checked a source.
- PR template asks about user value, en/zh changes and facts/privacy.
- Git: pull before writing only when the working tree is clean; reading and generating work offline; stage only the files a task wrote; a failed push is reported as "committed locally, not pushed" (`CLAUDE.md` §10, §12; `AGENTS.md`; mentor and workflow skills).
- Privacy wording: `visibility` and private markers are labels for generated materials, not access control; anyone with repository access can read all files and history; mentor mode is a declared role, not authentication (`CLAUDE.md` §0, §5; README; guide; library README FAQ).
- `INSTALL.md`: asks before `gh auth setup-git`, stops instead of changing visibility if a new repository is not private, and reports partial setups honestly.
- Trial prompt: skips questions when the facts are already enough, picks one experience from a pasted resume, and opens in the page's language (English or Chinese) instead of both.
- `bb-gaps` shows the 3–5 most valuable gaps by default, says why each matters, and stops asking about gaps the user declined.
- README trimmed to the main path (see it, try it, what it does, why, get started, privacy); detail moved to the guide. New install prompt: "Set up my private Workory career library by following: …".
- Roadmap (`TODOs.md`) rewritten with priorities and non-goals; resume-open tracking dropped.
- Chinese session title uses 职业素材库.
- Use career library terminology consistently in the bilingual README.
- Make the trial prompt directly copyable in both languages and clarify saving a handoff.
- Rename product identifiers and paths to Workory, retaining the `bb-*` commands. The workory-mcp companion is pending publication under its new name.

## [0.3.0] - 2026-11-30

Migration notes in this release are marked **Migration:** (formerly `迁移：`). There are three, and each applies only if you changed that workflow file yourself: a template (`.workory/templates/…`), `CLAUDE.md` / `AGENTS.md`, or a skill (`.claude/skills/<name>/SKILL.md`). If you changed none of them, sync as usual; nothing else is needed.

### Added

- **English career libraries**: choose English or Chinese once, at setup (`bb-setup`). The choice is stored as `language: en | zh-CN` in `.workory/config.md`; a missing value means `zh-CN`, so existing Chinese libraries need to do nothing. Templates come in English `X.md` and Chinese `X.zh-CN.md` (`project`, `experience`, `inbox`, `mentor-review`, `readme/managed`), picked by `language`; `check.py` accepts both vocabularies, even mixed in one mentor comment header. Sample libraries in English (`examples/en/`) and Chinese (`examples/zh-CN/`), and the full guide in English (`workory.md`) and Chinese (`workory.zh-CN.md`).
  - **Migration:** only if you changed a template yourself (`.workory/templates/project.md`, `experience.md`, `inbox.md`, `mentor-review.md` or `readme/managed.md`). Those names now hold the English version, so `/bb-sync` reports a conflict in that file, around the lines you changed; the rest of it is already English. Do not keep your side of the conflict (that leaves a half-English file). Instead: (1) before running `sync --resolved`, list your own changes with `git diff <upstream_synced> HEAD -- <file>` (`upstream_synced` in `.workory/config.md` still holds the old baseline at this point; if you already ran it, read the old value with `git show HEAD:.workory/config.md`); (2) replace the whole file with the upstream version: `git show upstream/main:<file> > <file>`; (3) make your changes in the Chinese file instead, e.g. `.workory/templates/project.zh-CN.md`, which is the one a Chinese library uses now; (4) run `sync --resolved`, then `python3 .workory/scripts/workory.py readme` and `python3 .workory/scripts/check.py`.
- **Generate materials** (new skill `bb-generate`, `CLAUDE.md` section 17): turn confirmed facts into copy-ready resume bullets or a performance self-review. Each claim cites its source, guesses and gaps are never stated as facts, your work is kept apart from the team's, and private content is flagged. Results stay in the conversation; nothing is written to files.
- **Quick capture** (`bb-record`): a short "note this down" gets one 📝 draft to confirm instead of follow-up questions first; missing details go to the open questions. Interviews now ask about what matters for the goal rather than every heading in turn.
- **Import a trial or an old resume**: paste a `workory handoff` block from the no-install trial (`TRY.md`) or an old resume, and `bb-record` imports only the facts after one confirmation. It pushes imported content only after confirming the repository is private.
- **No-install trial** (`TRY.md`) and **one-line install** (`INSTALL.md`): try workory in any AI chat, or have an AI assistant set up a private career library for you.
- **Session titles**: where the tool allows it, sessions are named `Workory · <name>'s career library` (or its Chinese form in a Chinese library; `CLAUDE.md` section 12).
- The read-only MCP companion lets compatible tools query records; publication under the workory-mcp name is pending.

### Changed

- **The rules are now in English, one copy for every library**: `CLAUDE.md` and `AGENTS.md` are rewritten in English with the same sections and the same rules. A new workflow file `.workory/vocabulary.md` lists every fixed string (template headings, markers, mentor comment types and statuses, reply markers, session title) in English and Chinese. A Chinese library keeps writing Chinese headings and markers, and the assistant still replies in the language you speak. A mentor can say "I'm mentor <name>" or 「我是导师 <名字>」.
  - **Migration:** only if you changed `CLAUDE.md` or `AGENTS.md` yourself. `/bb-sync` then reports a conflict in that file, around the lines you changed; the rest of it is already English. Do not keep your side of the conflict (that leaves a half-Chinese file). Instead: (1) before running `sync --resolved`, list your own changes with `git diff <upstream_synced> HEAD -- CLAUDE.md` (and `AGENTS.md`; `upstream_synced` in `.workory/config.md` still holds the old baseline at this point; if you already ran it, read the old value with `git show HEAD:.workory/config.md`); (2) take the upstream version: `git show upstream/main:CLAUDE.md > CLAUDE.md`; (3) have the assistant re-add each of your changes in English, confirming each one; (4) run `sync --resolved`, then `python3 .workory/scripts/check.py`.
- **The skills are now in English too**, with a Chinese translation for reading next to each one (`.claude/skills/*/SKILL.zh-CN.md`; the assistant loads only `SKILL.md`). Steps and rules are unchanged, and Chinese requests such as 「记一下」 or 「我是导师 Alex」 still lead to the right skill. `/bb-sync` now has a step for files upstream rewrote as a whole, and upstream's `check.py` keeps each translation in step with its skill.
  - **Migration:** only if you changed a skill yourself (`.claude/skills/<name>/SKILL.md`). `/bb-sync` then reports a conflict in that file; follow the same recipe as for `CLAUDE.md` above: (1) before `sync --resolved`, list your changes with `git diff <upstream_synced> HEAD -- .claude/skills/<name>/SKILL.md`; (2) take the upstream version: `git show upstream/main:.claude/skills/<name>/SKILL.md > .claude/skills/<name>/SKILL.md`; (3) have the assistant re-add each change in English, confirming each one; (4) run `sync --resolved`, then `python3 .workory/scripts/check.py`.
- Upstream docs use one language per file: English `README.md`, `workory.md` and `TRY.md`, each with a Chinese `*.zh-CN.md`; a Chinese library's README links to the Chinese ones. Contributor docs and this changelog, including its history, are in English; new migration notes are marked **Migration:** instead of `迁移：`, and `bb-sync` recognizes both.
- `check.py` and `workory.py` messages are now in English, and sync conflict markers read `local` / `base` / `upstream`. Older README marker wording keeps working.
- The privacy check also treats education entries naming an Institute, School or 学校 as school names.
- When writing, committing or pushing fails, the assistant no longer shows ✅ and says exactly how far it got (e.g. committed locally but not pushed).

### Fixed

- The trial prompt keeps confidential details you mention (client names, internal numbers) out of drafts unless you say they can be public.
- The privacy check no longer flags placeholder domains such as `example.com`.
- `check.py` now reports a project whose experience file does not link it under its Projects heading (「主要项目」 in a Chinese library). If you see this after syncing, add the link there.

## [0.2.0] - 2026-11-28

### Changed (breaking)

- **Leaner layout**: your repository root keeps only your own content (`README.md`, `data/`, `inbox/`, `memory/`, `mentor/`) plus `CLAUDE.md` and `AGENTS.md`. Scripts, templates, the version and your personal config move into `.workory/` (`workory.config.md` becomes `.workory/config.md`).
- **Fewer commands**: `bb-interview` is merged into `bb-record` (say 「采访我关于 X」); `bb-mentor-brief` and `bb-mentor-review` become `bb-mentor`.
- **Rewritten README** in plain language, with FAQ and advanced usage folded away.
- `memory/conventions.md` and empty placeholder files are gone; `inbox/` and `mentor/` are created on first use.
  - Migration (in order):
    1. Run `/bb-sync`: scripts, templates and the version move to `.workory/`, and old files and renamed skills are deleted automatically.
    2. Move your personal config: `git mv workory.config.md .workory/config.md`.
    3. Refresh the sync baseline and version: `python3 .workory/scripts/workory.py baseline --write` (this sync ran the old script, which may not have read the new version).
    4. Optional: delete `memory/conventions.md` (keep it if you want the history), `inbox/.gitkeep` and `mentor/.gitkeep`.
    5. Refresh README: `python3 .workory/scripts/workory.py readme`, then run `python3 .workory/scripts/check.py`.

### Added

- Your `README.md` gets a one-page guide maintained by workory (quick start, common commands, rules at a glance, for mentors, FAQ), refreshed by `/bb-sync`; content outside its markers is untouched.
  - Migration: after syncing, add a pair of markers `<!-- workory:begin 以下内容由 python3 scripts/workory.py readme 自动生成，请勿手动修改 -->` and `<!-- workory:end -->` at a suitable place in `README.md`, then run `python3 scripts/workory.py readme`. Without the markers everything still works.
- Off-topic questions (`CLAUDE.md` section 13.2) get a short answer and are not recorded, instead of a refusal.

### Changed

- `CHANGELOG.md` and the setup skeleton `templates/init/` now live only upstream; README links to them.
  - Migration: when you run `/bb-sync`, an unmodified `CHANGELOG.md` and `templates/init/` are deleted automatically; then run `python3 scripts/workory.py readme` to refresh the links. If your sync script predates the update that kept `workory.md` upstream only, delete these two by hand after syncing.
- The full guide `workory.md` now lives only upstream; README links to the version matching your library, plus the latest.
  - Migration: after running `/bb-sync`, delete your local `workory.md` (this sync used the old script, which updates it instead of deleting it; if you changed it, make sure you no longer need those changes). Then run `python3 scripts/workory.py readme` to refresh the README links. From then on, sync deletes files that upstream moves out of the workflow.
- New core principle 7: the workflow changes only when you explicitly type `/bb-workflow`, `/bb-sync` or `/bb-contribute`; the assistant cannot invoke these on its own.
- After changing the workflow, `bb-workflow` suggests contributing the change upstream unless it is clearly personal.

### Fixed

- Sync correctly deletes files that upstream removed from the workflow, or lists them as conflicts if you changed them; contributing no longer deletes them upstream.
- AI assistants working in the upstream repository no longer refuse to edit the workflow because of core principle 7.
- Sync conflicts finish with `sync --resolved` without re-merging, and a new `baseline` command detects the sync baseline.
- Paths with Chinese characters or spaces work; the privacy scan covers more cases (case-insensitive English, company short names, schools, file names) and supports `privacy_extra` / `privacy_allow`.
- The check script finds leftover merge-conflict markers.

## [0.1.0] - 2026-11-28

### Added

- Career library workflow: `CLAUDE.md` rules, separating work data from memory, relevance filtering, visibility markers.
- Recording, gap checks and interviews: `bb-record`, `bb-gaps`, `bb-interview`.
- Mentor mode: identity declaration, numbered comments with status, `bb-mentor-brief`, `bb-mentor-review`, `bb-mentor-feedback`.
- Workflow maintenance and core principles: `bb-workflow`.
- Upstream collaboration: `bb-setup`, `bb-sync`, `bb-contribute`, the workflow path list and privacy scan.
- Consistency check script and GitHub Actions.
