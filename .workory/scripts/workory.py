#!/usr/bin/env python3
"""workory workflow tool: sync with upstream, export contribution patches, privacy scan. Needs only the Python standard library and git.

Usage:
  python3 .workory/scripts/workory.py paths [REF]              list workflow files (default: working tree)
  python3 .workory/scripts/workory.py export [BASE] [HEAD]     export the diff of workflow paths (default HEAD~1..HEAD)
  python3 .workory/scripts/workory.py privacy [FILE|-]         scan a patch / text for personal information (exit 1 on a hit)
  python3 .workory/scripts/workory.py sync [--apply] [REF]     three-way merge workflow files from upstream (default upstream/main, preview only)
  python3 .workory/scripts/workory.py sync --resolved          after resolving conflicts, verify and update the sync baseline
  python3 .workory/scripts/workory.py baseline [--write] [REF] find the upstream commit matching the local workflow, as sync baseline
  python3 .workory/scripts/workory.py readme [--check]         refresh the workory-maintained part of README
  python3 .workory/scripts/workory.py apply-to DIR [BASE] [HEAD]
                                                       three-way merge this repo's BASE..HEAD workflow changes into upstream clone DIR
"""
import os, re, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
from career_git import git_value, reject_legacy, require_clean_main, require_main

# The repo the script lives in (not the current directory), so privacy terms always come from this repo
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # two levels above .workory/scripts/
MANIFEST = ".workory/workflow-paths"
CONFIG = ".workory/config.md"
LEGACY_CONFIG = "workory.config.md"  # location before 0.2.0
INSTANCE_ONLY = ["data/", "inbox/", "memory/", "mentor/", CONFIG, LEGACY_CONFIG]
VERSION_PATHS = [".workory/VERSION", "VERSION"]


def config_path(root=None):
    root = root or ROOT
    for p in (CONFIG, LEGACY_CONFIG):
        if os.path.exists(os.path.join(root, p)):
            return p
    return CONFIG


def version_at(ref):
    for p in VERSION_PATHS:
        r = git("show", f"{ref}:{p}", check=False)
        if r.returncode == 0:
            return r.stdout.strip()
    return ""


def git(*args, check=True, binary=False):
    r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=not binary)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed: {r.stderr.strip() if not binary else r.stderr.decode().strip()}")
    return r


# ---------- Config ----------

def read_config(root=ROOT):
    path = os.path.join(root, config_path(root))
    if not os.path.exists(path):
        return {}
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    cfg = {}
    for line in (m.group(1) if m else "").split("\n"):
        mm = re.match(r"^([\w-]+):\s*(.*?)\s*(#.*)?$", line)
        if mm:
            v = mm.group(2)
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
            cfg[mm.group(1)] = v
    return cfg


LANGUAGES = ("en", "zh-CN")


def language(root=ROOT):
    """Record language from config (en | zh-CN); missing means zh-CN. Invalid values are returned as is; check.py reports them."""
    v = read_config(root).get("language")
    return v if isinstance(v, str) and v else "zh-CN"


def write_config(updates):
    path = os.path.join(ROOT, config_path())
    text = open(path, encoding="utf-8").read()
    for k, v in updates.items():
        text, n = re.subn(rf"^{k}:.*$", f"{k}: {v}", text, count=1, flags=re.M)
        if n == 0:
            text = text.replace("\n---\n", f"\n{k}: {v}\n---\n", 1)
    open(path, "w", encoding="utf-8").write(text)


# ---------- Workflow paths ----------

def manifest_patterns(text):
    return [l.strip() for l in text.split("\n") if l.strip() and not l.strip().startswith("#")]


def in_manifest(path, patterns):
    if path == "tests" or path.startswith("tests/"):
        return False
    return any(path == p or (p.endswith("/") and path.startswith(p)) for p in patterns)


def files_at(ref):
    """Return {path: (mode, blob)}; ref None means files tracked in the working tree. Parsed with -z, so non-ASCII and spaced paths work."""
    out = {}
    raw = git("ls-files", "-s", "-z").stdout if ref is None else git("ls-tree", "-r", "-z", ref).stdout
    for rec in raw.split("\0"):
        if not rec:
            continue
        meta, path = rec.split("\t", 1)
        parts = meta.split()
        mode, blob = (parts[0], parts[1]) if ref is None else (parts[0], parts[2])
        out[path] = (mode, blob)
    return out


