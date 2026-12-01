# Workory install guide (for AI assistants)

The user sent you a sentence like this one, possibly in another language:

> Set up my private Workory career library by following: https://raw.githubusercontent.com/oluul/Workory/main/INSTALL.md

It may carry a second line with the links from the preflight below, for hosts that cannot open this URL. If you cannot fetch this URL but the checked-out repository contains `INSTALL.md`, read that copy.

Your job: create a **private** repository under the user's own GitHub account to serve as their career library, and initialize it. **Do everything you can yourself.** Ask the user to act only for these things: logging in to or authorizing GitHub (in a cloud session, also creating the repository from the template link), answering setup questions (such as what to call them), and confirming the account and repository name.

Talk to the user in the language they used. This file lives only in the Workory upstream repository; it is deleted from the user's repository during setup.

## Ground rules

- **Private repositories only, never a fork**: a fork of a public repository is also public.
- **Never ask the user to paste a token or password into the chat**; always log in through the browser.
- **Check before you act** at every step. If a command fails, do not keep retrying it: stop, explain in plain words what happened and what the user needs to do (see “Troubleshooting” at the end).
- The user may be on macOS, Windows or Linux; adapt commands to the actual system (on Windows, `python3` may be `py -3`).

## Preflight: where you run and what GitHub access really works (read-only)

Do this before step 0 and before creating anything. Run only read-only checks.

1. **Name the host**, from what you can observe:
   - **Codex cloud**: a Codex task on the web (chatgpt.com/codex, “Work in > Cloud”) running in a cloud environment;
   - **local Codex**: the Codex CLI, IDE extension or desktop app with a shell on the user's computer;
   - **Claude Code on the web**: a cloud session from claude.ai/code, the Claude app's Code tab or `claude --cloud`;
   - **local Claude Code**: the Claude Code CLI, IDE extension or desktop app on the user's computer.

   If you cannot tell, ask the user this one question: “Are you using Codex or Claude Code, on the web or on your computer?”
2. **Probe GitHub access**, and report only what you saw: `git remote -v` and `git ls-remote origin HEAD` for a checked-out repository; `gh auth status --hostname github.com` (never `--show-token`); `gh repo view OWNER/REPO --json nameWithOwner,visibility` for the intended repository. Do not treat a session's GitHub tools, or a connector you have heard of, as installed until a probe succeeds; installing a GitHub App does not mean you can create or push to repositories. When a probe cannot run, say “not verified” for that item.
3. **Classify** the access and act on it:

| State | What you see | What to do |
|---|---|---|
| Ready to create | Local host, `gh` logged in | Step 0, then steps 1–5 |
| Not connected, or not verifiable | No GitHub login and no checked-out GitHub repository, or the probes cannot tell | Local: steps 1–2. Cloud: “Cloud sessions” step 1, the App link first |
| Connected, target missing | GitHub works, but the intended repository is not checked out or `gh repo view` cannot see it | Cloud: grant the GitHub App access to that one repository (“Cloud sessions”). Local: check the account with `gh auth status` |
| Connected, cannot create | GitHub access is proven, but this session has proven unable to create a private repository (for example, no `gh` login) | Cloud: “Cloud sessions” step 2, the template link; never try to create the repository another way |

## Cloud sessions (Codex cloud, Claude Code on the web)

Show every link below **as a clickable link in this conversation**, then wait for the user to reply “done” and run the preflight probes again here. A missing `gh` alone does not mean the GitHub App is missing: cloud sessions often have no `gh`. Judge the connection by the checked-out repository, `git ls-remote origin HEAD` and what the user sees in the product.

1. **Authorize first.** When the preflight shows no connection, or cannot verify one and needs the user's help, the first next step is this product's GitHub App link. The user picks the right account or organization and chooses **Only select repositories**: the library repository if it exists, otherwise the fewest they are comfortable with. Once the repository exists, they open the same link again and add it. They do not need to grant access to all repositories.
   - **Codex cloud**: <https://github.com/apps/chatgpt-codex-connector/installations/select_target>. This is the GitHub App “ChatGPT Codex Connector”, published by OpenAI. OpenAI's Codex docs only say to connect GitHub when you create an environment ([Codex settings › Environments](https://chatgpt.com/codex/settings/environments)). After authorizing, create or edit the environment for the library repository there. The ChatGPT apps or connectors list in chat settings is not where Codex cloud gets repository access.
   - **Claude Code on the web**: <https://github.com/apps/claude/installations/new>, the Claude GitHub App ([Anthropic: GitHub authentication options](https://code.claude.com/docs/en/claude-code-on-the-web#github-authentication-options)). If GitHub is already connected and the repository shows up, nothing new is needed. With the browser connection, a private repository appears only when the App is installed on its owner with access to it. With `/web-setup`, it appears when the user's local `gh` login can see it. Judge by the repository selector.
