#!/usr/bin/env python3
"""Consistency check for a career library (read-only; changes no files).

Usage: python3 .workory/scripts/check.py [repository root]
Prints each problem and exits non-zero if any. Needs only the Python standard library.
"""
import os, re, sys
from pathlib import Path

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
errors = []

VISIBILITY = {"private", "public-ok", "ask"}
# Both vocabularies are accepted (zh-CN and en), also mixed in one header
MENTOR_TYPES = {"提问", "建议", "建议改为", "注意", "question", "suggestion", "rewrite", "note"}
MENTOR_STATUS = {"待处理", "已采纳", "部分采纳", "未采纳", "已回复", "pending", "accepted", "partial", "declined", "answered"}
PROJECTS_HEADINGS = ("主要项目", "Projects")  # experience heading that lists its projects
PROJECTS_HEADING = r"^## (?:" + "|".join(PROJECTS_HEADINGS) + r")\n"
ID_RE = r"M-[0-9]{8}-[0-9]{2}"
EXP_KEYS = ["type", "company", "title", "start", "end", "location", "employment", "tags", "visibility", "sources", "updated"]
PROJ_KEYS = ["type", "name", "experience", "role", "start", "end", "team_size", "tech", "tags", "visibility", "sources", "updated"]
INBOX_KEYS = ["date", "topic", "processed", "routed_to"]
DECISION_LABELS = {"Options", "Choice", "Reason", "In hindsight", "选项", "选择", "理由", "事后看"}
MANUAL_ONLY = {"bb-workflow", "bb-sync", "bb-contribute"}  # skills only the user may invoke


def err(path, msg):
    errors.append(f"{os.path.relpath(path, ROOT)}: {msg}")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def md_files(*dirs):
    for d in dirs:
        base = os.path.join(ROOT, d)
        if os.path.isfile(base):
            yield base
            continue
        for dp, dns, fns in os.walk(base):
            dns[:] = [x for x in dns if x != ".git"]
            for fn in fns:
                if fn.endswith(".md"):
                    yield os.path.join(dp, fn)


