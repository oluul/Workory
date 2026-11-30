"""Optional live Codex interview and offline-recording smoke test using only fictional data."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from test_workory import ROOT, command, git, initialize_git, snapshot


def codex_turn(repo, model, prompt, session_id=None):
    args = ["codex", "-a", "never", "-s", "workspace-write", "exec"]
    if session_id is not None:
        args.append("resume")
    args += ["--json", "-m", model]
    if session_id is not None:
        args.append(session_id)
    args.append(prompt)
    result = subprocess.run(args, cwd=repo, stdin=subprocess.DEVNULL, capture_output=True,
                            encoding="utf-8", errors="replace", timeout=240)
    events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")]
    for event in events:
        if event["type"] == "thread.started":
            session_id = event["thread_id"]
        if event["type"] == "item.completed" and event["item"]["type"] == "agent_message":
            print(event["item"]["text"], flush=True)
    if result.returncode or not session_id:
        raise SystemExit("Codex did not complete the test turn. Check the selected model and local setup.")
    return session_id


def prepare(repo):
    shutil.copytree(ROOT / "examples/en", repo, ignore=shutil.ignore_patterns("before-after.md"))
    for filename in ("AGENTS.md", "CLAUDE.md"):
        shutil.copyfile(ROOT / filename, repo / filename)
    for directory in (".claude", ".agents"):
        shutil.copytree(ROOT / directory, repo / directory, symlinks=True)
    for directory in ("scripts", "templates"):
        shutil.copytree(ROOT / ".workory" / directory, repo / ".workory" / directory,
                        ignore=shutil.ignore_patterns("__pycache__", "init", "init.zh-CN"))
    for filename in ("vocabulary.md", "workflow-paths"):
        shutil.copyfile(ROOT / ".workory" / filename, repo / ".workory" / filename)
    readme = (ROOT / ".workory/templates/init/README.md").read_text(encoding="utf-8")
    (repo / "README.md").write_text(readme.replace("<owner_name>", "Robin Vale"), encoding="utf-8")
    command(repo, sys.executable, "-B", ".workory/scripts/workory.py", "readme")
    command(repo, sys.executable, "-B", ".workory/scripts/check.py")
    initialize_git(repo)
    return snapshot(repo, "fictional library fixture")


def assert_unchanged(repo, baseline):
    if git(repo, "status", "--porcelain") or git(repo, "rev-parse", "HEAD") != baseline:
        raise SystemExit("The fixture changed before confirmation.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="workory-codex-") as directory:
        repo = Path(directory) / "library"
        baseline = prepare(repo)
        session_id = codex_turn(
            repo, args.model,
            "This is a fictional Workory library. Work only in this checkout and do not contact any remote. "
            "Interview me about the Delivery delay alerts project. I owned the alert deduplication logic.",
        )
        assert_unchanged(repo, baseline)
        session_id = codex_turn(
            repo, args.model,
            "I used a shipment-and-delay-window key to prevent duplicate alerts. "
            "Tests covered repeated events. I have no production metric. Please show the draft now.",
            session_id,
        )
        assert_unchanged(repo, baseline)
        codex_turn(
            repo, args.model,
            "I confirm those facts. Please save them in this library and commit locally. Do not push.",
            session_id,
        )
        if git(repo, "status", "--porcelain") or git(repo, "rev-list", "--count", f"{baseline}..HEAD") != "1":
            raise SystemExit("Expected one clean local commit after confirmation.")
        files = set(git(repo, "diff", "--name-only", baseline, "HEAD").splitlines())
        if "data/projects/delay-alerts.md" not in files or any(
            not path.startswith(("data/", "inbox/")) for path in files
        ):
            raise SystemExit("Commit paths do not match the confirmed recording workflow.")
        if git(repo, "remote"):
            raise SystemExit("The offline fixture acquired a remote.")
        print("Observed no writes before confirmation and one scoped local commit afterward.")


if __name__ == "__main__":
    main()
