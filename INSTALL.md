# Workory install guide (for AI assistants)

The user sent you a sentence like this one, possibly in another language:

> Set up my private Workory career library by following: https://raw.githubusercontent.com/oluul/Workory/main/INSTALL.md

If you cannot fetch this URL but the checked-out repository contains `INSTALL.md`, read that copy. If you can read neither, tell the user and give them <https://github.com/oluul/Workory/blob/main/INSTALL.md> to open themselves.

Your job: create a **private** repository under the user's own GitHub account to serve as their career library, and initialize it. **Do everything you can yourself.** Ask the user to act only for these things: logging in to or authorizing GitHub, creating the repository from the template link when no tool here can, answering setup questions (such as what to call them), and confirming the account and repository name.

Talk to the user in the language they used. This file lives only in the Workory upstream repository; it is deleted from the user's repository during setup.

## Ground rules

- **Private repositories only, never a fork**: a fork of a public repository is also public.
- **Never ask the user to paste a token or password into the chat**; always log in through the browser.
- **Check before you act** at every step. If a command fails, do not keep retrying it: stop, explain in plain words what happened and what the user needs to do (see “Troubleshooting” at the end).
- The user may be on macOS, Windows or Linux; adapt commands to the actual system (on Windows, `python3` may be `py -3`).

## Preflight: where you run and what GitHub access really works (read-only)

Do this before step 0 and before creating anything. Run only read-only checks, and report only what you saw.

1. **Name the host**, from what you can observe:
   - **Codex cloud**: a Codex task on the web (chatgpt.com/codex, “Work in > Cloud”) running in a cloud environment;
   - **local Codex**: the Codex CLI, IDE extension or desktop app with a shell on the user's computer;
   - **Claude Code on the web**: a cloud session from claude.ai/code, the Claude app's Code tab or `claude --cloud`;
   - **local Claude Code**: the Claude Code CLI, IDE extension or desktop app on the user's computer.

   If you cannot tell, ask the user this one question: “Are you using Codex or Claude Code, on the web or on your computer?”
2. **List the GitHub tools this session really has**, local or cloud, before anything else: GitHub connector or MCP tools and platform GitHub tools that are loaded now, `gh`, and `git`. Count only tools declared in this session, not a connector you have heard of. These are different things and none proves another: the platform's GitHub connection or GitHub App is an authorization; a loaded tool is something you can call; `gh` is a separate client; `git` may reach GitHub through its own credentials or proxy.
3. **Judge each operation separately**, reusing whichever existing tool can do it. Mark each one **yes**, **no** or **unknown**, with the evidence:

| Operation | Counts as evidence | Does not count |
|---|---|---|
| Account | A connector's “current user” result; `gh auth status --hostname github.com` (never `--show-token`) | A missing `gh`, or a tool error |
| Target repository: exact `OWNER/REPO`, private, not a fork | Authenticated metadata from a connector's repository tool, `gh repo view OWNER/REPO --json nameWithOwner,visibility,isFork`, or the GitHub REST API through the session's authorized proxy (`gh api repos/OWNER/REPO`) | An anonymous 404, a public `git ls-remote`, the user's description of a page |
| Create a private repository from the Workory template | A tool whose declaration says it generates from a template, or `gh repo create --template` with a working `gh` login | A plain “create repository” tool: it makes an empty repository, not one from the template. Never create a repository just to test |
| Check out and run scripts | The repository is checked out here; `git ls-remote origin HEAD`; `python3 --version` | |
| Write gate (precondition to write) | `python3 .workory/scripts/career_git.py private OWNER/REPO` passes (step 4) | Connector metadata, or a successful clone |
| Persistent save | A guarded `career_git.py push OWNER/REPO` that succeeded in this session. Until then, report it as not yet saved | A passing write gate alone: it does not prove push access |

   - When a tool cannot do one operation, use the normal authorized `gh` or Git path for it where that applies. Do not ask the user to install another connector because it would be “preferred”, and do not widen any permission.
   - A missing `gh`, a tool error, a GraphQL refusal or a network failure leaves the item **unknown**, with the reason. It never proves that the GitHub App or the product connection is missing.
   - When an item stays unknown and it decides the next step, ask the user one short question about what they see, for example “In the repository picker, can you see `OWNER/REPO`?”, instead of sending a link.
