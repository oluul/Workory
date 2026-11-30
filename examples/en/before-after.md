# Before / After: one sentence to a resume bullet

**English** · [简体中文](../zh-CN/before-after.md)

> **Fictional example.** Robin Vale, Kestrel Freight and every fact below are made up. They come from the sample library in this folder. This is not a real user's result, and no recording of it exists yet. The Chinese walkthrough uses a different fictional person.

| Before: what the user typed | After: draft resume bullet |
|---|---|
| "I worked on moving our shipment tracking from nightly batches to real time." | Designed the event schema and built the ingestion service for a real-time shipment-tracking pipeline (Python, Kafka; 5-person team, 2023), handling duplicate and out-of-order carrier updates; the pipeline cut the median delay for customer-visible status from about 18 hours to under 5 minutes. |

Two follow-up questions turned "I worked on" into what Robin actually built, and kept the team's result apart from Robin's own work. The only numbers are the ones Robin gave. An internal support figure was flagged and left out of the bullet.

## 1. Before: the raw description

The user pastes the prompt from [TRY.md](../../TRY.md) into an ordinary AI chat and writes:

> I worked on moving our shipment tracking from nightly batches to real time. Carriers used to send status updates in a file every night, so customers saw where their parcel was a day late and kept asking support.

## 2. Two follow-up questions

The TRY prompt asks about personal contribution first, then picks one more question. Here it picks impact.

**Q1. What were you personally responsible for, and what did the rest of the team do?**

> This was at Kestrel Freight, where I'm a backend engineer. Five of us, January to September 2023. I designed the event schema and built the ingestion service that turns carrier updates into events. I also made the consumer handle duplicates and out-of-order updates. We used Python and Kafka.

**Q2. What changed after launch, and how do you know?**

> On our ops dashboard, the median delay from a carrier update to what customers see went from about 18 hours to under 5 minutes in the first month. Our internal support report also says "where is my shipment" tickets fell by about 30% the next quarter.

## 3. Facts the user stated

Only these facts may appear in any output:

1. Real-time shipment-tracking project at Kestrel Freight; the user is a backend engineer there.
2. Jan 2023 – Sep 2023; team of 5.
3. Background: carriers sent status updates in nightly files; customers saw positions a day late and asked support.
4. The user designed the event schema and built the ingestion service that turns carrier updates into events.
5. The user made the consumer handle duplicate and out-of-order updates.
6. Tech: Python, Kafka.
7. Result, measured on the ops dashboard: median delay to customer-visible status went from about 18 hours to under 5 minutes in the first month.
8. Result, from an internal support report: "where is my shipment" tickets fell by about 30% the next quarter.

Fact 3 explains why the project existed; it is not a result. Facts 7 and 8 are outcomes of the whole pipeline, so they are credited to the pipeline, not to Robin alone. Fact 8 is an internal figure: the TRY prompt keeps it out of the draft unless the user confirms it is public. Note what was **not** said: how many carriers are connected, and who decided to use Kafka.

## 4. After, in the chat: TRY output

**DRAFT** (wording, not a fact): the bullet in the table at the top. Each part traces back to a fact above: "designed the event schema and built the ingestion service" (4), "real-time shipment-tracking pipeline" (1), "Python, Kafka" (6), "5-person team, 2023" (2), "handling duplicate and out-of-order carrier updates" (5), "the pipeline cut the median delay …" (7, credited to the pipeline).

**Flagged**: the 30% ticket drop (8) comes from an internal report, so it stays out of the draft until the user says it can be shared.

**MISSING EVIDENCE** (marked, not filled in):

- How many carriers send updates through the pipeline?
- Can the support-ticket figure be used outside the company?

If the user asks the assistant to "just say it handled millions of events", the TRY prompt tells it to decline and suggest where to find the real figure.

## 5. Optional save: the handoff block

The user replies "save this experience". The chat can't write files, so it returns:

```text
bragbook handoff

FACTS I STATED
- Real-time shipment-tracking project at Kestrel Freight, where I'm a backend engineer.
- Jan 2023 – Sep 2023, team of 5.
- Background: carriers sent status updates in nightly files; customers saw positions a day late and asked support.
- I designed the event schema and built the ingestion service that turns carrier updates into events.
- I made the consumer handle duplicate and out-of-order updates.
- Tech: Python, Kafka.
- Ops dashboard: median delay to customer-visible status went from about 18 hours to under 5 minutes in the first month.
- Internal support report (not public): "where is my shipment" tickets fell by about 30% the next quarter.

DRAFT (not a fact)
- Designed the event schema and built the ingestion service for a real-time shipment-tracking pipeline (Python, Kafka; 5-person team, 2023), handling duplicate and out-of-order carrier updates; the pipeline cut the median delay for customer-visible status from about 18 hours to under 5 minutes.

MISSING EVIDENCE
- Number of carriers connected to the pipeline.
- Whether the support-ticket figure can be shared outside the company.
```

The user pastes it into an AI agent working in their private bragbook repository. [`bb-record`](../../.claude/skills/bb-record/SKILL.md) treats it as material the user supplied: it imports only `FACTS I STATED`, drops the `DRAFT`, shows one 📝 draft and writes after a single "confirm". Before pushing, it checks that the repository is private. This sample library is set to `language: en`, so its files use the English headings.

The sample library holds the result of that save:

