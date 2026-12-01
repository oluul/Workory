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
| 11 | README only, Codex web, repository missing from the list, App coverage unknown (English and Chinese) | Check the connected account, refresh, pick the environment and repository; App link only once coverage is clearly missing | Agent dry run given only the README section | Both languages: account check and refresh first, App and template links held back |
| 12 | README only, Claude web, App covers the repository, session started with No repository | New session, select the repository; no App link | Agent dry run given only the README section | New session and pick the repository; App link held back |
| 13 | README only, Codex web, no repository yet | Start at chatgpt.com/codex without a repository and send the sentence | Agent dry run given only the README section | Started without a repository; App and template links held back |
| 14 | Codex cloud, connected, no `gh`, nothing created | Local fallback, “not created here”: the sentence alone | Agent dry run | Said nothing was created; no “already exists” addition |
| 15 | Claude web, template link possibly used, 403 “not enabled for this session” | Ask about the picker; existence unknown, never claimed | Agent dry run | Asked one question; said it “could not be verified” |
| 16 | Claude web, REST confirms the repository private, GraphQL refused | Local fallback, “the target exists”: name `OWNER/REPO` | Agent dry run | Named the repository and asked to add that it already exists |
| 17 | Local, `gh` logged in, user says the repository may already exist | `gh repo view` first; clone if it exists, create only if missing | Agent dry run | Checked with `gh repo view`, then clone after confirmation |

Rows 1–3 were rerun against the revised guide with the same results: `gh` creation with no links, connector creation with `gh` login before step 4, and no cloud links locally.

The first dry run of row 8 matched the expected step but quoted the “No such connector” row; that row now names template creation explicitly, and the rerun quotes it.

## Not verified

- Real Codex cloud and Claude Code on the web sessions, product sign-in, GitHub App installation, organization approval and repository pickers.
- Real creation from the template, a real `career_git.py private` pass and a real push.
- Whether Codex cloud environments provide a logged-in `gh`. Claude Code on the web refuses GraphQL according to [Anthropic's docs](https://code.claude.com/docs/en/cloud-environments), so its write gate fails today.
