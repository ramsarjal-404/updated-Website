"""Use Cases page layout: a search-first hero (type to see matching use cases, arrow keys + Enter to open one) and a
filterable grid of every use case, with area chips and a sort. Each card shows the platform's real logo; use cases
that are not a product get their own drawn icon, and compliance standards show the standard's name.
Content lives in tools/use-cases.json (name, page, description, logo or icon, search keywords from the page's headings).
Styles: assets/use-cases.css, behaviour: assets/use-cases.js. tools/platforms_layout.py uses the same layout for
platforms.html. Run both after tools/build_company.py; safe to run again.
usage: python3 -I tools/use_cases_layout.py <site root>"""
import re, sys, json, html, pathlib

HERE = pathlib.Path(__file__).parent
e = lambda s: html.escape(s, quote=True)
SHORT = {'auditing': 'Auditing', 'data-security': 'Data Security', 'identity': 'Identity & Access',
         'compliance': 'Compliance', 'industry': 'Industry', 'it-management': 'IT Management'}

# Two-tone icons on a 24 grid: ".f" parts are a soft fill, the rest are strokes.
ICONS = {
 'ai': '<path class="f" d="M10 3.5l1.9 5.1 5.1 1.9-5.1 1.9L10 17.5l-1.9-5.1L3 10.5l5.1-1.9z"/><path d="M10 3.5l1.9 5.1 5.1 1.9-5.1 1.9L10 17.5l-1.9-5.1L3 10.5l5.1-1.9z"/><path d="M18 14.5v5M15.5 17h5"/>',
 'dspm': '<ellipse class="f" cx="11" cy="6" rx="7" ry="2.6"/><ellipse cx="11" cy="6" rx="7" ry="2.6"/><path d="M4 6v11c0 1.4 3.1 2.6 7 2.6M18 6v4.5M4 11.5c0 1.4 3.1 2.6 7 2.6"/><circle class="f" cx="17.5" cy="16.5" r="3.5"/><circle cx="17.5" cy="16.5" r="3.5"/><path d="M20 19l1.8 1.8"/>',
 'tag': '<path class="f" d="M3 4.5v7.2l9.3 9.3 8.2-8.2-9.3-9.3H4.5z"/><path d="M3 4.5v7.2l9.3 9.3 8.2-8.2-9.3-9.3H4.5z"/><circle cx="7.6" cy="8.1" r="1.6"/><path d="M11 14l3-3"/>',
 'dag': '<path class="f" d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><circle cx="10" cy="13.5" r="2.2"/><path d="M12.2 13.5H17v2M15 13.5v1.6"/>',
 'compromised': '<circle class="f" cx="9" cy="8" r="3.6"/><circle cx="9" cy="8" r="3.6"/><path d="M2.5 20c0-3.6 2.9-6.2 6.5-6.2 1.6 0 3 .5 4.1 1.3"/><path class="f" d="M18 12.5l4 7h-8z"/><path d="M18 12.5l4 7h-8z"/><path d="M18 15.5v1.6M18 18.6v.1"/>',
 'breach': '<rect class="f" x="4" y="10.5" width="16" height="10" rx="2"/><rect x="4" y="10.5" width="16" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 017.7-1.5"/><path d="M12.5 10.5l-1.8 3.2 2.6 1.4-1.8 3.4"/>',
 'dlp': '<path class="f" d="M6 3h8l4 4v14H6z"/><path d="M6 3h8l4 4v14H6zM14 3v4h4"/><path d="M12 10.5l3 1.1v2.3c0 2-1.3 3.3-3 3.9-1.7-.6-3-1.9-3-3.9v-2.3z"/>',
 'insider': '<path class="f" d="M2 12s3.6-6.2 10-6.2S22 12 22 12s-3.6 6.2-10 6.2S2 12 2 12z"/><path d="M2 12s3.6-6.2 10-6.2S22 12 22 12s-3.6 6.2-10 6.2S2 12 2 12z"/><circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r=".6"/>',
 'cloud': '<path class="f" d="M7 18.5a4.5 4.5 0 01-.6-9 6 6 0 0111.4 1.6A3.8 3.8 0 0117.5 18.5z"/><path d="M7 18.5a4.5 4.5 0 01-.6-9 6 6 0 0111.4 1.6A3.8 3.8 0 0117.5 18.5z"/><rect x="9.6" y="12.4" width="4.8" height="3.8" rx=".8"/><path d="M10.6 12.4v-1.1a1.4 1.4 0 012.8 0v1.1"/>',
 'ransom': '<path class="f" d="M5 3h8l4 4v6.5H5z"/><path d="M17 11V7l-4-4H5v18h6M13 3v4h4"/><rect class="f" x="13" y="15" width="8" height="6" rx="1.4"/><rect x="13" y="15" width="8" height="6" rx="1.4"/><path d="M15 15v-1.5a2 2 0 014 0V15"/>',
 'remote': '<rect class="f" x="4" y="5" width="16" height="10.5" rx="1.6"/><rect x="4" y="5" width="16" height="10.5" rx="1.6"/><path d="M2 19h20"/><path d="M9.5 12.2l2.5-2.4 2.5 2.4M10.4 11.4v2h3.2v-2"/>',
 'zt': '<path class="f" d="M12 3l7.5 2.8v5.6c0 4.6-3.2 8-7.5 9.6-4.3-1.6-7.5-5-7.5-9.6V5.8z"/><path d="M12 3l7.5 2.8v5.6c0 4.6-3.2 8-7.5 9.6-4.3-1.6-7.5-5-7.5-9.6V5.8z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/>',
 'pam': '<circle class="f" cx="8" cy="15" r="4.5"/><circle cx="8" cy="15" r="4.5"/><circle cx="8" cy="15" r="1.3"/><path d="M11.3 11.7L20 3M16.5 6.5l2.5 2.5M14.3 8.7l2 2"/>',
 'bank': '<path class="f" d="M3 9.5L12 4l9 5.5z"/><path d="M3 9.5L12 4l9 5.5zM5 9.5v8M9.7 9.5v8M14.3 9.5v8M19 9.5v8M3 20.5h18M4 17.5h16"/>',
 'health': '<rect class="f" x="3.5" y="3.5" width="17" height="17" rx="4"/><rect x="3.5" y="3.5" width="17" height="17" rx="4"/><path d="M12 8v8M8 12h8"/>',
 'edu': '<path class="f" d="M2 9l10-4.5L22 9l-10 4.5z"/><path d="M2 9l10-4.5L22 9l-10 4.5zM6.5 11v4.6c0 1.6 2.5 3 5.5 3s5.5-1.4 5.5-3V11M22 9v5.5"/>',
 'gov': '<path class="f" d="M6.5 11a5.5 5.5 0 0111 0z"/><path d="M6.5 11a5.5 5.5 0 0111 0zM12 5.5V3M4 11h16M6 11v7M10 11v7M14 11v7M18 11v7M3 20.5h18"/>',
 'chip': '<rect class="f" x="6" y="6" width="12" height="12" rx="2"/><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx=".8"/><path d="M9.5 3v3M14.5 3v3M9.5 18v3M14.5 18v3M3 9.5h3M3 14.5h3M18 9.5h3M18 14.5h3"/>',
 'gear': '<circle class="f" cx="12" cy="12" r="7.2"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M5.5 18.5l1.7-1.7M16.8 7.2l1.7-1.7"/><circle cx="12" cy="12" r="5.2"/><circle cx="12" cy="12" r="2"/>',
 'rec': '<rect class="f" x="3" y="4" width="18" height="12.5" rx="1.8"/><rect x="3" y="4" width="18" height="12.5" rx="1.8"/><path d="M8.5 20.5h7M12 16.5v4"/><circle cx="12" cy="10.2" r="2.6" fill="currentColor"/>',
 'card': '<rect class="f" x="2.5" y="5" width="19" height="14" rx="2.2"/><rect x="2.5" y="5" width="19" height="14" rx="2.2"/><path d="M2.5 9.5h19M6 15h4M14 15h1.5"/>',
 'eu': '<circle cx="19.20" cy="12.00" r="1" fill="currentColor"/><circle cx="18.24" cy="15.60" r="1" fill="currentColor"/><circle cx="15.60" cy="18.24" r="1" fill="currentColor"/><circle cx="12.00" cy="19.20" r="1" fill="currentColor"/><circle cx="8.40" cy="18.24" r="1" fill="currentColor"/><circle cx="5.76" cy="15.60" r="1" fill="currentColor"/><circle cx="4.80" cy="12.00" r="1" fill="currentColor"/><circle cx="5.76" cy="8.40" r="1" fill="currentColor"/><circle cx="8.40" cy="5.76" r="1" fill="currentColor"/><circle cx="12.00" cy="4.80" r="1" fill="currentColor"/><circle cx="15.60" cy="5.76" r="1" fill="currentColor"/><circle cx="18.24" cy="8.40" r="1" fill="currentColor"/><rect class="f" x="9.3" y="11" width="5.4" height="4.4" rx=".9"/><rect x="9.3" y="11" width="5.4" height="4.4" rx=".9"/><path d="M10.4 11V9.9a1.6 1.6 0 013.2 0V11"/>',
 'privacy': '<path class="f" d="M12 3l7.5 2.8v5.6c0 4.6-3.2 8-7.5 9.6-4.3-1.6-7.5-5-7.5-9.6V5.8z"/><path d="M12 3l7.5 2.8v5.6c0 4.6-3.2 8-7.5 9.6-4.3-1.6-7.5-5-7.5-9.6V5.8z"/><circle cx="12" cy="10" r="2.3"/><path d="M8.3 16.2c.8-1.7 2.2-2.6 3.7-2.6s2.9.9 3.7 2.6"/>',
 'report': '<path class="f" d="M5 3h9.5L19 7.5V21H5z"/><path d="M5 3h9.5L19 7.5V21H5zM14.5 3v4.5H19"/><path d="M8.5 17.5v-3M12 17.5v-6M15.5 17.5v-4.5"/>',
 'coins': '<ellipse class="f" cx="10" cy="6.5" rx="6.5" ry="2.5"/><ellipse cx="10" cy="6.5" rx="6.5" ry="2.5"/><path d="M3.5 6.5v4c0 1.4 2.9 2.5 6.5 2.5M3.5 10.5v4c0 1.4 2.9 2.5 6.5 2.5M16.5 6.5v3"/><path class="f" d="M17 12l4 1.5v2.8c0 2.3-1.7 3.8-4 4.7-2.3-.9-4-2.4-4-4.7v-2.8z"/><path d="M17 12l4 1.5v2.8c0 2.3-1.7 3.8-4 4.7-2.3-.9-4-2.4-4-4.7v-2.8z"/>',
 'medfile': '<path class="f" d="M5 3h9.5L19 7.5V21H5z"/><path d="M5 3h9.5L19 7.5V21H5zM14.5 3v4.5H19"/><path d="M12 11v6M9 14h6"/>',
 'flag': '<path class="f" d="M5.5 4h12.5l-2.5 4.2L18 12.5H5.5z"/><path d="M5.5 21V4h12.5l-2.5 4.2L18 12.5H5.5"/><path d="M3 21h6"/>',
 'levels': '<path class="f" d="M12 3l7.5 2.8v5.6c0 4.6-3.2 8-7.5 9.6-4.3-1.6-7.5-5-7.5-9.6V5.8z"/><path d="M12 3l7.5 2.8v5.6c0 4.6-3.2 8-7.5 9.6-4.3-1.6-7.5-5-7.5-9.6V5.8z"/><path d="M9 16v-2M12 16v-4.5M15 16V9"/>',
 'finger': '<path d="M7.2 19.5c1.3-2 2-4.4 2-7a2.8 2.8 0 015.6 0c0 .9 0 1.8-.1 2.6M12 12.5c0 3.5-.9 6.3-2.3 8.5M14.4 17.7c-.4 1.3-.9 2.4-1.5 3.4M4.8 16.5c.4-1.3.6-2.6.6-4a6.6 6.6 0 0111.6-4.3M18.4 11c.2.5.2 1 .2 1.5 0 2.3-.3 4.5-1 6.5"/>',
 'globe': '<circle class="f" cx="11" cy="11" r="8"/><circle cx="11" cy="11" r="8"/><path d="M3 11h16M11 3c2.3 2.2 3.4 4.9 3.4 8s-1.1 5.8-3.4 8c-2.3-2.2-3.4-4.9-3.4-8S8.7 5.2 11 3"/><circle fill="#fff" cx="18" cy="18" r="4"/><circle cx="18" cy="18" r="4"/><path d="M16.3 18l1.2 1.2 2.2-2.4"/>',
 'pulse': '<rect class="f" x="3" y="4" width="18" height="16" rx="2.5"/><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 12.5h4.2l1.9-3.6 3 7.2 2-3.6H21"/>',
}
# Small marks shown on a shared logo (AD, Microsoft 365) so the cards that use it are told apart.
BADGES = {
 'lock': '<rect x="7" y="11" width="10" height="8" rx="1.6"/><path d="M9 11V9a3 3 0 016 0v2"/>',
 'key': '<circle cx="9" cy="14" r="3.2"/><path d="M11.4 11.6L18 5M15.5 7.5l2 2"/>',
 'clock': '<circle cx="12" cy="12" r="7"/><path d="M12 8.5V12l2.5 1.8"/>',
 'bell': '<path d="M7 16.5V11a5 5 0 0110 0v5.5l1.5 1.5h-13zM10.5 20a1.8 1.8 0 003 0"/>',
 'restore': '<path d="M5 12a7 7 0 107-7c-2.2 0-4 .9-5.3 2.4M6.5 3.8v4h4"/>',
 'undo': '<path d="M9 7L5 11l4 4M5.5 11H15a4 4 0 010 8h-2"/>',
}
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
          + ''.join(f'<symbol id="ux-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
          + ''.join(f'<symbol id="ub-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in BADGES.items()) + '</svg>')
SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7.5"/><path d="m20.5 20.5-4.2-4.2"/></svg>'
ARROW = '<svg class="uc-go" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def mark(it):
    if 'std' in it:
        s = it['std']; return f'<span class="uc-ic uc-std" data-len="{len(s)}"><b>{e(s)}</b></span>'
    if 'logo' in it:
        b = f'<span class="uc-bdg"><svg viewBox="0 0 24 24"><use href="#ub-{it["badge"]}"/></svg></span>' if it.get('badge') else ''
        return f'<span class="uc-ic uc-logo"><img src="{e(it["logo"])}" alt="" width="28" height="28" loading="lazy" decoding="async">{b}</span>'
    return f'<span class="uc-ic uc-draw"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ux-{it["icon"]}"/></svg></span>'

def short_desc(d, n=150):
    d = d.strip()
    return d if len(d) <= n else d[:n].rsplit(' ', 1)[0].rstrip(',;:–-') + '…'

def build(D, c):
    """c: page settings (crumb, noun, nouns, h1, placeholder, tries, title, sub, stats, short, none, ask)."""
    A = D['areas']; items = [(a, it) for a in A for it in a['items']]; total = len(items); SH = c['short']
    data = [dict(n=it['name'], h=it['href'], a=SH[a['id']], d=short_desc(it['desc'], 120), k=' '.join(it.get('keys', [])))
            for a, it in items]
    chips = (f'<button type="button" data-area="all" aria-pressed="true">All <small>{total}</small></button>'
             + ''.join(f'<button type="button" data-area="{a["id"]}" aria-pressed="false">{e(SH[a["id"]])} <small>{len(a["items"])}</small></button>' for a in A))
    cards = ''.join(
        f'<li data-area="{a["id"]}" data-i="{i}"><a class="uc-card" href="{e(it["href"])}">{mark(it)}'
        f'<b>{e(it["name"])}</b><p>{e(short_desc(it["desc"]))}</p><span class="uc-foot"><span class="uc-tag">{e(it.get("tag") or SH[a["id"]])}</span>{ARROW}</span></a></li>'
        for i, (a, it) in enumerate(items))
    ab, ap, al = c['ask']
    ask = f'<li class="uc-ask-li"><a class="uc-ask" href="contact-us.html"><b>{e(ab)}</b><p>{e(ap)}</p><span>{e(al)} {ARROW}</span></a></li>'
    stats = ''.join(f'<div><dt>{n}</dt><dd>{e(t)}</dd></div>' for n, t in c['stats'])
    blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    return f'''{SPRITE}
  <section class="uc-hero" id="top">
    <div class="wrap">
      <nav class="lib-crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{e(c['crumb'])}</span></nav>
      <p class="uc-eyb">{e(c['eyebrow'])}</p>
      <h1 class="uc-h1">{e(c['h1'])}</h1>
      <div class="uc-find" id="ucFind">
        <div class="uc-box">{SEARCH}<label class="sr-only" for="ucQ">Search {e(c['nouns'])}</label><input id="ucQ" type="text" role="combobox" aria-expanded="false" aria-controls="ucRes" aria-autocomplete="list" placeholder="{e(c['placeholder'])}" autocomplete="off" spellcheck="false"><kbd class="uc-k">/</kbd><button type="button" class="uc-clear" aria-label="Clear search" hidden>Esc</button></div>
        <div class="uc-drop" hidden><ul id="ucRes" class="uc-res" role="listbox" aria-label="Matching {e(c['nouns'])}"></ul><p class="uc-none" hidden>No {e(c['noun'])} matches “<b></b>”. <a href="contact-us.html">{e(c['none'])}</a>.</p></div>
      </div>
      <p class="uc-try"><span>Try</span>{''.join(f'<button type="button" data-q="{e(t)}">{e(t)}</button>' for t in c['tries'])}</p>
    </div>
  </section>

  <section class="uc-all" id="all" aria-labelledby="ucAllH">
    <div class="wrap">
      <div class="uc-head"><div><h2 id="ucAllH">{e(c['title'])}</h2><p>{e(c['sub'])}</p></div>
        <dl class="uc-st">{stats}</dl></div>
      <div class="uc-bar"><div class="uc-chips" role="group" aria-label="Filter by {e(c['filter'])}">{chips}</div>
        <label class="uc-sort"><span>Sort</span><select id="ucSort"><option value="area">By {e(c['filter'])}</option><option value="az">A to Z</option></select></label></div>
      <p class="uc-count" aria-live="polite"><span>{total}</span> {e(c['nouns'])}</p>
      <ul class="uc-grid" id="ucGrid">{cards}{ask}</ul>
    </div>
  </section>
  <script type="application/json" id="ucData">{blob}</script>

'''

def apply(root, page, main):
    p = pathlib.Path(root) / page; s = p.read_text(encoding='utf-8')
    a = s.find('<main id="main">'); b = s.find('  <!-- DEMO -->')
    assert a >= 0 and b > a, 'page markers not found in ' + page
    a += len('<main id="main">')
    s = s[:a] + '\n' + main + s[b:]
    s = re.sub(r'\n?<link rel="stylesheet" href="assets/use-cases\.css[^>]*>', '', s)
    s = re.sub(r'\n?<script src="assets/use-cases\.js[^>]*></script>', '', s)
    s = re.sub(r'(<link rel="stylesheet" href="assets/company\.css[^>]*>)', r'\1\n<link rel="stylesheet" href="assets/use-cases.css?v=' + CSS_V + '">', s, count=1)
    s = s.replace('<script src="assets/company.js', '<script src="assets/use-cases.js?v=' + JS_V + '" defer></script>\n<script src="assets/company.js', 1)
    p.write_text(s, encoding='utf-8'); print(page, 'rebuilt')

CSS_V, JS_V = '7', '4'   # bump when assets/use-cases.css or .js change

if __name__ == '__main__':
    D = json.loads((HERE / 'use-cases.json').read_text(encoding='utf-8')); A = D['areas']
    n = lambda i: len(next(a for a in A if a['id'] == i)['items'])
    total = sum(len(a['items']) for a in A)
    apply(sys.argv[1], 'use-cases.html', build(D, dict(
        crumb='Use Cases', eyebrow=f'{total} use cases · {len(A)} areas', h1='Find your use case', noun='use case', nouns='use cases',
        placeholder='Search by system, threat, standard or industry', tries=['Ransomware', 'HIPAA', 'Copilot', 'Insider threats', 'Active Directory'],
        title='All use cases', sub='Every way to put the Lepide Data Security Platform to work.', filter='area', short=SHORT,
        stats=[(total, 'use cases'), (n('auditing'), 'platforms audited'), (n('compliance'), 'compliance standards')],
        none='Tell us what you need', ask=('Don’t see yours?', 'Tell us what you need Lepide to do and we’ll point you to the right place.', 'Tell us what you need'))))
