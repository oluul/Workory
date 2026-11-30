---
name: bb-setup
description: Set up a private career library the first time someone uses bragbook - choose the library's language, fill in the owner's name and mentors, create the directory skeleton, remove upstream-only files, and connect to upstream. Use when the user has just created a repository from the bragbook template, or asks in any language to initialize, set up or get started.
---

# bb-setup: initialize

Rules: `CLAUDE.md` at the repository root (§3, §9, §16).

Fixed strings are shown in English; write them into files in the library's language and reply in the language the person is speaking (CLAUDE.md §9, §13; `.bragbook/vocabulary.md`).

## Steps

1. **Check the environment**:
   - The repository should be **private** (career material includes private information). If you cannot confirm it, remind the user to check in their GitHub settings; if it is a public fork, suggest creating a new private repository with "Use this template" instead.
   - If `.bragbook/config.md` already exists with `owner_name` filled in, it has been set up already: stop and say so.

2. **Confirm the library's language**: suggest a value (`en` or `zh-CN`) based on the language of the conversation and ask the user to confirm, e.g. "Your career library will be written in English, right?". A library uses one language (CLAUDE.md §9) and there is no command to switch after setup, so this step must wait for the user's explicit confirmation.

3. **Ask for personal settings** (one question at a time): name (`owner_name`), English name (`owner_name_en`, may be empty), whether they have mentors and what to call them (`mentors`, may be empty).

4. **Create the skeleton**: for the language confirmed above, copy the files under `.bragbook/templates/init/` (`en`) or `.bragbook/templates/init.zh-CN/` (`zh-CN`) to the repository root (`README.md`, `.bragbook/config.md`, `data/`, `memory/`; do not create `inbox/` or `mentor/` in advance, they are created on first use), and fill in the settings from steps 2 and 3 (`language:` in `.bragbook/config.md` holds the confirmed language); replace the name placeholder in `README.md` (`<owner_name>`, or its Chinese form in the Chinese skeleton; see `.bragbook/vocabulary.md`) with the name; set `updated` in each `data/` file to today's date.

5. **Remove upstream-only files**: `README.zh-CN.md`, `examples/`, `.bragbook/templates/init/` and `.bragbook/templates/init.zh-CN/` (delete both skeletons; the previous step is done with them), `CHANGELOG.md`, `BRAGBOOK.md`, `BRAGBOOK.zh-CN.md`, `CONTRIBUTING.md`, `TODOs.md`, `INSTALL.md`, `TRY.md`, `TRY.zh-CN.md`, `.bragbook/upstream`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/assets/` (keep `LICENSE`). Keep the `SKILL.zh-CN.md` files under `.claude/skills/`: they are part of the workflow (Chinese translations of the skills, for reading).

6. **Connect to upstream**:
   - `git remote add upstream https://github.com/<upstream from .bragbook/config.md>.git` (skip if it exists); `git fetch upstream`.
   - Run `python3 .bragbook/scripts/bragbook.py baseline --write`: it finds the commit in upstream history that exactly matches the local workflow and writes `upstream_synced` and `workflow_version`. **Do not** just fill in `upstream/main`: upstream may have moved on since the template was used, and a wrong value means future syncs never pick up new versions. If the reported number of differing files is not 0, explain it to the user and confirm.

7. **Generate the README**: run `python3 .bragbook/scripts/bragbook.py readme` (it uses `managed.md` or `managed.zh-CN.md` according to `language`) to fill in the maintained part of README (quick start, commands, rules at a glance, for mentors, FAQ).

8. **Check and commit**: run `python3 .bragbook/scripts/check.py`; once it passes, commit `chore: initialize bragbook` and push.

9. **Session title**: once you have the name, if the tool lets you set the session title, set it per `CLAUDE.md` §12 (in the library's language: `BragBook · <name>'s career library` for an English library; the Chinese form is in `.bragbook/vocabulary.md`).

10. **Wrap up**: close with a ✅ block, briefly explain how to start (the quick start in README, and a link to the full guide upstream), and give 👉 You could say next, e.g. "First list all my jobs in order", "I have an old resume, import it".
