"""The header menu, as set in the review deck "Module Page Template Updates (30.11.26)", slide "Updated menu":
  a small top row   Customer Portal | Support | Contact Us   (plus Search)
  the bar           Products  Solutions  Partners  Resources  Why Lepide  Pricing          [Book a demo]
The deck names the six items; what's inside each menu comes from pages the site already has. Every link is an existing page.
It keeps the header's engine (assets/nav.js: the panel that reshapes between menus, hover intent, keyboard support and
the drawer at 1120px and below) and replaces what's inside it on every page:
  - the menu items (<ul class="nv-items">) and the panels (<div class="nv-panel">),
  - the top row (<div class="nv-top">, Search moves into it from the bar; on phones it's hidden and the drawer has
    search, Support and Contact).
The link to the page you're on gets aria-current="page". Styles: assets/nav.css, the "header menu" block at the end.
build_detail.py copies the header from about-us.html, so pages it builds later get this menu too. Safe to run again.
usage: python -I tools/nav_minimal.py <site root>
NOTE: the menu panels and the Platform label now come from tools/nav_review.py (menu review, 03.12.26); run it after this one."""
import re, sys, html, pathlib

# (label, [(group title, [(name, description, page)], (more label, page) or None)], [(footer link, page)])  or  (label, page) for a plain link
MENU = [
  ('Products', [
    ('Products', [('Lepide Identify', 'Data classification', 'lepide-identify.html'), ('Lepide Auditor', 'Auditing and reporting', 'lepide-auditor.html'),
                  ('Lepide Trust', 'Permissions analysis', 'lepide-trust.html'), ('Lepide Protect', 'Access remediation', 'lepide-protect.html'),
                  ('Lepide Detect', 'Threat detection and response', 'lepide-detect.html'), ('Lepide AI', 'AI security analytics', 'lepide-ai.html')], None),
    ('Coverage', [('Active Directory', '', 'active-directory-auditing.html'), ('Windows File Servers', '', 'file-server-auditing.html'),
                  ('Microsoft 365', '', 'microsoft-365-auditing.html'), ('Microsoft 365 Copilot', '', 'microsoft-365-copilot-security.html'),
                  ('SharePoint', '', 'sharepoint-auditing.html'), ('SQL Server', '', 'sql-server-auditing.html')], ('All 17 platforms', 'platforms.html'))],
   [('Platform overview', 'lepide-platform.html')]),
  ('Solutions', [
    ('Use cases', [('Active Directory security', '', 'active-directory-security-tool.html'), ('Copilot security', '', 'microsoft-365-copilot-security.html'),
                   ('Data access governance', '', 'data-access-governance.html'), ('Insider threat detection', '', 'detect-and-prevent-insider-threats.html'),
                   ('Ransomware detection', '', 'ransomware-protection-solution.html')], ('All 54 use cases', 'use-cases.html')),
    ('By need', [('Compliance', '10 regulations', 'compliance.html'), ('Industries', '6 industries', 'industries.html'),
                 ('Data risk assessment', 'Free, with an expert', 'data-risk-assessment.html')], None)], []),
  ('Partners', [
    ('Partners', [('Partner program', '', 'partners.html'), ('Locate a partner', '', 'find-a-partner.html'), ('Become a partner', '', 'become-a-partner.html'),
                  ('Register a deal', '', 'register-a-deal.html'), ('Partner portal', '', 'partner-portal.html')], None)], []),
  ('Resources', [
    ('Learn', [('Blog', '', 'blog.html'), ('How-to guides', '', 'how-to.html'), ('Live sessions', '', 'live-sessions.html'),
               ('Whitepapers', '', 'whitepapers.html'), ('eBooks', '', 'ebooks.html'), ('CISO Talks podcast', '', 'ciso-talks.html')], None),
    ('Tools and help', [('Free tools', '6 free tools', 'freeware.html'), ('Knowledgebase', '', 'knowledgebase.html'),
                        ('Datasheets', '', 'datasheets.html'), ('Policy templates', '', 'policy-templates.html')], None)], []),
  ('Why Lepide', [
    ('Why Lepide', [('About us', '', 'about-us.html'), ('Customer stories', '', 'case-studies.html'), ('Compare Lepide', '', 'compare.html'),
                    ('Meet the team', '', 'meet-the-team.html'), ('News', '', 'news.html'), ('Careers', '', 'careers.html')], None)], []),
  ('Pricing', 'lepide-pricing.html'),
]
CHEV = '<svg viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
# the drawer's quick links (phones): Support, Contact us, Customer portal
QUICK = ('<div class="nv-quick"><a href="support.html"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.6"/>'
         '<path d="M5.6 5.6l3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/></svg>Support</a><a href="contact-us.html"><svg viewBox="0 0 24 24" aria-hidden="true">'
         '<path d="M5 4.5h14a2 2 0 0 1 2 2v8.5a2 2 0 0 1-2 2h-7.5L7 20.5V17H5a2 2 0 0 1-2-2V6.5a2 2 0 0 1 2-2z"/></svg>Contact us</a><a href="customer-portal.html">'
         '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.2-4 4.3-6 8-6s6.8 2 8 6"/></svg>Customer portal</a></div>')
