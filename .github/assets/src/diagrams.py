#!/usr/bin/env python3
"""Generate the diagrams in the bragbook docs (SVG, GitHub light and dark; diagram text in English).

Usage: python3 diagrams.py <font dir> <output dir>
The font dir needs:
  noto-sans-latin-400-normal.woff2
  noto-sans-latin-700-normal.woff2
  jetbrains-mono-latin-400-normal.woff2
(from the files/ directory of the npm packages @fontsource/noto-sans and @fontsource/jetbrains-mono)
Diagram titles live in the docs' Markdown and are not repeated in the SVG.
The glyphs used are subset and embedded in the SVG, so it looks the same on every device.
"""
import base64, io, os, sys
from fontTools.ttLib import TTFont
from fontTools import subset

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
FONTS = {
    ("sans", 400): "noto-sans-latin-400-normal.woff2",
    ("sans", 700): "noto-sans-latin-700-normal.woff2",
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
    def __init__(self, w, h, theme, top=0):
        """top: output starts at this y; the blank space above is cropped."""
        self.w, self.h, self.top, self.t, self.els = w, h, top, THEMES[theme], []
        self.used = {k: set() for k in FONTS}

    # ---------- basics ----------
    def width(self, text, size, weight=400, mono=False):
        cmap, hmtx, upm = _metrics[("mono" if mono else "sans", 400 if mono else weight)]
        total = 0
        for ch in text:
            g = cmap.get(ord(ch))
            total += hmtx[g][0] if g else upm * 0.6
        return total * size / upm

    def text(self, x, y, s, size=13, color=None, weight=400, mono=False, anchor="start", opacity=None, maxw=None):
        if maxw:
            self.fit(s, size, weight, maxw, mono)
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
        """Colored bar at the top of a card, clipped to the card's rounded corners."""
        self._clip = getattr(self, "_clip", 0) + 1
        cid = f"tb{self._clip}"
        self.els.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{r*2}" rx="{r}"/></clipPath>')
        self.els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" clip-path="url(#{cid})"/>')

    def fit(self, text, size, weight, maxw, mono=False):
        w = self.width(text, size, weight, mono)
        if w > maxw:
            raise SystemExit(f"text too wide: \"{text}\" is {w:.0f}px, at most {maxw}px")

    def raw(self, s):
        self.els.append(s)

    def group(self, opacity):
        self.els.append(f'<g opacity="{opacity}">')

    def end(self):
        self.els.append("</g>")

    # ---------- components ----------
    def arrow(self, x1, y1, x2, y2, color, dash=False, sw=2):
        """Straight arrow ending at (x2, y2)."""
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
        """Wrapped row of tags; returns the bottom y of the last row. With draw=False, only measures the height."""
        cx, cy = x, y
        for s in items:
            w = self.width(s, 12, mono=True) + 14
            if w > maxw:
                raise SystemExit(f"tag too wide: \"{s}\"")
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

    def person(self, cx, cy, color):
        """Person icon (head + shoulders), drawn inside the avatar circle."""
        self.els.append(f'<circle cx="{cx}" cy="{cy-4.5}" r="5" fill="{color}"/>'
                        f'<path d="M{cx-9},{cy+11} a9,8.5 0 0 1 18,0 z" fill="{color}"/>')

    def note(self, x, y, s):
        self.els.append(f'<rect x="{x}" y="{y-13}" width="4" height="18" rx="2" fill="url(#key)"/>')
        self.text(x + 14, y + 1, s, 13, self.t["muted"])

    # ---------- output ----------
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
        h = self.h - self.top
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{h}" viewBox="0 {self.top} {self.w} {h}">'
               f'<style>{self._font_css()}</style>{defs}' + "".join(self.els) + "</svg>")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)