4. **Check the write gate before asking the user to create or authorize anything.** Workory writes nothing personal until `career_git.py private OWNER/REPO` passes, and it runs again before every push. Today it needs a clean `main` branch and a working `gh` whose `gh repo view` reaches GitHub's GraphQL API. Connector metadata helps you choose and confirm the repository, but does not replace this check, and you must never skip or imitate it. If this host cannot pass it (no `gh`, GraphQL refused, a task branch other than `main`), say so now: this session can prepare the repository, and initialization finishes in a local assistant (“Local fallback” below).

Then go to the first matching row:

| Where | State | First next step |
|---|---|---|
| Local | `gh` logged in | Step 0, then steps 1–5. Loaded connector tools may still do the read-only checks |
| Local | A loaded connector can create from the template, `gh` not logged in | Create with the connector, clone with Git, then step 2 for `gh` before step 4 |
| Local | No loaded tool can create from the template, and `gh` is missing or logged out (even if `git` or a read-only connector works) | Steps 1–2. Never the cloud App links |
| Cloud | The product is not connected to GitHub | “Codex cloud” or “Claude Code on the web”, step 1 |
| Cloud | Connected, but the GitHub App does not cover the target repository | Step 2 there: the App link, for that repository only |
| Cloud | The repository is covered but not selected in this environment or session | Step 3 there: select it. No App link |
| Any | Access works, no tool here can create from the template | “Create from the template” |
| Any | Privacy cannot be verified here | Stop before writing; “Local fallback” |

Show only the link for the current step, as a clickable link. After the user reports “done”, run the preflight again.

### Codex cloud

1. **Connect GitHub in Codex**: in a new task choose **Work in › Cloud › Select environment › Create environment** (or **Settings › Codex Cloud › Environments › Create environment**), and **Connect GitHub** when prompted. If the **Default environment** is available, a task can start without a repository.
2. **Only when the App does not cover the repository**: <https://github.com/apps/chatgpt-codex-connector/installations/select_target> (the “ChatGPT Codex Connector” GitHub App, published by OpenAI). The user picks the right account or organization, chooses **Only select repositories** and adds just the library repository. They do not need all repositories. Then they return to Codex and refresh the environment.
3. **Select the repository**: create or edit the environment for the library repository, start a new task with it, and send the same sentence there.

### Claude Code on the web

1. **Connect GitHub in Claude**: at <https://claude.ai/code>, **Sign in with GitHub** when prompted; GitHub returns the user to claude.ai/code. On Team or Enterprise plans an Owner may first need to turn on the GitHub connector. **No repository** in the repository picker starts a session without one.
2. **Only when the App does not cover the repository**: <https://github.com/apps/claude/installations/new> (the Claude GitHub App, [Anthropic docs](https://code.claude.com/docs/en/web-quickstart)). A private repository appears only when the App is installed on its owner with access to it. The user chooses **Only select repositories**; an organization owner may need to approve. Then they return to claude.ai/code. A user who connected with `/web-setup` in the local Claude Code CLI instead sees what their local `gh` login can see; do not suggest it as a shortcut.
3. **Select the repository** in the repository picker of a new session and send the same sentence there. A repository not attached to the session gets a 403 that says it “is not enabled for this session”.
4. Claude Code's GitHub proxy refuses GraphQL, so `gh repo view` and the write gate fail there today. Use these steps to prepare the repository, then the “Local fallback”.

### Create from the template

