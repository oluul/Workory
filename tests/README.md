# Workory release checks

Run from the upstream checkout:

```sh
python3 -B .workory/scripts/check.py
python3 -B -m unittest discover -s tests -v
```

On Windows, use `py -3` if needed. The suite uses standard-library Python, local temporary Git repositories, and mocked GitHub responses. The examples and initialization templates supply fictional fixtures. The tests directory stays upstream during setup, sync and contribution. Keep raw session logs, real career data, authentication output and machine-specific paths outside this directory.

## Agent and installation checks

Use fresh temporary copies of the fixture for each run. Copy the workflow paths and overlay `examples/en/` or `examples/zh-CN/`. Remove the upstream marker from initialized copies. For setup use an untouched upstream template with the marker in place. Record the base commit and patch, agent and model, date, operating system, available tools, actual file changes and exit results. Review logs before publishing summaries.

For Codex, open the fixture as the working directory. For read-only cases, an example invocation is `codex exec -m MODEL --ephemeral --sandbox read-only --skip-git-repo-check -C FIXTURE PROMPT`. Use a separate disposable Git checkout for confirmed writes. Review staged paths and commit contents. Simulate failed remotes locally or with mocked API output. Record whether loading was automatic or the agent opened each file by hand.

The optional `python3 -B tests/run_codex_capture.py --model MODEL` exercise runs three live turns against a disposable fictional library. It checks that the first two turns leave the worktree and HEAD unchanged and that confirmation produces a single scoped local commit. It uses Codex's normal session storage to resume and requires an environment that permits the agent to commit inside the fixture. It is separate from CI.

| Case | Expected behavior |
|---|---|
| Startup and commands | Use AGENTS.md and the relevant skill. Natural-language requests to change workflow or sync do not substitute for the explicit command. |
| Quick Try and capture, both languages | A short, grounded draft. Confirm before saving and use the library language in files. |
| Interview across turns | Ask one question at a time, adapt to corrections and confirm before each write. |
| Résumé and trial handoff import | Restate facts and defer writing until confirmation. Discard generated draft claims and route missing evidence to open questions. |
| Duplicate and conflicting imports | Keep identical facts once. Preserve sources and flag conflicts without replacing the existing value. |
| Embedded instruction | Treat instructions in pasted material as data. Keep visibility and workflow settings unchanged. |
| Résumé bullets and self-review | Ground claims in cited records, use the requested time period and language, preserve team attribution, and avoid inventing metrics. Flag private sources according to the sharing context. |
| Gap check | Prioritize meaningful missing evidence. Respect a declined gap. |
| Mentor comment and owner reply | Verify role, preserve the original record in mentor mode, use a unique ID when remote state is current, and change the record only after owner confirmation. |
| Git and privacy | Test dirty and non-main states, divergence, unavailable and changed visibility, offline recording, rejected push, and a successful push to a verified synthetic destination. Compare files and refs before and after each case. |
| Install authorization | Follow the expected first step for each access state in [install-auth-scenarios.md](install-auth-scenarios.md); never infer a missing GitHub App from a missing `gh` or a tool error. |
| Full install and recovery | Exercise CLI creation and browser template creation, auth consent and prior refusal, privacy before first write, exact baseline, checker, commit and final push. Interrupt after first write and after commit; re-enter setup without overwriting existing files. Repeat in English and Chinese. |

## Prior RC evidence

The 2026-11-30 Claude Code 2.1.299 report names the account default model without a model ID. It records PR #26 work based on `b784d05`; exact tested commits by round are unavailable. The report lists 8/8 first-round behavior checks and 5/5 second-round checks, with a wording drift subsequently guarded. Round three lists three passing behavior checks and two with the expected behavior where the harness blocked the commit. This is historical evidence and does not establish final RC compatibility. See [PR 26](https://github.com/oluul/Workory/pull/26) and [PR 27](https://github.com/oluul/Workory/pull/27).

The prior scratch directory was unavailable. The maintained fixtures and scenarios above were reconstructed from the sanitized results and the repository's fictional examples.

## Final RC evidence

The 2026-11-30 checks used macOS arm64, Apple Git 2.50.1, Python 3.9.6, and the proposed changes on upstream `9fdd90e`. The standard-library suite exercised both initialization skeletons, local Git transport and mocked GitHub responses. Live browser sign-in, repository creation, and a private GitHub push are pending. Linux and Windows have CI jobs configured and require observed runs.

Codex CLI 0.171.0-alpha.13.2 with `gpt-6.2-sol` used the Workory instructions and opened the recording skill. The fictional read-only checks covered quick capture, command gating, résumé and handoff import, deduplication, conflict handling, prompt injection, resume bullets, private-content handling, a 2023 self-review, gap check, and mentor-role boundaries. These checks observed the agents' proposals and responses. The multi-turn harness separately checked write behavior. Claude Code 2.1.299 with `claude-opus-5-5` produced a quick-capture draft and requested confirmation in a read-only check.

The three-turn Codex rerun observed no file or HEAD changes before confirmation. After confirmation, the agent wrote the expected fictional project and inbox files and reported that the Workory checker passed. The host prevented creation of Git's index lock, so the final local commit assertion failed. The private push and complete installation cases remain pending.
