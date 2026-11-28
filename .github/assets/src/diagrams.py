#!/usr/bin/env python3
"""生成 bragbook 文档中的图示（SVG，GitHub 浅色 / 深色两套）。

用法：python3 diagrams.py <字体目录> <输出目录>
字体目录中需要：
  noto-sans-sc-chinese-simplified-400-normal.woff2
  noto-sans-sc-chinese-simplified-700-normal.woff2
  jetbrains-mono-latin-400-normal.woff2
（来自 npm 包 @fontsource/noto-sans-sc 与 @fontsource/jetbrains-mono 的 files/ 目录）
用到的字会被抽取成子集并内嵌进 SVG，因此在任何设备上显示一致。
"""
import base64, io, os, sys
from fontTools.ttLib import TTFont
from fontTools import subset

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
FONTS = {
    ("sans", 400): "noto-sans-sc-chinese-simplified-400-normal.woff2",
    ("sans", 700): "noto-sans-sc-chinese-simplified-700-normal.woff2",
    ("mono", 400): "jetbrains-mono-latin-400-normal.woff2",
}
_tt = {k: TTFont(os.path.join(FONT_DIR, v)) for k, v in FONTS.items()}
_metrics = {k: (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm) for k, f in _tt.items()}

THEMES = {
    "light": dict(fg="#1f2328", muted="#59636e", faint="#818b98", border="#d0d7de", card="#ffffff", subtle="#f6f8fa",
                  divider="#eaeef2", arrow="#8c959f",
                  blue="#0969da", blue_bg="#ddf4ff", green="#1a7f37", green_bg="#dafbe1",
                  orange="#bc4c00", orange_bg="#fff1e5", purple="#8250df", purple_bg="#fbefff",
                  glow=0.28, shadow="rgba(31,35,40,0.06)"),
    "dark": dict(fg="#e6edf3", muted="#9198a1", faint="#6e7681", border="#3d444d", card="#151b23", subtle="#212830",
                 divider="#262c36", arrow="#6e7681",
                 blue="#4493f8", blue_bg="#0d2a52", green="#3fb950", green_bg="#12301c",
                 orange="#f0883e", orange_bg="#3a2213", purple="#ab7df8", purple_bg="#2c2047",
                 glow=0.45, shadow="rgba(1,4,9,0.5)"),
}


