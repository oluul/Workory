# bragbook install guide (for AI assistants)

The user sent you a sentence like one of these:

> BragBook: please follow https://raw.githubusercontent.com/oluul/bragbook/main/INSTALL.md to set up my career data source.

> BragBook：请按 https://raw.githubusercontent.com/oluul/bragbook/main/INSTALL.md 的说明，帮我建好我的职业数据源。

Your job: create a **private** repository under the user's own GitHub account to serve as their career library, and initialize it. **Do everything you can yourself.** Ask the user to act only for these three things: logging in to GitHub, answering setup questions (such as what to call them), and confirming the account and repository name.

Talk to the user in the language they used (Chinese if they sent the Chinese sentence). This file lives only in the bragbook upstream repository; it is deleted from the user's repository during setup.

## Ground rules

- **Private repositories only, never a fork**: a fork of a public repository is also public.
- **Never ask the user to paste a token or password into the chat**; always log in through the browser.
- **Check before you act** at every step. If a command fails, do not keep retrying it: stop, explain in plain words what happened and what the user needs to do (see “Troubleshooting” at the end).
- The user may be on macOS, Windows or Linux; adapt commands to the actual system (on Windows, `python3` may be `py -3`).

## Step 0: figure out where to start

- **The current directory is an initialized library** (`.bragbook/config.md` exists and `owner_name` is filled in): tell the user it is already set up and they can start talking about their work. Stop here.
- **The current directory is the bragbook upstream repository itself** (`git remote get-url origin` points to `oluul/bragbook`): do not initialize here. Start from step 1 and create a separate repository.
- **The current directory is a repository freshly created from the template and not yet initialized** (`.bragbook/templates/init/` exists and `origin` points to the user's own repository): go to step 4.
- **You run in a cloud or web environment and cannot create repositories under the user's GitHub account** (for example, Claude Code on the web): ask the user to open <https://github.com/new?template_name=bragbook&template_owner=oluul>, choose themselves as Owner, set visibility to **Private**, and click **Create repository**; then start a new session with that repository and send the same sentence again. Stop here.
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

1. Run `gh auth status`. If logged in, note the account (`gh api user --jq .login`) and go to sub-step 4.
2. If not logged in, **do not run the login command yourself**: it blocks while waiting for the browser, and you cannot see the one-time code it prints in time. Ask the user to run it in their own terminal (in Claude Code they can type `!` followed by the command in the input box):

   ```bash
   gh auth login -h github.com -p https -w
   ```

   Tell the user: an 8-character code appears and a GitHub page opens in the browser; paste the code and click Authorize. If asked “Authenticate Git with your GitHub credentials?”, choose Yes. Reply “done” when finished.
3. Run `gh auth status` again to confirm.
4. Run `gh auth setup-git` so that git pushes use the gh login (no password prompt later).

## Step 3: create the private repository

1. **Ask once, with defaults** (the user can just reply “OK”):
   - account: the one found in step 2;
   - repository name: default `career-library`;
   - local folder: default a folder with the same name in the user's home directory (such as `~/career-library`).
2. Check: if `gh repo view <account>/<name>` finds a repository, the name is taken; pick another and ask again. If the local folder exists and is not empty, pick another. Do not create it inside another git repository.
3. From the parent directory of the local folder, run:

   ```bash
   gh repo create <name> --template oluul/bragbook --private --clone
   ```

4. Copying the template can take a few seconds. If cloning fails, or the cloned folder has no `CLAUDE.md`, wait 5 seconds and run `gh repo clone <account>/<name>`; retry up to 3 times.
5. **Confirm it is private**: `gh repo view <account>/<name> --json visibility --jq .visibility` must print `PRIVATE`. If not, immediately run `gh repo edit <account>/<name> --visibility private --accept-visibility-change-consequences` and tell the user.
6. Change into this folder; run all remaining steps there.

## Step 4: initialize

1. Read the new repository's `CLAUDE.md` in full: once initialized, it is the rulebook for this repository.
2. Follow the steps in `.claude/skills/bb-setup/SKILL.md` (its privacy check is already done above). Ask about the name, mentors and other settings one question at a time. This includes naming the session `BragBook · <owner_name>的职业数据源` if your tool lets you (see `CLAUDE.md` section 12).
3. Push: `git push origin main`.

## Step 5: wrap up

Tell the user, briefly:

- the repository URL (`https://github.com/<account>/<name>`) and the local folder;
- how to use it from now on: open the AI assistant in this folder (for example `cd ~/career-library && claude`), or pick this repository in Claude Code on the web (<https://claude.ai/code>), then just talk;
- 2–3 things they can send right away, such as「我有一份旧简历，帮我导入」(“I have an old résumé, import it for me”) or「先帮我把所有工作经历按时间列一遍」(“First list all my jobs in order”).
- if they tried bragbook first ([TRY.md](TRY.md)), they can paste the `bragbook handoff` block here; the assistant restates the facts and saves them once they confirm.

## Troubleshooting

| Symptom | What to do |
|---|---|
| `gh repo create` says the name already exists | Pick another name and confirm with the user |
| Template not found, or network timeout | Check the network; a company network or proxy may block GitHub. Ask the user to switch networks, or use the web flow in step 0 |
| `git push` returns 403 or asks for a password | Run `gh auth setup-git` and retry; if it still fails, run `gh auth status` and show the user the result |
| The user has several GitHub accounts | Use the active account shown by `gh auth status`, and name it clearly when confirming in step 3 |
| The user wants it under an organization | Use `<org>/<name>` as the repository name, and remind them that organization admins can see it |