def patterns_at(ref):
    if ref is None:
        p = os.path.join(ROOT, MANIFEST)
        return manifest_patterns(open(p, encoding="utf-8").read()) if os.path.exists(p) else []
    r = git("show", f"{ref}:{MANIFEST}", check=False)
    return manifest_patterns(r.stdout) if r.returncode == 0 else []


def workflow_files(ref=None, patterns=None):
    patterns = patterns or patterns_at(ref)
    return {p: v for p, v in files_at(ref).items() if in_manifest(p, patterns)}


# ---------- Privacy ----------

STOPWORDS = {"inc", "corp", "corporation", "global", "group", "limited", "ltd", "company", "co",
             "technology", "technologies", "tech", "finance", "financial", "software", "network", "networks",
             "china", "beijing", "shanghai", "the", "and", "of", "personal", "project", "app", "web", "data"}
CJK = re.compile(r"[\u4e00-\u9fff]")
SCHOOL_RE = re.compile(r"大学|学院|学校|\b(?:University|College|Institute|School)\b")


def _parts(name, min_latin=4, min_cjk=3):
    """Split a name into distinctive pieces: the whole name plus long enough, non-generic parts."""
    out = set()
    name = name.strip()
    if len(name) >= 2:
        out.add(name)
    for part in re.split(r"[\s（）()/·,，.\-_]+", name):
        part = part.strip()
        if not part or part.lower() in STOPWORDS:
            continue
        if CJK.search(part):
            if len(part) >= min_cjk:
                out.add(part)
        elif len(part) >= min_latin:
            out.add(part)
    return out


def privacy_terms(root=ROOT):
    """Collect terms from the personal config and records that must not appear in the workflow / upstream."""
    terms = set()
    cfg = read_config(root)
    for k in ("owner_name", "owner_name_en"):
        v = cfg.get(k)
        if isinstance(v, str) and v:
            terms.add(v)
            terms.update(x for x in v.split() if len(x) >= 3)
    for m in cfg.get("mentors", []) or []:
        terms.add(m)
    for t in cfg.get("privacy_extra", []) or []:
        terms.add(t)

    def field(path, key):
        m = re.search(rf"^{key}:\s*(.+?)\s*(#.*)?$", open(path, encoding="utf-8").read(), re.M)
        return m.group(1) if m else ""

    for sub, key in (("data/experiences", "company"), ("data/projects", "name")):
        d = os.path.join(root, sub)
        if not os.path.isdir(d):
            continue
        for fn in os.listdir(d):
            if not fn.endswith(".md"):
                continue
            value = field(os.path.join(d, fn), key)
            if sub == "data/experiences":
                terms.update(_parts(value))            # company name and its distinctive parts (Acme, Robotics in "Acme Robotics")
            else:
                terms.update(_parts(value, min_latin=99, min_cjk=4))  # project name: whole name and longer CJK pieces
            terms.add(fn[:-3])                         # file name (e.g. acme, acme-search)
    edu = os.path.join(root, "data/education.md")
    if os.path.exists(edu):
        for cell in re.findall(r"\|([^|\n]+)(?=\|)", open(edu, encoding="utf-8").read()):
            name = re.sub(r"（.*?）|\(.*?\)", "", cell).strip()
            if SCHOOL_RE.search(name) and SCHOOL_RE.sub("", name).strip():  # skip bare header cells such as "School" / 学校
                terms.add(name)
    for d in ("data", "memory"):
        base = os.path.join(root, d)
        for dp, _, fns in os.walk(base):
            for fn in fns:
                if fn.endswith(".md"):
                    t = open(os.path.join(dp, fn), encoding="utf-8").read()
                    for email in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
                        domain = email.split("@")[1]
                        if domain.lower() in ("example.com", "example.org", "example.net"):
                            continue  # RFC 2606 placeholder domain, not personal
                        terms.add(email)
                        terms.add(domain)
                    terms.update(re.findall(r"\+?\d[\d -]{9,}\d", t))
    allow = set(cfg.get("privacy_allow", []) or [])
    return {t for t in terms if len(t) >= 2 and t not in allow}


def _term_regex(t):
    if CJK.search(t):
        return re.compile(re.escape(t))
    # Latin words: case-insensitive, on word boundaries, so Tom does not match Tomcat
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])", re.I)