TOP = [('Customer Portal', 'customer-portal.html'), ('Support', 'support.html'), ('Contact Us', 'contact-us.html')]
SEARCH = ('<button class="nv-search" type="button" aria-haspopup="dialog" aria-expanded="false" aria-keyshortcuts="/"><svg viewBox="0 0 24 24" '
          'aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg><span>Search</span></button>')
ARR = ' <span aria-hidden="true">→</span>'
e = lambda s: html.escape(s, quote=True)
DROPS = [m for m in MENU if isinstance(m[1], list)]

def items(here):
    lis, k = [], 0
    for m in MENU:
        if isinstance(m[1], str):
            lis.append(f'<li><a class="nv-it" href="{m[1]}"{" aria-current=\"page\"" if m[1] == here else ""}>{e(m[0])}</a></li>')
        else:
            lis.append(f'<li class="nv-li"><button class="nv-it" type="button" aria-expanded="false" aria-controls="nvp-{k}">{e(m[0])} {CHEV}</button></li>'); k += 1
    return f'<ul class="nv-items"><li class="nv-ink" aria-hidden="true"></li>{"".join(lis)}<li class="nv-mcta"><a href="lepide-demo.html">Book a demo</a></li></ul>'

def panel(here):
    cur = lambda h: ' aria-current="page"' if h == here else ''
    out = []
    for i, (label, groups, foot) in enumerate(DROPS):
        n = 0; cols = []
        for title, links, more in groups:
            a = []
            for name, sub, href in links:
                a.append(f'<a class="nvm-a nv-a" style="--n:{n}" href="{href}"{cur(href)}><b>{e(name)}</b>{f"<small>{e(sub)}</small>" if sub else ""}</a>'); n += 1
            if more: a.append(f'<a class="nvm-more" href="{more[1]}"{cur(more[1])}>{e(more[0])}{ARR}</a>')
            cols.append(f'<div class="nvm-col"><h4>{e(title)}</h4>{"".join(a)}</div>')
        ft = f'<div class="nvm-ft">{"".join(f"<a href=\"{h}\"{cur(h)}>{e(t)}{ARR}</a>" for t, h in foot)}</div>' if foot else ''
        out.append(f'<div class="nv-pg" id="nvp-{i}"><div class="nvm" aria-label="{e(label)}"><div class="nvm-cols">{"".join(cols)}</div>{ft}</div></div>')
    return '<div class="nv-panel">' + ''.join(out) + '</div>'

def top(here):
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == here else ""}>{e(t)}</a>' for t, h in TOP)
    return f'<div class="nv-top">{SEARCH}<nav class="nv-tl" aria-label="Help">{links}</nav></div>'

