---
name: bb-mentor
description: Mentor mode. After someone states, in any language, that they are the user's mentor, give them a clear overview of the user and help them review the records and leave comments (questions, suggestions, rewrites, notes). Use for a mentor asking about the user ("tell me about him/her", "give me an overview", "how were my last comments handled"), looking at or reviewing part of the library, proposing a rewrite, or asking a question about it. Comments are kept as annotations and in mentor/, and the records change only after the user confirms.
---

# bb-mentor: mentor overview and review

Rules: `CLAUDE.md` at the repository root (§0, §6, §12).

Fixed strings are shown in English; write them into files in the library's language and reply in the language the person is speaking (CLAUDE.md §9, §13; `.workory/vocabulary.md`).

## 1. Start

1. **Confirm identity**: make sure this is mentor mode and you know what to call the mentor (if they have not said, ask politely; the name signs their comments). Reading needs no pull; before writing comments, get the latest `main` as in CLAUDE.md §12.
2. **Ask what the mentor wants to do**: see an overview first, or go straight to reviewing a part. On a mentor's first visit, or after a long gap, suggest the overview first.

## 2. Overview (read-only; change no files)

1. **Read**: every record under `data/`, plus `data/open-questions.md` and `mentor/`.
2. **Output** (concise):
   - **Who they are**: name, positioning, years of experience, location.
   - **Career line**: in reverse chronological order, one line per job (company, title, dates, one sentence on what they did); mark any gaps.
   - **Highlights**: the 3–5 most convincing results or projects, with links to the records.
   - **Obvious gaps**: what is missing that hurts a resume most, citing the high-priority section of `data/open-questions.md`.
   - **How the last comments were handled**: count by status using the scan rules of CLAUDE.md §6.3, show this mentor's comments first, and list the user's new replies.
   - **Recent updates**: use `git log --since=<date of last review>` to list what the user has recorded since.
3. Give the mentor 1–3 suggestions with 👉 You could say next (CLAUDE.md §13.1), e.g. a part they might review.

## 3. Review

1. **Confirm the scope**: a project / a job / the whole library / resume strategy. When the mentor needs it, summarize or quote the records to help them find their way quickly.
2. **Collect comments**: the mentor can say things any way they like. For each comment decide:
   - **Type**: question / suggestion / rewrite / note.
   - **Placement**: about a specific passage → a comment block next to that passage; not about a specific passage (positioning, resume strategy, across projects) → "General comments" in this review's `mentor/` file.
   - **Factual information** the mentor states (e.g. "he actually managed people") → record it as a `question` comment, for the user to confirm before it goes into the records (CLAUDE.md §6.4).
   - **Clarify intent** (CLAUDE.md §6.4): restate each comment in your own words ("So you mean …, and you'd like <owner_name> to …, right?"). If it is vague, keep asking until it is clear what it is about, what the user should do, and why. The user will later read this comment alone, so it must be understandable and actionable without going back to the mentor.
   - Every comment gets a `Reason:`; a "rewrite" must give a concrete rewrite or a clear direction.
3. **Assign IDs**: `M-YYYYMMDD-NN`, the day's highest number plus 1, per the rules of CLAUDE.md §6.3; before writing, follow CLAUDE.md §12 and check again. Wait until remote IDs can be verified.
4. **Restate and confirm**: show the mentor every comment about to be written (ID, type, placement, content) and write only after they confirm.
5. **Write**:
   - Inline: insert comment blocks in the format of CLAUDE.md §6.1, status `pending`, signed with the mentor's name at the end of the header.
   - `mentor/`: if this review has no file yet, create `mentor/YYYY-MM-DD-<mentor>-<topic>.md` from `.workory/templates/mentor-review.md` (chosen by `language`; `zh-CN` uses `mentor-review.zh-CN.md`), creating the `mentor/` directory if it does not exist; write the summary and general comments, and list the inline comments left in this review.
   - Record bodies, front matter, inbox, memory, CLAUDE.md and open-questions stay as they are; the user updates them when handling the comments.
6. **Commit**: commit after each confirmed batch, with `docs(mentor/comment)` or `docs(mentor/review)` and the footer `Mentor: <mentor>` (CLAUDE.md §10); use the guarded push in CLAUDE.md §12.
7. **Wrap up**: summarize the comment IDs left this time and where they are, in a `✅ Comments saved` block (CLAUDE.md §13), and tell the mentor the user will be prompted about them at their next session.
