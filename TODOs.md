# TODOs

What's planned next for bragbook. This file exists only in the upstream repository; it is deleted when users initialize their own career library. To help with any item, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## 1. Resumes tailored to a job description

Already in place: `bb-generate` turns material into resume bullets and performance self-reviews (shown only in the conversation, with sources). What follows is not done yet.

- Given a job description (JD), the assistant picks the best-matching experiences, projects and results from the career library, adjusts emphasis and wording, and generates resume content for that role.
- Typeset with [Typst](https://typst.app/), offer a few templates, and output PDF.
- Record each generated resume: which JD it targets, which material it used, and when it was generated, for later review. Use only `public-ok` content; confirm `ask` content item by item before generating.

## 2. Tracking resume opens

- **Links to the personal website**: give each resume a unique parameter (e.g. `?ref=<JD ID>`) so the website can count visits from each resume.
- **Other links** (GitHub, portfolio, etc.): use a short-link service with analytics and generate separate short links per resume.
- Note: how often the PDF itself is opened cannot be measured directly; only link clicks can.

## 3. Personal website

- Generate personal website content from the career library (experience timeline, project details, technical decision write-ups), sharing the same material as the resume.

## 4. Interview preparation

- A new material type for `bb-generate`: turn each project's "Key decisions" and "Challenges" sections into STAR-format interview stories that map to common behavioral questions.

## 5. Claude Code plugin

- Package the skills as a Claude Code plugin, so commands can look like `/bragbook:record` and installing and upgrading is easier.
- A plugin only works in Claude Code, not other AI tools, so the template repository stays the main path and the plugin is optional.

## 6. Project page and evidence

- Record a 45–60 s demo (GIF) from a real run for the README; the shot list is in [`examples/en/before-after.md`](examples/en/before-after.md).
- Add a real, anonymized end-to-end case alongside the fictional examples.
- Write model compatibility notes based on real tests.
- Set the GitHub About description and topics.
