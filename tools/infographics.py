"""Redesigned infographics, diagrams and product mock-ups for the article pages.

The live site's pictures are never reused. Each one was transcribed into a spec (tools/infographics.json, keyed by the
image URL it replaces) and is drawn here as HTML and inline SVG in the site's theme. Styles are in assets/infographics.css.

Layouts: grid, steps, hub, compare, flow, stats, tree, table, people.
Also: promo() for the in-article resource promos, video() for video thumbnails, banner() for ad banners, tick() for check marks.
"""
import html, json, re
from pathlib import Path
from ig_icons import svg

DATA = json.loads(Path(__file__).with_name('infographics.json').read_text(encoding='utf-8'))
TONES = ('risk', 'warn', 'good', 'brand', 'neutral')

def e(s):
    return html.escape(str(s or ''), quote=True)

def t(x):
    """tone class"""
    return f' t-{x}' if x in TONES else ''

def num(i):
    return f'{i:02d}'

def head(sp):
    eb = sp.get('eyebrow') or sp.get('finding')
    out = []
    if eb: out.append(f'<span class="ig-eb">{e(eb)}</span>')
    if sp.get('title'): out.append(f'<p class="ig-t">{e(sp["title"])}</p>')
    if sp.get('subtitle'): out.append(f'<p class="ig-s">{e(sp["subtitle"])}</p>')
    return f'<div class="ig-hd">{"".join(out)}</div>' if out else ''

def foot(text, icon='shield', cls='ig-ft'):
    return f'<p class="{cls}">{svg(icon)}<span>{e(text)}</span></p>' if text else ''

def tile(icon, tone=None, cls='ig-tile'):
    return f'<span class="{cls}{t(tone)}">{svg(icon or "shield")}</span>'

def txt(it):
    return f'<p class="ig-x">{e(it["text"])}</p>' if it.get('text') else ''

def val(it):
    return f'<b class="ig-v">{e(it["value"])}</b>' if it.get('value') else ''

# ---------------------------------------------------------------- layouts
def grid(sp):
    items = sp.get('items', []); n = len(items); ordered = sp.get('ordered')
    dense = n >= 7 or (n >= 5 and not any(i.get('text') for i in items))
    if dense:
        cells = ''.join(
            f'<li class="ig-row{t(it.get("tone"))}">{tile(it.get("icon"), it.get("tone"))}'
            f'<div><p class="ig-n">{"<i>" + num(k) + "</i>" if ordered else ""}{e(it["title"])}</p>{txt(it)}</div>{val(it)}</li>'
            for k, it in enumerate(items, 1))
        return f'<ol class="ig-rows">{cells}</ol>'
    cols = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3}.get(n, 3)
    if n == 4 and not any(len(i.get('text', '')) > 60 for i in items): cols = 4
    cells = ''.join(
        f'<li class="ig-card{t(it.get("tone"))}">{tile(it.get("icon"), it.get("tone"))}'
        f'{"<span class=ig-no>" + num(k) + "</span>" if ordered else ""}'
        f'<p class="ig-n">{e(it["title"])}</p>{txt(it)}{val(it)}</li>' for k, it in enumerate(items, 1))
    return f'<ol class="ig-cards" style="--c:{cols}">{cells}</ol>'

def steps(sp):
    items = sp.get('items', []); n = len(items)
    short = all(len(i.get('text', '')) <= 140 for i in items)
    if n <= 4 and short:
        cells = ''.join(
            f'<li class="ig-st{t(it.get("tone"))}"><span class="ig-dot">{k}</span>{tile(it.get("icon"), it.get("tone"))}'
            f'<p class="ig-n">{e(it["title"])}</p>{txt(it)}{val(it)}</li>' for k, it in enumerate(items, 1))
        return f'<ol class="ig-stepper" style="--c:{n}">{cells}</ol>'
    two = n >= 7 and short
    rows = (n + 1) // 2
    ends = {n} | ({rows} if two else set())
    cells = ''.join(
        f'<li class="ig-tl{t(it.get("tone"))}{" end" if k in ends else ""}"><span class="ig-dot">{k}</span><div class="ig-tlc">{tile(it.get("icon"), it.get("tone"), "ig-tile sm")}'
        f'<div><p class="ig-n">{e(it["title"])}</p>{txt(it)}</div>{val(it)}</div></li>' for k, it in enumerate(items, 1))
    return f'<ol class="ig-timeline{" two" if two else ""}" style="--r:{rows}">{cells}</ol>'

