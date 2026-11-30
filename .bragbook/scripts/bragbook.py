#!/usr/bin/env python3
"""bragbook 工作流工具：与上游同步、导出贡献补丁、隐私扫描。只依赖 Python 标准库与 git。

用法：
  python3 .bragbook/scripts/bragbook.py paths [REF]              列出属于工作流的文件（默认工作区）
  python3 .bragbook/scripts/bragbook.py export [BASE] [HEAD]     导出工作流路径的 diff（默认 HEAD~1..HEAD）
  python3 .bragbook/scripts/bragbook.py privacy [FILE|-]         扫描补丁 / 文本中的个人信息（命中则退出码 1）
  python3 .bragbook/scripts/bragbook.py sync [--apply] [REF]     与上游三方合并工作流文件（默认 upstream/main，仅预览）
  python3 .bragbook/scripts/bragbook.py sync --resolved          冲突处理完后，确认并更新同步基线
  python3 .bragbook/scripts/bragbook.py baseline [--write] [REF] 找出与本地工作流一致的上游提交，作为同步基线
  python3 .bragbook/scripts/bragbook.py readme [--check]         刷新 README 中由 bragbook 自动维护的部分
  python3 .bragbook/scripts/bragbook.py apply-to DIR [BASE] [HEAD]
                                                       把本库 BASE..HEAD 的工作流改动三方合并到上游克隆 DIR
"""
import os, re, subprocess, sys

# 以脚本所在仓库为准（而不是当前目录），保证隐私词表总是来自本库
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # .bragbook/scripts/ 的上上级
MANIFEST = ".bragbook/workflow-paths"
CONFIG = ".bragbook/config.md"
LEGACY_CONFIG = "bragbook.config.md"  # 0.2.0 之前的位置
INSTANCE_ONLY = ["data/", "inbox/", "memory/", "mentor/", CONFIG, LEGACY_CONFIG]
VERSION_PATHS = [".bragbook/VERSION", "VERSION"]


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
        sys.exit(f"git {' '.join(args)} 失败：{r.stderr.strip() if not binary else r.stderr.decode().strip()}")
    return r


# ---------- 配置 ----------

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


def write_config(updates):
    path = os.path.join(ROOT, config_path())
    text = open(path, encoding="utf-8").read()
    for k, v in updates.items():
        text, n = re.subn(rf"^{k}:.*$", f"{k}: {v}", text, count=1, flags=re.M)
        if n == 0:
            text = text.replace("\n---\n", f"\n{k}: {v}\n---\n", 1)
    open(path, "w", encoding="utf-8").write(text)


# ---------- 工作流路径 ----------

def manifest_patterns(text):
    return [l.strip() for l in text.split("\n") if l.strip() and not l.strip().startswith("#")]


def in_manifest(path, patterns):
    return any(path == p or (p.endswith("/") and path.startswith(p)) for p in patterns)


def files_at(ref):
    """返回 {路径: (mode, blob)}；ref 为 None 表示工作区中被 git 跟踪的文件。用 -z 解析，支持中文与空格路径。"""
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


# ---------- 隐私 ----------

STOPWORDS = {"inc", "corp", "corporation", "global", "group", "limited", "ltd", "company", "co",
             "technology", "technologies", "tech", "finance", "financial", "software", "network", "networks",
             "china", "beijing", "shanghai", "the", "and", "of", "personal", "project", "app", "web", "data"}
CJK = re.compile(r"[\u4e00-\u9fff]")


def _parts(name, min_latin=4, min_cjk=3):
    """把名称拆成有辨识度的片段：整名 + 足够长、非通用词的部分。"""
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
    """从个人配置与资料中收集不应出现在工作流 / 上游中的词。"""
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
                terms.update(_parts(value))            # 公司名及其有辨识度的部分（如 “Acme Robotics” 中的 Acme、Robotics）
            else:
                terms.update(_parts(value, min_latin=99, min_cjk=4))  # 项目名：整名与较长的中文片段
            terms.add(fn[:-3])                         # 文件名（如 acme、acme-search）
    edu = os.path.join(root, "data/education.md")
    if os.path.exists(edu):
        for cell in re.findall(r"\|\s*([^|\n]*(?:大学|学院|University|College)[^|\n]*?)\s*\|", open(edu, encoding="utf-8").read()):
            terms.add(re.sub(r"（.*?）|\(.*?\)", "", cell).strip())
    for d in ("data", "memory"):
        base = os.path.join(root, d)
        for dp, _, fns in os.walk(base):
            for fn in fns:
                if fn.endswith(".md"):
                    t = open(os.path.join(dp, fn), encoding="utf-8").read()
                    for email in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
                        domain = email.split("@")[1]
                        if domain.lower() in ("example.com", "example.org", "example.net"):
                            continue  # RFC 2606 占位域名，不是个人信息
                        terms.add(email)
                        terms.add(domain)
                    terms.update(re.findall(r"\+?\d[\d -]{9,}\d", t))
    allow = set(cfg.get("privacy_allow", []) or [])
    return {t for t in terms if len(t) >= 2 and t not in allow}


