---
name: bb-mentor-feedback
description: Help the user go through comments their mentor left, one by one (accept, partly accept, decline, or answer a question), and update each comment's status and reply. Use when the user, in any language, asks to see, handle or respond to their mentor's comments or feedback, or asks what the mentor said; also offer it when pending comments are found at session start. User mode only.
---

# bb-mentor-feedback: handle mentor comments

Rules: `CLAUDE.md` at the repository root (§6, §7).

Fixed strings are shown in English; write them into files in the library's language and reply in the language the person is speaking (CLAUDE.md §9, §13; `.workory/vocabulary.md`). When updating an existing comment, keep the language its header already uses (CLAUDE.md §6).

## Steps

1. **Confirm identity and sync**: make sure this is user mode (CLAUDE.md §0); get the latest `main` as in CLAUDE.md §12.
2. **Build the list**: using the scan rules of CLAUDE.md §6.3 (scan only `data/` and `mentor/`, skip comments and code blocks, count only real IDs), find comment headers and `###` headings in `mentor/` whose status is `pending` or `待处理`. List them grouped by file: ID, type, one-line summary. Give the total first, plus a short summary of the "Summary" in the mentor's most recent review.
3. **Handle them one at a time** (the user can skip or stop at any time):
   - Show the full comment and the passage it comments on.
   - **question**: the user answers → useful information goes into the records through the `bb-record` flow (filter, restate, confirm, write) → status `answered`.
   - **suggestion / rewrite**: the user decides to accept, partly accept, or decline. When accepting or partly accepting changes the body, restate the revised content through the `bb-record` flow and, after confirmation, **replace the original text directly** (this is a user-confirmed change, so the keep-both conflict rule of CLAUDE.md §8 does not apply; check against §8 only if the rewrite also changes facts) → status `accepted` / `partial`. When declining, ask for a reason (optional) → status `declined`.
   - **note**: the user acknowledges or responds → status `answered`.
   - Appending a reply: for an inline comment block, append two lines starting with `>` inside the block (one line with just `>`, one line `> **Reply from <owner_name> (YYYY-MM-DD)**: …`), otherwise the reply falls outside the quote block; for a `###` entry in `mentor/`, add one line `**Reply from <owner_name> (YYYY-MM-DD)**: …` at the end of the entry. Update the status in the header too. **Never delete a comment.**
4. **Commit**: commit after each comment (or small batch); body changes use `feat(data)`/`fix(data)`, status and reply updates use `docs(mentor/reply)`, all with the footer `Refs: <ID>` (CLAUDE.md §10); use the guarded push in CLAUDE.md §12. Mark the outcome of each comment with ✅ / 🟡 / ❌ / 💬 / ⏳ (§13).
5. **Wrap up**: summarize how many were handled and how many remain; list what was not recorded this time, per CLAUDE.md §2.1.