2. **Create the repository only when needed**: only after GitHub access is proven and this session has proven unable to create a private repository. Give <https://github.com/new?template_owner=oluul&template_name=Workory&owner=@me&name=career-library&visibility=private>. The user checks the Owner (their account, or an organization whose admins may see it) and the name. They make sure **Private** is selected, then click **Create repository**, and check the **Private** label on the new page. Never fork. If the App does not cover the new repository, repeat step 1's link to add it.
   - **Separate prerequisite**: some products cannot start a session or environment without a repository. Only then does the user create it with this link before step 1, and then authorize the App for it.
3. **Continue in the right session**: if the repository is still not checked out here, tell the user to start a new session or task with it. In Codex cloud, select the environment for the library repository and refresh it if needed. In Claude Code on the web, use <https://claude.ai/code?repositories=OWNER/REPO>. Ask them to send the same sentence again there.
4. **In the session with the library repository**: if `.workory/templates/init/` exists, follow the step 0 route for a freshly created repository, skipping the tool and login steps you cannot run. Step 4's privacy check is mandatory. It needs trusted, authenticated repository metadata showing **Private**. An anonymous 404 is not proof, and neither is the user's description of the GitHub page. If the check cannot run, write nothing. Explain this, and suggest finishing setup with a local assistant in a clone of the repository.

Local Codex and local Claude Code keep using whatever already works on the computer, usually the GitHub CLI login from step 2. They need no cloud GitHub App.

## Step 0: figure out where to start

- **The current directory contains `.bragbook/`**: stop. Automatic migration is unsupported. Keep the existing library and workflow intact. Back up the entire folder, including hidden files and Git history, before starting a separate private Workory library.
- **The current directory contains personal setup files**: follow the existing-files check in `bb-setup`. Inspect the setup state, including the baseline, checker, commit and final push. Preserve the files and use the recovery instructions if setup was interrupted.
- **The current directory is the Workory upstream repository itself** (`git remote get-url origin` points to `oluul/Workory`): do not initialize here. Start from step 1 and create a separate repository.
- **The current directory is a repository freshly created from the template and not yet initialized** (`.workory/templates/init/` exists and `origin` points to the user's own repository): check tools and GitHub access (steps 1–2; in a cloud session, the preflight instead), confirm the intended account and repository, then go to step 4. The same privacy check applies.
- **You run in Codex cloud or Claude Code on the web**: follow “Cloud sessions” above instead of steps 1–3.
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
2. Check: if `gh repo view <account>/<name>` finds a repository, the name is taken; pick another and ask again. If the local folder exists and is not empty, pick another. Do not create it inside another git repository.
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
| Template not found, or network timeout | Check the network; a company network or proxy may block GitHub. Ask the user to switch networks, or use the template link in “Cloud sessions” |
| A cloud session cannot see GitHub or the library repository | Follow “Cloud sessions”: give the product's App link, ask for only that repository, then probe again. Never ask for a token |
| Push returns 403 or asks for a password | Check the account and repository access. Use step 2's consent rule before any `gh auth setup-git`, honor a previous refusal, and summarize the outcome without raw diagnostics or credentials. Before retrying, recheck Git state and use the guarded push from `CLAUDE.md` §12. |
| Privacy verification is unavailable or fails | Stop initialization. Check the intended repository, GitHub access and connectivity. Ask the user to correct visibility themselves if needed, then rerun the verification. |
| Setup has partially written or committed files | Follow the recovery instructions in `bb-setup`. Preserve the existing files, including uncommitted changes. A filled-in owner name alone does not mean setup finished. |
| Push is rejected because remote history changed | Keep the local commit. Explain the divergence and ask the user how to reconcile it. Do not automatically merge, rebase or force-push. |
| The user has several GitHub accounts | Use the active account shown by `gh auth status`, and name it clearly when confirming in step 3 |
| Python cannot be installed | The records still work as Markdown, but the check script cannot run; say so, and do not report checks as passed |
| The user wants it under an organization | Use `<org>/<name>` as the repository name, and remind them that organization admins can see it |
