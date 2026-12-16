# Builds 404.html, the page a host serves for any address that doesn't exist, from the About page's header and footer.
# It carries <base href="/"> so its links and assets still resolve when it's served for a nested missing path
# (e.g. /blog/old/post): this assumes the site is deployed at the domain root.
# usage: python3 -I tools/build_404.py <site root>
import re, sys, pathlib
root = pathlib.Path(sys.argv[1])
s = (root / 'about-us.html').read_text(encoding='utf-8')
head_top = s[:s.index('<title>')]
links = s[s.index('<link rel="preconnect"'):s.index('</head>')]
links = re.sub(r'<link rel="stylesheet" href="assets/(about|library)\.css[^"]*">\n?', '', links)
body_top = s[s.index('</head>'):s.index('<main id="main">')]
footer = s[s.index('</main>') + 7:s.index('<script src="assets/site.js')]
scripts = s[s.index('<script src="assets/site.js'):]
scripts = re.sub(r'<script src="assets/(about|fx-glyph-sonar|fx-mark)\.js[^"]*"></script>\n?', '', scripts)
body_top = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', body_top)
footer = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', footer)

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PAGES = [
    ('lepide-platform.html', 'Platform overview', 'What Lepide covers, from Active Directory to AI tools.'),
    ('lepide-pricing.html', 'Pricing', 'How licensing works and what a quote includes.'),
    ('freeware.html', 'Free tools', 'Download free AD and file server tools.'),
    ('blog.html', 'Blog', 'Guides and research on data and identity security.'),
    ('live-sessions.html', 'Live sessions', 'Upcoming sessions and every recording.'),
    ('support.html', 'Support', 'Help for existing customers, with the customer portal.'),
]
links_html = ''.join(f'<li><a href="{h}"><span><b>{t}</b><small>{d}</small></span>{ARROW}</a></li>' for h, t, d in PAGES)

RADAR = '''<svg class="nf-radar" viewBox="0 0 320 320" aria-hidden="true">
  <defs><radialGradient id="nfSweep" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(160 160) scale(150)">
    <stop offset="0" stop-color="#2E98D4" stop-opacity=".0"/><stop offset="1" stop-color="#2E98D4" stop-opacity=".35"/></radialGradient></defs>
  <circle cx="160" cy="160" r="150" class="ring o"/>
  <circle cx="160" cy="160" r="112" class="ring"/>
  <circle cx="160" cy="160" r="74" class="ring"/>
  <circle cx="160" cy="160" r="36" class="ring"/>
  <path d="M160 10V310M10 160H310" class="axis"/>
  <g class="sweep"><path d="M160 160L160 10A150 150 0 0 1 266 54Z" fill="url(#nfSweep)"/><path d="M160 160L266 54" class="beam"/></g>
  <g class="blip b1"><circle cx="222" cy="104" r="5"/></g>
  <g class="blip b2"><circle cx="96" cy="214" r="4"/></g>
  <circle cx="160" cy="160" r="5" class="core"/>
  <text x="160" y="248" class="code">404</text>
</svg>'''

MAIN = f'''<section class="nf" aria-labelledby="nfT">
  <div class="wrap nf-top">
    <div class="nf-copy">
      <p class="eyebrow">Error 404 · Page not found</p>
      <h1 id="nfT">We scanned everywhere. <em>This page isn&#39;t here.</em></h1>
      <p class="nf-lede">The link may be out of date, or the page moved when the site was rebuilt. One of these should get you back on track.</p>
      <form class="nf-search" action="search.html" role="search"><label class="nf-box"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg><input name="q" type="search" placeholder="Search guides, products and posts" aria-label="Search Lepide" autocomplete="off"></label><button class="btn btn-primary" type="submit">Search</button></form>
      <div class="nf-ctas"><a class="btn btn-outline" href="index.html">Go to the homepage</a><a class="btn btn-outline" href="contact-us.html">Tell us what you were looking for</a></div>
    </div>
    {RADAR}
  </div>
  <div class="wrap">
    <h2 class="nf-h">Popular pages</h2>
    <ul class="nf-links">{links_html}</ul>
  </div>
</section>
'''
head_top = head_top.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1)
doc = (head_top + '<title>Page not found · Lepide</title>\n<meta name="description" content="This page doesn\'t exist. Find what you need on the Lepide site.">\n'
       + links + '<link rel="stylesheet" href="assets/notfound.css?v=3">\n'
       + body_top + '<main id="main">\n' + MAIN + '</main>' + footer + scripts)
(root / '404.html').write_text(doc, encoding='utf-8')
print('wrote 404.html', len(doc))
