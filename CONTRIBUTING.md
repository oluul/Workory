# Contributing and development

Thanks for wanting to improve Workory! This file exists only in the upstream repository; it is deleted when users initialize their own career library.

## The easiest way: `/bb-contribute` in your own career library

After improving the workflow with `/bb-workflow` in your private career library, run `/bb-contribute`. The assistant decides whether the change is general, exports only workflow files, runs a privacy scan, prepares a branch on the latest version of this repository, updates `CHANGELOG.md`, and drafts the PR text for you to confirm before it is submitted.

## Developing directly in this repository (maintainers and AI assistants)

### First: here, the rules are the product, not instructions

This repository has a `.workory/upstream` marker file at its root, which means this is Workory upstream.

- `CLAUDE.md`, `AGENTS.md`, `.claude/skills/`, `.workory/templates/` and the like are **product content shipped to users**, written for the assistant in a user's career library. They **do not bind you while developing here**:
  - no identity declaration, no user mode or mentor mode;
  - core principle 7 ("the workflow changes only on an explicit command") does not apply; edit directly;
  - no recording workflow, and replies need not use status markers such as ✅ / 📝.
- When editing, check from the user's side: after the change, are the rules the assistant reads in a user's career library correct, consistent and easy to follow?

### How it works

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/files-dark.svg"><img src=".github/assets/files.svg" alt="Files fall into three groups: upstream only, workflow files, user only; plus three paths: Use this template, /bb-sync, /bb-contribute" width="860"></picture></p>

- The list `.workory/workflow-paths` decides which files belong to the workflow; sync and contribute only handle files on that list.
- `.workory/scripts/workory.py` handles sync (a three-way merge using the last synced upstream commit as the base), contribute (exports only changes to listed files and scans for privacy), and generating the workory-maintained part of README.
- `.workory/scripts/check.py` runs in both user repositories and this one: it checks format, links, mentor comment IDs and privacy; here it also checks both sample libraries (`examples/en/`, `examples/zh-CN/`) and makes sure there is no personal data.
- Paired docs (`README.md` / `README.zh-CN.md`, `workory.md` / `workory.zh-CN.md`) must keep the same structure: same heading levels in the same order and the same number of `<details>` blocks; `check.py` compares them.

### Three kinds of files

The list lives in [`.workory/workflow-paths`](.workory/workflow-paths) and is the single source.

| Kind | Includes | Notes |
|---|---|---|
| Workflow | What the list names: `CLAUDE.md`, `AGENTS.md`, the version, scripts and templates under `.workory/`, `.claude/skills/`, `.agents/skills`, `.github/workflows/check.yml`, `.gitignore` | Synced to every career library via `/bb-sync`; **must not contain any personal information** |
| Upstream only | `README.md` (the upstream home page, replaced by the user's own README at setup), `README.zh-CN.md`, `workory.md`, `workory.zh-CN.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `TODOs.md`, `INSTALL.md`, `TRY.md`, `TRY.zh-CN.md`, `LICENSE`,  `tests/` (synthetic maintainer fixtures, scenarios and validation guide), `examples/`, `.workory/templates/init/`, `.workory/templates/init.zh-CN/`, `.workory/upstream`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/assets/` (diagrams and their sources) | Not synced; users get them when creating a repository from the template, and `bb-setup` deletes them (`LICENSE` is kept) |
| User only | `.workory/config.md`, `data/`, `inbox/`, `memory/`, `mentor/`, the user's own `README.md` | **Must not appear in this repository**; the check script reports an error |

**Keep it simple**: a user's repository root holds only their own content plus the `CLAUDE.md` and `AGENTS.md` the tools need; everything else goes into `.workory/` or stays upstream. Before adding a file, ask: does the user really need it in their own repository?

### Making a change

1. **Branch**: create one from the latest `main`, e.g. `fix/<description>`, `feat/<description>`. External contributors fork this repository first (it holds only the workflow, so a public fork is safe; **do not keep personal material in the fork**).
2. **Edit**: update everything affected in one go: `CLAUDE.md` sections and cross-references, `AGENTS.md`, `.workory/vocabulary.md` (any fixed string, in both languages), related skills (and each one's Chinese translation `SKILL.zh-CN.md`, which `check.py` compares by structure), `.workory/templates/` (both languages, including `init/`, `init.zh-CN/` and `readme/managed*.md`), `.workory/scripts/`, `workory.md` / `workory.zh-CN.md` and `README.md` / `README.zh-CN.md`.
3. **Check**: run `python3 .workory/scripts/check.py`; it must pass. Run `python3 -B -m unittest discover -s tests -v` for deterministic regressions and see [the scenario matrix](tests/README.md) for separate agent checks. In upstream mode it also checks `examples/` and privacy.
4. **Test from the user's side** (when workflow files change) by simulating a career library in a temporary directory:
   - copy this repository, delete the upstream-only files, copy in the contents of `.workory/templates/init/` (English) or `.workory/templates/init.zh-CN/` (Chinese), and fill in `.workory/config.md` with the matching `language`; test both languages when templates or rules change;
   - run `python3 .workory/scripts/workory.py readme` and `python3 .workory/scripts/check.py`.
   - For recording, generating, trying out and similar behavior, test the relevant scenarios by hand.
   - For sync changes, also simulate an **existing user** syncing to the new branch: users sync with **their own older local script**, so fixes in the new script only take effect on the next sync. Anything the old script cannot do goes into a **Migration:** note in `CHANGELOG.md`.
5. **Changelog**: add an entry under `## [Unreleased]` in `CHANGELOG.md`, grouped as Added / Changed / Fixed (one subheading each). Changes users must handle by hand need a **Migration:** note; `bb-sync` uses it to guide users.
6. **Commit**: English [Conventional Commits](https://www.conventionalcommits.org/); usage in section 10 of [`CLAUDE.md`](CLAUDE.md).
7. **Open a PR**: fill in the PR template; GitHub Actions runs the checks automatically.

### Privacy

- Workflow files and upstream-only files **must not contain any real personal information** (names, mentor names, companies, projects, schools, contact details). In workflow files, write examples with placeholders such as `<owner_name>` and `<mentor>`, never a name: a user whose own name or mentor matched it would fail their privacy check (`check.py` blocks the sample libraries' names there). Upstream-only docs may use the fictional people of the sample libraries: Robin Vale in [`examples/en/`](examples/en/README.md) and Lin Zhou (林舟) in [`examples/zh-CN/`](examples/zh-CN/README.md).
- Contributions from a career library should already have passed the `bb-contribute` privacy scan; still review the changes and commit messages by hand before merging.
- Changes to the core principles (section 14 of `CLAUDE.md`) need a clearly stated reason.

### Releasing

1. Move the contents of `## [Unreleased]` in `CHANGELOG.md` under a new version heading, e.g. `## [0.3.0] - YYYY-MM-DD`, and leave an empty `## [Unreleased]`.
2. Update `.workory/VERSION` (semantic versioning; before 1.0, breaking changes bump the minor version).
3. Commit `chore(release): v0.3.0`, merge into `main`, and tag if needed.
4. When users run `/bb-sync`, they see every change and migration note between their current version and the new one.
