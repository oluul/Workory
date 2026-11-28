#!/usr/bin/env python3
"""bragbook 工作流工具：与上游同步、导出贡献补丁、隐私扫描。只依赖 Python 标准库与 git。

用法：
  python3 scripts/bragbook.py paths [REF]              列出属于工作流的文件（默认工作区）
  python3 scripts/bragbook.py export [BASE] [HEAD]     导出工作流路径的 diff（默认 HEAD~1..HEAD）
  python3 scripts/bragbook.py privacy [FILE|-]         扫描补丁 / 文本中的个人信息（命中则退出码 1）
  python3 scripts/bragbook.py sync [--apply] [REF]     与上游三方合并工作流文件（默认 upstream/main，仅预览）
  python3 scripts/bragbook.py apply-to DIR [BASE] [HEAD]
                                                       把本库 BASE..HEAD 的工作流改动三方合并到上游克隆 DIR
"""
import os, re, subprocess, sys

# 以脚本所在仓库为准（而不是当前目录），保证隐私词表总是来自本库
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = ".bragbook/workflow-paths"
CONFIG = "bragbook.config.md"
INSTANCE_ONLY = ["data/", "inbox/", "memory/", "mentor/", CONFIG]


def git(*args, check=True, binary=False):
    r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=not binary)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} 失败：{r.stderr.strip() if not binary else r.stderr.decode().strip()}")
    return r


# ---------- 配置 ----------

def read_config(root=ROOT):
    path = os.path.join(root, CONFIG)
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
    path = os.path.join(ROOT, CONFIG)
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
    """返回 {路径: (mode, blob)}；ref 为 None 表示工作区中被 git 跟踪的文件。"""
    out = {}
    if ref is None:
        for line in git("ls-files", "-s").stdout.splitlines():
            meta, path = line.split("\t", 1)
            mode, blob, _ = meta.split()
            out[path] = (mode, blob)
    else:
        for line in git("ls-tree", "-r", ref).stdout.splitlines():
            meta, path = line.split("\t", 1)
            mode, _, blob = meta.split()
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
    exp_dir = os.path.join(root, "data/experiences")
    if os.path.isdir(exp_dir):
        for fn in os.listdir(exp_dir):
            if not fn.endswith(".md"):
                continue
            text = open(os.path.join(exp_dir, fn), encoding="utf-8").read()
            m = re.search(r"^company:\s*(.+?)\s*(#.*)?$", text, re.M)
            if m:
                for part in re.split(r"[（）()/·,，]", m.group(1)):
                    part = part.strip()
                    for suffix in (" Inc.", " Corp.", " Global Inc."):
                        part = part.replace(suffix, "")
                    if len(part) >= 2:
                        terms.add(part.strip())
    proj_dir = os.path.join(root, "data/projects")
    if os.path.isdir(proj_dir):
        for fn in os.listdir(proj_dir):
            if fn.endswith(".md"):
                m = re.search(r"^name:\s*(.+?)\s*(#.*)?$", open(os.path.join(proj_dir, fn), encoding="utf-8").read(), re.M)
                if m:
                    for part in re.split(r"[（）()/]", m.group(1)):
                        if len(part.strip()) >= 4:
                            terms.add(part.strip())
    for d in ("data", "memory"):
        base = os.path.join(root, d)
        for dp, _, fns in os.walk(base):
            for fn in fns:
                if fn.endswith(".md"):
                    t = open(os.path.join(dp, fn), encoding="utf-8").read()
                    terms.update(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t))
                    terms.update(re.findall(r"\+?\d[\d -]{9,}\d", t))
    return {t for t in terms if len(t) >= 2}


GENERIC_PATTERNS = [
    (r"[\w.+-]+@[\w-]+\.[\w.]+", "邮箱"),
    (r"(?<!\d)1[3-9]\d[ -]?\d{4}[ -]?\d{4}(?!\d)", "手机号"),
]
ALLOWED_EMAILS = {"noreply@anthropic.com", "noreply@github.com"}