def hub(sp):
    items = sp.get('items', []); n = len(items); ordered = sp.get('ordered', True)
    k = (n + 1) // 2
    def side(part, start, cls):
        return f'<ol class="ig-side {cls}">' + ''.join(
            f'<li class="ig-sat{t(it.get("tone"))}">{tile(it.get("icon"), it.get("tone"), "ig-tile sm")}'
            f'<div><p class="ig-n">{"<i>" + num(start + j) + "</i>" if ordered else ""}{e(it["title"])}</p>{txt(it)}</div></li>'
            for j, it in enumerate(part)) + '</ol>'
    c = sp.get('center') or {'title': sp.get('title', '')}
    core = (f'<div class="ig-core"><span class="ig-orbit" aria-hidden="true"></span>'
            f'<div class="ig-sun">{svg(c.get("icon") or "shield")}<b>{e(c.get("title"))}</b></div></div>')
    return f'<div class="ig-hub">{side(items[:k], 1, "l")}{core}{side(items[k:], k + 1, "r")}</div>'

def compare(sp):
    cols = sp.get('columns', [])
    out = []
    for j, c in enumerate(cols):
        tone = c.get('tone') or ('risk' if j == 0 and len(cols) == 2 else 'good')
        mark = {'risk': 'x', 'warn': 'alert', 'good': 'check'}.get(tone, 'check')
        rows = ''.join(
            f'<li>{svg(it.get("icon") or mark)}<div><p class="ig-n">{e(it["title"])}</p>{txt(it)}</div></li>' for it in c.get('items', []))
        out.append(f'<div class="ig-col{t(tone)}"><div class="ig-ch">{tile(c.get("icon") or mark, tone)}<div><p class="ig-n">{e(c["title"])}</p>'
                   f'{"<p class=ig-x>" + e(c["subtitle"]) + "</p>" if c.get("subtitle") else ""}</div></div>'
                   f'{"<ul>" + rows + "</ul>" if rows else ""}</div>')
        if j < len(cols) - 1:
            out.append('<span class="ig-vs" aria-hidden="true">' + ('vs' if len(cols) == 2 else '+') + '</span>')
    broken = ' broken' if not any(c.get('items') for c in cols) else ''
    v = sp.get('verdict')
    verdict = f'<p class="ig-verdict">{svg("arrow-down")}<span>{e(v)}</span></p>' if v else ''
    return f'<div class="ig-compare n{len(cols)}{broken}">{"".join(out)}</div>{verdict}'

def flow(sp):
    out = []
    for k, nd in enumerate(sp.get('nodes', [])):
        kind = nd.get('kind', 'step')
        mark = {'decision': 'ig-q', 'start': 'ig-s0', 'end': 'ig-s9'}.get(kind, '')
        icon = nd.get('icon') or {'decision': 'filter', 'end': 'flag', 'start': 'user'}.get(kind, 'arrow-right')
        side = ''
        if nd.get('side'):
            s = nd['side']
            side = (f'<div class="ig-exit{t(s.get("tone") or "risk")}"><span class="ig-lbl">{e(s.get("label", ""))}</span>'
                    f'<p>{svg("x" if (s.get("tone") or "risk") == "risk" else "check")}<span>{e(s.get("title", ""))}</span></p></div>')
        out.append(f'<li class="ig-fl {kind}"><div class="ig-node {mark}">{tile(icon, None, "ig-tile sm")}'
                   f'<div><p class="ig-n">{e(nd["title"])}</p>{txt(nd)}</div></div>{side}</li>')
    return f'<ol class="ig-flow">{"".join(out)}</ol>'

def donut(p, tone):
    r = 42; c = 2 * 3.14159 * r; d = max(0.0, min(100.0, float(p))) / 100 * c
    return (f'<svg class="ig-donut{t(tone)}" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="{r}" class="bg"/>'
            f'<circle cx="50" cy="50" r="{r}" class="fg" stroke-dasharray="{d:.1f} {c:.1f}" transform="rotate(-90 50 50)"/></svg>')

