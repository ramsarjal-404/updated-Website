"""Product screenshots for the website, drawn in the new Lepide Console design and filled with the data shown in the
live site's own screenshots (www.lepide.com). Review deck: "These should be detailed accurate screenshots of the product."

Design: the new console prototype (Manrope; canvas #F2F3F5; white results card, radius 20, 1px #EFF0F3 border and a
soft shadow; grey header row #F7F8F9 with 12px/600 #666B74 labels; 13px rows 56px tall; pill chips and filters).
Content: tools/console_shots.json, one entry per screenshot: which page image it replaces, the breadcrumb, title,
description, filter chips, columns and rows (transcribed from the live screenshot of the same feature).

Each entry is rendered as an HTML page (tools/console/<file>.html, kept so it can be edited and recaptured), then
headless Chrome prints it to a vector PDF and PyMuPDF turns that into an SVG with outlined text, written over
assets/shots/<file>.svg. The page's <img> for that file is set to fill its box (no shadow margins needed).

usage: python tools/console_shots.py <site root> [file ...]      (no file names = every entry)
"""
import sys, json, re, html, pathlib, time
import pymupdf
from playwright.sync_api import sync_playwright

root = pathlib.Path(sys.argv[1]); only = set(a for a in sys.argv[2:] if not a.startswith('--'))
specs = json.loads((root / 'tools/console_shots.json').read_text(encoding='utf-8'))
for part in sorted((root / 'tools/console_specs').glob('part-*.json')):      # transcribed batches (tools/console_specs/BRIEF.md)
    have = {x['file'] for x in specs}; specs += [x for x in json.loads(part.read_text(encoding='utf-8')) if x['file'] not in have]
work = root / 'tools/console'; work.mkdir(exist_ok=True)
e = lambda s: html.escape(str(s), quote=True)

