---
name: bb-generate
description: Turn confirmed facts in the career library into copy-ready materials - resume bullets and performance self-reviews. Use when the user asks, in any language, to write, draft, rewrite, shorten or translate materials from their records, e.g. "turn this project into resume bullets", "write a few bullets", "write my self-review for this year", "summarize what I did in the last six months", "translate into English resume bullets". Read-only - the result appears only in the reply, with the source of every claim, missing evidence, and private content to check before sharing; no files are written.
---

# bb-generate: generate materials

Rules: `CLAUDE.md` at the repository root (§5, §7, §8, §9, §14, §17). This skill only sets out the steps; where it conflicts with CLAUDE.md, CLAUDE.md wins.

Fixed strings are shown in English; reply in the language the person is speaking (CLAUDE.md §9, §13; `.bragbook/vocabulary.md`).

**Read-only**: this flow writes no files and makes no commits (§17). Both user mode and mentor mode may use it. In mentor mode, what the mentor says is not written into materials as fact, and the "this conversation (not saved)" and "tell you directly" options below apply only to the user; facts a mentor adds are recorded as `question` comments through `bb-mentor` instead (§6.4).

## Common steps

1. **Work out what is wanted** from the user's words:
   - type: resume bullets / performance self-review (see the sections below);
   - scope: a project, a job, or a time range (e.g. "this year", "the second half of 2023", converted to `YYYY-MM` start and end);
   - optional: language, audience (outside applications / inside the company), length, tone. Use defaults for anything not stated; do not ask.

   Ask once only when several targets are equally likely and you cannot tell which one the user means; if the library has nothing matching, go to step 3; otherwise start drafting.

2. **Find the material**: locate it in `data/timeline.md` first, then read the `data/projects/` and `data/experiences/` files in scope, and `data/skills.md`, `data/achievements.md`, `data/profile.md` when needed; follow writing preferences in `memory/preferences.md` (e.g. "resume within one page"). When only the read-only bragbook-mcp tools are available, read with `get_timeline`, `list_projects`, `search` and `get_document`, without going around their access level.
   - Facts the user states directly in this conversation may also be used, with the source "this conversation (not saved)" (not what a mentor says).
   - Numbers the user says are made up, estimated, or "just put something" are not facts: leave them out of the text, say why, and ask for the real number and how it was measured under ❓.
   - **Not facts**: inferences marked `(unconfirmed)`, conflicts per §8 (two statements side by side, front-matter values marked `# unconfirmed`), questions under "Open questions", mentor comments inline and in `mentor/`, and template hints in HTML comments. They can show you where evidence is missing, but never go into the body of the material.

3. **When there is no usable material**: say plainly "Your record has nothing on X yet."; do not draft, and do not fill in from general knowledge. Offer two choices: "Interview me about X" (a `bb-record` interview), or "tell you directly": once the user has told you, ask at most two key questions (first their own contribution, then the result or evidence), draft from what the user said with the source "this conversation (not saved)", and finally offer to save it.

4. **Check every claim** (before drafting, for each sentence you plan to write):
   - **Has a source**: it points to a heading or anchor (`{#r-…}`, `{#d-…}`) in some file, or to the user's own words in this conversation. Anything without a source is not written.
   - **Adds nothing**: no numbers, technologies, scale or results the source does not have; do not turn "background/goals" into achieved results (if the source says "lots of duplicated development", you may write "to address …", not "reduced duplicated development").
   - **Keep the user apart from the team**: only "My role" or content that explicitly says "I" counts as the user's own contribution; "Approach", "Key decisions", "Results" and the like that do not say who did it (including decisions that do not say who made the call) are written as the project's or team's results ("the team …", "the project …"), not credited to the user. Match the verb to the source: if the source says "was responsible for", do not write "led".
   - **Conflicts and doubts**: claims involving a conflict, `(unconfirmed)`, or a pending mentor question stay out of the body; when it matters a lot to the material, you may offer two versions for the user to choose, and explain under ❓.
   - **Private**: note each `<!-- private -->` passage and `visibility: ask` file used (one by one); when the use is outside (resumes default to outside, self-reviews to inside, and whatever the user says is for outside counts as outside) and a `visibility: private` file was used, note one general reminder only, without listing the files.

5. **Draft**: following the requirements for the type below, in the language the user asks for (by default the language of the user's request; if the data is in another language, translate directly, keep technical terms in their original form, and add or drop no facts in translation).

6. **Reply format** (light; no 📝/✅ blocks, since nothing was written):

   ```
   <the material: ready to copy, no notes or numbering mixed in>

   Sources
   - Point 1: <claim> ← data/projects/<file>.md "<heading>" {#r-…}
   - … (facts from this conversation: "this conversation (not saved)")

   ❓ Evidence needed
   - <what is missing, with one question that can be answered directly> (at most 3; "none" if there are none)

   🔒 Check before sharing
   - <private passages and ask files used, one by one>
   - Sources are private (the default); check before sharing. (only when the material is for outside use and drew on private files)
   (omit this section if neither applies)

   👉 You could say next:
   "…"
   ```

   The first 👉 line preferably opens an answer to the most important missing evidence (e.g. "The design system was adopted by … teams"); it can also be "Make it English", "Shorter", "Make it a self-review".
   In mentor mode, 👉 is aimed at the mentor (e.g. "Record this as a question", "Show the pending comments"), with no half sentences stating facts; if a fact the mentor adds answers an existing pending `question`, attach it to that comment instead of creating a duplicate (§6.4, §13.1).

7. **Afterwards**:
   - The user asks to change length, tone or language: regenerate, keeping facts and sources the same.
   - The user **adds or corrects facts** during this: use them in the draft first (source "this conversation (not saved)"), then ask whether to save them to the library; if so, restate, confirm, write and commit through the `bb-record` flow (§7). Do not write files on the side within the generating flow.
   - The user wants to save the generated text itself: explain that generated output does not go into the library (§17) and ask the user to copy it themselves; any new facts in it can go through `bb-record`.

## Resume bullets

- 1–3 bullets, one sentence each, starting with a verb: **what was done + key technology or decision + proven impact**. Concise and professional, ready to paste.
- Use quantified data when there is some, saying how it was measured; without data, use an accurate qualitative statement, or write only the action and decision; **never vague phrases like "significantly improved" or "greatly optimized"**; missing data goes under ❓.
- One project gets 1–2 bullets by default; with little material, write fewer rather than padding.
- Promise no ATS score or hiring outcome. Tailoring to a job description and PDF layout are outside this flow (see upstream `TODOs.md`).

## Performance self-review

- **Scope**: one project, or several projects in a time range. Filter by the start and end dates of projects and results; when a project crosses the boundary of the range and a result has no recorded date, it may be included, but note in Sources "Date not recorded; confirm it falls in this period." Do the same, and add it under ❓, when the dates themselves conflict or are marked `# unconfirmed` so it is unclear whether they fall in the range.
- **No double counting**: a result that appears both under "Key results" in the experience file and under "Results" in the project file counts once; list both places in Sources.
- **First sort it mentally into four blocks**: contribution (what I was responsible for), actions (how, key decisions, collaboration or leading people), results and impact (technical improvement, business impact), evidence needed. **Do not force** a block with no material; put the gap under ❓.
- **Output**: one copy-ready self-review paragraph (2–3 paragraphs for several projects), first person, about 120–200 words by default (200–300 characters in Chinese); with little material write less, never padding; follow requests for shorter, longer, more formal or more casual. Team results are written as "the team/project …", the user's own as "I …".

<!-- When adding a new material type later (e.g. STAR interview stories, promotion materials), add an equally short section here; the common steps stay the same. -->
