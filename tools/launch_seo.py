"""Run once, at launch, when this site replaces www.lepide.com. Until then the prototype must stay out of search results,
so the default is a dry run that only reports what it would change.

With --apply it:
  1. removes <meta name="robots" content="noindex, nofollow"> from every public page (preview-* pages, the backup
     homepage and the 404 page keep it),
  2. adds <link rel="canonical"> to each public page (https://www.lepide.com/<page>, the homepage as /),
  3. adds Organization structured data to the homepage,
  4. writes sitemap.xml (public pages, with last-modified dates) and a production robots.txt that points to it.
Also install the redirects in launch/ (see launch/README.md) the same day.
usage: python -I tools/launch_seo.py <site root> [--apply]
"""
import sys, re, json, pathlib, datetime
root = pathlib.Path(sys.argv[1]); apply = '--apply' in sys.argv
BASE = 'https://www.lepide.com/'
KEEP_HIDDEN = lambda n: n.startswith('preview-') or n in ('index.backup-before-ai-era.html', '404.html', 'search.html')
NOINDEX = re.compile(r'\s*<meta name="robots" content="noindex,\s*nofollow">', re.I)
ORG = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Lepide', 'url': BASE,
       'logo': BASE + 'assets/brand/lepide-logo.svg', 'sameAs': []}
pages, changed = [], 0
for p in sorted(root.glob('*.html')):
    s = p.read_text(encoding='utf-8'); o = s; name = p.name
    if KEEP_HIDDEN(name): continue
    url = BASE if name == 'index.html' else BASE + name
    s = NOINDEX.sub('', s)
    if 'rel="canonical"' not in s:
        s = s.replace('</head>', f'<link rel="canonical" href="{url}"></head>', 1)
    if name == 'index.html' and '"@type": "Organization"' not in s:
        s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ORG) + '</script></head>', 1)
    pages.append((url, datetime.date.fromtimestamp(p.stat().st_mtime).isoformat()))
    if s != o:
        changed += 1
        if apply: p.write_text(s, encoding='utf-8')
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
          ''.join(f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in pages) + '</urlset>\n'
robots = ('# www.lepide.com\nUser-agent: *\nAllow: /\nDisallow: /preview-\nDisallow: /search.html\n\n'
          f'Sitemap: {BASE}sitemap.xml\n')
if apply:
    (root / 'sitemap.xml').write_text(sitemap, encoding='utf-8'); (root / 'robots.txt').write_text(robots, encoding='utf-8')
print(('APPLIED' if apply else 'DRY RUN (nothing written; add --apply at launch)') +
      f': {changed} pages would lose noindex / gain a canonical, sitemap with {len(pages)} URLs, production robots.txt')