def stats(sp):
    st = sp.get('stats', [])
    bars = [s for s in st if s.get('chart') == 'bar']
    split = len(bars) == 2 and abs(sum(float(s.get('pct', 0)) for s in bars) - 100) < 1
    cards = []
    for s in st:
        if split and s in bars: continue
        ch = s.get('chart')
        if ch == 'donut' and s.get('pct') is not None:
            cards.append(f'<div class="ig-stat dn{t(s.get("tone"))}"><div class="ig-ring">{donut(s["pct"], s.get("tone"))}<b>{e(s["value"])}</b></div><p>{e(s.get("label"))}</p></div>')
        elif ch == 'bar' and s.get('pct') is not None:
            cards.append(f'<div class="ig-stat br{t(s.get("tone"))}"><b>{e(s["value"])}</b><span class="ig-bar"><i style="width:{max(1.5, float(s["pct"]))}%"></i></span><p>{e(s.get("label"))}</p></div>')
        else:
            cards.append(f'<div class="ig-stat big{t(s.get("tone"))}"><b>{e(s["value"])}</b><p>{e(s.get("label"))}</p></div>')
    if split:
        a, b = sorted(bars, key=lambda s: -float(s['pct']))
        cards.append(f'<div class="ig-stat sp"><div class="ig-split"><i class="{t(a.get("tone") or "brand").strip()}" style="flex:{float(a["pct"])}"></i>'
                     f'<i class="{t(b.get("tone") or "risk").strip()}" style="flex:{max(1.2, float(b["pct"]))}"></i></div>'
                     f'<div class="ig-leg"><span class="{t(a.get("tone") or "brand").strip()}"><b>{e(a["value"])}</b>{e(a.get("label"))}</span>'
                     f'<span class="{t(b.get("tone") or "risk").strip()}"><b>{e(b["value"])}</b>{e(b.get("label"))}</span></div></div>')
    items = sp.get('items', [])
    rows = ''.join(f'<li class="{t(it.get("tone")).strip()}">{tile(it.get("icon"), it.get("tone"), "ig-tile sm")}<div><p class="ig-n">{e(it["title"])}</p>{txt(it)}</div></li>' for it in items)
    return f'<div class="ig-stats n{len(cards)}{" has-split" if split else ""}">{"".join(cards)}</div>' + (f'<ul class="ig-support">{rows}</ul>' if rows else '')

def _depth(nd):
    return 1 + max((_depth(c) for c in nd.get('children', [])), default=0)

def tree(sp):
    root = sp['tree']
    if _depth(root) <= 2:
        kids = root.get('children', [])
        same = len({c.get('text') for c in kids}) == 1 and kids[0].get('text')
        lab = f'<span class="ig-lbl">{svg("arrow-down")}{e(kids[0]["text"])}</span>' if same else ''
        cells = ''.join(f'<li>{tile(c.get("icon"), None)}<p class="ig-n">{e(c["title"])}</p>{"" if same else txt(c)}</li>' for c in kids)
        return (f'<div class="ig-org"><div class="ig-root">{tile(root.get("icon"), "brand")}<div><p class="ig-n">{e(root["title"])}</p>{txt(root)}</div></div>'
                f'{lab}<ul class="ig-leaves" style="--c:{len(kids)}">{cells}</ul></div>')
    def box(nd, lvl):
        kids = nd.get('children', [])
        if not kids:
            return f'<li class="ig-leaf">{svg(nd.get("icon") or "layers")}<span>{e(nd["title"])}</span></li>'
        inner = ''.join(box(c, lvl + 1) for c in kids)
        leafy = all(not c.get('children') for c in kids)
        return (f'<li class="ig-box l{lvl}"><p class="ig-bh">{svg(nd.get("icon") or "hierarchy")}<span>{e(nd["title"])}</span></p>'
                f'<ul class="{"ig-chips" if leafy else "ig-nest"}">{inner}</ul></li>')
    return f'<ul class="ig-nest top">{box(root, 0)}</ul>'

def cellv(c):
    if isinstance(c, str):
        return e(c)
    if c.get('check'): return f'<span class="ig-ck{t(c.get("tone"))}" role="img" aria-label="{"Yes, excessive" if c.get("tone") == "risk" else "Yes"}">{svg("check")}</span>'
    if c.get('cross'): return f'<span class="ig-ck t-risk x" role="img" aria-label="No">{svg("x")}</span>'
    if 'toggle' in c: return f'<span class="ig-tg{" on" if c["toggle"] else ""}" aria-label="{"On" if c["toggle"] else "Off"}"></span>'
    if 'progress' in c:
        p = float(c['progress'])
        return (f'<span class="ig-pg{" done" if p >= 100 else ""}"><span>{e(c.get("label", ""))}<b>{int(p)}%</b></span>'
                f'<span class="ig-bar"><i style="width:{p}%"></i></span></span>')
    if 'badge' in c: return f'<span class="ig-bd t-{e(c.get("tone") or "info")}">{e(c["badge"])}</span>'
    if 'link' in c: return f'<span class="ig-ln">{svg("search")}{e(c["link"])}</span>'
    if 'select' in c: return f'<span class="ig-sel">{e(c["select"])}{svg("chevron-down")}</span>'
    if 'user' in c:
        ini = ''.join(w[0] for w in re.findall(r'[A-Za-z]+', c['user'])[:2]).upper()
        return f'<span class="ig-u"><i>{e(ini)}</i><span>{e(c["user"])}{"<small>" + e(c["sub"]) + "</small>" if c.get("sub") else ""}</span></span>'
    return ''

