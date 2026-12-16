"""Header menus Use Cases (nvp-1) and Free tools (nvp-2): the "See all" link becomes a full-width row at the foot of
the list, saying what is behind it, and the dark rail's "All" links show their count. Each ends in an arrow tile
that fills on hover (same as the Platform menu, tools/nav_platform.py). Counts are read from the pages they open.
Styles: assets/nav.css (.nv-rowlink, .nv-pm-see, .nv-arc). build_detail.py copies the header from about-us.html,
so pages it builds later get the same menus. Safe to run again.
usage: python3 -I tools/nav_links.py <site root>"""
import re, sys, json, pathlib

root = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).parent
ARC = '<span class="nv-arc" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8"/></svg></span>'
OLD_ARROW = ' <span aria-hidden="true">→</span>'

def links(page, pat):
    s = (root / page).read_text(encoding='utf-8'); m = s[s.find('<main'):s.find('</main>')]
    return len(set(re.findall(pat, m)))

uc = sum(len(a['items']) for a in json.loads((HERE / 'use-cases.json').read_text(encoding='utf-8'))['areas'])
ind = links('industries.html', r'href="(industry-[^"#]+\.html)"')
comp = links('compliance.html', r'href="([a-z0-9-]+-compliance\.html)"')
free = links('freeware.html', r'href="(freeware-[^"#]+\.html)"')

def row(href, label, sub):
    return f'<a class="nv-rowlink" href="{href}"><span>{label} <small>{sub}</small></span>{ARC}</a>'

def see(href, label, aria):
    return f'<a class="nv-pm-see" href="{href}" aria-label="{aria}">{label} {ARC}</a>'

def fix_panel(seg, n):
    if n == 1:
        seg = seg.replace(f'<a class="nv-more" href="use-cases.html">See all{OLD_ARROW}</a>', '')
        seg = re.sub(r'<a class="nv-rowlink" href="use-cases.html">.*?</a>', '', seg)
        seg = seg.replace('</div></div><div class="nv-rail nv-dark nv-wc">',
                          '</div>' + row('use-cases.html', 'All use cases', f'{uc} use cases') + '</div><div class="nv-rail nv-dark nv-wc">', 1)
        seg = re.sub(r'<a class="nv-(?:more|pm-see)" href="industries.html"[^>]*>.*?</a>', see('industries.html', f'All {ind}', f'All {ind} industries'), seg)
        seg = re.sub(r'<a class="nv-(?:more|pm-see)" href="compliance.html"[^>]*>.*?</a>', see('compliance.html', f'All {comp}', f'All {comp} compliance standards'), seg)
    else:
        seg = seg.replace(f'<a class="nv-more" href="freeware.html">See all{OLD_ARROW}</a>', '')
        seg = re.sub(r'<a class="nv-rowlink" href="freeware.html">.*?</a>', '', seg)
        seg = seg.replace('</a></div></div><a class="nv-dark nv-intro nv-risk"',
                          '</a></div>' + row('freeware.html', 'All freeware', f'{free} free tools') + '</div><a class="nv-dark nv-intro nv-risk"', 1)
    return seg

if __name__ == '__main__':
    changed = 0
    for p in sorted(root.glob('*.html')):
        if p.name.startswith(('preview-', 'index.backup')): continue
        s = p.read_text(encoding='utf-8'); t = s
        for n in (1, 2):
            a = t.find(f'<div class="nv-pg" id="nvp-{n}">'); b = t.find(f'<div class="nv-pg" id="nvp-{n + 1}">')
            if a < 0 or b < 0: continue
            t = t[:a] + fix_panel(t[a:b], n) + t[b:]
        if t != s: p.write_text(t, encoding='utf-8'); changed += 1
    print(f'use cases {uc}, industries {ind}, compliance {comp}, freeware {free}; pages updated {changed}')