def _term_regex(t):
    if CJK.search(t):
        return re.compile(re.escape(t))
    # 拉丁字母词：不区分大小写，按词边界匹配，避免 Tom 命中 Tomcat
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])", re.I)


GENERIC_PATTERNS = [
    (r"[\w.+-]+@[\w-]+\.[\w.]+", "邮箱"),
    (r"(?<!\d)1[3-9]\d[ -]?\d{4}[ -]?\d{4}(?!\d)", "手机号"),
]
ALLOWED_EMAILS = {"noreply@anthropic.com", "noreply@github.com"}


def scan_text(text, terms):
    """返回命中列表 [(行号, 原因, 行内容)]。对 diff 检查新增行与文件头（含路径、重命名）。"""
    hits = []
    regs = [(t, _term_regex(t)) for t in terms if t]
    is_diff = text.startswith("diff --git") or "\n+++ " in text
    header = ("+++ ", "--- ", "diff --git", "rename from", "rename to", "copy from", "copy to")
    for i, line in enumerate(text.split("\n"), 1):
        if is_diff:
            if line.startswith(header):
                for p in INSTANCE_ONLY:
                    if re.search(rf"(^|[ \t])(?:[ab]/)?{re.escape(p)}", line.split(" ", 1)[-1] if " " in line else line):
                        hits.append((i, f"包含仅属于个人仓库的路径 {p}", line))
            elif not line.startswith("+"):
                continue
        for t, r in regs:
            if r.search(line):
                hits.append((i, f"个人信息「{t}」", line))
        for pat, why in GENERIC_PATTERNS:
            for m in re.findall(pat, line):
                if why == "邮箱" and (m in ALLOWED_EMAILS or m.endswith("@example.com")):
                    continue
                hits.append((i, why, line))
    return hits


# ---------- 子命令 ----------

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
        print("提示：以下改动不属于工作流，已排除：\n  " + "\n  ".join(outside), file=sys.stderr)
    paths = [p for p in changed if in_manifest(p, patterns)]
    if not paths:
        sys.exit("这段提交没有工作流文件的改动。")
    sys.stdout.write(git("diff", "--binary", base, head, "--", *paths).stdout)


def cmd_privacy(args):
    src = args[0] if args else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    hits = scan_text(text, privacy_terms())
    if hits:
        print(f"隐私扫描发现 {len(hits)} 处问题，已中止：")
        for i, why, line in hits:
            print(f"  第 {i} 行：{why}：{line.strip()[:120]}")
        sys.exit(1)
    print("隐私扫描通过 ✅")


def make_link(target, full):
    """创建符号链接；系统不支持（如未开启开发者模式的 Windows）时写成内容为目标路径的文本文件。"""
    try:
        os.symlink(target, full)
    except (OSError, NotImplementedError):
        open(full, "w", encoding="utf-8").write(target)


def blob_bytes(blob):
    return git("cat-file", "-p", blob, binary=True).stdout if blob else None


PENDING = os.path.join(ROOT, ".git", "bragbook-sync", "pending")


def find_baseline(ref):
    """在 ref 的历史中，找工作流文件与本地完全一致的最近提交；没有完全一致的，取差异最少的。"""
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
    best = find_baseline(ref)
    if not best:
        sys.exit("找不到上游提交。")
    sha, diff = best
    version = version_at(sha)
    print(f"同步基线：{sha[:7]}（版本 {version or '未知'}），与本地工作流相差 {diff} 个文件")
    if write:
        write_config({"upstream_synced": sha, "workflow_version": version})
        print(f"已写入 {config_path()}")


def cmd_sync_resolved():
    if not os.path.exists(PENDING):
        sys.exit("没有待完成的同步。")
    lines = open(PENDING, encoding="utf-8").read().split("\n")
    sha, version, files = lines[0], lines[1], [l for l in lines[2:] if l]
    bad = []
    for f in files:
        full = os.path.join(ROOT, f)
        if os.path.isfile(full) and re.search(r"^(<<<<<<<|>>>>>>>) ", open(full, encoding="utf-8", errors="ignore").read(), re.M):
            bad.append(f)
    if bad:
        sys.exit("以下文件仍有冲突标记，请先处理：\n  " + "\n  ".join(bad))
    for f in files:
        git("add", "-A", "--", f, check=False)
    write_config({"upstream_synced": sha, "workflow_version": version})
    git("add", "--", config_path())
    os.remove(PENDING)
    print(f"冲突已处理，同步基线更新为 {sha[:7]}（版本 {version}）。请运行 python3 .bragbook/scripts/check.py 后提交。")


