#!/usr/bin/env python3
"""Generate the bilingual README workflow illustrations using only the standard library."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
# Match the palette in diagrams.py. The canvas is transparent, as in the suite.
THEMES = {
    'light': dict(fg='#1f2328', muted='#59636e', border='#d0d7de', card='#ffffff', subtle='#f6f8fa', divider='#eaeef2', arrow='#8c959f', blue='#0969da', blue_bg='#ddf4ff', green='#1a7f37', green_bg='#dafbe1'),
    'dark': dict(fg='#e6edf3', muted='#9198a1', border='#3d444d', card='#151b23', subtle='#212830', divider='#262c36', arrow='#6e7681', blue='#4493f8', blue_bg='#0d2a52', green='#3fb950', green_bg='#12301c'),
}
COPY = {
'en': dict(title='Turn everyday work into resume bullets', sub='Fictional example · Illustrative workflow', one='Say what you did', two='AI asks what matters', three='Get a resume draft', input=['“I worked on moving', 'shipment tracking from', 'nightly batches to', 'real time.”'], q1='What did you personally do?', a1=['Designed the event schema, built ingestion,', 'and handled duplicate and out-of-order updates.'], q2='What changed, and how do you know?', result='Team result · median customer-visible delay', metric='~18 hours  →  under 5 minutes', source='Source: operations dashboard', draft='EDITABLE RESUME BULLET', bullet=['Designed the event schema and built', 'the ingestion service for real-time', 'shipment tracking, helping the team', 'cut median customer-visible delay', 'from about 18 hours to under 5 minutes.'], missing='Missing: number of carriers', bottom='Save confirmed facts in your private Markdown / Git library', reuse='Reuse for: resume bullets  ·  performance self-reviews'),
'zh-CN': dict(title='把日常工作变成简历要点', sub='虚构案例 · 流程示意', one='说一句工作', two='AI 追问关键细节', three='得到简历草稿', input=['“我参与了把物流追踪从', '每晚批处理改成实时更新', '的项目。”'], q1='你本人具体做了什么？', a1=['设计事件 schema、搭建接入服务，', '并处理重复和乱序更新。'], q2='上线后有什么变化？证据是什么？', result='团队系统成果 · 客户可见状态的中位延迟', metric='约 18 小时  →  不足 5 分钟', source='来源：运营仪表板', draft='可编辑的简历要点', bullet=['设计事件 schema 并搭建实时物流', '追踪的接入服务，协助团队将客户', '可见状态的中位延迟从约 18 小时', '缩短至不足 5 分钟。'], missing='缺少证据：接入的承运商数量', bottom='确认后保存到私有 Markdown / Git 职业素材库', reuse='可复用于：简历要点  ·  绩效自评'),
}


def generate(lang, theme):
    c, t = COPY[lang], THEMES[theme]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="543" viewBox="0 77 1200 543" role="img" aria-labelledby="title desc">', f'<title id="title">{escape(c["title"])}</title>', f'<desc id="desc">{escape(c["sub"])}. {escape(c["one"])} → {escape(c["two"])} → {escape(c["three"])}.</desc>', '<g font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">']
    def rect(x, y, w, h, fill, stroke=None, r=12, sw=1):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + '/>')
    def text(x, y, value, size=18, color=None, weight=400, anchor=None):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color or t["fg"]}"' + (f' text-anchor="{anchor}"' if anchor else '') + f'>{escape(value)}</text>')
    def lines(x, y, values, size=18, step=26, color=None):
        for i, value in enumerate(values): text(x, y + i * step, value, size, color)
    def path(d, color=None, width=2):
        o.append(f'<path d="{d}" fill="none" stroke="{color or t["arrow"]}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')
    def arrow(x1, x2, y):
        path(f'M{x1} {y}H{x2-9}', t['arrow']); o.append(f'<path d="M{x2} {y}l-10 -5v10z" fill="{t["arrow"]}"/>')
    def panel(x, w, number, heading, color):
        rect(x, 101, w, 354, t['card'], t['border'])
        # A clipped-looking top stripe with rounded ends, like the suite's card topbars.
        o.append(f'<path d="M{x+12} 101H{x+w-12}a12 12 0 0 1 9 4H{x+3}a12 12 0 0 1 9-4z" fill="{color}"/>')
        o.append(f'<circle cx="{x+31}" cy="{136}" r="15" fill="{color}"/>')
        text(x+31, 142, str(number), 16, '#ffffff', 700, 'middle')
        text(x+56, 143, heading, 22, t['fg'], 700)
    # Title and subtitle live in the README Markdown; the viewBox starts just above the cards.
    panel(24, 265, 1, c['one'], t['blue'])
    panel(308, 474, 2, c['two'], t['blue'])
    panel(801, 375, 3, c['three'], t['green'])
    arrow(290, 307, 280); arrow(783, 800, 280)
    o.append('<g id="capture">')
    path('M48 181h21v16H58l-7 6v-6h-3z', t['blue'])
    lines(48, 232, c['input'], 18, 29)
    o.append('</g><g id="explore">')
    text(332, 194, c['q1'], 19, t['blue'], 700)
    lines(332, 224, c['a1'], 17, 25)
    path('M332 270H758', t['divider'], 1)
    text(332, 303, c['q2'], 19, t['blue'], 700)
    text(332, 336, c['result'], 16, t['muted'])
    rect(332, 352, 426, 68, t['blue_bg'], None, 9)
    text(348, 381, c['metric'], 23, t['blue'], 700)
    text(348, 405, c['source'], 15, t['muted'])
    o.append('</g><g id="generate">')
    text(825, 187, c['draft'], 15, t['green'], 700)
    lines(825, 222, c['bullet'], 18, 28)
    path('M825 376H1152', t['divider'], 1)
    text(825, 408, c['missing'], 16, t['muted'])
    o.append('</g><g id="remember">')
    rect(24, 483, 1152, 95, t['card'], t['green'], 12, 1.5)
    path('M47 514v-4a8 8 0 0 1 16 0v4 M44 514h22v19H44z', t['green'])
    text(83, 518, c['bottom'], 19, t['fg'], 700)
    text(83, 548, c['reuse'], 18, t['muted'])
    o.append('</g></g></svg>')
    (OUT / f'workflow.{lang}.{theme}.svg').write_text('\n'.join(o) + '\n', encoding='utf-8')


if __name__ == '__main__':
    for language in COPY:
        for palette in THEMES:
            generate(language, palette)