Only when access works and no tool here can create a private repository from the template, or as a separate prerequisite when the product cannot start a session or environment without a repository: <https://github.com/new?template_owner=oluul&template_name=Workory&owner=@me&name=career-library&visibility=private>. First check that the repository does not already exist. The user checks the Owner (their account, or an organization whose admins may see it) and the name, makes sure **Private** is selected, clicks **Create repository**, and checks the **Private** label on the new page. Never fork. If the GitHub App does not cover the new repository, add it with the App link above.

### Local fallback

When privacy cannot be verified here, write nothing. Tell the user to finish on their computer: open Codex or Claude Code in an empty folder and send the same sentence. What to add depends on the evidence you have:

- **The target exists**, confirmed by authenticated metadata (the target-repository row) or by the creation you just made: name it in the reply, and have the user add that the repository `OWNER/REPO` already exists. The local assistant confirms it, clones it in step 3 and runs step 4.
- **Not created here**: say so plainly. The user sends the sentence alone and the local assistant follows steps 1–5 as usual.
- **Existence unknown** (for example the user may have used the template link, but no trusted metadata confirms it): say it could not be verified, never that it is ready or exists. The user adds that `OWNER/REPO` may already exist; the local assistant checks it in step 3 before creating anything. This guide only improves authorization guidance; it does not make cloud setup complete.

## Step 0: figure out where to start