def front_matter(path, text):
    if not text.startswith("---\n"):
        err(path, "missing YAML front matter (the file must start with ---)")
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        err(path, "YAML front matter has no closing ---")
        return None
    fm = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*(#.*)?$", line)
        if m:
            fm[m.group(1)] = m.group(2)
    return fm


def strip_code(text):
    """Drop code blocks and inline code so examples are not taken as real content."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def check_comment_nesting(path, text):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    depth_open = None
    for m in re.finditer(r"<!--|-->", body):
        if m.group() == "<!--":
            if depth_open is not None:
                err(path, "nested HTML comment (<!-- inside a comment) breaks rendering")
                return
            depth_open = m.start()
        else:
            depth_open = None
    if depth_open is not None:
        err(path, "unclosed HTML comment")
    opens = len(re.findall(r"<!--\s*private\b", body))
    closes = len(re.findall(r"<!--\s*/private\s*-->", body))
    if opens != closes:
        err(path, f"unpaired private markers: <!-- private appears {opens} time(s), <!-- /private --> {closes} time(s)")


# 1. data/ front matter
for p in md_files("data"):
    t = read(p)
    fm = front_matter(p, t)
    check_comment_nesting(p, t)
    if fm is None:
        continue
    rel = Path(p).relative_to(ROOT).as_posix()
    keys = ["type", "visibility", "updated"]
    if rel.startswith("data/experiences/"):
        keys = EXP_KEYS
    elif rel.startswith("data/projects/"):
        keys = PROJ_KEYS
    for k in keys:
        if k not in fm:
            err(p, f"front matter is missing {k}")
    v = fm.get("visibility")
    if v is not None and v not in VISIBILITY:
        err(p, f"invalid visibility: {v!r} (use private / public-ok / ask)")
    if rel.startswith("data/projects/"):
        # labelled bullets under a decision must use the template's labels (both languages)
        for sec in re.findall(r"^### (?:Decision:|决策：).*?\n(.*?)(?=^#{1,3} |\Z)", strip_comments(strip_code(t)), re.M | re.S):
            for label in re.findall(r"^- \*{0,2}([^:：*\n]{1,30}?)\*{0,2}\s*[:：]", sec, re.M):
                if label.strip() not in DECISION_LABELS:
                    err(p, f"decision bullet label {label.strip()!r} is not one of: Options, Choice, Reason, In hindsight (选项, 选择, 理由, 事后看)")
        exp = fm.get("experience", "")
        if exp and exp != "personal" and not os.path.exists(os.path.join(ROOT, "data/experiences", exp + ".md")):
            err(p, f"experience: {exp} has no matching data/experiences/{exp}.md")
        elif exp and exp != "personal":
            m = re.search(PROJECTS_HEADING + r"(.*?)(?=^## |\Z)", read(os.path.join(ROOT, "data/experiences", exp + ".md")), re.M | re.S)
            links = re.findall(r"\]\(([^)\s]+)\)", m.group(1) if m else "")
            if os.path.basename(p) not in {os.path.basename(x.split("#")[0]) for x in links}:
                err(p, f"data/experiences/{exp}.md does not link this project under \"Projects\" (主要项目)")
    for src in re.findall(r"inbox/[^,\]\s]+\.md", fm.get("sources", "")):
        if not os.path.exists(os.path.join(ROOT, src)):
            err(p, f"{src} in sources does not exist")

# 2. inbox front matter
for p in md_files("inbox"):
    t = read(p)
    fm = front_matter(p, t)
    check_comment_nesting(p, t)
    if fm is None:
        continue
    for k in INBOX_KEYS:
        if k not in fm:
            err(p, f"front matter is missing {k}")
    for dst in re.findall(r"(?:data|memory)/[^,\]\s]+\.md", fm.get("routed_to", "")):
        if not os.path.exists(os.path.join(ROOT, dst)):
            err(p, f"{dst} in routed_to does not exist")

# 3. comments in templates and mentor/
for p in md_files(".workory/templates", "mentor"):
    check_comment_nesting(p, read(p))

# 4. relative links
LINK_DIRS = ["data", "inbox", "memory", "mentor", ".workory/templates", "README.md", "README.zh-CN.md", "CLAUDE.md", "AGENTS.md", "workory.md", "workory.zh-CN.md", "CONTRIBUTING.md", "TODOs.md", "INSTALL.md", "TRY.md", "TRY.zh-CN.md", "before-after.md", "workory.config.md", ".claude/skills"]
for p in md_files(*[d for d in LINK_DIRS if os.path.exists(os.path.join(ROOT, d))]):
    if Path(p).relative_to(ROOT).as_posix().startswith((".workory/templates/init/", ".workory/templates/init.zh-CN/", ".workory/templates/readme/")):
        continue  # links in the init skeleton are relative to a new repo root; not checked here
    t = strip_comments(strip_code(read(p)))
    for target in re.findall(r"\]\(([^)\s]+)\)", t):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        target = target.split("#")[0]
        if target and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), target))):
            err(p, f"link target does not exist: {target}")

# 5. skills
skills_dir = os.path.join(ROOT, ".claude/skills")
for d in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
    sp = os.path.join(skills_dir, d, "SKILL.md")
    if not os.path.isfile(sp):
        err(os.path.join(skills_dir, d), "missing SKILL.md")
        continue
    fm = front_matter(sp, read(sp)) or {}
    if fm.get("name") != d:
        err(sp, f"name must match the directory: name={fm.get('name')!r}, directory={d!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d) or len(d) > 64:
        err(sp, "skill names use only lower-case letters, digits and single hyphens, at most 64 characters")
    if not fm.get("description"):
        err(sp, "missing description")
    if d in MANUAL_ONLY and fm.get("disable-model-invocation") != "true":
        err(sp, "this skill may only be invoked by the user: set disable-model-invocation: true (CLAUDE.md section 14, item 7)")
agents_link = os.path.join(ROOT, ".agents/skills")
if os.path.lexists(agents_link) and not os.path.isdir(agents_link):
    # on systems without symlinks it is checked out as a text file holding the target; that is fine
    if not (os.path.isfile(agents_link) and read(agents_link).strip() == "../.claude/skills"):
        err(agents_link, ".agents/skills link is broken")

# 6. mentor comments
seen = {}
for p in md_files("data", "mentor"):
    t = strip_comments(strip_code(read(p)))
    for line in t.split("\n"):
        m = re.match(r"^\s*>\s*\[!mentor\]\s*(.*)$", line) or re.match(r"^###\s+(M-.*)$", line)
        if not m:
            continue
        parts = [x.strip() for x in m.group(1).split("·")]
        if len(parts) != 4 or not re.fullmatch(ID_RE, parts[0]):
            err(p, f"mentor comment header must be \"ID · type · status · mentor\": {line.strip()}")
            continue
        mid, typ, status, _ = parts
        if typ not in MENTOR_TYPES:
            err(p, f"{mid} invalid type: {typ}")
        if status not in MENTOR_STATUS:
            err(p, f"{mid} invalid status: {status}")
        if mid in seen:
            err(p, f"{mid} duplicate ID (also in {seen[mid]})")
        seen[mid] = os.path.relpath(p, ROOT)

# 7. upstream / instance mode
sys.dont_write_bytecode = True  # no __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workory  # noqa: E402
workory.reject_legacy(Path(ROOT))

UPSTREAM = os.path.exists(os.path.join(ROOT, ".workory/upstream"))
manifest_file = os.path.join(ROOT, ".workory/workflow-paths")
patterns = workory.manifest_patterns(read(manifest_file)) if os.path.exists(manifest_file) else []
if any(p == "tests" or p.startswith("tests/") for p in patterns):
    err(manifest_file, "maintainer tests must stay out of the workflow manifest")
if not UPSTREAM and os.path.lexists(os.path.join(ROOT, "tests")):
    err(os.path.join(ROOT, "tests"), "maintainer tests belong to upstream only")


def manifest_files():
    for pat in patterns:
        full = os.path.join(ROOT, pat)
        if pat.endswith("/") and os.path.isdir(full):
            for dp, _, fns in os.walk(full):
                for fn in fns:
                    yield os.path.join(dp, fn)
        elif os.path.isfile(full):
            yield full


# merge conflict markers
for p in md_files("."):
    if "/.git/" in p:
        continue
    if re.search(r"^(<<<<<<<|>>>>>>>) ", read(p), re.M):
        err(p, "unresolved merge conflict markers")
for p in manifest_files():
    if p.endswith(".py") and re.search(r"^(<<<<<<<|>>>>>>>) ", read(p), re.M):
        err(p, "unresolved merge conflict markers")

lang = workory.language(ROOT)
if lang not in workory.LANGUAGES:
    err(os.path.join(ROOT, workory.config_path(ROOT)), f"invalid language: {lang!r} (use {' or '.join(workory.LANGUAGES)})")

if UPSTREAM:
    # the sample libraries' names count as personal data: a user with the same name or mentor would fail their own check
    sample_terms = set()
    for ex in ("examples/en", "examples/zh-CN"):
        if os.path.isdir(os.path.join(ROOT, ex)):
            sample_terms |= workory.privacy_terms(os.path.join(ROOT, ex))
    for p in manifest_files():
        try:
            text = read(p)
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        for _, why, line in workory.scan_text(text, sample_terms):
            err(p, f"workflow file contains {why}: {line.strip()[:80]}")
    for p in workory.INSTANCE_ONLY:
        if os.path.exists(os.path.join(ROOT, p.rstrip("/"))):
            err(os.path.join(ROOT, p), "the upstream repository must not contain personal-library content")
    # The TRY.md prompt runs outside the repo; it must keep these key constraints so it does not drift from the interview rules
    try_md = os.path.join(ROOT, "TRY.md")
    if os.path.isfile(try_md):
        m = re.search(r"```text\r?\n(.*?)```", read(try_md), re.S)
        prompt = m.group(1) if m else ""
        for phrase in ["Never invent facts, metrics", "Distinguish my personal contribution from the team's",
                       "one question at a time", "at most two follow-up questions", "skip any question",
                       "ask for the draft immediately", "Do not claim to save anything unless you actually can",
                       "Mark missing or conflicting evidence instead of guessing", "Reply in the language I write in",
                       "workory handoff", "keep them out of the draft unless I confirm they are public",
                       "in English whatever language we use"]:
            if phrase not in prompt:
                err(try_md, f"prompt (```text block) is missing a key constraint: \"{phrase}\"")
    # Both trial pages expose the same directly copyable prompt; avoid silent drift.
    try_zh = os.path.join(ROOT, "TRY.zh-CN.md")
    if os.path.isfile(try_md) and os.path.isfile(try_zh):
        zh_match = re.search(r"```text\r?\n(.*?)```", read(try_zh), re.S)
        # only the first-question language line may differ (English page asks in English, Chinese page in Chinese)
        same = lambda t: re.sub(r"Ask your first question in [^\n]*", "", t)
        if not zh_match or same(zh_match.group(1)) != same(prompt):
            err(try_zh, "copyable prompt must match TRY.md (except the first-question language)")
    # every fixed string check.py parses, and every English template heading, must be in the vocabulary
    vocab_file = os.path.join(ROOT, ".workory/vocabulary.md")
    vocab = read(vocab_file) if os.path.isfile(vocab_file) else ""
    tokens = set(MENTOR_TYPES) | MENTOR_STATUS | set(PROJECTS_HEADINGS)
    tdir = os.path.join(ROOT, ".workory/templates")
    for fn in sorted(os.listdir(tdir)) if os.path.isdir(tdir) else []:
        if fn.endswith(".md") and not fn.endswith(".zh-CN.md"):
            tokens |= {h for h in re.findall(r"^#{1,6} (.+?)\s*$", read(os.path.join(tdir, fn)), re.M) if not h.startswith("M-")}
    for tok in sorted(tokens):
        if not re.search(r"\|\s*`?" + re.escape(tok) + r"`?\s", vocab):
            err(vocab_file, f"fixed string missing from the vocabulary table: {tok!r}")
    # every skill has a Chinese translation SKILL.zh-CN.md for reading: no front matter (so no tool loads it),
    # and the same headings (by level) with the same number of top-level numbered steps under each
    def skill_shape(text):
        shape = []
        for line in strip_comments(strip_code(text)).split("\n"):
            h = re.match(r"(#{1,6}) ", line)
            if h:
                shape.append([len(h.group(1)), 0])
            elif shape and re.match(r"\d+\. ", line):
                shape[-1][1] += 1
        return shape
    for d in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
        sp, zp = os.path.join(skills_dir, d, "SKILL.md"), os.path.join(skills_dir, d, "SKILL.zh-CN.md")
        if not os.path.isfile(sp):
            continue
        if not os.path.isfile(zp):
            err(zp, "missing: every skill needs its Chinese translation next to SKILL.md")
            continue
        zh = read(zp)
        if zh.startswith("---"):
            err(zp, "must have no front matter (it is a translation for reading, not a skill)")
        en_shape, zh_shape = skill_shape(read(sp)), skill_shape(zh)
        if en_shape != zh_shape:
            err(zp, f"structure differs from SKILL.md ([heading level, numbered steps] per heading): SKILL.md {en_shape}, SKILL.zh-CN.md {zh_shape}")
    # paired English/Chinese docs keep the same structure (TRY.md / TRY.zh-CN.md differ on purpose)
    for en in ("README.md", "workory.md"):
        ep, zp = os.path.join(ROOT, en), os.path.join(ROOT, en[:-3] + ".zh-CN.md")
        if os.path.isfile(ep) and os.path.isfile(zp):
            et, zt = read(ep), read(zp)
            el, zl = [lvl for lvl, _ in skill_shape(et)], [lvl for lvl, _ in skill_shape(zt)]
            if el != zl or et.count("<details") != zt.count("<details"):
                err(zp, f"structure differs from {en}: heading levels {el} vs {zl}, <details> blocks {et.count('<details')} vs {zt.count('<details')}")
    # examples/<language>/ each hold a sample library in that language
    for lang_dir in workory.LANGUAGES:
        ex = os.path.join(ROOT, "examples", lang_dir)
        if not os.path.isdir(ex):
            err(ex, "sample library is missing")
            continue
        if workory.language(ex) != lang_dir:
            err(ex, f"sample library must set language: {lang_dir} in .workory/config.md")
        r = __import__("subprocess").run([sys.executable, os.path.abspath(__file__), ex], capture_output=True, text=True)
        if r.returncode:
            err(ex, "sample library failed the check:\n" + r.stdout)
elif patterns:
    cfg = workory.read_config(ROOT)
    if os.path.exists(os.path.join(ROOT, workory.LEGACY_CONFIG)):
        err(os.path.join(ROOT, workory.LEGACY_CONFIG), "personal settings now live in .workory/config.md: run git mv workory.config.md .workory/config.md")
    if not os.path.exists(os.path.join(ROOT, workory.config_path(ROOT))):
        err(os.path.join(ROOT, workory.CONFIG), "missing personal settings file (bb-setup creates it)")
    elif not cfg.get("owner_name"):
        err(os.path.join(ROOT, workory.config_path(ROOT)), "owner_name is empty")
    rendered = workory.render_readme(ROOT)
    if rendered and rendered[0] != rendered[1]:
        err(os.path.join(ROOT, "README.md"), "the maintained part of README is out of date: run python3 .workory/scripts/workory.py readme")
    terms = workory.privacy_terms(ROOT)
    for p in manifest_files():
        try:
            text = read(p)
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        for _, why, line in workory.scan_text(text, terms):
            err(p, f"workflow file contains {why} (the workflow syncs to the public upstream; keep personal information in .workory/config.md or memory/): {line.strip()[:80]}")

if errors:
    print(f"Found {len(errors)} problem(s):")
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print("Check passed ✅")
