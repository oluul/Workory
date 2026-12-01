import contextlib
from io import StringIO
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / ".workory" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import career_git


def command(directory, *args, expected=0):
    result = subprocess.run(
        args, cwd=directory, capture_output=True, encoding="utf-8", errors="replace", timeout=45,
    )
    if result.returncode != expected:
        raise AssertionError(f"{args}: expected {expected}, got {result.returncode}\n{result.stdout}{result.stderr}")
    return result.stdout.strip()


def git(directory, *args, expected=0):
    return command(directory, "git", *args, expected=expected)


def initialize_git(directory):
    git(directory, "init", "-b", "main")
    git(directory, "config", "user.name", "Fictional Test")
    git(directory, "config", "user.email", "test@example.invalid")
    git(directory, "config", "commit.gpgSign", "false")
    git(directory, "config", "core.autocrlf", "false")
    git(directory, "config", "core.hooksPath", ".git/no-hooks")


def snapshot(directory, message):
    git(directory, "add", "--all", "--", ".")
    git(directory, "commit", "-m", message)
    return git(directory, "rev-parse", "HEAD")


class Fixture(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.repo = self.root / "library"
        self.repo.mkdir()

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def script(self, name, *args, expected=0):
        return command(self.repo, sys.executable, "-B", str(self.repo / ".workory/scripts" / name),
                       *args, expected=expected)

    def copy_workflow(self):
        for name in ("AGENTS.md", "CLAUDE.md"):
            shutil.copyfile(ROOT / name, self.repo / name)
        shutil.copytree(SCRIPTS, self.repo / ".workory/scripts", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(ROOT / ".workory/vocabulary.md", self.repo / ".workory/vocabulary.md")
        templates = self.repo / ".workory/templates"
        shutil.copytree(ROOT / ".workory/templates/readme", templates / "readme")
        for path in (ROOT / ".workory/templates").glob("*.md"):
            shutil.copyfile(path, templates / path.name)


class CareerGitTests(Fixture):
    def setUp(self):
        super().setUp()
        initialize_git(self.repo)
        self.write("README.md", "Fictional library\n")
        snapshot(self.repo, "template")
        git(self.repo, "remote", "add", "origin", "git@github.com:fictional-owner/library.git")
        root_patch = patch.object(career_git, "ROOT", self.repo)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def execute(self, action):
        args = [action] if action == "local" else [action, "fictional-owner/library"]
        with patch.object(sys, "argv", ["career_git.py", *args]), contextlib.redirect_stdout(StringIO()):
            career_git.main()

    def mock_network(self, *answers, rejected=False):
        actual_run = career_git.run
        responses = iter(answers)
        calls = []

        def fake_run(*args, **kwargs):
            if args[0] == "gh":
                calls.append(args)
                code, output = next(responses)
                return subprocess.CompletedProcess(args, code, output, "unprinted diagnostic")
            if args[:2] == ("git", "push"):
                calls.append(args)
                return subprocess.CompletedProcess(args, int(rejected), "", "unprinted diagnostic")
            return actual_run(*args, **kwargs)

        return patch.object(career_git, "run", side_effect=fake_run), calls

    def test_setup_fails_closed_for_public_unknown_internal_and_fork(self):
        for result in ((0, "PUBLIC\tfalse"), (0, "INTERNAL\tfalse"), (0, "PRIVATE\ttrue"), (1, "")):
            with self.subTest(result=result):
                mock, calls = self.mock_network((result[0], f"fictional-owner/library\t{result[1]}"))
                with mock, self.assertRaisesRegex(SystemExit, "could not be verified"):
                    self.execute("private")
                self.assertEqual(len(calls), 1)
                self.assertIn("https://github.com/fictional-owner/library", calls[0])
                self.assertFalse((self.repo / ".workory/config.md").exists())

    def test_web_template_route_requires_common_private_gate(self):
        install = (ROOT / "INSTALL.md").read_text(encoding="utf-8")
        route = next(line for line in install.splitlines() if "freshly created from the template" in line)
        initialize = install.split("## Step 4: initialize", 1)[1]
        self.assertIn("then go to step 4", route)
        self.assertLess(initialize.index("career_git.py private OWNER/REPO"), initialize.index("bb-setup/SKILL.md"))
        self.assertIn("Stop on any failure", initialize)
        mock, _ = self.mock_network((0, "fictional-owner/library\tPRIVATE\tfalse"))
        with mock:
            self.execute("private")

    def test_unverifiable_privacy_stops_before_writes(self):
        # Install scenarios: no gh while Git works, Claude's proxy refusing GraphQL, a cloud task branch.
        actual = subprocess.run
        graphql = "GitHub GraphQL is not available from Claude Code sessions"

        def missing_gh(args, **kwargs):
            if args[0] == "gh":
                raise FileNotFoundError("gh")
            return actual(args, **kwargs)

        def refused_graphql(args, **kwargs):
            if args[0] == "gh":
                return subprocess.CompletedProcess(args, 1, "", graphql)
            return actual(args, **kwargs)

        cases = (("no gh", missing_gh, "main", "unavailable"),
                 ("GraphQL refused", refused_graphql, "main", "could not be verified"),
                 ("task branch", refused_graphql, "claude/task", "require main"))
        for name, fake, branch, message in cases:
            with self.subTest(name):
                git(self.repo, "switch", "-C", branch)
                with patch.object(career_git.subprocess, "run", side_effect=fake) as run:
                    for action in ("private", "push"):
                        with self.assertRaisesRegex(SystemExit, message):
                            self.execute(action)
                self.assertNotIn(("git", "push"), [tuple(call.args[0][:2]) for call in run.call_args_list])
                self.assertEqual(git(self.repo, "branch", "--show-current"), branch)
                self.assertFalse((self.repo / ".workory/config.md").exists())
                git(self.repo, "switch", "main")

    def test_install_links_stay_published(self):
        # Link guard only; routing is covered by tests/install-auth-scenarios.md.
        codex = "https://github.com/apps/chatgpt-codex-connector/installations/select_target"
        for name in ("INSTALL.md", "README.md", "README.zh-CN.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn(codex, text, name)
            if name != "INSTALL.md":
                for start in ("(https://chatgpt.com/codex)", "(https://claude.ai/code)"):
                    self.assertIn(start, text, name)

    def test_changed_visibility_blocks_next_push(self):
        mock, calls = self.mock_network((0, "fictional-owner/library\tPRIVATE\tfalse"),
                                        (0, "fictional-owner/library\tPUBLIC\tfalse"))
        with mock:
            self.execute("push")
            with self.assertRaisesRegex(SystemExit, "could not be verified"):
                self.execute("push")
        pushes = [call for call in calls if call[:2] == ("git", "push")]
        self.assertEqual(len(pushes), 1)
        self.assertEqual(pushes[0][-2:], ("origin", git(self.repo, "rev-parse", "HEAD") + ":refs/heads/main"))

    def test_mismatched_push_url_blocks_verification(self):
        git(self.repo, "remote", "set-url", "--push", "origin", "https://github.com/fictional-owner/other")
        mock, calls = self.mock_network()
        with mock, self.assertRaisesRegex(SystemExit, "one fetch and one push URL"):
            self.execute("push")
        self.assertEqual(calls, [])

    def test_setup_recovery_rechecks_privacy_and_preserves_partial_files(self):
        private = (0, "fictional-owner/library\tPRIVATE\tfalse")
        unavailable = (1, "")
        self.write(".workory/config.md", "Fictional interrupted setup")
        before = git(self.repo, "status", "--porcelain")
        mock, calls = self.mock_network(unavailable, private)
        with mock:
            with self.assertRaisesRegex(SystemExit, "dirty"):
                self.execute("private")
            with self.assertRaisesRegex(SystemExit, "could not be verified"):
                self.execute("recover")
            self.execute("recover")
        self.assertEqual(len(calls), 2)
        self.assertEqual(git(self.repo, "status", "--porcelain"), before)
        self.assertEqual((self.repo / ".workory/config.md").read_text(), "Fictional interrupted setup")

    def test_dirty_non_main_and_in_progress_block_writes(self):
        self.write("unrelated.txt", "keep this")
        with self.assertRaisesRegex(SystemExit, "dirty"):
            self.execute("local")
        self.assertEqual((self.repo / "unrelated.txt").read_text(), "keep this")
        (self.repo / "unrelated.txt").unlink()
        git(self.repo, "switch", "-c", "session")
        with self.assertRaisesRegex(SystemExit, "require main"):
            self.execute("local")
        self.assertEqual(git(self.repo, "branch", "--show-current"), "session")
        git(self.repo, "switch", "main")
        for state in ("MERGE_HEAD", "rebase-merge", "workory-sync/pending"):
            marker = self.repo / ".git" / state
            marker.parent.mkdir(parents=True, exist_ok=True)
            marker.touch()
            with self.assertRaisesRegex(SystemExit, "in progress"):
                self.execute("local")
            marker.unlink()

    def test_offline_local_commit_and_rejected_push(self):
        offline, calls = self.mock_network((1, ""))
        with offline:
            self.execute("local")
            self.write("README.md", "Confirmed fictional record\n")
            saved = snapshot(self.repo, "record")
            with self.assertRaisesRegex(SystemExit, "could not be verified"):
                self.execute("push")
        self.assertEqual(len(calls), 1)
        rejected, calls = self.mock_network((0, "fictional-owner/library\tPRIVATE\tfalse"), rejected=True)
        with rejected, self.assertRaisesRegex(SystemExit, "failed or was rejected"):
            self.execute("push")
        self.assertEqual(len(calls), 2)
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), saved)
        self.assertEqual(git(self.repo, "status", "--porcelain"), "")

    def test_divergence_does_not_merge(self):
        remote = self.root / "remote"
        git(self.root, "clone", "--no-local", str(self.repo), str(remote))
        git(remote, "config", "user.name", "Fictional Test")
        git(remote, "config", "user.email", "test@example.invalid")
        git(remote, "config", "commit.gpgSign", "false")
        git(remote, "config", "core.hooksPath", ".git/no-hooks")
        (remote / "remote.txt").write_text("remote")
        snapshot(remote, "remote edit")
        self.write("local.txt", "local")
        local = snapshot(self.repo, "local edit")
        git(self.repo, "pull", "--ff-only", str(remote), "main", expected=128)
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), local)
        self.assertFalse((self.repo / "remote.txt").exists())

    def test_guarded_push_sends_one_branch_to_temporary_bare_remote(self):
        remote = self.root / "bare"
        git(self.root, "clone", "--bare", str(self.repo), str(remote))
        git(self.repo, "remote", "set-url", "origin", str(remote))
        self.write("README.md", "Confirmed fictional library\n")
        revision = snapshot(self.repo, "initialize")
        git(self.repo, "tag", "local-only")
        with patch.object(career_git, "verify_origin") as verify:
            self.execute("push")
        verify.assert_called_once_with("fictional-owner/library")
        self.assertEqual(git(remote, "rev-parse", "refs/heads/main"), revision)
        self.assertEqual(git(remote, "tag", "--list"), "")

    def test_legacy_rejected_without_touching_files(self):
        self.write(".bragbook/config.md", "old private configuration")
        self.write("CLAUDE.md", "old workflow")
        with self.assertRaisesRegex(SystemExit, "Back up the entire library"):
            self.execute("private")
        self.assertEqual((self.repo / "CLAUDE.md").read_text(), "old workflow")