- **The current directory contains `.bragbook/`**: stop. Automatic migration is unsupported. Keep the existing library and workflow intact. Back up the entire folder, including hidden files and Git history, before starting a separate private Workory library.
- **The current directory contains personal setup files**: follow the existing-files check in `bb-setup`. Inspect the setup state, including the baseline, checker, commit and final push. Preserve the files and use the recovery instructions if setup was interrupted.
- **The current directory is the Workory upstream repository itself** (`git remote get-url origin` points to `oluul/Workory`): do not initialize here. Start from step 1 and create a separate repository.
- **The current directory is a repository freshly created from the template and not yet initialized** (`.workory/templates/init/` exists and `origin` points to the user's own repository): check tools and GitHub access (the preflight; locally also steps 1–2), confirm the intended account and repository, then go to step 4. The same privacy check applies.
- **You run in Codex cloud or Claude Code on the web**: follow the preflight's cloud steps instead of steps 1–3.
- Otherwise (usually the user opened you in some directory on their own computer): start from step 1.

## Step 1: check the tools

Run these in order and fill in whatever is missing:

| Tool | Check | If missing |
|---|---|---|
| git | `git --version` | Ask the user to install it: <https://git-scm.com/downloads> |
| Python 3 | `python3 --version` (on Windows, try `py -3 --version`) | Ask the user to install it: <https://www.python.org/downloads/> |
| GitHub CLI | `gh --version` | macOS: `brew install gh`; Windows: `winget install --id GitHub.cli`; Linux: see <https://github.com/cli/cli#installation> |

You may run the install command for the user once they agree. If it needs an administrator password or fails, give the user the command to run themselves. On Windows, the terminal may need a restart before `gh` is found.

## Step 2: log in to GitHub

1. Run `gh auth status --hostname github.com` without `--show-token`. Summarize only the login outcome and account. If logged in, go to sub-step 4.
2. If not logged in, **do not run the login command yourself**: it blocks while waiting for the browser, and you cannot see the one-time code it prints in time. Ask the user to run it in their own terminal (in Claude Code they can type `!` followed by the command in the input box):

   ```bash
   gh auth login -h github.com -p https -w
   ```

   Tell the user: an 8-character code appears and a GitHub page opens in the browser; paste the code and click Authorize. If asked “Authenticate Git with your GitHub credentials?”, choose Yes only if you want to configure Git credentials on this computer and have explicitly agreed. Honor a previous refusal unless the user explicitly reverses it. Reply “done” when finished.
3. Run the same auth status check again to confirm.
4. Ask before running `gh auth setup-git`: it changes this computer's global Git settings so that pushes to github.com use the gh login. Run it only with explicit consent. If the user previously declined, skip it unless they explicitly reverse that decision. Keep tokens, credentials and raw diagnostic output out of logs and replies.

## Step 3: create the private repository

1. **Ask once, with defaults** (the user can just reply “OK”):
   - account: the one found in step 2;
   - repository name: default `career-library`;
   - local folder: default a folder with the same name in the user's home directory (such as `~/career-library`).
2. Check: if the user says they already created, or may have created, the library repository (for example on the web), check it with `gh repo view <account>/<name>`. If it does not exist, create it in sub-step 3. If it exists, confirm with the user that it is that repository, clone it with `gh repo clone <account>/<name>` instead of creating one, and go to sub-step 5. Otherwise, if `gh repo view <account>/<name>` finds a repository, the name is taken; pick another and ask again. If the local folder exists and is not empty, pick another. Do not create it inside another git repository.
3. From the parent directory of the local folder, run:

   ```bash
   gh repo create <account>/<name> --template oluul/Workory --private --clone
   ```

4. Copying the template can take a few seconds. If cloning fails, or the cloned folder has no `CLAUDE.md`, wait 5 seconds and run `gh repo clone <account>/<name>`; retry up to 3 times.
5. Change into this folder and run all remaining steps there.

## Step 4: initialize

1. For both creation paths, run `python3 .workory/scripts/career_git.py private OWNER/REPO` with the confirmed repository. Stop on any failure, including unavailable or unknown visibility. Write no personal settings or data until it succeeds. Only the user may change repository visibility.
2. Read the new repository's `CLAUDE.md` in full and follow `.claude/skills/bb-setup/SKILL.md` through its guarded final push. Confirm the library language, then ask for personal settings one question at a time. Setup owns the push, so do not push a second time here.

## Step 5: wrap up

Tell the user, briefly (if the check, commit or push did not finish, say exactly how far it got instead of calling it ready):

- the repository URL (`https://github.com/<account>/<name>`) and the local folder;
- how to use it from now on: open the AI assistant in this folder (for example `cd ~/career-library && claude`), or pick this repository in Claude Code on the web (<https://claude.ai/code>), then just talk;
- 2–3 things they can send right away, such as “I have an old résumé, import it for me” or “First list all my jobs in order” (phrase them in the user's language).
- if they tried Workory first ([TRY.md](TRY.md)), they can paste the `workory handoff` block here; the assistant restates the facts and saves them once they confirm.

## Troubleshooting

| Symptom | What to do |
|---|---|
| `gh repo create` says the name already exists | Pick another name and confirm with the user |
| Template not found, or network timeout | Check the network; a company network or proxy may block GitHub. Ask the user to switch networks, or use “Create from the template” |
| A cloud session cannot see GitHub or the library repository | Use the preflight table: product connection, App coverage or repository selection are separate fixes. Never ask for a token |
| Push returns 403 or asks for a password | Check the account and repository access. Use step 2's consent rule before any `gh auth setup-git`, honor a previous refusal, and summarize the outcome without raw diagnostics or credentials. Before retrying, recheck Git state and use the guarded push from `CLAUDE.md` §12. |
| Privacy verification is unavailable or fails | Stop initialization. Check the intended repository, GitHub access and connectivity. Ask the user to correct visibility themselves if needed, then rerun the verification. |
| Setup has partially written or committed files | Follow the recovery instructions in `bb-setup`. Preserve the existing files, including uncommitted changes. A filled-in owner name alone does not mean setup finished. |
| Push is rejected because remote history changed | Keep the local commit. Explain the divergence and ask the user how to reconcile it. Do not automatically merge, rebase or force-push. |
| The user has several GitHub accounts | Use the active account shown by `gh auth status`, and name it clearly when confirming in step 3 |
| Python cannot be installed | The records still work as Markdown, but the check script cannot run; say so, and do not report checks as passed |
| The user wants it under an organization | Use `<org>/<name>` as the repository name, and remind them that organization admins can see it |
