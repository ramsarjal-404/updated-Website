"""Launch: a 301 redirect for every live lepide.com URL that has a page here (from audit/map.json), so rankings and
backlinks carry over when the new site replaces the old one. Writes launch/:
  redirects.csv            old URL, new path (the master list; review it)
  redirects.htaccess       Apache (mod_rewrite), including the knowledgebase's ?page_id=…&slug=… URLs
  redirects-nginx.conf     nginx (map + return 301)
  vercel-redirects.json    Vercel "redirects" (path-only URLs; query-string ones are listed in the CSV for the server)
  not-mapped.txt           live URLs with no page here (PDFs and others): keep them live or decide a target
usage: python -I tools/build_redirects.py <site root>
"""
import sys, json, re, pathlib, csv, urllib.request, html
root = pathlib.Path(sys.argv[1]); out = root / 'launch'; out.mkdir(exist_ok=True)
m = json.loads((root / 'audit/map.json').read_text(encoding='utf-8'))
xml = urllib.request.urlopen(urllib.request.Request('https://www.lepide.com/sitemap.xml', headers={'User-Agent': 'Mozilla/5.0 (site launch redirects)'}), timeout=60).read().decode('utf-8', 'replace')
live = [html.unescape(u) for u in re.findall(r'<loc>([^<]+)</loc>', xml)]
rows = []
for page, url in sorted(m.items(), key=lambda kv: kv[1]):
    path = re.sub(r'^https://www\.lepide\.com', '', url) or '/'
    new = '/' if page == 'index.html' else '/' + page
    if path.split('?')[0] in (new, new + '/'): continue          # same address: nothing to redirect
    rows.append((url, path, new))
mapped = {r[0] for r in rows} | set(m.values())
# hub and listing pages with no page of the same name: send each to its natural home here.
# Left alone on purpose: PDFs (keep the files live) and the knowledgebase / documentation center (the live KB stays, per review).
RULES = [
    (r'^/policytemplates/?$', 'policy-templates.html'), (r'^/whitepaper/?$', 'whitepapers.html'), (r'^/ebook/?$', 'ebooks.html'),
    (r'^/industry/?$', 'industries.html'), (r'^/research/state-of-identity-data-security-2026/.+', 'research-state-of-identity-data-security-2026.html'),
    (r'^/freeservices/active-directory-self-assessment\.html$', 'ad-self-assessment.html'),
    (r'^/active-directory-self-service/(demorequest|download)\.html$', 'lepide-demo.html'), (r'^/active-directory-self-service/quoterequest\.html$', 'lepide-pricing.html'),
    (r'^/careers/careers-form\.html$', 'careers.html'), (r'^/deal-registration\.html$', 'register-a-deal.html'), (r'^/contactus\.html$', 'contact-us.html'),
    (r'^/blog/category/active-directory/?$', 'topic-active-directory.html'), (r'^/blog/category/compliance/?$', 'topic-compliance.html'),
    (r'^/blog/category/office-365/?$', 'topic-microsoft-365.html'), (r'^/blog/category/access-management/?$', 'topic-permissions.html'),
    (r'^/blog/category/(ransomware|incident-response)/?$', 'topic-threats.html'), (r'^/blog/category/.+', 'blog.html'),
    (r'^/blog/author/sandeepv/?$', 'author-sandeep-verma.html'), (r'^/blog/author/rupeshk/?$', 'author-rupesh-kumar.html'),
    (r'^/blog/author/sarahm/?$', 'author-sarah-marshall.html'), (r'^/blog/author/anna/?$', 'author-anna-szentgyorgyi-siklosi.html'),
    (r'^/blog/author/phillip-robinson/?$', 'author-philip-robinson.html'), (r'^/news/category/.+', 'news.html'), (r'^/cyber-learning/category/.+', 'cyber-learning.html'),
]
local = {p.name for p in root.glob('*.html')}
for u in live:
    if u in mapped or u.endswith('.pdf'): continue
    path = re.sub(r'^https://www\.lepide\.com', '', u)
    for rx, target in RULES:
        if re.search(rx, path) and target in local:
            rows.append((u, path, '/' + target)); mapped.add(u); break
missing = [u for u in live if u not in mapped]
with open(out / 'redirects.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['old url', 'old path', 'new path']); w.writerows(rows)
ap = ['# 301 redirects from the old lepide.com URLs to the new pages (tools/build_redirects.py)', 'RewriteEngine On']
ng = ['# include inside the server { } block for www.lepide.com', 'map $request_uri $lepide_new {', '    default "";']
vc = []
for url, path, new in rows:
    p, _, q = path.partition('?')
    if q:
        slug = re.search(r'slug=([^&]+)', q)
        if slug:
            ap += [f'RewriteCond %{{QUERY_STRING}} (^|&)slug={re.escape(slug.group(1))}(&|$)', f'RewriteRule ^{re.escape(p.lstrip("/"))}$ {new}? [R=301,L]']
        ng.append(f'    "{path}" "{new}";')
    else:
        pp = p.rstrip('/')
        ap.append(f'RewriteRule ^{re.escape(pp.lstrip("/"))}/?$ {new} [R=301,L]')
        ng.append(f'    "~^{re.escape(pp)}/?$" "{new}";')
        vc.append({'source': pp + '{/}?' if pp else '/', 'destination': new, 'permanent': True})
ng += ['}', 'if ($lepide_new != "") { return 301 $lepide_new; }']
(out / 'redirects.htaccess').write_text('\n'.join(ap) + '\n', encoding='utf-8')
(out / 'redirects-nginx.conf').write_text('\n'.join(ng) + '\n', encoding='utf-8')
(out / 'vercel-redirects.json').write_text(json.dumps({'redirects': vc}, indent=1), encoding='utf-8')
(out / 'not-mapped.txt').write_text('\n'.join(missing) + '\n', encoding='utf-8')
pdf = sum(u.endswith('.pdf') for u in missing)
print(f'redirects {len(rows)} (Vercel path-only {len(vc)}) | live URLs with no page here {len(missing)} (PDFs {pdf})')