class SVG:
    def __init__(self, w, h, theme):
        self.w, self.h, self.t, self.els = w, h, THEMES[theme], []
        self.used = {k: set() for k in FONTS}

    # ---------- 基础 ----------
    def width(self, text, size, weight=400, mono=False):
        cmap, hmtx, upm = _metrics[("mono" if mono else "sans", 400 if mono else weight)]
        total = 0
        for ch in text:
            g = cmap.get(ord(ch))
            total += hmtx[g][0] if g else upm * 0.6
        return total * size / upm

    def text(self, x, y, s, size=13, color=None, weight=400, mono=False, anchor="start", opacity=None):
        fam = "mono" if mono else "sans"
        self.used[(fam, 400 if mono else weight)].update(s)
        esc = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        op = f' opacity="{opacity}"' if opacity is not None else ""
        self.els.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{"BBMono" if mono else "BBSans"}" '
                        f'font-size="{size}" font-weight="{weight}" fill="{color or self.t["fg"]}" '
                        f'text-anchor="{anchor}"{op}>{esc}</text>')

    def rect(self, x, y, w, h, r=12, fill=None, stroke=None, sw=1, dash=None, glow=None, opacity=None):
        f = fill or self.t["card"]
        s = stroke or self.t["border"]
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if glow:
            extra += f' filter="url(#glow-{glow})"'
        else:
            extra += ' filter="url(#shadow)"' if f == self.t["card"] else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        self.els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"{extra}{op}/>')

    def topbar(self, x, y, w, color, r=12, h=4):
        """卡片顶部的彩色条，裁剪到卡片圆角内。"""
        self._clip = getattr(self, "_clip", 0) + 1
        cid = f"tb{self._clip}"
        self.els.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{r*2}" rx="{r}"/></clipPath>')
        self.els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" clip-path="url(#{cid})"/>')

    def fit(self, text, size, weight, maxw, mono=False):
        w = self.width(text, size, weight, mono)
        if w > maxw:
            raise SystemExit(f"文字超出范围：「{text}」宽 {w:.0f}px，最多 {maxw}px")

    def raw(self, s):
        self.els.append(s)

    def group(self, opacity):
        self.els.append(f'<g opacity="{opacity}">')

    def end(self):
        self.els.append("</g>")

    # ---------- 组件 ----------
    def arrow(self, x1, y1, x2, y2, color, dash=False, sw=2):
        """直线箭头，终点在 (x2, y2)。"""
        import math
        ang = math.atan2(y2 - y1, x2 - x1)
        L, W = 10, 5.5
        bx, by = x2 - L * math.cos(ang), y2 - L * math.sin(ang)
        px, py = -math.sin(ang) * W, math.cos(ang) * W
        d = f' stroke-dasharray="6 5"' if dash else ""
        self.els.append(f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{d}/>')
        self.els.append(f'<path d="M{x2:.1f},{y2:.1f} L{bx+px:.1f},{by+py:.1f} L{bx-px:.1f},{by-py:.1f} Z" fill="{color}"/>')

    def chip(self, x, y, s, h=22):
        w = self.width(s, 12, mono=True) + 14
        self.rect(x, y, w, h, r=6, fill=self.t["subtle"], stroke=self.t["border"])
        self.text(x + 7, y + h / 2 + 4.3, s, 12, self.t["fg"], mono=True)
        return w

    def chips(self, x, y, items, maxw, gap=6, h=22, vgap=6, draw=True):
        """换行排列的标签，返回最后一行的底部 y。draw=False 时只计算高度。"""
        cx, cy = x, y
        for s in items:
            w = self.width(s, 12, mono=True) + 14
            if w > maxw:
                raise SystemExit(f"标签过宽：「{s}」")
            if cx + w > x + maxw:
                cx, cy = x, cy + h + vgap
            if draw:
                self.chip(cx, cy, s, h)
            cx += w + gap
        return cy + h

    def pill(self, cx, cy, s, size=12.5, grad="key", color="#ffffff", check=True):
        tw = self.width(s, size, 700)
        w = tw + 26 + (16 if check else 0)
        h = 26
        x = cx - w / 2
        self.els.append(f'<rect x="{x:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h}" rx="13" fill="url(#{grad})" filter="url(#glow-purple)"/>')
        tx = x + 13
        if check:
            self.els.append(f'<path d="M{tx+1:.1f},{cy:.1f} l3.5,3.5 l6.5,-7" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
            tx += 16
        self.text(tx, cy + size * 0.36, s, size, color, 700)
        return w

    def tag(self, x, y, s):
        w = self.width(s, 11) + 16
        self.rect(x, y, w, 20, r=10, fill=self.t["subtle"], stroke=self.t["border"])
        self.text(x + 8, y + 14, s, 11, self.t["muted"])

    def dot(self, x, y, color, r=5):
        self.els.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def lock(self, x, y, color):
        self.els.append(f'<g transform="translate({x},{y}) scale(0.95)"><path fill="{color}" d="M4 7V5a4 4 0 1 1 8 0v2h.5A1.5 1.5 0 0 1 14 8.5v5a1.5 1.5 0 0 1-1.5 1.5h-9A1.5 1.5 0 0 1 2 13.5v-5A1.5 1.5 0 0 1 3.5 7H4zm1.5 0h5V5a2.5 2.5 0 0 0-5 0v2z"/></g>')

    def title(self, x, y, s, sub=None):
        self.text(x, y, s, 22, self.t["fg"], 700)
        if sub:
            self.text(x, y + 28, sub, 14, self.t["muted"])

    def note(self, x, y, s):
        self.els.append(f'<rect x="{x}" y="{y-13}" width="4" height="18" rx="2" fill="url(#key)"/>')
        self.text(x + 14, y + 1, s, 13, self.t["muted"])

    # ---------- 输出 ----------
    def _font_css(self):
        css = []
        for (fam, wt), chars in self.used.items():
            if not chars:
                continue
            font = TTFont(os.path.join(FONT_DIR, FONTS[(fam, wt)]))
            opts = subset.Options()
            opts.flavor = "woff2"
            opts.layout_features = ["*"]
            sub = subset.Subsetter(opts)
            sub.populate(text="".join(sorted(chars)) + " ")
            sub.subset(font)
            buf = io.BytesIO()
            font.flavor = "woff2"
            font.save(buf)
            b64 = base64.b64encode(buf.getvalue()).decode()
            name = "BBMono" if fam == "mono" else "BBSans"
            css.append(f"@font-face{{font-family:{name};font-weight:{wt};src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
        return "".join(css)

    def save(self, path):
        t = self.t
        defs = f'''<defs>
<linearGradient id="key" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["blue"]}"/><stop offset="1" stop-color="{t["purple"]}"/></linearGradient>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="1" stdDeviation="1" flood-color="{t["shadow"]}"/></filter>'''
        for name in ("blue", "green", "purple"):
            defs += f'<filter id="glow-{name}" x="-20%" y="-30%" width="140%" height="160%"><feDropShadow dx="0" dy="0" stdDeviation="7" flood-color="{t[name]}" flood-opacity="{t["glow"]}"/></filter>'
        defs += "</defs>"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               f'<style>{self._font_css()}</style>{defs}' + "".join(self.els) + "</svg>")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)


# ======================================================================
def how_it_works(theme):
    s = SVG(860, 600, theme); t = s.t
    s.title(24, 42, "bragbook 是怎么工作的", "你只管讲，AI 助手负责整理；你确认了才会保存。")
    # 你 / 导师
    for (y, label, sub, color, op, ch) in [(132, "你", "随口讲经历", t["blue"], 1, "你"), (214, "导师（可选）", "提问、提建议", t["orange"], 0.7, "导")]:
        s.group(op)
        s.raw(f'<circle cx="46" cy="{y}" r="21" fill="{color}"/>')
        s.text(46, y + 5.5, ch, 15, "#ffffff", 700, anchor="middle")
        s.text(78, y - 3, label, 15, t["fg"], 700)
        s.text(78, y + 17, sub, 12.5, t["muted"])
        s.end()
    s.text(250, 120, "讲给助手听", 12, t["muted"], anchor="middle")
    s.arrow(196, 132, 304, 132, t["blue"])
    s.group(0.7); s.text(250, 202, "留下意见", 12, t["muted"], anchor="middle"); s.arrow(196, 214, 304, 214, t["orange"]); s.end()
    # AI 助手
    s.rect(306, 92, 250, 158)
    s.topbar(306, 92, 250, t["blue"])
    s.text(326, 124, "AI 助手", 16, t["fg"], 700)
    s.text(326, 146, "按 bragbook 的规则工作", 12.5, t["muted"])
    for i, line in enumerate(["整理成清楚的档案", "追问缺的细节", "告诉你哪些没有记"]):
        s.dot(332, 178 + i * 26 - 4, t["blue"], 3.5)
        s.text(344, 178 + i * 26, line, 13, t["fg"])
    # 确认后保存（向下）
    s.arrow(431, 254, 431, 330, t["purple"], sw=2.5)
    s.pill(540, 292, "你确认后才保存")
    # 私有仓库
    s.rect(281, 334, 300, 236, glow="blue", stroke=t["blue"], sw=1.5)
    s.lock(301, 356, t["blue"])
    s.text(325, 370, "你的私有仓库", 16, t["fg"], 700)
    s.text(301, 394, "只有你和你邀请的人能看到", 12.5, t["muted"])
    for i, (c, d) in enumerate([("data/", "经历、项目、时间线"), ("inbox/", "每次记录的整理稿"), ("memory/", "你的偏好"), ("mentor/", "导师的意见")]):
        y = 412 + i * 38
        s.rect(301, y, 78, 24, r=6, fill=t["subtle"], stroke=t["border"])
        s.text(340, y + 16.5, c, 12, t["fg"], mono=True, anchor="middle")
        s.text(393, y + 16.5, d, 13, t["fg"])
    # 将来
    s.group(0.75)
    s.text(616, 392, "将来", 12, t["muted"], anchor="middle")
    s.arrow(585, 404, 650, 404, t["arrow"], dash=True)
    s.rect(654, 348, 182, 112, fill=t["subtle"], stroke=t["border"], dash="5 4")
    s.text(672, 380, "简历、个人网站", 14, t["fg"], 700)
    s.text(672, 402, "面试准备", 14, t["fg"], 700)
    s.tag(672, 418, "计划中")
    s.end()
    # bragbook
    s.rect(654, 490, 182, 80)
    s.dot(676, 516, t["green"])
    s.text(690, 521, "bragbook", 15, t["fg"], 700)
    s.text(672, 544, "规则、模板、脚本", 12, t["muted"])
    s.text(672, 561, "不含任何个人数据", 12, t["muted"])
    s.arrow(650, 506, 585, 506, t["green"])
    s.text(617, 498, "新版本", 11.5, t["green"], 700, anchor="middle")
    s.arrow(585, 552, 650, 552, t["purple"], dash=True)
    s.text(617, 544, "分享改进", 11.5, t["purple"], 700, anchor="middle")
    return s


def journey(theme):
    s = SVG(860, 470, theme); t = s.t
    s.title(24, 42, "一条信息的旅程", "从你讲出来，到导师提建议，每一步都由你确认。")
    cols = [
        ("你来记录", "你、AI 助手", t["blue"], t["blue_bg"], 1, None,
         ["你随口讲一段经历", "助手过滤、复述并追问", "你回复「确认」才保存", "写进档案，告诉你没记什么"], 2),
        ("导师提建议", "导师、AI 助手（可选）", t["orange"], t["orange_bg"], 0.75, None,
         ["导师说「我是导师 + 名字」", "助手介绍你的整体情况", "导师提意见，助手澄清意图", "导师确认后留下署名意见"], None),
        ("你来决定", "你、AI 助手", t["green"], t["green_bg"], 1, "green",
         ["下次打开时提醒你有新意见", "逐条：采纳 / 不采纳 / 回答", "采纳的内容更新进档案", "意见和回复都会保留"], 1),
    ]
    W, G, X0, Y0, H = 256, 20, 24, 86, 316
    for i, (title, who, c, bg, op, glow, steps, hl) in enumerate(cols):
        x = X0 + i * (W + G)
        s.group(op)
        s.rect(x, Y0, W, H, glow=glow, stroke=c if glow else None, sw=1.5 if glow else 1)
        s.topbar(x, Y0, W, c)
        s.raw(f'<circle cx="{x+30}" cy="{Y0+38}" r="14" fill="{c}"/>')
        s.text(x + 30, Y0 + 43, str(i + 1), 14, "#ffffff", 700, anchor="middle")
        s.text(x + 54, Y0 + 44, title, 16, t["fg"], 700)
        s.text(x + 54, Y0 + 66, who, 12, t["muted"])
        for j, st in enumerate(steps):
            y = Y0 + 96 + j * 52
            if j == hl:
                s.raw(f'<rect x="{x+10}" y="{y}" width="{W-20}" height="42" rx="9" fill="{t["purple_bg"]}" stroke="{t["purple"]}" stroke-width="1.2" filter="url(#glow-purple)"/>')
            elif j > 0 and j - 1 != hl:
                s.raw(f'<line x1="{x+18}" y1="{y-5}" x2="{x+W-18}" y2="{y-5}" stroke="{t["divider"]}"/>')
            s.raw(f'<circle cx="{x+30}" cy="{y+21}" r="10" fill="{bg}" stroke="{c}" stroke-width="1"/>')
            s.text(x + 30, y + 25.5, str(j + 1), 11, c, 700, anchor="middle")
            s.fit(st, 13, 700 if j == hl else 400, W - 64)
            s.text(x + 48, y + 26, st, 13, t["fg"], 700 if j == hl else 400)
        s.end()
    s.note(24, 446, "导师不会直接改你的档案：建议以意见的形式保留，由你决定是否采纳。")
    return s


def sync(theme):
    s = SVG(860, 464, theme); t = s.t
    s.title(24, 42, "获取新版本，分享你的改进", "bragbook 只包含规则、模板和脚本，不含任何人的资料。")
    s.rect(24, 92, 812, 64, glow="green", stroke=t["green"], sw=1.5)
    s.dot(48, 118, t["green"])
    s.text(62, 123, "bragbook", 16, t["fg"], 700)
    s.text(44, 144, "规则、模板、脚本，不含任何个人数据", 12.5, t["muted"])
    repos = [(24, "你的私有素材库", "同步时保留你改过的规则，有冲突会逐个问你", 1, "blue"),
             (442, "其他人的私有素材库", "每个人各自一份，互相看不到", 0.7, None)]
    for (x, name, sub, op, glow) in repos:
        s.group(op)
        a, b = x + 90, x + 250
        s.arrow(a, 160, a, 268, t["green"])
        s.text(a + 12, 206, "获取新版本", 12.5, t["green"], 700)
        s.text(a + 12, 226, "/bb-sync", 12, t["muted"], mono=True)
        s.arrow(b, 268, b, 160, t["purple"], dash=True)
        s.text(b + 12, 206, "分享改进", 12.5, t["purple"], 700)
        s.text(b + 12, 226, "/bb-contribute", 12, t["muted"], mono=True)
        s.rect(x, 272, 394, 72, glow=glow, stroke=t["blue"] if glow else None, sw=1.5 if glow else 1)
        s.lock(x + 20, 289, t["blue"])
        s.text(x + 44, 303, name, 15, t["fg"], 700)
        s.text(x + 20, 326, sub, 12.5, t["muted"])
        s.end()
    s.raw(f'<rect x="24" y="372" width="812" height="72" rx="12" fill="{t["purple_bg"]}" stroke="{t["purple"]}" stroke-width="1.2" filter="url(#glow-purple)"/>')
    s.raw(f'<g transform="translate(44,392)" fill="none" stroke="{t["purple"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 2l12 4.5v9c0 6.7-5.1 12.4-12 13.5C9.1 27.9 4 22.2 4 15.5v-9L16 2z"/><path d="M10.5 15.5l4 4 7-7.5"/></g>')
    s.text(88, 402, "你的资料永远留在你的私有仓库", 14, t["fg"], 700)
    s.text(88, 425, "同步和分享只涉及规则与模板；分享前先做隐私扫描，PR 内容由你确认。", 12.5, t["muted"])
    return s


def files(theme):
    s = SVG(860, 10, theme); t = s.t
    s.title(24, 42, "文件分三类", "清单 .bragbook/workflow-paths 决定哪些是“工作流文件”；同步和分享只处理这一类。")
    L, M, R, CW, PAD = 24, 294, 566, 270, 18
    mx = (M + R) / 2
    up_chips = ["README", "BRAGBOOK.md", "CHANGELOG", "examples/", "templates/init/"]
    me_chips = ["data/", "inbox/", "memory/", "mentor/", ".bragbook/config.md"]
    wf_chips = ["CLAUDE.md", "AGENTS.md", ".claude/skills/", ".bragbook/scripts/", ".bragbook/templates/"]
    s.dot(L + 8, 104, t["green"]); s.text(L + 22, 109, "bragbook 上游", 14, t["fg"], 700)
    s.dot(R + 8, 104, t["blue"]); s.text(R + 22, 109, "使用者的私有素材库", 14, t["fg"], 700)
    # 第一行：高度取两张卡片内容的较大者
    y1 = 128
    left_bottom = s.chips(L + PAD, y1 + 68, up_chips, CW - 2 * PAD, draw=False)
    right_bottom = s.chips(R + PAD, y1 + 48, me_chips, CW - 2 * PAD, draw=False) + 12 + 26
    h1 = max(left_bottom, right_bottom) - y1 + PAD
    s.group(0.75)
    s.rect(L, y1, CW, h1)
    s.text(L + PAD, y1 + 30, "仅上游", 15, t["fg"], 700)
    s.text(L + PAD, y1 + 52, "创建仓库时带上，初始化后删除", 12.5, t["muted"])
    s.chips(L + PAD, y1 + 68, up_chips, CW - 2 * PAD)
    cy = y1 + h1 / 2
    s.text(mx, cy - 24, "Use this template", 12, t["muted"], anchor="middle")
    s.text(mx, cy - 6, "+ /bb-setup，用完即删", 12, t["muted"], anchor="middle")
    s.arrow(M + 10, cy + 8, R - 10, cy + 8, t["arrow"])
    s.end()
    s.rect(R, y1, CW, h1, glow="blue", stroke=t["blue"], sw=1.5)
    s.lock(R + PAD, y1 + 17, t["blue"])
    s.text(R + PAD + 24, y1 + 31, "仅使用者", 15, t["fg"], 700)
    bottom = s.chips(R + PAD, y1 + 48, me_chips, CW - 2 * PAD)
    pw = s.width("永远不会离开私有仓库", 12, 700) + 26
    s.pill(R + PAD + pw / 2, bottom + 12 + 13, "永远不会离开私有仓库", size=12, check=False)
    # 第二行
    y2 = y1 + h1 + 20
    wf_bottom = s.chips(L + PAD, y2 + 86, wf_chips, CW - 2 * PAD, draw=False)
    h2 = max(wf_bottom - y2 + PAD, 176)
    s.rect(L, y2, CW, h2, stroke=t["green"], sw=1.2)
    s.text(L + PAD, y2 + 30, "工作流文件", 15, t["fg"], 700)
    s.text(L + PAD, y2 + 52, "规则、技能、脚本与模板", 12.5, t["muted"])
    s.text(L + PAD, y2 + 70, "不含任何个人信息", 12.5, t["muted"])
    s.chips(L + PAD, y2 + 86, wf_chips, CW - 2 * PAD)
    s.rect(R, y2, CW, h2, stroke=t["green"], sw=1.2)
    s.text(R + PAD, y2 + h2 / 2 - 4, "工作流文件（副本）", 15, t["fg"], 700)
    s.text(R + PAD, y2 + h2 / 2 + 18, "与上游同步，也可以在本地修改", 12.5, t["muted"])
    c2 = y2 + h2 / 2
    s.text(mx, c2 - 46, "/bb-sync", 12.5, t["green"], 700, anchor="middle")
    s.text(mx, c2 - 28, "三方合并，保留本地修改", 12, t["muted"], anchor="middle")
    s.arrow(M + 10, c2 - 14, R - 10, c2 - 14, t["green"])
    s.arrow(R - 10, c2 + 18, M + 10, c2 + 18, t["purple"], dash=True)
    s.text(mx, c2 + 40, "/bb-contribute", 12.5, t["purple"], 700, anchor="middle")
    s.text(mx, c2 + 58, "只带工作流文件", 12, t["muted"], anchor="middle")
    s.text(mx, c2 + 75, "隐私扫描后提 PR", 12, t["muted"], anchor="middle")
    s.h = int(y2 + h2 + 16)
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("how-it-works", how_it_works), ("journey", journey), ("sync", sync), ("files", files)]:
        for theme in ("light", "dark"):
            path = os.path.join(OUT, f"{name}{'-dark' if theme == 'dark' else ''}.svg")
            fn(theme).save(path)
            print(path, os.path.getsize(path) // 1024, "KB")