def table(sp):
    tb = sp['table']; cols = tb.get('columns', []); hl = tb.get('highlight_col')
    th = ''.join(f'<th{" class=hl" if j == hl else ""}>{e(c)}</th>' for j, c in enumerate(cols))
    rows = []
    for r in tb.get('rows', []):
        if len(cols) > 1 and isinstance(r[0], str) and all(x in ('', None) for x in r[1:]):
            rows.append(f'<tr class="grp"><td colspan="{len(cols)}">{e(r[0])}</td></tr>'); continue
        rows.append('<tr>' + ''.join(f'<td{" class=hl" if j == hl else ""}>{cellv(c)}</td>' for j, c in enumerate(r)) + '</tr>')
    prod = tb.get('product') or 'Lepide'
    if prod.strip().lower() in ('lepide', ''): prod = 'Lepide'
    win = tb.get('window') or sp.get('title', '')
    return (f'<div class="ig-win"><div class="ig-bar3"><i></i><i></i><i></i><span>{e(prod)}</span></div>'
            f'<div class="ig-wb"><p class="ig-wt">{e(win)}</p><div class="ig-tw"><table><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div></div></div>')

def people(sp):
    def av(b):
        badge = {'lock': ('lock', 'warn'), 'check': ('check', 'good'), 'x': ('x', 'risk')}.get(b)
        return (f'<span class="ig-av{" dim" if b == "x" else ""}">{svg("user")}'
                + (f'<i class="t-{badge[1]}">{svg(badge[0])}</i>' if badge else '') + '</span>')
    return '<div class="ig-people">' + ''.join('<div>' + ''.join(av(b) for b in r) + '</div>' for r in sp.get('rows', [])) + '</div>'

LAYOUT = {'grid': grid, 'steps': steps, 'hub': hub, 'compare': compare, 'flow': flow, 'stats': stats, 'tree': tree, 'table': table, 'people': people}

def render(sp):
    lay = sp.get('layout', 'grid')
    body = LAYOUT.get(lay, grid)(sp)
    # a product mock shows its title in the window, so it needs no heading of its own
    hd = '' if lay in ('table', 'people') else head(sp)
    ft = foot(sp.get('footer'), 'lightbulb' if lay in ('stats', 'steps') else 'shield')
    label = sp.get('alt') or sp.get('title') or ''
    return (f'<figure class="ig ig--{lay}" role="group" aria-label="{e(label)}" data-ig="{e(sp.get("id"))}">'
            f'<div class="ig-in">{hd}{body}{ft}</div></figure>')

def for_src(src):
    """The redesigned graphic for a live image URL, or None."""
    sp = DATA.get(src) or DATA.get(re.sub(r'-\d+x\d+(?=\.\w+$)', '', src))
    return render(sp) if sp else None

# ---------------------------------------------------------------- promos, videos, banners
def promo(kind, title, text, href, cover):
    """In-article resource promo: the resource's own book cover beside its pitch."""
    art = f'<span class="dx-promo-cv" aria-hidden="true">{cover}</span>' if cover else ''
    return (f'<aside class="dx-promo{" has-cv" if cover else ""}"><div class="dx-promo-c"><span class="ig-eb">{e(kind)}</span>'
            f'<p class="dx-promo-t">{e(title)}</p>{"<p class=dx-promo-x>" + e(text) + "</p>" if text else ""}'
            f'<a class="dx-promo-b" href="{e(href)}">Download {e(kind)}{svg("arrow-right")}</a></div>{art}</aside>')

def video(title, href, sub='Watch the video'):
    """A video thumbnail drawn in the theme: the topic as a title card with a play button."""
    ext = href.startswith('http') and 'lepide.com' not in href
    return (f'<figure class="dx-vid"><a href="{e(href)}"{" target=_blank rel=noopener" if ext else ""}>'
            f'<span class="dx-vid-glow" aria-hidden="true"></span><span class="ig-eb">Video</span>'
            f'<b>{e(title)}</b><span class="dx-vid-p">{svg("play")}<span>{e(sub)}</span></span></a></figure>')

def banner(title, text, label, href):
    return (f'<aside class="dx-cta dx-cta-in"><div><p class="dx-cta-t">{e(title)}</p>{"<p>" + e(text) + "</p>" if text else ""}</div>'
            f'<a class="btn btn-primary" href="{e(href)}">{e(label)}</a></aside>')

def tick():
    return f'<span class="ig-ck t-good inline" role="img" aria-label="Yes">{svg("check")}</span>'