# ======================================================================
def how_it_works(theme):
    s = SVG(860, 600, theme, top=68); t = s.t
    # You / mentor
    for (y, label, sub, color, op) in [(132, "You", "Just talk", t["blue"], 1), (214, "Mentor", "Optional", t["orange"], 0.7)]:
        s.group(op)
        s.raw(f'<circle cx="46" cy="{y}" r="21" fill="{color}"/>')
        s.person(46, y, "#ffffff")
        s.text(78, y - 3, label, 15, t["fg"], 700, maxw=114)
        s.text(78, y + 17, sub, 12.5, t["muted"], maxw=114)
        s.end()
    s.text(252, 120, "your story", 12, t["muted"], anchor="middle", maxw=96)
    s.arrow(200, 132, 304, 132, t["blue"])
    s.group(0.7); s.text(252, 202, "comments", 12, t["muted"], anchor="middle", maxw=96); s.arrow(200, 214, 304, 214, t["orange"]); s.end()
    # AI assistant
    s.rect(306, 92, 250, 158)
    s.topbar(306, 92, 250, t["blue"])
    s.text(326, 124, "AI assistant", 16, t["fg"], 700)
    s.text(326, 146, "Follows bragbook's rules", 12.5, t["muted"], maxw=216)
    for i, line in enumerate(["Organizes it into records", "Asks about missing details", "Tells you what it skipped"]):
        s.dot(332, 178 + i * 26 - 4, t["blue"], 3.5)
        s.text(344, 178 + i * 26, line, 13, t["fg"], maxw=200)
    # saved after you confirm (downward)
    s.arrow(431, 254, 431, 330, t["purple"], sw=2.5)
    label = "Saved only after you confirm"
    pw = s.width(label, 12.5, 700) + 42
    s.pill(446 + pw / 2, 292, label)
    # private repo
    s.rect(281, 334, 300, 236, glow="blue", stroke=t["blue"], sw=1.5)
    s.lock(301, 356, t["blue"])
    s.text(325, 370, "Your career library", 16, t["fg"], 700, maxw=242)
    s.text(301, 394, "A private GitHub repo, invite-only", 12.5, t["muted"], maxw=264)
    for i, (c, d) in enumerate([("data/", "Jobs, projects, timeline"), ("inbox/", "Notes from each session"), ("memory/", "Your preferences"), ("mentor/", "Mentor comments")]):
        y = 412 + i * 38
        s.rect(301, y, 78, 24, r=6, fill=t["subtle"], stroke=t["border"])
        s.text(340, y + 16.5, c, 12, t["fg"], mono=True, anchor="middle")
        s.text(393, y + 16.5, d, 13, t["fg"], maxw=176)
    # later
    s.group(0.75)
    s.text(616, 392, "later", 12, t["muted"], anchor="middle")
    s.arrow(585, 404, 650, 404, t["arrow"], dash=True)
    s.rect(654, 348, 182, 112, fill=t["subtle"], stroke=t["border"], dash="5 4")
    s.text(672, 380, "Résumé, website", 14, t["fg"], 700, maxw=150)
    s.text(672, 402, "Interview prep", 14, t["fg"], 700, maxw=150)
    s.tag(672, 418, "Planned")
    s.end()
    # bragbook
    s.rect(654, 490, 182, 80)
    s.dot(676, 516, t["green"])
    s.text(690, 521, "bragbook", 15, t["fg"], 700)
    s.text(672, 544, "Rules, templates, scripts", 12, t["muted"], maxw=152)
    s.text(672, 561, "No personal data", 12, t["muted"], maxw=152)
    s.arrow(650, 506, 585, 506, t["green"])
    s.text(617, 498, "updates", 11.5, t["green"], 700, anchor="middle", maxw=62)
    s.arrow(585, 552, 650, 552, t["purple"], dash=True)
    s.text(617, 544, "share", 11.5, t["purple"], 700, anchor="middle", maxw=62)
    return s


