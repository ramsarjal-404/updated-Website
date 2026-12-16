"""Content audit, step 1: map every local page to its page on the live www.lepide.com.

Uses the live sitemap (fetched fresh) and each section's naming pattern here:
  /blog/<slug>/ -> blog-<slug>.html, /how-to/<slug>.html -> how-to-<slug>.html, /knowledgebase/?...slug=<slug> -> kb-<slug>.html,
  /news/... -> news-<slug>.html, /live-sessions/... -> live-session-<slug>.html, /whitepaper/... -> whitepaper-<slug>.html,
  anything else -> <slug>.html, plus the product/home paths listed in tools/ctas.py (LIVE_MAP).
Writes audit/map.json {local page: live url} and audit/unmapped.txt (local pages with no live counterpart).
usage: python -I tools/audit_map.py <site root>
"""
import sys, re, json, pathlib, urllib.request, html
root = pathlib.Path(sys.argv[1]); out = root / 'audit'; out.mkdir(exist_ok=True)
sys.path.insert(0, str(root / 'tools')); import ctas

req = urllib.request.Request('https://www.lepide.com/sitemap.xml', headers={'User-Agent': 'Mozilla/5.0 (site content audit)'})
xml = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
live = [html.unescape(u) for u in re.findall(r'<loc>([^<]+)</loc>', xml)]
local = {p.name for p in root.glob('*.html')}
PREFIX = {'blog': 'blog-', 'how-to': 'how-to-', 'news': 'news-', 'live-sessions': 'live-session-', 'whitepaper': 'whitepaper-',
          'datasheet': 'datasheet-', 'casestudy': 'case-study-', 'cyber-learning': 'cyber-learning-', 'ebook': 'ebook-', 'guide': 'guide-'}
mapping = {}
for u in live:
    if u.endswith('.pdf'): continue
    path = re.sub(r'^https://www\.lepide\.com/', '', u)
    cands = []
    if path in ctas.LIVE_MAP: cands.append(ctas.LIVE_MAP[path])
    m = re.search(r'[?&]slug=([a-z0-9-]+)', path)
    if path.startswith('knowledgebase') and m: cands.append(f'kb-{m.group(1)}.html')
    clean = path.split('?')[0].rstrip('/')
    parts = clean.split('/') if clean else ['']
    slug = re.sub(r'\.(html|php)$', '', parts[-1])
    if len(parts) > 1 and parts[0] in PREFIX: cands.append(PREFIX[parts[0]] + slug + '.html')
    if slug: cands.append(slug + '.html')
    for c in cands:
        if c in local and c not in mapping: mapping[c] = u; break
(out / 'map.json').write_text(json.dumps(dict(sorted(mapping.items())), indent=1), encoding='utf-8')
unm = sorted(local - set(mapping) - {'index.backup-before-ai-era.html'})
(out / 'unmapped.txt').write_text('\n'.join(unm), encoding='utf-8')
print('live urls', len(live), '| local pages', len(local), '| mapped', len(mapping), '| unmapped local', len(unm))
