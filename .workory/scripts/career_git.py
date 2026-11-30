"""Check a career library's Git state, verify its private origin, or push main safely."""
import argparse
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[2]
GITHUB_REMOTE = re.compile(
    r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
    r"([A-Za-z0-9-]+/[A-Za-z0-9_.-]+?)(?:\.git)?/?"
)
LEGACY_MESSAGE = (
    "Legacy .bragbook library detected. Workory does not migrate it automatically. "
    "Keep the old library and workflow files intact. Back up the entire library, "
    "including hidden files and Git history, before starting a separate private Workory library."
)


def reject_legacy(root):
    legacy = root / ".bragbook"
    if legacy.exists() or legacy.is_symlink():
        raise SystemExit(LEGACY_MESSAGE)


def run(*args, timeout=30):
    try:
        return subprocess.run(
            args, cwd=ROOT, capture_output=True, text=True, timeout=timeout,
            encoding="utf-8", errors="replace",
        )
    except (OSError, subprocess.TimeoutExpired):
        raise SystemExit(f"{args[0]} is unavailable or timed out.") from None


def git_value(*args):
    result = run("git", *args)
    if result.returncode:
        raise SystemExit(f"Git could not verify {args[0]}.")
    return result.stdout.strip()


def require_main(*, allow_pending=False):
    if Path(git_value("rev-parse", "--show-toplevel")).resolve() != ROOT:
        raise SystemExit("Open the intended Workory repository at its root.")
    if git_value("branch", "--show-current") != "main":
        raise SystemExit("Workory writes require main. Keep the current branch and ask the user how to proceed.")
    states = ["MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "REVERT_HEAD", "sequencer"]
    if not allow_pending:
        states.append("workory-sync/pending")
    for state in states:
        state_path = ROOT / git_value("rev-parse", "--git-path", state)
        if state_path.exists():
            raise SystemExit("A Git or Workory sync operation is in progress. Resolve it before continuing.")


def require_clean_main():
    require_main()
    if git_value("status", "--porcelain=v1", "--untracked-files=all"):
        raise SystemExit("The working tree is dirty. Preserve all existing changes and stop.")


def verify_origin(expected_repo):
    for direction in ((), ("--push",)):
        urls = git_value("remote", "get-url", *direction, "--all", "origin").splitlines()
        match = GITHUB_REMOTE.fullmatch(urls[0]) if len(urls) == 1 else None
        if not match or match[1].casefold() != expected_repo.casefold():
            raise SystemExit("Origin must have one fetch and one push URL for the intended GitHub repository.")
    if expected_repo.casefold() == "oluul/workory":
        raise SystemExit("The upstream Workory repository cannot hold a career library.")
    mirror = run("git", "config", "--type=bool", "--get", "remote.origin.mirror")
    if mirror.returncode not in (0, 1) or mirror.stdout.strip() == "true":
        raise SystemExit("Origin must not be a mirror remote.")
    result = run(
        "gh", "repo", "view", f"https://github.com/{expected_repo}",
        "--json", "nameWithOwner,visibility,isFork", "--jq",
        '[.nameWithOwner, .visibility, .isFork] | @tsv',
    )
    if result.returncode or result.stdout.strip().casefold() != f"{expected_repo}\tPRIVATE\tfalse".casefold():
        raise SystemExit("Origin could not be verified as the intended private, non-fork GitHub repository.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("local", "private", "recover", "push"))
    parser.add_argument("repository", nargs="?", help="the intended GitHub OWNER/REPO")
    args = parser.parse_args()
    if args.action != "local" and (
        not args.repository or not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", args.repository)
    ):
        parser.error("provide the intended GitHub repository as OWNER/REPO")
    reject_legacy(ROOT)
    if args.action == "recover":
        require_main()
    else:
        require_clean_main()
    if args.action != "local":
        verify_origin(args.repository)
    if args.action == "push":
        revision = git_value("rev-parse", "--verify", "refs/heads/main^{commit}")
        result = run("git", "push", "--no-follow-tags", "--recurse-submodules=no",
                     "origin", f"{revision}:refs/heads/main", timeout=120)
        if result.returncode:
            raise SystemExit("Push failed or was rejected. Keep the local commit and inspect remote main before retrying.")
        print("Pushed to verified private origin/main.")
    else:
        print("Git preflight passed.")


if __name__ == "__main__":
    main()
