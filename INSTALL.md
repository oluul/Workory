# Workory install guide (for AI assistants)

The user sent you a sentence like this one, possibly in another language:

> Set up my private Workory career library by following: https://raw.githubusercontent.com/oluul/Workory/main/INSTALL.md

Your job: create a **private** repository under the user's own GitHub account to serve as their career library, and initialize it. **Do everything you can yourself.** Ask the user to act only for these three things: logging in to GitHub, answering setup questions (such as what to call them), and confirming the account and repository name.

Talk to the user in the language they used. This file lives only in the Workory upstream repository; it is deleted from the user's repository during setup.

## Ground rules

- **Private repositories only, never a fork**: a fork of a public repository is also public.
- **Never ask the user to paste a token or password into the chat**; always log in through the browser.
- **Check before you act** at every step. If a command fails, do not keep retrying it: stop, explain in plain words what happened and what the user needs to do (see “Troubleshooting” at the end).
- The user may be on macOS, Windows or Linux; adapt commands to the actual system (on Windows, `python3` may be `py -3`).

## Step 0: figure out where to start

- **The current directory contains `.bragbook/`**: stop. Automatic migration is unsupported. Keep the existing library and workflow intact. Back up the entire folder, including hidden files and Git history, before starting a separate private Workory library.
- **The current directory contains personal setup files**: follow the existing-files check in `bb-setup`. Inspect the setup state, including the baseline, checker, commit and final push. Preserve the files and use the recovery instructions if setup was interrupted.
- **The current directory is the Workory upstream repository itself** (`git remote get-url origin` points to `oluul/Workory`): do not initialize here. Start from step 1 and create a separate repository.
- **The current directory is a repository freshly created from the template and not yet initialized** (`.workory/templates/init/` exists and `origin` points to the user's own repository): check tools and GitHub access (steps 1–2), confirm the intended account and repository, then go to step 4. The same privacy check applies.
- **You run in a cloud or web environment and cannot create repositories under the user's GitHub account** (for example, Claude Code on the web): ask the user to open <https://github.com/new?template_name=Workory&template_owner=oluul>, choose themselves as Owner, set visibility to **Private**, and click **Create repository**; then start a new session with that repository and send the same sentence again. Stop here.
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
| Template not found, or network timeout | Check the network; a company network or proxy may block GitHub. Ask the user to switch networks, or use the web flow in step 0 |
| Push returns 403 or asks for a password | Check the account and repository access. Use step 2's consent rule before any `gh auth setup-git`, honor a previous refusal, and summarize the outcome without raw diagnostics or credentials. Before retrying, recheck Git state and use the guarded push from `CLAUDE.md` §12. |
| Privacy verification is unavailable or fails | Stop initialization. Check the intended repository, GitHub access and connectivity. Ask the user to correct visibility themselves if needed, then rerun the verification. |
| Setup has partially written or committed files | Follow the recovery instructions in `bb-setup`. Preserve the existing files, including uncommitted changes. A filled-in owner name alone does not mean setup finished. |
| Push is rejected because remote history changed | Keep the local commit. Explain the divergence and ask the user how to reconcile it. Do not automatically merge, rebase or force-push. |
| The user has several GitHub accounts | Use the active account shown by `gh auth status`, and name it clearly when confirming in step 3 |
| Python cannot be installed | The records still work as Markdown, but the check script cannot run; say so, and do not report checks as passed |
| The user wants it under an organization | Use `<org>/<name>` as the repository name, and remind them that organization admins can see it |
