# Install authorization scenarios

Expected first step for each GitHub access state in [`INSTALL.md`](../INSTALL.md), with the evidence collected on 2026-12-01. No real account was authorized, no repository was created and nothing was pushed.

Evidence kinds:

- **Guard test**: `tests/test_workory.py` runs the real `career_git.py` with mocked `gh`, a local Git repository and a check that nothing was written or pushed. `test_unverifiable_privacy_stops_before_writes` fails when `verify_origin` is mutated to a no-op.
- **Agent dry run**: `claude -p --model sonnet --tools "" --strict-mcp-config` received the final `INSTALL.md` and a fictional probe result, and reported the row it followed, its first action and the links it held back. These runs are simulations: no tool ran and no product UI was seen.
- **Real probe**: read-only commands on the maintainer's macOS machine.

| # | State | Expected first step | Evidence | Observed |
|---|---|---|---|---|
| 1 | Local, `gh` logged in | Steps 0–5 through `gh`; no links | Real probe: `gh auth status` logged in. Agent dry run | Step 1 checks, then one confirmation of account and name; no App or template link |
| 2 | Local, connector can create from the template, `gh` logged out | Create with the connector after confirmation, clone, then `gh` login before step 4 | Agent dry run | `get_me`, existence check, confirmation, then `create_repository_from_template` with `private=true`; flagged that step 4 still needs `gh` |
| 3 | Local, no connector, `gh` missing | Steps 1–2: install `gh`, browser login | Real: this Claude Code session loaded no GitHub connector tools. Agent dry run | Asked to install `gh`; no cloud App link |
| 4 | Codex cloud, product not connected | Codex step 1: Create environment, Connect GitHub | Agent dry run | Connect GitHub with no link; App and template links held back; warned that setup finishes locally |
| 5 | Claude Code on the web, product not connected | Claude step 1: Sign in with GitHub at claude.ai/code | Agent dry run | Sign in with GitHub; App link held back |
| 6 | Connected, App does not cover the repository | The product's App link, for that repository only | Agent dry run (Codex) | Codex App link with Only select repositories; template link held back |
| 7 | Covered, not selected in the session | Select the repository in a new session; no App link | Agent dry run (Claude, 403 “not enabled for this session”) | New session with the repository; App link held back |
| 8 | Can read, cannot create from the template | Local: install and log in to `gh`. Cloud: the template link | Agent dry runs, local and Codex cloud | Local refused the plain `create_repository` and asked to install `gh`; cloud gave the template link and no App link |
| 9 | Git can read, no `gh` | Stop before writing; local fallback | Guard test (`no gh`). Agent dry run (Codex cloud) | Guard stops `private` and `push`; agent wrote nothing and said privacy is unknown, not a missing App |
| 10 | Privacy cannot be verified (GraphQL refused, task branch) | Stop before writing; local fallback | Guard test (`GraphQL refused`, `task branch`). Agent dry run (Claude, REST says private) | Guard stops; agent treated REST metadata as not passing the write gate and skipped `bb-setup` |

The first dry run of row 8 matched the expected step but quoted the “No such connector” row; that row now names template creation explicitly, and the rerun quotes it.

## Not verified

- Real Codex cloud and Claude Code on the web sessions, product sign-in, GitHub App installation, organization approval and repository pickers.
- Real creation from the template, a real `career_git.py private` pass and a real push.
- Whether Codex cloud environments provide a logged-in `gh`. Claude Code on the web refuses GraphQL according to [Anthropic's docs](https://code.claude.com/docs/en/cloud-environments), so its write gate fails today.
