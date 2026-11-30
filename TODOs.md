# Roadmap

What's planned for Workory, in priority order. This file exists only in the upstream repository; it is deleted when users initialize their own career library. Shipped work moves to [`CHANGELOG.md`](CHANGELOG.md). To help with any item, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Current focus

Validate the core career-memory loop with real users: do they come back, without a reminder, to record a second and a third piece of work, and reuse it?

## P0: release readiness

- Finish the Codex scenario matrix and repeat Claude Code against the final RC. See [the recorded scope and results](tests/README.md).
- Run live installation using `INSTALL.md` and the web-template path, including real GitHub auth, baseline matching and final push. Record macOS, Windows, Linux and cloud results separately.
- Compare the Quick Try prompt with a plain "help me write a resume bullet" prompt on the same model and the same work description.
- Update English and Chinese guidance together when behavior changes. The final RC semantic review covered docs, skills and templates.
- Run the [5–10 participant protocol](tests/real-user-validation.md) and freeze feature development until the first feedback is collected.

## P1: career outputs

- **STAR interview stories**: a new `bb-generate` type built from each project's "Key decisions" and "Challenges".
- **Resumes tailored to a job description**: pick the best-matching experiences, adjust emphasis, use only `public-ok` content and confirm `ask` content item by item.
- Better evidence coaching during interviews and gap checks.
- A real, anonymized end-to-end case next to the fictional examples.
- Model compatibility notes based on the tests above.

## P2: ecosystem and advanced workflows

- **workory-mcp**: publish the read-only companion under its new name after verifying the package name, install, read-only behaviour, full and public modes, and conservative handling of missing or invalid `visibility`.
- An AI mentor and an anonymized review package, as lighter alternatives to inviting a person into the whole repository.
- Optional Claude Code plugin (commands like `/workory:record`); the template repository stays the main path.
- A short demo of a real agent session (no real personal data); shot list in [`examples/en/before-after.md`](examples/en/before-after.md).

## P3: later

- Typst / PDF resume layout.
- Personal website generated from `public-ok` content.
- Importing work records from other tools.
- Other storage hosts and a supported local-only setup.

## Non-goals

- Tracking who opens a resume or clicks its links.
- A hosted Workory database, accounts or a SaaS resume builder.
- Enterprise HR or team performance management.
- Automatic career scores or rankings.
- Telemetry of any kind.