ICON = {  # small line icons (24 grid), stroke = currentColor
  'home': '<path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6h-6v6H5a1 1 0 0 1-1-1z"/>',
  'ai': '<circle cx="12" cy="12" r="8"/><path d="M8.5 12h7M12 8.5v7"/>',
  'shield': '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/>',
  'audit': '<path d="M5 19c2-6 5-9 7-9s5 3 7 9"/><circle cx="12" cy="6" r="2.5"/>',
  'trust': '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
  'detect': '<circle cx="12" cy="12" r="8"/><path d="M12 7v5l3 2"/>',
  'protect': '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M4 9h16"/>',
  'identify': '<circle cx="9" cy="10" r="3"/><circle cx="16" cy="10" r="3"/><path d="M5 18c1-3 3-4 4-4M15 14c1 0 3 1 4 4"/>',
  'grid': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
  'filter': '<path d="M4 6h16M7 12h10M10 18h4"/>', 'export': '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>', 'gen': '<path d="M20 12a8 8 0 1 1-2.3-5.6M20 4v4h-4"/>',
  'search': '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4-4"/>', 'plus': '<path d="M12 5v14M5 12h14"/>', 'sort': '<path d="M8 5v14M5 8l3-3 3 3M16 19V5M13 16l3 3 3-3"/>',
  'server': '<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/>',
}
ic = lambda n, s=14: f'<svg class="i" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg>'
RAIL = ['home', 'ai', 'shield', 'audit', 'trust', 'detect', 'protect', 'identify', 'grid']
TONE = {'hi': ('#FDECEC', '#C2272D'), 'med': ('#FFF4E0', '#B86E00'), 'ok': ('#E7F6EE', '#1E8A4C'), 'info': ('#EAF1FC', '#1C4599'), '': ('#EFF1F3', '#666B74')}

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap');
*{box-sizing:border-box;box-shadow:none!important} html,body{margin:0;background:transparent}   /* shadows would print as bitmaps */
.cs{width:var(--w);font:400 13px/18px Manrope,system-ui,sans-serif;color:#121417;background:#F2F3F5;border-radius:18px;display:grid;grid-template-columns:52px 1fr;overflow:hidden;
  box-shadow:0 0 0 1px #E3E6EB}
.rail{background:#FBFBFC;border-right:1px solid #EFF0F3;display:flex;flex-direction:column;align-items:center;gap:14px;padding:14px 0}
.rail .logo{width:22px;height:22px;margin-bottom:6px}
.rail .i{color:#8A9099;stroke:currentColor;fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.rail .on{width:32px;height:32px;border-radius:10px;background:#fff;box-shadow:0 0 0 1px #EFF0F3,0 1px 2px rgba(18,20,23,.05);display:grid;place-items:center}
.rail .on .i{color:#1C4599}
.main{padding:18px 20px 20px;min-width:0}
.crumb{display:flex;gap:6px;color:#8A9099;font-size:11.5px;font-weight:500}
.crumb b{color:#4A4F58;font-weight:600}
.kick{margin-top:8px;font-size:11.5px;font-weight:600;color:#1C4599}
.head{display:flex;align-items:flex-end;justify-content:space-between;gap:16px}
h2{margin:2px 0 0;font-size:24px;line-height:30px;font-weight:600;letter-spacing:-.8px}
.desc{margin:3px 0 0;color:#666B74;font-size:12.5px}
.btns{display:flex;gap:8px;flex:none}
.btn{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border-radius:999px;background:#fff;border:1px solid #E6E8EC;font-size:12px;font-weight:600;color:#121417;box-shadow:0 1px 2px rgba(18,20,23,.04)}
.btn.pri{background:#1C4599;border-color:#173B85;color:#fff}
.btn .i,.chip .i,.flt .i,.th .i{stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.chips{display:flex;gap:8px;margin:12px 0 12px;align-items:center}
.chip{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 11px;border-radius:999px;background:#F7F8F9;border:1px solid #EFF0F3;font-size:11.5px;font-weight:500;color:#4A4F58}
.chip em{font-style:normal;color:#8A9099} .chip b{font-weight:600;color:#121417}
.chip.add{background:none;border-color:transparent;color:#666B74}
.card{background:#fff;border:1px solid #EFF0F3;border-radius:16px;box-shadow:0 1px 2px rgba(18,20,23,.04),0 4px 14px -6px rgba(18,20,23,.08);overflow:hidden}
.ch{display:flex;align-items:center;gap:8px;padding:12px 16px}
.ch span{font-size:14px;font-weight:700} .ch small{padding:3px 9px;border-radius:999px;background:#EFF1F3;color:#666B74;font-size:11.5px;font-weight:500}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th{background:#F7F8F9;color:#666B74;font-size:11.5px;font-weight:600;text-align:left;padding:0 12px 0 16px;height:36px;border-top:1px solid #EFF0F3;border-bottom:1px solid #EFF0F3;white-space:nowrap}
th .th{display:flex;align-items:center;gap:5px} th .i{color:#A3A8B0}
tr.f td{background:#F7F8F9;padding:0 8px 8px 12px;height:auto;border-bottom:1px solid #EFF0F3}
.flt{display:flex;align-items:center;gap:5px;height:26px;padding:0 9px;border-radius:999px;background:#fff;border:1px solid #EFF0F3;color:#A3A8B0;font-size:11px;font-weight:500}
td{height:44px;padding:0 12px 0 16px;border-bottom:1px solid #EFF0F3;color:#4A4F58;font-size:12px;letter-spacing:-.1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
td:first-child{color:#121417;font-weight:600}
tbody tr:last-child td{border-bottom:0}
.pill{display:inline-flex;align-items:center;gap:5px;height:22px;padding:0 9px 0 7px;border-radius:999px;font-size:11px;font-weight:600}
.pill::before{content:"";width:5px;height:5px;border-radius:50%;background:currentColor}
.foot{display:flex;align-items:center;justify-content:space-between;padding:10px 16px;border-top:1px solid #EFF0F3;color:#666B74;font-size:11.5px}
.pg{display:flex;gap:6px;align-items:center} .pg i{font-style:normal;display:grid;place-items:center;min-width:24px;height:24px;border-radius:999px;border:1px solid #EFF0F3;color:#8A9099;font-size:11px}
.pg i.on{color:#121417;font-weight:700;border-color:#DADDE2}

/* cells */
.sel{display:inline-flex;align-items:center;justify-content:space-between;gap:10px;min-width:150px;height:28px;padding:0 10px 0 12px;border-radius:9px;border:1px solid #E6E8EC;background:#fff;color:#121417;font-size:11.5px;font-weight:600}
.sel::after{content:"";width:6px;height:6px;border-right:1.6px solid #8A9099;border-bottom:1.6px solid #8A9099;transform:translateY(-2px) rotate(45deg)}
.ck{display:inline-grid;place-items:center;width:16px;height:16px;border-radius:5px;border:1.5px solid #C9CED6;background:#fff;vertical-align:middle}
.ck.on{background:#1C4599;border-color:#1C4599}
.ck.on::after{content:"";width:7px;height:4px;border-left:2px solid #fff;border-bottom:2px solid #fff;transform:translateY(-1px) rotate(-45deg)}
.tg{display:inline-block;width:30px;height:17px;border-radius:999px;background:#D9DDE3;position:relative;vertical-align:middle}
.tg::after{content:"";position:absolute;top:2px;left:2px;width:13px;height:13px;border-radius:50%;background:#fff}
.tg.on{background:#1C4599} .tg.on::after{left:15px}
.lnk{color:#1C4599;font-weight:600}
/* dashboards */
.grid{display:grid;grid-template-columns:repeat(var(--cols,2),minmax(0,1fr));gap:12px;margin-top:14px}
.wd{background:#fff;border:1px solid #EFF0F3;border-radius:16px;padding:14px 16px 12px;min-width:0}
.wd.span2{grid-column:span 2}
.wd h4{margin:0 0 8px;font-size:13px;font-weight:700;display:flex;justify-content:space-between;align-items:center}
.wd h4 small{font-size:11px;font-weight:500;color:#8A9099}
.wd svg.ch{display:block;width:100%;height:auto}
.kp{display:grid;grid-template-columns:repeat(var(--n,4),1fr);gap:10px}
.kp div{background:#F7F8F9;border:1px solid #EFF0F3;border-radius:12px;padding:10px 12px}
.kp small{display:block;color:#666B74;font-size:11px;font-weight:600}
.kp b{display:block;font-size:20px;font-weight:700;letter-spacing:-.5px;margin-top:2px}
.fd{display:flex;gap:10px;padding:8px 0;border-top:1px solid #EFF0F3;font-size:11.5px;line-height:16px}
.fd:first-of-type{border-top:0}
.fd i{flex:none;width:8px;height:8px;border-radius:50%;margin-top:4px;background:#E5484D}
.fd b{display:block;font-weight:700;color:#121417} .fd span{color:#4A4F58} .fd em{font-style:normal;color:#8A9099;margin-left:auto;white-space:nowrap}
.lg{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px;font-size:10.5px;color:#666B74}
.lg span{display:inline-flex;align-items:center;gap:5px} .lg i{width:8px;height:8px;border-radius:2px}
/* dialogs and wizards */
.dlg{background:#fff;border:1px solid #EFF0F3;border-radius:16px;padding:16px 18px;margin-top:14px}
.dlg table{border:1px solid #EFF0F3;border-radius:12px;overflow:hidden;border-collapse:separate;border-spacing:0}
.tools{display:flex;justify-content:flex-end;gap:6px;margin-bottom:8px}
.tools .btn{height:26px;padding:0 10px;font-size:11px}
.cks{display:grid;gap:9px;margin-top:14px;font-size:12px;color:#121417}
.cks label{display:flex;align-items:center;gap:9px}
.flds{display:flex;flex-wrap:wrap;gap:14px;margin-top:14px;align-items:center;font-size:12px;color:#4A4F58}
.flds span{display:inline-flex;align-items:center;gap:8px}
.inp{display:inline-flex;align-items:center;min-width:90px;height:30px;padding:0 10px;border:1px solid #E6E8EC;border-radius:9px;background:#fff;color:#121417;font-weight:600}
.acts{display:flex;justify-content:flex-end;gap:8px;margin-top:16px;padding-top:14px;border-top:1px solid #EFF0F3}
.note{margin-top:10px;padding:9px 12px;border-radius:10px;background:#EAF1FC;color:#1C4599;font-size:11.5px;font-weight:500}
"""
MARK = ('<svg class="logo" viewBox="0 0 30 26" aria-hidden="true"><g fill="#2E98D4"><path d="M0 0h6l6 13H6z"/><path d="M9 0h6l6 13h-6z"/><path d="M18 0h6l6 13h-6z"/>'
        '<path d="M0 13h6l6 13H6z"/><path d="M9 13h6l6 13h-6z"/><path d="M18 13h6l6 13h-6z"/></g></svg>')

PAL = ['#1C4599', '#2E98D4', '#F5A524', '#14A37F', '#E5484D', '#8B5CF6', '#8A9099']

def cell(v):
    if isinstance(v, dict):
        if 'pill' in v:
            bg, fg = TONE.get(v.get('tone', ''), TONE[''])
            return f'<span class="pill" style="background:{bg};color:{fg}">{e(v["pill"])}</span>'
        if 'select' in v: return f'<span class="sel">{e(v["select"])}</span>'
        if 'check' in v: return f'<span class="ck{" on" if v["check"] else ""}"></span>' + (f' {e(v["label"])}' if v.get('label') else '')
        if 'toggle' in v: return f'<span class="tg{" on" if v["toggle"] else ""}"></span>'
        if 'link' in v: return f'<span class="lnk">{e(v["link"])}</span>'
    return e(v)

def table(cols, rows, widths=None, filters=True):
    widths = widths or [''] * len(cols)
    colg = ''.join(f'<col style="width:{w}">' if w else '<col>' for w in widths)
    th = ''.join(f'<th><span class="th">{e(c)} {ic("sort", 11)}</span></th>' for c in cols)
    flt = ('<tr class="f">' + ''.join(f'<td><span class="flt">{ic("search", 11)}Filter</span></td>' for _ in cols) + '</tr>') if filters else ''
    body = ''.join('<tr>' + ''.join(f'<td>{cell(v)}</td>' for v in r) + '</tr>' for r in rows)
    return f'<table><colgroup>{colg}</colgroup><thead><tr>{th}</tr>{flt}</thead><tbody>{body}</tbody></table>'

def nice(mx):
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000, 20000, 50000):
        if mx / step <= 5: return step * 5, step
    return mx, mx / 5

def chart(w):
    kind = w['kind']; W, Hh, L, B, T = 340, 150, 30, 22, 8
    if kind == 'donut':
        tot = sum(v for _, v in w['items']) or 1; a0 = -90; out = []; cx, cy, r = 70, 72, 52
        import math
        for i, (lab, v) in enumerate(w['items']):
            a1 = a0 + 360 * v / tot; large = 1 if a1 - a0 > 180 else 0
            p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
            (x0, y0), (x1, y1) = p(a0), p(a1 - .01)
            out.append(f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{PAL[i % len(PAL)]}" stroke-width="18"/>'); a0 = a1
        leg = ''.join(f'<text x="150" y="{30 + i * 18}" font-size="10.5" fill="#4A4F58"><tspan fill="{PAL[i % len(PAL)]}">●</tspan> {e(l)}  <tspan fill="#121417" font-weight="700">{e(v)}</tspan></text>' for i, (l, v) in enumerate(w['items']))
        return f'<svg class="ch" viewBox="0 0 {W} {Hh}">{"".join(out)}<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-size="16" font-weight="700" fill="#121417">{e(w.get("center", tot))}</text>{leg}</svg>'
    labels = w['labels']; series = w.get('series') or [{'name': '', 'values': w['values']}]
    mx, step = nice(max(max(s['values']) for s in series) or 1)
    pw, ph = W - L - 6, Hh - B - T; n = len(labels)
    grid = ''.join(f'<line x1="{L}" x2="{W - 6}" y1="{T + ph - ph * k / 5:.1f}" y2="{T + ph - ph * k / 5:.1f}" stroke="#EFF0F3"/><text x="{L - 5}" y="{T + ph - ph * k / 5 + 3:.1f}" text-anchor="end" font-size="9" fill="#8A9099">{int(step * k) if step * k == int(step * k) else step * k}</text>' for k in range(6))
    fit = max(3, int(pw / n / 5.2))   # characters that fit under each bar or point
    short = lambda l: str(l) if len(str(l)) <= fit else str(l)[:fit - 1].rstrip() + '…'
    xl = ''.join(f'<text x="{L + pw * (i + .5) / n:.1f}" y="{Hh - 6}" text-anchor="middle" font-size="9" fill="#8A9099">{e(short(l))}</text>' for i, l in enumerate(labels))
    y = lambda v: T + ph - ph * v / mx
    if kind == 'bar':
        ns = len(series); bw = min(26, pw / n * .62 / ns); out = []
        for si, sr in enumerate(series):
            for i, v in enumerate(sr['values']):
                x = L + pw * (i + .5) / n - bw * ns / 2 + bw * si
                col = (w.get('colors') or [])[i] if (ns == 1 and w.get('colors')) else PAL[si % len(PAL)]
                out.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{bw - 2:.1f}" height="{T + ph - y(v):.1f}" rx="3" fill="{col}"/>')
        body = ''.join(out)
    else:
        out = []
        for si, sr in enumerate(series):
            pts = [(L + pw * (i + .5) / n, y(v)) for i, v in enumerate(sr['values'])]
            d = 'M' + ' L'.join(f'{x:.1f} {yy:.1f}' for x, yy in pts); col = PAL[si % len(PAL)]
            if kind == 'area': out.append(f'<path d="{d} L{pts[-1][0]:.1f} {T + ph} L{pts[0][0]:.1f} {T + ph}Z" fill="{col}" fill-opacity=".14"/>')
            out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
            out += [f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="2.6" fill="#fff" stroke="{col}" stroke-width="1.6"/>' for x, yy in pts]
        body = ''.join(out)
    leg = ''
    if len(series) > 1 and any(s.get('name') for s in series):   # a legend only for named series (no invented names)
        leg = '<div class="lg">' + ''.join(f'<span><i style="background:{PAL[i % len(PAL)]}"></i>{e(s["name"])}</span>' for i, s in enumerate(series) if s.get('name')) + '</div>'
    return f'<svg class="ch" viewBox="0 0 {W} {Hh}">{grid}{body}{xl}</svg>{leg}'

def widget(w):
    k = w['kind']; span = ' span2' if w.get('span') == 2 else ''
    head = f'<h4>{e(w.get("title", ""))}{f"<small>{e(w["note"])}</small>" if w.get("note") else ""}</h4>' if w.get('title') else ''
    if k in ('bar', 'line', 'area', 'donut'): body = chart(w)
    elif k == 'kpis': body = f'<div class="kp" style="--n:{len(w["items"])}">' + ''.join(f'<div><small>{e(a)}</small><b>{e(b)}</b></div>' for a, b in w['items']) + '</div>'
    elif k == 'feed': body = ''.join(f'<div class="fd"><i style="background:{TONE.get(it[3] if len(it) > 3 else "hi", TONE["hi"])[1]}"></i><div><b>{e(it[0])}</b><span>{e(it[1])}</span></div><em>{e(it[2]) if len(it) > 2 else ""}</em></div>' for it in w['items'])
    elif k == 'table': body = f'<div class="card" style="box-shadow:none">{table(w["cols"], w["rows"], w.get("widths"), False)}</div>'
    else: body = ''
    return f'<div class="wd{span}">{head}{body}</div>'

def frame(sp, inner, kick='Report Name', buttons=True):
    rail = ''.join(f'<span class="on">{ic(n, 17)}</span>' if n == sp.get('module') else ic(n, 17) for n in RAIL)
    crumb = '<span>›</span>'.join(f'<b>{e(c)}</b>' if i == len(sp['crumb']) - 1 else f'<span>{e(c)}</span>' for i, c in enumerate(sp['crumb']))
    btns = sp.get('buttons')
    if btns is None: btns = [['Modify filters', 'filter'], ['Export', 'export'], ['Generate report', 'gen', 1]] if buttons else []
    bh = ''.join(f'<span class="btn{" pri" if len(b) > 2 and b[2] else ""}">{ic(b[1], 13) if len(b) > 1 and b[1] else ""}{e(b[0])}</span>' for b in btns)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cs" id="shot" style="--w:{sp.get('width', 880)}px"><nav class="rail">{MARK}{rail}</nav><div class="main">
<div class="crumb">{crumb}</div>{f'<div class="kick">{e(sp.get("kick", kick))}</div>' if sp.get("kick", kick) else ''}
<div class="head"><div><h2>{e(sp['title'])}</h2><p class="desc">{e(sp['desc'])}</p></div><div class="btns">{bh}</div></div>
{inner}</div></div></body></html>"""

def page(sp):
    t = sp.get('type', 'report')
    if t == 'board':
        inner = f'<div class="grid" style="--cols:{sp.get("cols", 2)}">' + ''.join(widget(w) for w in sp['widgets']) + '</div>'
        return frame(sp, inner, kick='Dashboard', buttons=False)
    if t == 'dialog':
        parts = []
        for bl in sp['blocks']:
            k = bl['kind']
            if k == 'table':
                tools = ''.join(f'<span class="btn">{e(x)}</span>' for x in bl.get('tools', []))
                parts.append((f'<div class="tools">{tools}</div>' if tools else '') + table(bl['cols'], bl['rows'], bl.get('widths'), False))
            elif k == 'checks': parts.append('<div class="cks">' + ''.join(f'<label><span class="ck{" on" if on else ""}"></span>{e(l)}</label>' for l, on in bl['items']) + '</div>')
            elif k == 'fields': parts.append('<div class="flds">' + ''.join(f'<span>{e(f[0])}<b class="inp">{e(f[1])}</b>{f"<b class=inp>{e(f[2])}</b>" if len(f) > 2 else ""}</span>' for f in bl['items']) + '</div>')
            elif k == 'note': parts.append(f'<div class="note">{e(bl["text"])}</div>')
            elif k == 'actions': parts.append('<div class="acts">' + ''.join(f'<span class="btn{" pri" if p else ""}">{e(l)}</span>' for l, p in bl['items']) + '</div>')
        return frame(sp, '<section class="dlg">' + ''.join(parts) + '</section>', kick=sp.get('kick', ''), buttons=False)
    chips = ''.join(f'<span class="chip">{ic("server", 12)}<b>{e(k)}</b><em>equals</em>{e(v)}</span>' for k, v in sp.get('chips', [])) + f'<span class="chip add">{ic("plus", 12)}Add filter</span>'
    n = sp.get('total', len(sp['rows']))
    inner = (f'<div class="chips">{chips}</div><section class="card"><div class="ch"><span>Results</span><small>{n} records</small></div>'
             + table(sp['cols'], sp['rows'], sp.get('widths'))
             + f'<div class="foot"><span>Total Records - {n}</span><span class="pg"><i>«</i><i>‹</i><i class="on">1</i><i>›</i><i>»</i></span><span class="btn">50 / page</span></div></section>')
    return frame(sp, inner)

done = []
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    for sp in specs:
        if only and sp['file'] not in only: continue
        f = work / sp['file'].replace('.svg', '.html'); f.write_text(page(sp), encoding='utf-8')
        pg = br.new_page(viewport={'width': 1400, 'height': 1000}, device_scale_factor=1)
        pg.goto(f.resolve().as_uri(), wait_until='networkidle'); pg.evaluate('document.fonts.ready'); time.sleep(.6)
        b = pg.evaluate("(() => { const r = document.getElementById('shot').getBoundingClientRect(); return [Math.ceil(r.width), Math.ceil(r.height)]; })()")
        pdf = pg.pdf(width=f'{b[0]}px', height=f'{b[1]}px', print_background=True, page_ranges='1', margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
        pg.close()
        doc = pymupdf.open(stream=pdf, filetype='pdf')
        svg = doc[0].get_svg_image(text_as_path=True)
        svg = re.sub(r'(\d+\.\d{2})\d+', r'\1', svg)
        (root / 'assets/shots' / sp['file']).write_text(svg, encoding='utf-8')
        done.append((sp, b)); print(sp['file'], f'{b[0]}x{b[1]}', f'{len(svg)/1024:.0f} KB', svg.count('<image'), 'raster', flush=True)
    br.close()

# point each page's <img> at the new drawing: full width of its box, new size, fresh cache tag
ver = str(int(time.time()) % 1000000)
for sp, (w, h) in done:
    for p in root.glob('*.html'):
        s = p.read_text(encoding='utf-8')
        if sp['file'] not in s: continue
        pat = re.compile(r'<img src="assets/shots/' + re.escape(sp['file']) + r'\?v=\w+"([^>]*)>')
        def fix(m):
            a = re.sub(r'\s(width|height|style)="[^"]*"', '', m.group(1))
            prod = sp['crumb'][1] if len(sp['crumb']) > 1 else 'Lepide'
            alt = sp.get('alt') or f"Screenshot of {prod}: the {sp['title']} report"
            a = re.sub(r'\salt="[^"]*"', '', a) + f' alt="{e(alt)}"'
            return f'<img src="assets/shots/{sp["file"]}?v={ver}"{a} width="{w}" height="{h}" style="--sw:1;--sl:0;--st:0;--sb:0">'
        s2 = pat.sub(fix, s)
        # the figure may carry the old shadow-margin values: they now come from the <img>
        if s2 != s: p.write_text(s2, encoding='utf-8'); print('  ', p.name)
print('done')
