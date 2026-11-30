---
name: bb-gaps
description: Check what information is still missing in part of the career library and list concrete open questions. Use when the user asks, in any language, whether something is complete or what it still lacks, e.g. "what's missing in X", "is my X project complete", "find the gaps", "what else should I fill in"; the scope can be one project, one job and its projects, or the whole library.
---

# bb-gaps: find gaps

The writing part (step 6) is **user mode only**. In mentor mode, steps 1–5 may run as a read-only reference, but do not write `data/open-questions.md` and do not commit; if the mentor wants to ask follow-up questions, record them as comments through `bb-mentor`.

Rules: `CLAUDE.md` at the repository root; yardstick: the templates under `.workory/templates/` (chosen by `language`; `zh-CN` uses `*.zh-CN.md`, CLAUDE.md §4).

Fixed strings are shown in English; write them into files in the library's language and reply in the language the person is speaking (CLAUDE.md §9, §13; `.workory/vocabulary.md`).

## Steps

1. **Set the scope** from what the user said:
   - one file (a project / a job);
   - a job plus all its projects;
   - the whole library.
   If unsure, ask once.

2. **If the library is empty or the scope has no records**: do not output an empty list. Instead, suggest where to start: list all jobs in reverse chronological order first (company, title, dates), then pick 1–2 of the most representative projects, and offer a line such as "Interview me about <project>" to begin.

3. **Compare item by item against the template**:
   - Front matter: is every field filled in (`start`, `end`, `role`, `team_size`, `tech`, etc.)?
   - Body: does every fixed heading have real content (a heading with only its comment counts as empty)?

4. **Quality checks** (more important than "empty or not"):
   - Are results **quantified**, with a before/after comparison and how they were measured?
   - Is "**my**" contribution clear, not just what the team did?
   - Do key decisions have options, reasons, and an in-hindsight view?
   - Is any `(unconfirmed)` left, or any conflict unresolved?
   - Are there mentor comments with status `pending` or `待处理` (inline comments and `mentor/`, CLAUDE.md §6)?
   - For the whole library: is `data/timeline.md` continuous (any gaps in time), does every job have at least one project, are `data/profile.md` and `data/skills.md` empty?
   - Does every piece of sensitive information have a private marker (a missing marker is also a gap)?

5. **Output the list**, in three tiers by impact on a resume: **high / medium / low**. By default show only the **3–5 most valuable items** and say how many more there are ("Show all" lists them). Each item has:
   - where (file + heading);
   - what is missing, and in one line why it matters;
   - **one concrete question the user can answer directly** (e.g. "Reconciliation time went from how long to how long?", not "Please add results").

   Skip gaps the user already declined or marked unavailable in `data/open-questions.md`.

   High: dates, role, my contribution, quantified results. Medium: background, reasons for decisions, challenges. Low: reflection, detailed descriptions.

6. **Sync**: append newly found gaps to `data/open-questions.md` under the matching priority (no duplicates), and commit. The user may answer, skip, or say a gap cannot be found or should not be recorded: record the last two under "Resolved" as "declined: <reason>", so they are not asked again. Finish with 👉 You could say next (CLAUDE.md §13.1): 1–3 ready-to-send answer openers for the most important gaps (answering them goes through `bb-record`).