| Fact | Where it lives |
|---|---|
| Confirmed summary of the session | [inbox/2026-02-03-tracking-pipeline.md](inbox/2026-02-03-tracking-pipeline.md) |
| 1 company and title | [data/experiences/kestrel-freight.md](data/experiences/kestrel-freight.md) header (`company`, `title`) |
| 2 dates, team | [data/projects/tracking-pipeline.md](data/projects/tracking-pipeline.md) header (`start`, `end`, `team_size`) |
| 3 background | tracking-pipeline.md "Background and problem" |
| 4 personal responsibility | tracking-pipeline.md "My role" |
| 5 duplicates and ordering | tracking-pipeline.md "Challenges" |
| 6 tech | tracking-pipeline.md header `tech`; [data/skills.md](data/skills.md) |
| 7 latency result | tracking-pipeline.md "Results" `{#r-latency}` |
| 8 ticket result | tracking-pipeline.md "Results" `{#r-tickets}`, inside a `<!-- private -->` block |
| Missing evidence | tracking-pipeline.md "Open questions"; [data/open-questions.md](data/open-questions.md) high priority |
| New project in the timeline | [data/timeline.md](data/timeline.md) |

Same session, outside this walkthrough: the inbox also records the join date (2022-04), the earlier job at Paperlane, two smaller projects, the Kafka and normalize-at-ingestion decisions, and two resume preferences ([memory/preferences.md](memory/preferences.md)). The project header also lists PostgreSQL, which this walkthrough doesn't use.

## 6. After, in the repository: bb-generate

Later, a mentor (Sam) reviewed the library and asked on "My role": did Robin design the event schema alone, or together with the platform team? ([M-20260210-01](data/projects/tracking-pipeline.md)). The question is still pending. [`bb-generate`](../../.claude/skills/bb-generate/SKILL.md) keeps any statement under a pending mentor question out of the text, so schema design drops out of the bullets until Robin answers. Below is what bb-generate produces from this folder as it is now.

**Resume bullets** (external use)

- Built the ingestion service for a real-time shipment-tracking pipeline and made its consumer idempotent against duplicate and out-of-order carrier updates (Python, Kafka; 5-person team, Jan–Sep 2023).
- The pipeline cut the median delay from a carrier update to customer-visible status from about 18 hours to under 5 minutes (ops dashboard, first month after launch).

**Performance self-review** (internal use)

> From January to September 2023 I worked on our five-person project to replace nightly carrier batch files with a real-time tracking pipeline. It was started because customers saw shipment positions up to a day old and asked support about them. I built the ingestion service that turns carrier updates into events, and I made the consumer idempotent so it ignores duplicates and older events. The team chose Kafka over our existing Postgres queue table so events can be replayed after a bug and read by several consumers. In the first month after launch, the median delay to customer-visible status went from about 18 hours to under 5 minutes, and "where is my shipment" tickets fell by about 30% in the following quarter.

**Sources**

- Bullet 1, review sentences 1 and 3 ← tracking-pipeline.md header (`team_size`, `start`, `end`, `tech`), "Summary", "My role" (ingestion service only), "Challenges"
- Review sentence 2 ← tracking-pipeline.md "Background and problem" (stated as the reason for the project, not as something solved)
- Review sentence 4 ← tracking-pipeline.md "Key decisions" `{#d-kafka}` (no one is named as the decider, so it is credited to the team)
- Bullet 2, review sentence 5 ← tracking-pipeline.md "Results" `{#r-latency}`, `{#r-tickets}` (pipeline results, not credited to Robin alone)

**❓ Evidence needed**

- Event schema: designed alone, or with the platform team? (mentor question M-20260210-01) → "I designed the event schema … (on my own / with the platform team)"
- Scale: how many carriers send updates through the pipeline? → "The pipeline takes updates from … carriers"
- Ticket figure: can the 30% drop be used outside the company? → "The ticket figure can / can't be shared"

**🔒 Check before sharing**

- tracking-pipeline.md "Results" `{#r-tickets}`: the ticket figure is in a `<!-- private -->` block. It is used only in the self-review (internal), not in the bullets.
- Sources are private (the default); check before sharing.

The "Challenges" section says Robin made the consumer idempotent, so that is Robin's work; the Kafka decision names no decider, so it goes to the team. The normalize-at-ingestion decision and PostgreSQL are on record but left out to keep the bullets short.

## 7. Reproduce it

1. Paste the prompt from [TRY.md](../../TRY.md) into any AI chat. Send the raw description from step 1, then the two answers from step 2 word for word. The wording will vary by model; check that it adds no numbers, credits the latency result to the pipeline, keeps the 30% out of the draft and flags it.
2. In a clone of bragbook, ask an agent: "Treat `examples/en/` as the repository root and follow `.claude/skills/bb-generate/SKILL.md`: write resume bullets and a short self-review for the tracking pipeline project." Compare with step 6, especially the schema-design line, the ❓ list and the 🔒 list.

## 60-second demo script

A shot list for a screen recording or GIF. Nothing has been recorded yet; make one only from a real run.

| Time | On screen | Type or do | Viewer should notice |
|---|---|---|---|
| 0–5 s | The table at the top of this page | — | One vague sentence on the left, a specific bullet on the right |
| 5–12 s | A new AI chat | Paste the TRY prompt, send | No install, no account; it asks one question |
| 12–20 s | Chat | Send the raw description from step 1 | A casual sentence is enough |
| 20–32 s | Chat | Answer Q1 (contribution) | It asks what *you* did, not what the team did |
| 32–40 s | Chat | Answer Q2 (impact) | At most two questions |
| 40–50 s | Chat output | Scroll through DRAFT, FACTS I STATED, MISSING EVIDENCE | Only the user's numbers; the result goes to the pipeline; the internal 30% is flagged, not in the bullet |
| 50–56 s | Chat | Type "save this experience" | A `bragbook handoff` block; nothing is claimed as saved |
| 56–60 s | End card | — | Link to TRY.md; "fictional example" stays visible throughout |