def journey(theme):
    s = SVG(860, 470, theme, top=62); t = s.t
    cols = [
        ("You record", "You + AI assistant", t["blue"], t["blue_bg"], 1, None,
         ["You talk about your work", "AI filters, recaps and asks", "Reply “confirm” to save", "Saved; skipped items listed"], 2),
        ("Mentor reviews", "Mentor + AI assistant (optional)", t["orange"], t["orange_bg"], 0.75, None,
         ["Mentor says who they are", "AI gives an overview of you", "Mentor comments, AI clarifies", "Signed comment, once agreed"], None),
        ("You decide", "You + AI assistant", t["green"], t["green_bg"], 1, "green",
         ["Reminded of new comments", "Accept, decline or answer", "Accepted edits go in", "Comments and replies are kept"], 1),
    ]
    W, G, X0, Y0, H = 256, 20, 24, 86, 316
    for i, (title, who, c, bg, op, glow, steps, hl) in enumerate(cols):
        x = X0 + i * (W + G)
        s.group(op)
        s.rect(x, Y0, W, H, glow=glow, stroke=c if glow else None, sw=1.5 if glow else 1)
        s.topbar(x, Y0, W, c)
        s.raw(f'<circle cx="{x+30}" cy="{Y0+38}" r="14" fill="{c}"/>')
        s.text(x + 30, Y0 + 43, str(i + 1), 14, "#ffffff", 700, anchor="middle")
        s.text(x + 54, Y0 + 44, title, 16, t["fg"], 700, maxw=W - 66)
        s.text(x + 54, Y0 + 66, who, 12, t["muted"], maxw=W - 66)
        for j, st in enumerate(steps):
            y = Y0 + 96 + j * 52
            if j == hl:
                s.raw(f'<rect x="{x+10}" y="{y}" width="{W-20}" height="42" rx="9" fill="{t["purple_bg"]}" stroke="{t["purple"]}" stroke-width="1.2" filter="url(#glow-purple)"/>')
            elif j > 0 and j - 1 != hl:
                s.raw(f'<line x1="{x+18}" y1="{y-5}" x2="{x+W-18}" y2="{y-5}" stroke="{t["divider"]}"/>')
            s.raw(f'<circle cx="{x+30}" cy="{y+21}" r="10" fill="{bg}" stroke="{c}" stroke-width="1"/>')
            s.text(x + 30, y + 25.5, str(j + 1), 11, c, 700, anchor="middle")
            s.text(x + 48, y + 26, st, 13, t["fg"], 700 if j == hl else 400, maxw=W - 64)
        s.end()
    s.note(24, 446, "Mentors never edit your records: their suggestions stay as comments until you accept them.")
    return s


def sync(theme):
    s = SVG(860, 464, theme, top=68); t = s.t
    s.rect(24, 92, 812, 64, glow="green", stroke=t["green"], sw=1.5)
    s.dot(48, 118, t["green"])
    s.text(62, 123, "bragbook", 16, t["fg"], 700)
    s.text(44, 144, "Rules, templates and scripts. No personal data.", 12.5, t["muted"], maxw=772)
    repos = [(24, "Your career library", "Sync keeps your own rule edits and asks about each conflict", 1, "blue"),
             (442, "Other people's career libraries", "One per person, and no one can see the others", 0.7, None)]
    for (x, name, sub, op, glow) in repos:
        s.group(op)
        a, b = x + 90, x + 250
        s.arrow(a, 160, a, 268, t["green"])
        s.text(a + 12, 206, "Get updates", 12.5, t["green"], 700, maxw=b - a - 20)
        s.text(a + 12, 226, "/bb-sync", 12, t["muted"], mono=True)
        s.arrow(b, 268, b, 160, t["purple"], dash=True)
        s.text(b + 12, 206, "Share back", 12.5, t["purple"], 700, maxw=x + 394 - b - 20)
        s.text(b + 12, 226, "/bb-contribute", 12, t["muted"], mono=True)
        s.rect(x, 272, 394, 72, glow=glow, stroke=t["blue"] if glow else None, sw=1.5 if glow else 1)
        s.lock(x + 20, 289, t["blue"])
        s.text(x + 44, 303, name, 15, t["fg"], 700, maxw=334)
        s.text(x + 20, 326, sub, 12.5, t["muted"], maxw=354)
        s.end()
    s.raw(f'<rect x="24" y="372" width="812" height="72" rx="12" fill="{t["purple_bg"]}" stroke="{t["purple"]}" stroke-width="1.2" filter="url(#glow-purple)"/>')
    s.raw(f'<g transform="translate(44,392)" fill="none" stroke="{t["purple"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 2l12 4.5v9c0 6.7-5.1 12.4-12 13.5C9.1 27.9 4 22.2 4 15.5v-9L16 2z"/><path d="M10.5 15.5l4 4 7-7.5"/></g>')
    s.text(88, 402, "Your data never leaves your private repo", 14, t["fg"], 700, maxw=732)
    s.text(88, 425, "Only rules and templates are synced or shared. Sharing runs a privacy scan first, and you approve the PR.", 12.5, t["muted"], maxw=732)
    return s