EMAIL, PHONE = "email address", "mobile number"
GENERIC_PATTERNS = [
    (r"[\w.+-]+@[\w-]+\.[\w.]+", EMAIL),
    (r"(?<!\d)1[3-9]\d[ -]?\d{4}[ -]?\d{4}(?!\d)", PHONE),
]
ALLOWED_EMAILS = {"noreply@anthropic.com", "noreply@github.com"}


def scan_text(text, terms):
    """Return hits [(line number, reason, line)]. For a diff, checks added lines and file headers (paths, renames)."""
    hits = []
    regs = [(t, _term_regex(t)) for t in terms if t]
    is_diff = text.startswith("diff --git") or "\n+++ " in text
    header = ("+++ ", "--- ", "diff --git", "rename from", "rename to", "copy from", "copy to")
    for i, line in enumerate(text.split("\n"), 1):
        if is_diff:
            if line.startswith(header):
                for p in INSTANCE_ONLY:
                    if re.search(rf"(^|[ \t])(?:[ab]/)?{re.escape(p)}", line.split(" ", 1)[-1] if " " in line else line):
                        hits.append((i, f"path {p} that belongs only to a personal library", line))
            elif not line.startswith("+"):
                continue
        for t, r in regs:
            if r.search(line):
                hits.append((i, f"personal information \"{t}\"", line))
        for pat, why in GENERIC_PATTERNS:
            for m in re.findall(pat, line):
                if why == EMAIL and (m in ALLOWED_EMAILS or m.endswith("@example.com")):
                    continue
                hits.append((i, why, line))
    return hits


# ---------- Subcommands ----------

def cmd_paths(args):
    for p in sorted(workflow_files(args[0] if args else None)):
        print(p)


def cmd_export(args):
    base = args[0] if args else "HEAD~1"
    head = args[1] if len(args) > 1 else "HEAD"
    patterns = sorted(set(patterns_at(base)) | set(patterns_at(head)))
    changed = [p for p in git("diff", "--name-only", "-z", base, head).stdout.split("\0") if p]
    outside = [p for p in changed if not in_manifest(p, patterns)]
    if outside:
        print("Note: these changes are not workflow files and were left out:\n  " + "\n  ".join(outside), file=sys.stderr)
    paths = [p for p in changed if in_manifest(p, patterns)]
    if not paths:
        sys.exit("These commits change no workflow files.")
    sys.stdout.write(git("diff", "--binary", base, head, "--", *paths).stdout)


def cmd_privacy(args):
    src = args[0] if args else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    hits = scan_text(text, privacy_terms())
    if hits:
        print(f"Privacy scan found {len(hits)} problem(s); stopped:")
        for i, why, line in hits:
            print(f"  line {i}: {why}: {line.strip()[:120]}")
        sys.exit(1)
    print("Privacy scan passed ✅")


def make_link(target, full):
    """Create a symlink; where unsupported (e.g. Windows without developer mode) write a text file holding the target path."""
    try:
        os.symlink(target, full)
    except (OSError, NotImplementedError):
        open(full, "w", encoding="utf-8").write(target)


def blob_bytes(blob):
    return git("cat-file", "-p", blob, binary=True).stdout if blob else None


def sync_dir():
    return Path(ROOT) / git_value("rev-parse", "--git-path", "workory-sync")


def find_baseline(ref):
    """In ref's history, find the latest commit whose workflow files match local exactly; failing that, the one with the fewest differences."""
    local_patterns = patterns_at(None)
    best = None
    for sha in git("rev-list", ref).stdout.split():
        patterns = sorted(set(local_patterns) | set(patterns_at(sha)))
        ours, theirs = workflow_files(None, patterns), workflow_files(sha, patterns)
        diff = sum(1 for p in set(ours) | set(theirs) if ours.get(p) != theirs.get(p))
        if best is None or diff < best[1]:
            best = (sha, diff)
        if diff == 0:
            break
    return best


