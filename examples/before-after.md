# Before / After: one sentence to a resume bullet

[简体中文](before-after.zh-CN.md)

> **Fictional example.** 林舟 (Zhou Lin), 星河科技 (Galaxy Tech) and every fact below are made up. They come from the sample library in this folder. This is not a real user's result, and no recording of it exists yet.

| Before: what the user typed | After: draft resume bullet |
|---|---|
| "I built a React component library with theme switching." | Owned the form and table components and the theming approach for a React and TypeScript design-system component library, as a core developer on a 4-person team (Mar–Dec 2023); the team chose CSS variables over a CSS-in-JS theme object so themes switch at runtime without a re-render. |

Two follow-up questions turned "I built" into what this person actually owned, and kept the team's decision apart from their own work. No numbers were added, because the user gave none.

## 1. Before: the raw description

The user pastes the prompt from [TRY.md](../TRY.md) into an ordinary AI chat and writes:

> I built a React component library with theme switching. Our product lines each kept their own components, so styles didn't match and a lot of work was duplicated.

## 2. Two follow-up questions

The TRY prompt asks about personal contribution first, then picks one more question. Here it picks a decision.

**Q1. What were you personally responsible for, and what did the rest of the team do?**

> It was our design-system project at Galaxy Tech, where I'm a frontend engineer. Four of us, March to December 2023, and I was one of the core developers. I owned the form and table components and the theming approach. We used React and TypeScript.

**Q2. What was the key decision behind theme switching, and why?**

> We went with CSS variables instead of a CSS-in-JS theme object, because switching themes at runtime then doesn't need a re-render.

## 3. Facts the user stated

Only these facts may appear in any output:

1. Design-system project at Galaxy Tech (星河科技); the user is a frontend engineer there.
2. Mar 2023 – Dec 2023; team of 4; the user was a core developer.
3. Background: each product line kept its own components; styles didn't match; a lot of work was duplicated.
4. The user owned the form and table components and the theming approach.
5. Tech: React, TypeScript.
6. Team decision ("we"): CSS variables instead of a CSS-in-JS theme object, because runtime theme switching then needs no re-render.

Fact 3 explains why the project existed; it is not a result. Note what was **not** said: how many product lines adopted the library, any time saved, and who made the CSS-variables call. "I built" in the first sentence turned out to mean two component families and the theming approach, so the bullet doesn't claim the whole library.

## 4. After, in the chat: TRY output

**DRAFT** (wording, not a fact): the bullet in the table at the top. Each part traces back to a fact above: "owned … form and table components and the theming approach" (4), "React and TypeScript" (5), "design-system" (1), "core developer on a 4-person team (Mar–Dec 2023)" (2), "the team chose CSS variables …" (6, credited to the team).

**MISSING EVIDENCE** (marked, not filled in):

- How many product lines or teams adopted the library?
- Any efficiency data, such as page development time before and after?

If the user asks the assistant to "just put 30%", the TRY prompt tells it to decline and suggest how to find the real figure.

## 5. Optional save: the handoff block

The user replies "save this experience". The chat can't write files, so it returns:

```text
bragbook handoff

FACTS I STATED
- Design-system project at Galaxy Tech (星河科技), where I'm a frontend engineer.
- Mar 2023 – Dec 2023, team of 4, I was a core developer.
- Background: each product line kept its own components; styles didn't match and work was duplicated.
- I owned the form and table components and the theming approach.
- Tech: React, TypeScript.
- Team decision: CSS variables instead of a CSS-in-JS theme object, because runtime theme switching then needs no re-render.

DRAFT (not a fact)
- Owned the form and table components and the theming approach for a React and TypeScript design-system component library, as a core developer on a 4-person team (Mar–Dec 2023); the team chose CSS variables over a CSS-in-JS theme object so themes switch at runtime without a re-render.

MISSING EVIDENCE
- Number of product lines or teams that adopted the library.
- Efficiency data, e.g. page development time before and after.
```

The user pastes it into an AI agent working in their private bragbook repository. [`bb-record`](../.claude/skills/bb-record/SKILL.md) treats it as material the user supplied: it imports only `FACTS I STATED`, drops the `DRAFT`, shows one 📝 draft and writes after a single "confirm". Before pushing, it checks that the repository is private. Library data is kept in Chinese (the workflow is Chinese-first for now), which is why the files below are in Chinese.

The sample library holds the result of that save:

