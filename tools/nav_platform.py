"""The header's Platform menu (panel nvp-0) on every page: a product list on the left, a preview of the product you
point at in the middle, coverage logos on the right and an Evaluate bar. Content lives in tools/nav-platform.json.
Styles: assets/nav.css (.nv-pm), behaviour: assets/nav.js. Safe to run again; build_detail.py copies the header from
about-us.html, so pages it builds later get the same menu.
usage: python3 -I tools/nav_platform.py <site root>"""
import re, sys, json, html, pathlib

root = pathlib.Path(sys.argv[1])
D = json.loads((pathlib.Path(__file__).parent / 'nav-platform.json').read_text(encoding='utf-8'))
e = lambda s: html.escape(s, quote=True)
ORB_LIST = '<i class="nv-orb"><span class="nv-orb-box" data-nv-orb></span></i>'   # nav.js animates this one
ARROW = '<span aria-hidden="true">→</span>'
# arrow in a thin circle that fills on hover (Platform overview, See all, footer link)
ARC = '<span class="nv-arc" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8"/></svg></span>'
def platform_count():
    try: return sum(len(a['items']) for a in json.loads((pathlib.Path(__file__).parent / 'platforms.json').read_text(encoding='utf-8'))['areas'])
    except (OSError, KeyError, ValueError): return 0

def icon(p, big=False):
    if p['icon']: return f'<i>{p["icon"]}</i>' if not big else f'<span class="nv-pmp-ic">{p["icon"]}</span>'
    return ORB_LIST if not big else '<span class="nv-pmp-ic nv-pmp-orb" aria-hidden="true"></span>'

CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7"/></svg>'

def menu():
    P, C, EV, PF = D['products'], D['coverage'], D['evaluate'], D['platform']
    items = ''.join(
        f'<a class="nv-pmi nv-a{" is-on" if i == 0 else ""}" style="--n:{i}" href="{p["href"]}" data-pm="{i}">{icon(p)}'
        f'<span><b>{e(p["name"])}</b><small>{e(p["short"])}</small></span></a>' for i, p in enumerate(P))
    panes = ''.join(
        f'<div class="nv-pmp{" is-on" if i == 0 else ""}" data-pm="{i}">'
        f'<div class="nv-pmp-tx"><small>{e(p["short"])}</small><b>{e(p["name"])}</b><p>{e(p["desc"])}</p>'
        f'<ul>' + ''.join(f'<li><a href="{x["href"]}" tabindex="-1">{CHECK}{e(x["label"])}</a></li>' for x in p["points"]) + '</ul>'
        f'<span class="nv-pmp-act"><a class="nv-pmp-go" href="{p["href"]}" tabindex="-1">Explore {e(p["name"].replace("Lepide ", ""))} {ARROW}</a>'
        f'<a class="nv-pmp-demo" href="lepide-demo.html" tabindex="-1">Book a demo</a></span></div>'
        + (f'<img class="nv-pmp-shot" src="{p["shot"]}" alt="" width="367" height="270" loading="lazy" decoding="async">' if p['icon'] else '<span class="nv-pmp-ring" aria-hidden="true"></span>')
        + '</div>'
        for i, p in enumerate(P))
    first, rest = C[0], C[1:]   # option D: the newest coverage on its own row, the rest in an even two-column list
    logos = (f'<a class="nv-pmf nv-a" style="--n:2" href="{first["href"]}"><img src="{first["img"]}" alt="" width="30" height="30" loading="lazy">'
             f'<span><b>{e(first["name"])}</b><small>Newest coverage</small></span>{"<em>New</em>" if first["new"] else ""}</a>'
             '<div class="nv-pmls">' + ''.join(
                 f'<a class="nv-pml nv-a" style="--n:{i + 3}" href="{c["href"]}"><img src="{c["img"]}" alt="" width="22" height="22" loading="lazy">'
                 f'<span>{e(c["name"])}</span></a>' for i, c in enumerate(rest)) + '</div>')
    n = platform_count(); see_n = f' {n}' if n else ''; see_lbl = f' aria-label="See all {n} platforms"' if n else ''
    btns = ''.join(f'<a class="nv-pmb{" p" if i == 0 else ""}" href="{x["href"]}">{e(x["label"])}</a>' for i, x in enumerate(EV[:2]))
    more = ''.join(f'<a href="{x["href"]}">{e(x["label"])}</a>' for x in EV[2:])
    return (f'<div class="nv-pg" id="nvp-0"><div class="nv-split nv-g0 nv-pm">'
            f'<div class="nv-pm-l"><div class="nv-h"><h4>Products</h4></div><div class="nv-pmis">{items}</div>'
            f'<a class="nv-pm-all" href="{PF["href"]}"><span>Platform overview <small>{len(P)} products</small></span>{ARC}</a></div>'
            f'<div class="nv-pm-c">{panes}</div>'
            f'<div class="nv-pm-r"><div class="nv-h"><h4>Coverage</h4><a class="nv-pm-see" href="{D["coverage_all"]}"{see_lbl}>See all{see_n} {ARC}</a></div>'
            f'{logos}'
            f'<div class="nv-pm-more"><h4>More ways to evaluate</h4><div>{more}</div></div></div>'
            f'<div class="nv-foot nv-pm-f"><h4>Evaluate Lepide</h4><div class="nv-pm-btns">{btns}</div>'
            f'<a class="nv-pm-plat" href="{PF["href"]}"><b>{e(PF["title"])}</b> <span>Platform overview <small>{len(P)} products</small>{ARC}</span></a></div>'
            f'</div></div>')

if __name__ == '__main__':
    new = menu(); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name.startswith(('preview-', 'index.backup')): continue
        s = p.read_text(encoding='utf-8')
        a = s.find('<div class="nv-pg" id="nvp-0">'); b = s.find('<div class="nv-pg" id="nvp-1">')
        if a < 0 or b < 0: continue
        t = s[:a] + new + s[b:]
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('pages updated', n)
