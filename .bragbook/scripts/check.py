#!/usr/bin/env python3
"""职业素材库一致性检查（只读，不修改任何文件）。

用法：python3 .bragbook/scripts/check.py [仓库根目录]
有问题时逐条打印并以非零状态退出。只依赖 Python 标准库。
"""
import os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
errors = []

VISIBILITY = {"private", "public-ok", "ask"}
MENTOR_TYPES = {"提问", "建议", "建议改为", "注意"}
MENTOR_STATUS = {"待处理", "已采纳", "部分采纳", "未采纳", "已回复"}
ID_RE = r"M-[0-9]{8}-[0-9]{2}"
EXP_KEYS = ["type", "company", "title", "start", "end", "location", "employment", "tags", "visibility", "sources", "updated"]
PROJ_KEYS = ["type", "name", "experience", "role", "start", "end", "team_size", "tech", "tags", "visibility", "sources", "updated"]
INBOX_KEYS = ["date", "topic", "processed", "routed_to"]
MANUAL_ONLY = {"bb-workflow", "bb-sync", "bb-contribute"}  # 只能由用户手动调用的 skill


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
        err(path, "缺少 YAML 头信息（文件须以 --- 开头）")
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        err(path, "YAML 头信息没有结束的 ---")
        return None
    fm = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*(#.*)?$", line)
        if m:
            fm[m.group(1)] = m.group(2)
    return fm


def strip_code(text):
    """去掉代码块与行内代码，避免把示例当成真实内容。"""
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
                err(path, "HTML 注释嵌套（注释内又出现 <!--），渲染会出错")
                return
            depth_open = m.start()
        else:
            depth_open = None
    if depth_open is not None:
        err(path, "HTML 注释没有闭合")
    opens = len(re.findall(r"<!--\s*private\b", body))
    closes = len(re.findall(r"<!--\s*/private\s*-->", body))
    if opens != closes:
        err(path, f"私密标记不成对：<!-- private 出现 {opens} 次，<!-- /private --> 出现 {closes} 次")


# 1. data/ 头信息
for p in md_files("data"):
    t = read(p)
    fm = front_matter(p, t)
    check_comment_nesting(p, t)
    if fm is None:
        continue
    rel = os.path.relpath(p, ROOT)
    keys = ["type", "visibility", "updated"]
    if rel.startswith("data/experiences/"):
        keys = EXP_KEYS
    elif rel.startswith("data/projects/"):
        keys = PROJ_KEYS
    for k in keys:
        if k not in fm:
            err(p, f"头信息缺少字段 {k}")
    v = fm.get("visibility")
    if v is not None and v not in VISIBILITY:
        err(p, f"visibility 取值无效：{v!r}（应为 private / public-ok / ask）")
    if rel.startswith("data/projects/"):
        exp = fm.get("experience", "")
        if exp and exp != "personal" and not os.path.exists(os.path.join(ROOT, "data/experiences", exp + ".md")):
            err(p, f"experience: {exp} 找不到对应的 data/experiences/{exp}.md")
        elif exp and exp != "personal":
            m = re.search(r"^## 主要项目\n(.*?)(?=^## |\Z)", read(os.path.join(ROOT, "data/experiences", exp + ".md")), re.M | re.S)
            links = re.findall(r"\]\(([^)\s]+)\)", m.group(1) if m else "")
            if os.path.basename(p) not in {os.path.basename(x.split("#")[0]) for x in links}:
                err(p, f"data/experiences/{exp}.md 的「主要项目」中没有链接到本项目")
    for src in re.findall(r"inbox/[^,\]\s]+\.md", fm.get("sources", "")):
        if not os.path.exists(os.path.join(ROOT, src)):
            err(p, f"sources 中的 {src} 不存在")

# 2. inbox 头信息
for p in md_files("inbox"):
    t = read(p)
    fm = front_matter(p, t)
    check_comment_nesting(p, t)
    if fm is None:
        continue
    for k in INBOX_KEYS:
        if k not in fm:
            err(p, f"头信息缺少字段 {k}")
    for dst in re.findall(r"(?:data|memory)/[^,\]\s]+\.md", fm.get("routed_to", "")):
        if not os.path.exists(os.path.join(ROOT, dst)):
            err(p, f"routed_to 中的 {dst} 不存在")

# 3. 模板与 mentor/ 的注释
for p in md_files(".bragbook/templates", "mentor"):
    check_comment_nesting(p, read(p))

# 4. 相对链接
LINK_DIRS = ["data", "inbox", "memory", "mentor", ".bragbook/templates", "README.md", "README.zh-CN.md", "CLAUDE.md", "AGENTS.md", "BRAGBOOK.md", "CONTRIBUTING.md", "TODOs.md", "INSTALL.md", "TRY.md", "TRY.zh-CN.md", "docs/testing.md", "docs/feedback-template.md", "docs/feedback-template.zh-CN.md", "before-after.md", "before-after.zh-CN.md", "bragbook.config.md", ".claude/skills"]
for p in md_files(*[d for d in LINK_DIRS if os.path.exists(os.path.join(ROOT, d))]):
    if os.path.relpath(p, ROOT).startswith((".bragbook/templates/init/", ".bragbook/templates/readme/")):
        continue  # 初始化骨架中的链接相对于新仓库根目录，不在此处检查
    t = strip_comments(strip_code(read(p)))
    for target in re.findall(r"\]\(([^)\s]+)\)", t):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        target = target.split("#")[0]
        if target and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), target))):
            err(p, f"链接指向的文件不存在：{target}")