def cmd_baseline(args):
    write = "--write" in args
    rest = [a for a in args if a != "--write"]
    ref = rest[0] if rest else "upstream/main"
    if write and rest:
        if not re.fullmatch(r"[a-fA-F0-9]{7,64}", ref):
            sys.exit("To confirm a non-matching baseline, pass its commit ID, not a branch name.")
        sha = git("rev-parse", "--verify", f"{ref}^{{commit}}").stdout.strip()
        patterns = sorted(set(patterns_at(None)) | set(patterns_at(sha)))
        ours, theirs = workflow_files(None, patterns), workflow_files(sha, patterns)
        best = (sha, sum(ours.get(p) != theirs.get(p) for p in set(ours) | set(theirs)))
    else:
        best = find_baseline(ref)
    if not best:
        sys.exit("No upstream commit found.")
    sha, diff = best
    version = version_at(sha)
    print(f"Sync baseline: {sha[:7]} (version {version or 'unknown'}), {diff} file(s) differ from the local workflow")
    if write:
        if diff and not rest:
            sys.exit("The workflow differs. Review the differences and confirm the exact baseline commit before writing.")
        write_config({"upstream_synced": sha, "workflow_version": version})
        print(f"Written to {config_path()}")


def cmd_sync_resolved():
    require_main(allow_pending=True)
    pending = sync_dir() / "pending"
    if not pending.exists():
        sys.exit("No sync in progress.")
    lines = pending.read_text(encoding="utf-8").split("\n")
    sha, version, files = lines[0], lines[1], [l for l in lines[2:] if l]
    allowed_file = sync_dir() / "allowed"
    changed = {
        entry[3:] for entry in git("status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames").stdout.split("\0") if entry
    }
    if allowed_file.exists():
        allowed = set(allowed_file.read_text(encoding="utf-8").splitlines())
        unrelated = changed - allowed
    else:
        patterns = patterns_at(None) + patterns_at(sha)
        unrelated = {path for path in changed if path not in files and not in_manifest(path, patterns)}
    if unrelated:
        sys.exit("Unrelated changes are present. Preserve them and resolve the sync in its original working tree.")
    bad = []
    for f in files:
        full = os.path.join(ROOT, f)
        if os.path.isfile(full) and re.search(r"^(<<<<<<<|>>>>>>>) ", open(full, encoding="utf-8", errors="ignore").read(), re.M):
            bad.append(f)
    if bad:
        sys.exit("These files still have conflict markers; resolve them first:\n  " + "\n  ".join(bad))
    for f in files:
        if f in changed:
            git("add", "--", f)
    write_config({"upstream_synced": sha, "workflow_version": version})
    git("add", "--", config_path())
    pending.unlink()
    if allowed_file.exists():
        allowed_file.unlink()
    print(f"Conflicts resolved; sync baseline updated to {sha[:7]} (version {version}). Run python3 .workory/scripts/check.py, then commit.")