CSS = '''
/* ---------- header menu (tools/nav_minimal.py): the review deck's menu, two plain columns per panel ---------- */
.nvm{padding:22px 26px 18px}
.nvm-cols{display:flex; gap:34px}
.nvm-col{min-width:196px}
.nvm-col h4{margin:0 0 8px}
.nvm-a{display:block; margin:0 -10px; padding:7px 10px; border-radius:10px; color:var(--nv-ink); text-decoration:none; font-size:14px; line-height:1.35; transition:background 160ms,color 160ms}
.nvm-a b{font-weight:600}
.nvm-a small{display:block; margin-top:1px; font-size:12.5px; color:var(--nv-muted)}
.nvm-a:hover,.nvm-a:focus-visible{background:var(--nv-tint); color:var(--nv-blue)}
.nvm-a[aria-current="page"]{color:var(--nv-blue)}
.nvm-a[aria-current="page"] b::after{content:""; display:inline-block; width:6px; height:6px; margin-left:7px; border-radius:50%; background:#2E98D4; vertical-align:middle}
.nvm-more{display:inline-block; margin-top:8px; font-size:13.5px; font-weight:700; color:var(--nv-blue); text-decoration:none}
.nvm-ft{display:flex; gap:22px; margin-top:16px; padding-top:12px; border-top:1px solid var(--nv-line)}
.nvm-ft a{font-size:13.5px; font-weight:700; color:var(--nv-blue); text-decoration:none}
.nvm-more span,.nvm-ft a span{display:inline-block; transition:transform 200ms var(--nv-out)}
.nvm-more:hover span,.nvm-ft a:hover span{transform:translateX(3px)}
/* the small row above the bar: Search, Customer Portal | Support | Contact Us. It folds away once the page scrolls. */
/* it sits above the blue bar, straight on the page */
.nv-top{position:relative; display:flex; justify-content:flex-end; align-items:center; gap:14px; height:32px; margin-bottom:6px; padding:0 22px; font-size:12.5px; transition:height 300ms var(--nv-out),margin 300ms var(--nv-out),opacity 200ms}
/* no backing: its text follows the section behind it, dark on light sections and white on dark ones (nv.js sets .nv-top-d) */
.nv-top .nv-search,.nv-tl a{transition:color 250ms}
.nv.nv-top-d .nv-top .nv-search,.nv.nv-top-d .nv-tl a{color:#fff}
.nv.nv-top-d .nv-tl a + a::before{color:rgba(255,255,255,.5)}
.nv.nv-top-d .nv-tl a:hover,.nv.nv-top-d .nv-tl a[aria-current="page"]{color:#BFE0F7}
.nv-top .nv-search{height:24px; padding:0 4px; gap:5px; font-size:12.5px; font-weight:600}
.nv-top .nv-search svg{width:13px; height:13px}
.nv-tl{display:flex; align-items:center}
.nv-tl a{color:var(--nv-ink); text-decoration:none; font-weight:600; padding:2px 0}
.nv-tl a + a::before{content:"|"; margin:0 10px; color:#9AA8BF; font-weight:400}
.nv-tl a:hover,.nv-tl a[aria-current="page"]{color:var(--nv-blue)}
.nv{top:env(safe-area-inset-top,0px); transition:top 300ms var(--nv-out)}
html.nv-scrolled .nv{top:calc(14px + env(safe-area-inset-top,0px))}
html.nv-scrolled .nv-top{height:0; margin-bottom:0; opacity:0; pointer-events:none}
html.nv-scrolled .nv-top *{visibility:hidden}
.nv-panel{top:calc(66px + var(--nv-toph,38px))}
html.nv-scrolled .nv-panel{--nv-toph:0px}
@media (min-width: 1121px){
  .nv-it svg{display:none}   /* the deck's bar has no arrows; the phone drawer keeps them */
  .nv-menu{justify-content:flex-start; margin-left:26px}
  .nv-it{padding:0 14px}
}
@media (max-width: 1120px){
  .nv-quick a:nth-child(3){grid-column:1 / -1}
  .nv-top{display:none}
  .nv{top:calc(10px + env(safe-area-inset-top,0px))}
  .nvm{padding:2px 0 6px}
  .nvm-cols{flex-direction:column; gap:16px}
  .nvm-a{margin:0; padding:8px 10px}
  .nvm-more{margin-left:10px}
  .nvm-ft{flex-direction:column; gap:10px; padding:12px 10px 0}
}
'''
JS = r'''
/* the header's top row (Customer Portal | Support | Contact Us) folds away once the page scrolls (tools/nav_minimal.py) */
(() => {
  const nv = document.getElementById('nv'), top = nv && nv.querySelector('.nv-top');
  // is the section behind the top row dark? (a .dark-band, or a dark background colour on the way up)
  const dark = () => {
    if (!top) return false;
    const r = top.getBoundingClientRect(), x = r.right - 120, y = r.top + r.height / 2;
    const el = document.elementsFromPoint(x, y).find(n => !nv.contains(n) && n !== document.documentElement);
    for (let n = el; n && n !== document.documentElement; n = n.parentElement) {
      if (n.classList.contains('dark-band')) return true;
      const m = getComputedStyle(n).backgroundColor.match(/[\d.]+/g);
      if (m && (m[3] === undefined || +m[3] > .5)) return (.2126 * m[0] + .7152 * m[1] + .0722 * m[2]) / 255 < .45;
    }
    return false;
  };
  let q = 0;
  const on = () => { document.documentElement.classList.toggle('nv-scrolled', scrollY > 40);
    cancelAnimationFrame(q); q = requestAnimationFrame(() => nv && nv.classList.toggle('nv-top-d', dark())); };
  addEventListener('scroll', on, { passive: true }); addEventListener('resize', on); addEventListener('load', () => { on(); setTimeout(on, 400); setTimeout(on, 1500); }); on();
})();
'''

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    css = root / 'assets/nav.css'; c = css.read_text(encoding='utf-8')
    for mark in ('\n/* ---------- header menu', '\n/* ---------- minimal menu'):
        if mark in c:
            i = c.index(mark); j = c.find('\n/* ---------- pale blue bar', i)   # keep the later pale-blue / button blocks
            c = c[:i] + (c[j:] if j > 0 else '')
    css.write_text(c.rstrip('\n') + '\n' + CSS, encoding='utf-8')
    js = root / 'assets/nav.js'; j = js.read_text(encoding='utf-8')
    if 'nv-scrolled' not in j: js.write_text(j.rstrip('\n') + '\n' + JS, encoding='utf-8')
    for p in sorted(root.glob('*.html')):
        s = p.read_text(encoding='utf-8')
        m = re.search(r'<header class="nv" id="nv".*?</header>', s, re.S)
        if not m: continue
        h = m.group(0)
        h2 = re.sub(r'\s*<div class="nv-top">.*?</nav></div>', '', h, count=1, flags=re.S)
        h2 = re.sub(r'\s*<button class="nv-search".*?</button>', '', h2, count=1, flags=re.S)
        h2 = re.sub(r'\s*<span class="nv-util">.*?</span>', '', h2, count=1, flags=re.S)
        h2 = re.sub(r'(<header class="nv" id="nv"[^>]*>)', lambda x: x.group(1) + '\n  ' + top(p.name), h2, count=1)
        h2 = re.sub(r'<div class="nv-quick">.*?</div>', lambda _: QUICK, h2, count=1, flags=re.S)
        h2 = re.sub(r'<ul class="nv-items">.*?</ul>(?=\s*</div>)', lambda _: items(p.name), h2, count=1, flags=re.S)
        h2 = re.sub(r'<div class="nv-panel">.*</div>(?=\s*</header>)', lambda _: panel(p.name), h2, count=1, flags=re.S)
        assert 'nvp-4' in h2 and 'nvp-5' not in h2 and h2.count('nv-search') == 1, p.name
        if h2 != h: p.write_text(s[:m.start()] + h2 + s[m.end():], encoding='utf-8'); n += 1
    print(n, 'pages updated')