def cmd_sync(args):
    if "--resolved" in args:
        return cmd_sync_resolved()
    if os.path.exists(PENDING):
        sys.exit("上一次同步还有冲突没处理完：处理后运行 sync --resolved。")
    apply = "--apply" in args
    rest = [a for a in args if a != "--apply"]
    theirs_ref = rest[0] if rest else "upstream/main"
    cfg = read_config()
    base_ref = cfg.get("upstream_synced") or None
    if not base_ref:
        found = find_baseline(theirs_ref)
        if found and found[1] == 0:
            base_ref = found[0]
            print(f"未记录同步基线，自动识别为与本地一致的上游提交 {base_ref[:7]}。")
    theirs_sha = git("rev-parse", theirs_ref).stdout.strip()
    patterns = sorted(set(patterns_at(None)) | set(patterns_at(theirs_ref)) | (set(patterns_at(base_ref)) if base_ref else set()))
    # 每一方只看自己清单里的文件：上游从清单移除的文件（如改为“仅上游”）视为对方已删除，
    # 本地未改动过的副本会被删除，改动过的则列为冲突
    base = workflow_files(base_ref, patterns_at(base_ref) or patterns) if base_ref else {}
    ours = workflow_files(None, patterns)
    theirs = workflow_files(theirs_ref, patterns_at(theirs_ref) or patterns)
    report = {"更新": [], "新增": [], "删除": [], "合并": [], "冲突": [], "保留本地": []}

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
            report["保留本地"].append(path)
            continue
        if b == o or (o is None and b is None):
            if t is None:
                report["删除"].append(path)
                if apply:
                    git("rm", "-q", "--", path)
            else:
                report["新增" if o is None else "更新"].append(path)
                if apply:
                    write(path, *t)
            continue
        # 双方都改了
        if o and t and b and o[0] == t[0] == "100644":
            if apply:
                tmp = os.path.join(ROOT, ".git", "bragbook-sync")
                os.makedirs(tmp, exist_ok=True)
                fb, ft = os.path.join(tmp, "base"), os.path.join(tmp, "theirs")
                open(fb, "wb").write(blob_bytes(b[1]))
                open(ft, "wb").write(blob_bytes(t[1]))
                r = subprocess.run(["git", "merge-file", "-L", "本地", "-L", "上次同步", "-L", "上游",
                                    os.path.join(ROOT, path), fb, ft], capture_output=True)
                (report["冲突"] if r.returncode else report["合并"]).append(path)
                if r.returncode == 0:
                    git("add", "--", path)
            else:
                report["合并"].append(path + "（双方都改过，将尝试自动合并）")
        else:
            report["冲突"].append(path + "（一方删除或无同步基线，保留本地，需人工决定）")

    version = version_at(theirs_ref)
    print(f"上游 {theirs_ref} = {theirs_sha[:7]}（版本 {version or '未知'}）；上次同步：{(base_ref or '无')[:7]}（版本 {cfg.get('workflow_version') or '未知'}）")
    any_change = False
    for k, v in report.items():
        if v:
            any_change = any_change or k != "保留本地"
            print(f"{k}（{len(v)}）：\n  " + "\n  ".join(v))
    if not any_change:
        print("工作流已是最新，无需同步。")
    if not apply:
        print("\n（仅预览，加 --apply 执行）")
        return
    if report["冲突"]:
        os.makedirs(os.path.dirname(PENDING), exist_ok=True)
        files = [c.split("（")[0] for c in report["冲突"]]
        open(PENDING, "w", encoding="utf-8").write("\n".join([theirs_sha, version] + files))
        print("\n存在冲突：请逐一处理（编辑冲突标记，或决定保留 / 删除文件），然后运行 sync --resolved。")
        sys.exit(2)
    write_config({"upstream_synced": theirs_sha, "workflow_version": version})
    git("add", "--", config_path())
    print(f"\n已同步并更新 {config_path()}。请运行 python3 .bragbook/scripts/check.py 后提交。")