def files(theme):
    s = SVG(860, 10, theme, top=75); t = s.t
    L, M, R, CW, PAD = 24, 294, 566, 270, 18
    mx = (M + R) / 2
    up_chips = ["README", "BRAGBOOK.md", "CHANGELOG", "examples/", "templates/init/"]
    me_chips = ["data/", "inbox/", "memory/", "mentor/", ".bragbook/config.md"]
    wf_chips = ["CLAUDE.md", "AGENTS.md", ".claude/skills/", ".bragbook/scripts/", ".bragbook/templates/"]
    s.dot(L + 8, 104, t["green"]); s.text(L + 22, 109, "bragbook (upstream)", 14, t["fg"], 700, maxw=CW - 22)
    s.dot(R + 8, 104, t["blue"]); s.text(R + 22, 109, "User's private repo", 14, t["fg"], 700, maxw=CW - 22)
    # row 1: height is the taller of the two cards
    y1 = 128
    left_bottom = s.chips(L + PAD, y1 + 68, up_chips, CW - 2 * PAD, draw=False)
    right_bottom = s.chips(R + PAD, y1 + 48, me_chips, CW - 2 * PAD, draw=False) + 12 + 26
    h1 = max(left_bottom, right_bottom) - y1 + PAD
    s.group(0.75)
    s.rect(L, y1, CW, h1)
    s.text(L + PAD, y1 + 30, "Upstream only", 15, t["fg"], 700)
    s.text(L + PAD, y1 + 52, "Removed during setup", 12.5, t["muted"], maxw=CW - 2 * PAD)
    s.chips(L + PAD, y1 + 68, up_chips, CW - 2 * PAD)
    cy = y1 + h1 / 2
    s.text(mx, cy - 24, "Use this template", 12, t["muted"], anchor="middle", maxw=R - M - 20)
    s.text(mx, cy - 6, "+ /bb-setup, then deleted", 12, t["muted"], anchor="middle", maxw=R - M - 20)
    s.arrow(M + 10, cy + 8, R - 10, cy + 8, t["arrow"])
    s.end()
    s.rect(R, y1, CW, h1, glow="blue", stroke=t["blue"], sw=1.5)
    s.lock(R + PAD, y1 + 17, t["blue"])
    s.text(R + PAD + 24, y1 + 31, "User only", 15, t["fg"], 700)
    bottom = s.chips(R + PAD, y1 + 48, me_chips, CW - 2 * PAD)
    label = "Never leaves the private repo"
    pw = s.width(label, 12, 700) + 26
    s.fit(label, 12, 700, CW - 2 * PAD - 26)
    s.pill(R + PAD + pw / 2, bottom + 12 + 13, label, size=12, check=False)
    # row 2
    y2 = y1 + h1 + 20
    wf_bottom = s.chips(L + PAD, y2 + 86, wf_chips, CW - 2 * PAD, draw=False)
    h2 = max(wf_bottom - y2 + PAD, 176)
    s.rect(L, y2, CW, h2, stroke=t["green"], sw=1.2)
    s.text(L + PAD, y2 + 30, "Workflow files", 15, t["fg"], 700)
    s.text(L + PAD, y2 + 52, "Rules, skills, scripts, templates", 12.5, t["muted"], maxw=CW - 2 * PAD)
    s.text(L + PAD, y2 + 70, "No personal information", 12.5, t["muted"], maxw=CW - 2 * PAD)
    s.chips(L + PAD, y2 + 86, wf_chips, CW - 2 * PAD)
    s.rect(R, y2, CW, h2, stroke=t["green"], sw=1.2)
    s.text(R + PAD, y2 + h2 / 2 - 4, "Workflow files (copy)", 15, t["fg"], 700, maxw=CW - 2 * PAD)
    s.text(R + PAD, y2 + h2 / 2 + 18, "Synced with upstream, editable here", 12.5, t["muted"], maxw=CW - 2 * PAD)
    c2 = y2 + h2 / 2
    s.text(mx, c2 - 46, "/bb-sync", 12.5, t["green"], 700, anchor="middle")
    s.text(mx, c2 - 28, "3-way merge keeps local edits", 12, t["muted"], anchor="middle", maxw=R - M - 20)
    s.arrow(M + 10, c2 - 14, R - 10, c2 - 14, t["green"])
    s.arrow(R - 10, c2 + 18, M + 10, c2 + 18, t["purple"], dash=True)
    s.text(mx, c2 + 40, "/bb-contribute", 12.5, t["purple"], 700, anchor="middle")
    s.text(mx, c2 + 58, "Workflow files only", 12, t["muted"], anchor="middle", maxw=R - M - 20)
    s.text(mx, c2 + 75, "PR after a privacy scan", 12, t["muted"], anchor="middle", maxw=R - M - 20)
    s.h = int(y2 + h2 + 16)
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("how-it-works", how_it_works), ("journey", journey), ("sync", sync), ("files", files)]:
        for theme in ("light", "dark"):
            path = os.path.join(OUT, f"{name}{'-dark' if theme == 'dark' else ''}.svg")
            fn(theme).save(path)
            print(path, os.path.getsize(path) // 1024, "KB")