def cmd_sync(args):
    if "--resolved" in args:
        return cmd_sync_resolved()
    pending = sync_dir() / "pending"
    if pending.exists():
        sys.exit("The last sync still has unresolved conflicts: resolve them, then run sync --resolved.")
    apply = "--apply" in args
    if apply:
        require_clean_main()
    rest = [a for a in args if a != "--apply"]
    theirs_ref = rest[0] if rest else "upstream/main"
    cfg = read_config()
    base_ref = cfg.get("upstream_synced") or None
    if not base_ref:
        found = find_baseline(theirs_ref)
        if found and found[1] == 0:
            base_ref = found[0]
            print(f"No sync baseline recorded; using upstream commit {base_ref[:7]}, which matches the local workflow.")
    theirs_sha = git("rev-parse", theirs_ref).stdout.strip()
    patterns = sorted(set(patterns_at(None)) | set(patterns_at(theirs_ref)) | (set(patterns_at(base_ref)) if base_ref else set()))
    # Each side sees only files on its own list: a file upstream dropped from the list (e.g. made upstream-only)
    # counts as deleted there; an unchanged local copy is removed, a changed one is a conflict
    base = workflow_files(base_ref, patterns_at(base_ref) or patterns) if base_ref else {}
    ours = workflow_files(None, patterns)
    theirs = workflow_files(theirs_ref, patterns_at(theirs_ref) or patterns)
    report = {"Updated": [], "Added": [], "Removed": [], "Merged": [], "Conflicts": [], "Kept local": []}
    notes = {}

    def write(path, mode, blob):
        full = os.path.join(ROOT, path)
        if os.path.lexists(full):
            os.remove(full)
        os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
        data = blob_bytes(blob)
        if mode == "120000":
            make_link(data.decode(), full)
        else:
            open(full, "wb").write(data)
            if mode == "100755":
                os.chmod(full, 0o755)
        git("add", "--", path)

    for path in sorted(set(base) | set(ours) | set(theirs)):
        b, o, t = base.get(path), ours.get(path), theirs.get(path)
        if o == t:
            continue
        if b == t:
            report["Kept local"].append(path)
            continue
        if b == o or (o is None and b is None):
            if t is None:
                report["Removed"].append(path)
                if apply:
                    git("rm", "-q", "--", path)
            else:
                report["Added" if o is None else "Updated"].append(path)
                if apply:
                    write(path, *t)
            continue
        # both sides changed
        if o and t and b and o[0] == t[0] == "100644":
            if apply:
                tmp = sync_dir()
                os.makedirs(tmp, exist_ok=True)
                fb, ft = os.path.join(tmp, "base"), os.path.join(tmp, "theirs")
                open(fb, "wb").write(blob_bytes(b[1]))
                open(ft, "wb").write(blob_bytes(t[1]))
                r = subprocess.run(["git", "merge-file", "-L", "local", "-L", "base", "-L", "upstream",
                                    os.path.join(ROOT, path), fb, ft], capture_output=True)
                (report["Conflicts"] if r.returncode else report["Merged"]).append(path)
                if r.returncode == 0:
                    git("add", "--", path)
            else:
                report["Merged"].append(path)
                notes[path] = "both sides changed; will try an automatic merge"
        else:
            report["Conflicts"].append(path)
            notes[path] = "deleted on one side or no sync baseline; local copy kept, decide by hand"

    version = version_at(theirs_ref)
    print(f"Upstream {theirs_ref} = {theirs_sha[:7]} (version {version or 'unknown'}); last sync: {(base_ref or 'none')[:7]} (version {cfg.get('workflow_version') or 'unknown'})")
    any_change = False
    for k, v in report.items():
        if v:
            any_change = any_change or k != "Kept local"
            print_report(k, v, notes)
    if not any_change:
        print("The workflow is up to date; nothing to sync.")
    if not apply:
        print("\n(Preview only; add --apply to run it.)")
        return
    if report["Conflicts"]:
        pending.parent.mkdir(parents=True, exist_ok=True)
        allowed = set().union(*(report[key] for key in ("Updated", "Added", "Removed", "Merged", "Conflicts")))
        (pending.parent / "allowed").write_text("\n".join(sorted(allowed)), encoding="utf-8")
        pending.write_text("\n".join([theirs_sha, version] + report["Conflicts"]), encoding="utf-8")
        print("\nConflicts: resolve each one (edit the conflict markers, or decide to keep / delete the file), then run sync --resolved.")
        sys.exit(2)
    write_config({"upstream_synced": theirs_sha, "workflow_version": version})
    git("add", "--", config_path())
    print(f"\nSynced and updated {config_path()}. Run python3 .workory/scripts/check.py, then commit.")


def print_report(k, v, notes):
    print(f"{k} ({len(v)}):\n  " + "\n  ".join(p + (f" ({notes[p]})" if p in notes else "") for p in v))