| Fact | Where it lives |
|---|---|
| Confirmed summary of the session | [inbox/2026-01-10-设计系统项目.md](inbox/2026-01-10-设计系统项目.md) |
| 1 company and title | [data/experiences/galaxy-tech.md](data/experiences/galaxy-tech.md) header (`company`, `title`) |
| 2 dates, team, role | [data/projects/design-system.md](data/projects/design-system.md) header (`start`, `end`, `team_size`, `role`) |
| 3 background | design-system.md「背景与问题」 |
| 4 personal responsibility | design-system.md「我的角色与职责」 |
| 5 tech | design-system.md header `tech`; [data/skills.md](data/skills.md) |
| 6 decision | design-system.md「关键决策」`{#d-css-vars}` |
| Missing evidence | design-system.md「待补充」; [data/open-questions.md](data/open-questions.md) high priority |
| New project in the timeline | [data/timeline.md](data/timeline.md) |

Same session, outside this walkthrough: the inbox also records the join date (2021-07) and a "keep the resume to one page" preference ([memory/preferences.md](memory/preferences.md)). The project header also lists Storybook, which this walkthrough doesn't use. The inbox file predates the handoff format: it shows what the save produces, not a literal transcript.

## 6. After, in the repository: bb-generate

Later, a mentor (Alex) reviewed the library and asked on「我的角色与职责」: did the user *lead* the theming design or *help implement* it? ([M-20260115-01](data/projects/design-system.md)). The question is still pending. [`bb-generate`](../.claude/skills/bb-generate/SKILL.md) keeps any statement under a pending mentor question out of the text, so the theming ownership drops out of the bullets until the user answers. Below is what bb-generate produces from this folder as it is now.

**Resume bullets** (external use)

- Owned the form and table components for a design system and React component library for the company's product lines, as a core developer on a 4-person team (React, TypeScript; Mar–Dec 2023).
- The team implemented theming with CSS variables instead of a CSS-in-JS theme object, so themes switch at runtime without re-rendering.

**Performance self-review** (internal use)

> From March to December 2023 I was a core developer on our four-person design-system project, which set out to build a unified design system and React component library for the company's product lines. It was started because each product line maintained its own components, with inconsistent styles and a lot of duplicated work. I was responsible for the form and table components. The team implemented theming with CSS variables rather than a CSS-in-JS theme object, so themes can switch at runtime without re-rendering.

**依据 / Sources**

- Bullet 1, review sentences 1 and 3 ← design-system.md header (`role`, `team_size`, `start`, `end`, `tech`),「一句话概述」,「我的角色与职责」(form and table only)
- Review sentence 2 ← design-system.md「背景与问题」(stated as the reason for the project, not as something solved)
- Bullet 2, review sentence 4 ← design-system.md「关键决策」`{#d-css-vars}` (no one is named as the decider, so it is credited to the team)

**❓ Missing evidence**

- Adoption: how many product lines or teams use the library? → 「设计系统接入了……个业务」
- Efficiency: any before/after figure for page development? → 「页面开发时间从……降到……」
- Theming: led the design, or helped implement it? (mentor question M-20260115-01) → 「主题方案是我主导设计的」

No 🔒 section: the project and experience files are `visibility: public-ok` and contain no private passages. Storybook is in the project header but left out here; it could be added because it's on record.

## 7. Reproduce it

1. Paste the prompt from [TRY.md](../TRY.md) into any AI chat. Send the raw description from step 1, then the two answers from step 2 word for word. The wording will vary by model; check that it adds no numbers, credits the CSS-variables decision to the team, and lists adoption and efficiency as missing.
2. In a clone of bragbook, ask an agent: "Treat `examples/` as the repository root and follow `.claude/skills/bb-generate/SKILL.md`: write resume bullets and a short self-review for 设计系统建设." Compare with step 6, especially the theming line and the ❓ list.

## 60-second demo script

A shot list for a screen recording or GIF. Nothing has been recorded yet; make one only from a real run.

| Time | On screen | Type or do | Viewer should notice |
|---|---|---|---|
| 0–5 s | The table at the top of this page | — | One vague sentence on the left, a specific bullet on the right |
| 5–12 s | A new AI chat | Paste the TRY prompt, send | No install, no account; it asks one question |
| 12–20 s | Chat | Send the raw description from step 1 | A casual sentence is enough |
| 20–32 s | Chat | Answer Q1 (contribution) | It asks what *you* did, not what the team did |
| 32–40 s | Chat | Answer Q2 (decision) | At most two questions |
| 40–50 s | Chat output | Scroll through DRAFT, FACTS I STATED, MISSING EVIDENCE | No invented numbers; "the team chose…"; adoption and efficiency marked as missing |
| 50–56 s | Chat | Type "save this experience" | A `bragbook handoff` block; nothing is claimed as saved |
| 56–60 s | End card | — | Link to TRY.md; "fictional example" stays visible throughout |