class WorkflowTests(Fixture):
    def test_template_readme_and_checker_for_each_language(self):
        self.copy_workflow()
        for template, language, placeholder in (("init", "en", "<owner_name>"), ("init.zh-CN", "zh-CN", "<用户称呼>")):
            with self.subTest(language=language):
                shutil.copytree(ROOT / ".workory/templates" / template, self.repo, dirs_exist_ok=True)
                config = self.repo / ".workory/config.md"
                settings = config.read_text(encoding="utf-8").replace("owner_name:", "owner_name: Nimbus Tester", 1)
                config.write_text(settings, encoding="utf-8")
                readme = self.repo / "README.md"
                readme.write_text(readme.read_text(encoding="utf-8").replace(placeholder, "Nimbus Tester")
                                  + "\nUser notes stay here.\n", encoding="utf-8")
                self.script("workory.py", "readme")
                first = readme.read_bytes()
                self.script("workory.py", "readme")
                self.script("workory.py", "readme", "--check")
                self.assertEqual(readme.read_bytes(), first)
                self.assertIn(b"User notes stay here.", first)
                self.assertIn(f"language: {language}", settings)
                self.assertIn(b"Nimbus Tester", first)
                self.assertIn("Check passed", self.script("check.py"))
        skill = (ROOT / ".claude/skills/bb-setup/SKILL.md").read_text(encoding="utf-8")
        self.assertLess(skill.index("Never re-copy a skeleton over personal files"), skill.index("**Create the skeleton**"))

    def test_privacy_and_decision_validation(self):
        self.copy_workflow()
        self.write(".workory/config.md", "---\nowner_name: Nimbus Tester\nlanguage: en\n---\n")
        self.write("sample.txt", "A scheduling example")
        self.script("workory.py", "privacy", "sample.txt")
        self.write("sample.txt", "Nimbus Tester wrote the example")
        self.script("workory.py", "privacy", "sample.txt", expected=1)
        example = ROOT / "examples/en"
        shutil.copytree(example / "data", self.repo / "data")
        shutil.copytree(example / "inbox", self.repo / "inbox")
        shutil.copytree(example / "memory", self.repo / "memory")
        self.assertIn("Check passed", self.script("check.py"))
        record = "data/projects/tracking-pipeline.md"
        source = (example / record).read_text(encoding="utf-8")
        self.write(record, source.replace("Choice:", "Chosen:", 1))
        result = subprocess.run([sys.executable, "-B", str(self.repo / ".workory/scripts/check.py")],
                                cwd=self.repo, capture_output=True, encoding="utf-8", timeout=45)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("decision bullet label 'Chosen'", result.stdout + result.stderr)

    def test_sync_three_way_preserves_custom_workflow_and_omits_tests(self):
        self.copy_workflow()
        initialize_git(self.repo)
        self.write(".workory/workflow-paths", "CLAUDE.md\nAGENTS.md\ntests/\n")
        self.write("CLAUDE.md", "base first\n\ncommon middle\n\nbase last\n")
        self.write("AGENTS.md", "base instructions\n")
        self.write(".workory/config.md", "---\nupstream_synced:\nworkflow_version:\n---\n")
        baseline = snapshot(self.repo, "base")
        git(self.repo, "switch", "-c", "synthetic-upstream")
        self.write("CLAUDE.md", "base first\n\ncommon middle\n\nupstream last\n")
        self.write("tests/fixture.txt", "upstream only")
        upstream = snapshot(self.repo, "upstream workflow")
        git(self.repo, "switch", "main")
        git(self.repo, "update-ref", "refs/remotes/upstream/main", upstream)
        self.assertIn("0 file(s) differ", self.script("workory.py", "baseline", "--write"))
        self.assertIn(baseline, (self.repo / ".workory/config.md").read_text(encoding="utf-8"))
        self.write("CLAUDE.md", "local first\n\ncommon middle\n\nbase last\n")
        self.write("AGENTS.md", "custom instructions\n")
        snapshot(self.repo, "user customization")
        preview = self.script("workory.py", "sync", upstream)
        self.assertIn("Kept local", preview)
        self.assertIn("Merged", preview)
        self.script("workory.py", "sync", "--apply", upstream)
        self.assertEqual((self.repo / "CLAUDE.md").read_text(), "local first\n\ncommon middle\n\nupstream last\n")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), "custom instructions\n")
        self.assertFalse((self.repo / "tests").exists())

    def test_sync_resolution_requires_main_and_preserves_unrelated_changes(self):
        self.copy_workflow()
        initialize_git(self.repo)
        self.write(".workory/workflow-paths", "CLAUDE.md\n")
        self.write("CLAUDE.md", "base\n")
        baseline = snapshot(self.repo, "base")
        git(self.repo, "switch", "-c", "synthetic-upstream")
        self.write("CLAUDE.md", "upstream\n")
        upstream = snapshot(self.repo, "upstream")
        git(self.repo, "switch", "main")
        self.write(".workory/config.md", f"---\nupstream_synced: {baseline}\nworkflow_version:\n---\n")
        self.write("CLAUDE.md", "local\n")
        snapshot(self.repo, "local")
        self.script("workory.py", "sync", "--apply", upstream, expected=2)
        self.assertIn("<<<<<<<", (self.repo / "CLAUDE.md").read_text())
        git(self.repo, "switch", "-c", "other")
        self.script("workory.py", "sync", "--resolved", expected=1)
        git(self.repo, "switch", "main")
        self.write("CLAUDE.md", "local and upstream\n")
        self.write("unrelated.txt", "keep this")
        self.script("workory.py", "sync", "--resolved", expected=1)
        self.assertEqual((self.repo / "unrelated.txt").read_text(), "keep this")
        (self.repo / "unrelated.txt").unlink()
        self.script("workory.py", "sync", "--resolved")
        self.assertIn(upstream, (self.repo / ".workory/config.md").read_text())
        self.assertEqual((self.repo / "CLAUDE.md").read_text(), "local and upstream\n")

    def test_baseline_requires_confirmation_on_mismatch(self):
        self.copy_workflow()
        initialize_git(self.repo)
        self.write(".workory/workflow-paths", "CLAUDE.md\n")
        original = snapshot(self.repo, "upstream baseline")
        git(self.repo, "update-ref", "refs/remotes/upstream/main", original)
        self.write("CLAUDE.md", "Custom workflow\n")
        self.write(".workory/config.md", "---\nupstream_synced:\nworkflow_version:\n---\n")
        snapshot(self.repo, "customization")
        config = self.repo / ".workory/config.md"
        before = config.read_bytes()
        self.assertIn("1 file(s) differ", self.script("workory.py", "baseline"))
        self.script("workory.py", "baseline", "--write", expected=1)
        self.assertEqual(config.read_bytes(), before)
        self.script("workory.py", "baseline", "--write", original)
        self.assertIn(original, config.read_text())


if __name__ == "__main__":
    unittest.main()