def cmd_apply_to(args):
    if not args:
        sys.exit("Usage: apply-to <upstream clone dir> [BASE] [HEAD]")
    dest = os.path.abspath(args[0])
    base_ref = args[1] if len(args) > 1 else "HEAD~1"
    head_ref = args[2] if len(args) > 2 else "HEAD"
    patterns = sorted(set(patterns_at(base_ref)) | set(patterns_at(head_ref)))
    base, head = workflow_files(base_ref, patterns), workflow_files(head_ref, patterns)
    report = {"Updated": [], "Added": [], "Removed": [], "Merged": [], "Already upstream": [], "Conflicts": []}
    notes = {}
    tmp = os.path.join(ROOT, ".git", "workory-contrib")
    os.makedirs(tmp, exist_ok=True)
    for path in sorted(set(base) | set(head)):
        b, h = base.get(path), head.get(path)
        if b == h:
            continue
        if h is None and not in_manifest(path, patterns_at(head_ref)):
            report.setdefault("Removed from workflow (kept upstream, not deleted)", []).append(path)
            continue
        full = os.path.join(dest, path)
        up = None
        if os.path.islink(full):
            up = ("120000", os.readlink(full).encode())
        elif os.path.isfile(full):
            up = ("100755" if os.access(full, os.X_OK) else "100644", open(full, "rb").read())
        bdata = blob_bytes(b[1]) if b else None
        hdata = blob_bytes(h[1]) if h else None
        updata = up[1] if up else None
        if updata == hdata:
            report["Already upstream"].append(path)
            continue
        if updata == bdata:
            if h is None:
                subprocess.run(["git", "-C", dest, "rm", "-q", "--", path], capture_output=True)
                report["Removed"].append(path)
            else:
                os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
                if os.path.lexists(full):
                    os.remove(full)
                if h[0] == "120000":
                    make_link(hdata.decode(), full)
                else:
                    open(full, "wb").write(hdata)
                    if h[0] == "100755":
                        os.chmod(full, 0o755)
                subprocess.run(["git", "-C", dest, "add", "--", path], capture_output=True)
                report["Added" if up is None else "Updated"].append(path)
            continue
        if b and h and up and h[0] != "120000" and up[0] != "120000":
            fb, fh = os.path.join(tmp, "base"), os.path.join(tmp, "head")
            open(fb, "wb").write(bdata)
            open(fh, "wb").write(hdata)
            r = subprocess.run(["git", "merge-file", "-L", "upstream", "-L", "before", "-L", "after", full, fb, fh], capture_output=True)
            (report["Conflicts"] if r.returncode else report["Merged"]).append(path)
            if r.returncode == 0:
                subprocess.run(["git", "-C", dest, "add", "--", path], capture_output=True)
        else:
            report["Conflicts"].append(path)
            notes[path] = "deleted on one side or types differ; resolve by hand"
    for k, v in report.items():
        if v:
            print_report(k, v, notes)
    if report["Conflicts"]:
        print("\nConflicts: resolve them in the upstream clone before going on.")
        sys.exit(2)
    print(f"\nApplied and staged in {dest}. Run the check there, then privacy-scan git diff --cached.")


README_BEGIN = "<!-- workory:begin generated by python3 .workory/scripts/workory.py readme; do not edit by hand -->"
README_END = "<!-- workory:end -->"
README_TEMPLATE = ".workory/templates/readme/managed.md"
README_TEMPLATE_ZH = ".workory/templates/readme/managed.zh-CN.md"
README_BEGIN_RE = re.compile(r"<!-- workory:begin[^>]*-->")


def render_readme(root=ROOT):
    """Return (current README text, expected README text); None if README has no markers or the template is missing."""
    zh = os.path.join(root, README_TEMPLATE_ZH)
    tpl = zh if language(root) == "zh-CN" and os.path.exists(zh) else os.path.join(root, README_TEMPLATE)
    readme = os.path.join(root, "README.md")
    if not (os.path.exists(readme) and os.path.exists(tpl)):
        return None
    text = open(readme, encoding="utf-8").read()
    m = README_BEGIN_RE.search(text)  # matched by prefix, so older marker wording still works
    if not m or README_END not in text[m.end():]:
        return None
    cfg = read_config(root)
    version_files = [os.path.join(root, p) for p in VERSION_PATHS if os.path.exists(os.path.join(root, p))]
    values = {
        "version": open(version_files[0], encoding="utf-8").read().strip() if version_files else "",
        "upstream": cfg.get("upstream") or "oluul/Workory",
        "owner_name": cfg.get("owner_name") or "",
        "synced": cfg.get("upstream_synced") or "main",
    }
    body = open(tpl, encoding="utf-8").read().strip()
    for k, v in values.items():
        body = body.replace("{{" + k + "}}", v)
    head, rest = text[:m.start()], text[m.end():]
    _, tail = rest.split(README_END, 1)
    # keep the existing marker line as is, so libraries with the older wording are not reported as stale
    return text, head + m.group(0) + "\n\n" + body + "\n\n" + README_END + tail


def cmd_readme(args):
    r = render_readme()
    if r is None:
        sys.exit(f"README.md has no maintained-section markers ({README_BEGIN} … {README_END}), or {README_TEMPLATE} is missing.")
    current, expected = r
    if "--check" in args:
        print("README is up to date ✅" if current == expected else "README needs a refresh: run python3 .workory/scripts/workory.py readme")
        sys.exit(0 if current == expected else 1)
    if current == expected:
        print("README is up to date ✅")
        return
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(expected)
    print("README refreshed ✅")


if __name__ == "__main__":
    reject_legacy(Path(ROOT))
    cmds = {"paths": cmd_paths, "export": cmd_export, "privacy": cmd_privacy, "sync": cmd_sync,
            "apply-to": cmd_apply_to, "baseline": cmd_baseline, "readme": cmd_readme}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])