def cmd_apply_to(args):
    if not args:
        sys.exit("用法：apply-to <上游克隆目录> [BASE] [HEAD]")
    dest = os.path.abspath(args[0])
    base_ref = args[1] if len(args) > 1 else "HEAD~1"
    head_ref = args[2] if len(args) > 2 else "HEAD"
    patterns = sorted(set(patterns_at(base_ref)) | set(patterns_at(head_ref)))
    base, head = workflow_files(base_ref, patterns), workflow_files(head_ref, patterns)
    report = {"更新": [], "新增": [], "删除": [], "合并": [], "已存在于上游": [], "冲突": []}
    tmp = os.path.join(ROOT, ".git", "bragbook-contrib")
    os.makedirs(tmp, exist_ok=True)
    for path in sorted(set(base) | set(head)):
        b, h = base.get(path), head.get(path)
        if b == h:
            continue
        if h is None and not in_manifest(path, patterns_at(head_ref)):
            report.setdefault("移出工作流（上游保留，不删除）", []).append(path)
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
            report["已存在于上游"].append(path)
            continue
        if updata == bdata:
            if h is None:
                subprocess.run(["git", "-C", dest, "rm", "-q", "--", path], capture_output=True)
                report["删除"].append(path)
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
                report["新增" if up is None else "更新"].append(path)
            continue
        if b and h and up and h[0] != "120000" and up[0] != "120000":
            fb, fh = os.path.join(tmp, "base"), os.path.join(tmp, "head")
            open(fb, "wb").write(bdata)
            open(fh, "wb").write(hdata)
            r = subprocess.run(["git", "merge-file", "-L", "上游", "-L", "本库改动前", "-L", "本库改动后", full, fb, fh], capture_output=True)
            (report["冲突"] if r.returncode else report["合并"]).append(path)
            if r.returncode == 0:
                subprocess.run(["git", "-C", dest, "add", "--", path], capture_output=True)
        else:
            report["冲突"].append(path + "（一方删除或类型不同，需人工处理）")
    for k, v in report.items():
        if v:
            print(f"{k}（{len(v)}）：\n  " + "\n  ".join(v))
    if report["冲突"]:
        print("\n存在冲突，请在上游克隆中处理后再继续。")
        sys.exit(2)
    print(f"\n已应用并暂存到 {dest}。请在该目录运行检查，再用 git diff --cached 做隐私扫描。")


README_BEGIN = "<!-- bragbook:begin 以下内容由 python3 .bragbook/scripts/bragbook.py readme 自动生成，请勿手动修改 -->"
README_END = "<!-- bragbook:end -->"
README_TEMPLATE = ".bragbook/templates/readme/managed.md"
README_BEGIN_RE = re.compile(r"<!-- bragbook:begin[^>]*-->")


def render_readme(root=ROOT):
    """返回 (当前 README 文本, 应有的 README 文本)；README 没有标记或缺少模板时返回 None。"""
    readme, tpl = os.path.join(root, "README.md"), os.path.join(root, README_TEMPLATE)
    if not (os.path.exists(readme) and os.path.exists(tpl)):
        return None
    text = open(readme, encoding="utf-8").read()
    m = README_BEGIN_RE.search(text)  # 按前缀识别，兼容旧版标记文字
    if not m or README_END not in text[m.end():]:
        return None
    cfg = read_config(root)
    version_files = [os.path.join(root, p) for p in VERSION_PATHS if os.path.exists(os.path.join(root, p))]
    values = {
        "version": open(version_files[0], encoding="utf-8").read().strip() if version_files else "",
        "upstream": cfg.get("upstream") or "oluul/bragbook",
        "owner_name": cfg.get("owner_name") or "",
        "synced": cfg.get("upstream_synced") or "main",
    }
    body = open(tpl, encoding="utf-8").read().strip()
    for k, v in values.items():
        body = body.replace("{{" + k + "}}", v)
    head, rest = text[:m.start()], text[m.end():]
    _, tail = rest.split(README_END, 1)
    return text, head + README_BEGIN + "\n\n" + body + "\n\n" + README_END + tail


def cmd_readme(args):
    r = render_readme()
    if r is None:
        sys.exit(f"README.md 中没有找到自动维护区的标记（{README_BEGIN} … {README_END}），或缺少 {README_TEMPLATE}。")
    current, expected = r
    if "--check" in args:
        print("README 已是最新 ✅" if current == expected else "README 需要刷新：运行 python3 .bragbook/scripts/bragbook.py readme")
        sys.exit(0 if current == expected else 1)
    if current == expected:
        print("README 已是最新 ✅")
        return
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(expected)
    print("README 已刷新 ✅")


if __name__ == "__main__":
    cmds = {"paths": cmd_paths, "export": cmd_export, "privacy": cmd_privacy, "sync": cmd_sync,
            "apply-to": cmd_apply_to, "baseline": cmd_baseline, "readme": cmd_readme}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])