def scan_text(text, terms):
    """返回命中列表 [(行号, 原因, 行内容)]。对 diff 只看新增行与文件头。"""
    hits = []
    is_diff = text.startswith("diff --git") or "\n+++ " in text
    for i, line in enumerate(text.split("\n"), 1):
        if is_diff:
            if line.startswith("+++ ") or line.startswith("diff --git"):
                for p in INSTANCE_ONLY:
                    if re.search(rf"(^| |\t)[ab]/{re.escape(p)}", line[4:] if line.startswith("+++ ") else line[11:]):
                        hits.append((i, f"包含仅属于个人仓库的路径 {p}", line))
                continue
            if not line.startswith("+"):
                continue
        for t in terms:
            if t and t in line:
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
    changed = git("diff", "--name-only", base, head).stdout.split()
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


def blob_bytes(blob):
    return git("cat-file", "-p", blob, binary=True).stdout if blob else None


def cmd_sync(args):
    apply = "--apply" in args
    rest = [a for a in args if a != "--apply"]
    theirs_ref = rest[0] if rest else "upstream/main"
    cfg = read_config()
    base_ref = cfg.get("upstream_synced") or None
    theirs_sha = git("rev-parse", theirs_ref).stdout.strip()
    patterns = sorted(set(patterns_at(None)) | set(patterns_at(theirs_ref)) | (set(patterns_at(base_ref)) if base_ref else set()))
    base = workflow_files(base_ref, patterns) if base_ref else {}
    ours = workflow_files(None, patterns)
    theirs = workflow_files(theirs_ref, patterns)
    report = {"更新": [], "新增": [], "删除": [], "合并": [], "冲突": [], "保留本地": []}

    def write(path, mode, blob):
        full = os.path.join(ROOT, path)
        if os.path.lexists(full):
            os.remove(full)
        os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
        data = blob_bytes(blob)
        if mode == "120000":
            os.symlink(data.decode(), full)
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

    version = git("show", f"{theirs_ref}:VERSION", check=False).stdout.strip()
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
        print("\n存在冲突：请逐一处理后再运行检查并提交；同步基线未更新。")
        sys.exit(2)
    write_config({"upstream_synced": theirs_sha, "workflow_version": version})
    git("add", "--", CONFIG)
    print(f"\n已同步并更新 {CONFIG}。请运行 python3 scripts/check.py 后提交。")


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
        full = os.path.join(dest, path)
        up = None
        if os.path.islink(full):
            up = ("120000", os.readlink(full).encode())
        elif os.path.isfile(full):
            up = ("100644", open(full, "rb").read())
        bdata = blob_bytes(b[1]) if b else None
        hdata = blob_bytes(h[1]) if h else None
        updata = up[1] if up else None
        if updata == hdata:
            report["已存在于上游"].append(path)
            continue
        if updata == bdata:
            if h is None:
                os.remove(full)
                report["删除"].append(path)
            else:
                os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
                if os.path.lexists(full):
                    os.remove(full)
                if h[0] == "120000":
                    os.symlink(hdata.decode(), full)
                else:
                    open(full, "wb").write(hdata)
                report["新增" if up is None else "更新"].append(path)
            continue
        if b and h and up and h[0] == "100644" and up[0] == "100644":
            fb, fh = os.path.join(tmp, "base"), os.path.join(tmp, "head")
            open(fb, "wb").write(bdata)
            open(fh, "wb").write(hdata)
            r = subprocess.run(["git", "merge-file", "-L", "上游", "-L", "本库改动前", "-L", "本库改动后", full, fb, fh], capture_output=True)
            (report["冲突"] if r.returncode else report["合并"]).append(path)
        else:
            report["冲突"].append(path + "（一方删除或类型不同，需人工处理）")
    for k, v in report.items():
        if v:
            print(f"{k}（{len(v)}）：\n  " + "\n  ".join(v))
    if report["冲突"]:
        print("\n存在冲突，请在上游克隆中处理后再继续。")
        sys.exit(2)
    print(f"\n已应用到 {dest}。请在该目录运行检查，并用 git diff 复查后再做隐私扫描。")


if __name__ == "__main__":
    cmds = {"paths": cmd_paths, "export": cmd_export, "privacy": cmd_privacy, "sync": cmd_sync, "apply-to": cmd_apply_to}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])