# 5. skills
skills_dir = os.path.join(ROOT, ".claude/skills")
for d in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
    sp = os.path.join(skills_dir, d, "SKILL.md")
    if not os.path.isfile(sp):
        err(os.path.join(skills_dir, d), "缺少 SKILL.md")
        continue
    fm = front_matter(sp, read(sp)) or {}
    if fm.get("name") != d:
        err(sp, f"name 应与目录名一致：name={fm.get('name')!r}，目录={d!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d) or len(d) > 64:
        err(sp, "skill 名只能用小写字母、数字和单个连字符，且不超过 64 个字符")
    if not fm.get("description"):
        err(sp, "缺少 description")
    if d in MANUAL_ONLY and fm.get("disable-model-invocation") != "true":
        err(sp, "该 skill 只能由用户手动调用，须设置 disable-model-invocation: true（CLAUDE.md 第 14 节第 7 条）")
agents_link = os.path.join(ROOT, ".agents/skills")
if os.path.lexists(agents_link) and not os.path.isdir(agents_link):
    # 不支持符号链接的系统上会被检出为文本文件，内容是链接目标，视为正常
    if not (os.path.isfile(agents_link) and read(agents_link).strip() == "../.claude/skills"):
        err(agents_link, ".agents/skills 链接失效")

# 6. 导师意见
seen = {}
for p in md_files("data", "mentor"):
    t = strip_comments(strip_code(read(p)))
    for line in t.split("\n"):
        m = re.match(r"^\s*>\s*\[!mentor\]\s*(.*)$", line) or re.match(r"^###\s+(M-.*)$", line)
        if not m:
            continue
        parts = [x.strip() for x in m.group(1).split("·")]
        if len(parts) != 4 or not re.fullmatch(ID_RE, parts[0]):
            err(p, f"导师意见头格式应为“编号 · 类型 · 状态 · 导师名”：{line.strip()}")
            continue
        mid, typ, status, _ = parts
        if typ not in MENTOR_TYPES:
            err(p, f"{mid} 类型无效：{typ}")
        if status not in MENTOR_STATUS:
            err(p, f"{mid} 状态无效：{status}")
        if mid in seen:
            err(p, f"{mid} 编号重复（另见 {seen[mid]}）")
        seen[mid] = os.path.relpath(p, ROOT)

# 7. 上游 / 实例模式
sys.dont_write_bytecode = True  # 不生成 __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bragbook  # noqa: E402

UPSTREAM = os.path.exists(os.path.join(ROOT, ".bragbook/upstream"))
manifest_file = os.path.join(ROOT, ".bragbook/workflow-paths")
patterns = bragbook.manifest_patterns(read(manifest_file)) if os.path.exists(manifest_file) else []


def manifest_files():
    for pat in patterns:
        full = os.path.join(ROOT, pat)
        if pat.endswith("/") and os.path.isdir(full):
            for dp, _, fns in os.walk(full):
                for fn in fns:
                    yield os.path.join(dp, fn)
        elif os.path.isfile(full):
            yield full


# 合并冲突标记
for p in md_files("."):
    if "/.git/" in p:
        continue
    if re.search(r"^(<<<<<<<|>>>>>>>) ", read(p), re.M):
        err(p, "存在未处理的合并冲突标记")
for p in manifest_files():
    if p.endswith(".py") and re.search(r"^(<<<<<<<|>>>>>>>) ", read(p), re.M):
        err(p, "存在未处理的合并冲突标记")

if UPSTREAM:
    for p in manifest_files():
        try:
            text = read(p)
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        for _, why, line in bragbook.scan_text(text, set()):
            err(p, f"工作流文件中出现{why}：{line.strip()[:80]}")
    for p in bragbook.INSTANCE_ONLY:
        if os.path.exists(os.path.join(ROOT, p.rstrip("/"))):
            err(os.path.join(ROOT, p), "上游仓库不得包含仅属于个人仓库的内容")
    # TRY.md 的提示词脱离仓库独立运行，须保留这些关键约束，防止与访谈规范漂移
    try_md = os.path.join(ROOT, "TRY.md")
    if os.path.isfile(try_md):
        m = re.search(r"```text\r?\n(.*?)```", read(try_md), re.S)
        prompt = m.group(1) if m else ""
        for phrase in ["Never invent facts, metrics", "Distinguish my personal contribution from the team's",
                       "one question at a time", "at most two follow-up questions", "skip any question",
                       "ask for the draft immediately", "Do not claim to save anything unless you actually can",
                       "Mark missing or conflicting evidence instead of guessing", "Use my language",
                       "bragbook handoff", "keep them out of the draft unless I confirm they are public",
                       "in English whatever language we use"]:
            if phrase not in prompt:
                err(try_md, f"提示词（```text 代码块）缺少关键约束：“{phrase}”")
    ex = os.path.join(ROOT, "examples")
    if os.path.isdir(ex):
        r = __import__("subprocess").run([sys.executable, os.path.abspath(__file__), ex], capture_output=True, text=True)
        if r.returncode:
            err(ex, "示例未通过检查：\n" + r.stdout)
elif patterns:
    cfg = bragbook.read_config(ROOT)
    if os.path.exists(os.path.join(ROOT, bragbook.LEGACY_CONFIG)):
        err(os.path.join(ROOT, bragbook.LEGACY_CONFIG), "个人配置已改放在 .bragbook/config.md：运行 git mv bragbook.config.md .bragbook/config.md")
    if not os.path.exists(os.path.join(ROOT, bragbook.config_path(ROOT))):
        err(os.path.join(ROOT, bragbook.CONFIG), "缺少个人配置文件（可运行 bb-setup 生成）")
    elif not cfg.get("owner_name"):
        err(os.path.join(ROOT, bragbook.config_path(ROOT)), "owner_name 未填写")
    rendered = bragbook.render_readme(ROOT)
    if rendered and rendered[0] != rendered[1]:
        err(os.path.join(ROOT, "README.md"), "README 中自动维护的部分不是最新：运行 python3 .bragbook/scripts/bragbook.py readme")
    terms = bragbook.privacy_terms(ROOT)
    for p in manifest_files():
        try:
            text = read(p)
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        for _, why, line in bragbook.scan_text(text, terms):
            err(p, f"工作流文件中出现{why}（工作流会同步到公开的上游，个人信息请放进 bragbook.config.md 或 memory/）：{line.strip()[:80]}")

if errors:
    print(f"发现 {len(errors)} 个问题：")
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print("检查通过 ✅")
