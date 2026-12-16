"""SEO/AEO: FAQs that only existed after JavaScript ran are written into the HTML, and every page with an FAQ gets
schema.org FAQPage structured data, so search engines and AI crawlers (many of which don't run JavaScript) can read them.

- Coverage and solution pages: the FAQ in the page's own JSON (cvData / slData) is rendered into <div id="cvFaq">,
  with exactly the markup assets/coverage.js and assets/solutions.js produce (they now only add the behaviour).
- Platform page: the FAQ list in assets/platform.js is rendered into <div id="fqList">.
- Articles (.dx-faq <details>) and pricing (.pq-i) already had their FAQ in the HTML: they get the structured data.
Re-runnable: a filled container is left alone and an existing FAQPage block is replaced.
usage: python -I tools/faq_static.py <site root>
"""
import sys, re, json, html, pathlib, subprocess
root = pathlib.Path(sys.argv[1])
esc = lambda s: html.escape(str(s), quote=True)
text = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def items_html(faq, q_id, a_id):
    return ''.join(f'<div class="fq-i{" open" if i == 0 else ""}"><h3 style="margin:0"><button class="fq-q" type="button" aria-expanded="{str(i == 0).lower()}" '
                   f'aria-controls="{a_id}{i}" id="{q_id}{i}">{esc(q)}<span class="fq-pm" aria-hidden="true"></span></button></h3>'
                   f'<div class="fq-a" id="{a_id}{i}" role="region" aria-labelledby="{q_id}{i}"><div><p>{esc(a)}</p></div></div></div>' for i, (q, a) in enumerate(faq))

def ld(faq):
    data = {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}
    return '<script type="application/ld+json" data-faq>' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'

def put_ld(s, faq):
    s = re.sub(r'<script type="application/ld\+json" data-faq>.*?</script>', '', s, flags=re.S)
    return s.replace('</head>', ld(faq) + '</head>', 1) if faq else s

# the platform page's FAQ lives in assets/platform.js as `const F = [ ... ];`
js = (root / 'assets/platform.js').read_text(encoding='utf-8')
m = re.search(r'const F = (\[.*?\n\s*\]);', js, re.S)
PLATFORM_F = json.loads(subprocess.run(['node', '-e', f'process.stdout.write(JSON.stringify({m.group(1)}))'], capture_output=True, text=True, encoding='utf-8').stdout)

stats = {'rendered': 0, 'ld': 0}
for p in sorted(root.glob('*.html')):
    s = p.read_text(encoding='utf-8'); o = s; faq = []
    if 'id="cvFaq"' in s:
        dm = re.search(r'<script type="application/json" id="(?:cvData|slData)">(.*?)</script>', s, re.S)
        faq = [tuple(x) for x in json.loads(dm.group(1)).get('faq', [])] if dm else []
        if faq and re.search(r'id="cvFaq"></div>', s):
            s = s.replace('id="cvFaq"></div>', 'id="cvFaq">' + items_html(faq, 'cfQ', 'cfA') + '</div>', 1); stats['rendered'] += 1
    elif 'id="fqList"' in s and PLATFORM_F:
        faq = [tuple(x) for x in PLATFORM_F]
        if 'id="fqList"></div>' in s:
            s = s.replace('id="fqList"></div>', 'id="fqList">' + items_html(faq, 'fqQ', 'fqA') + '</div>', 1); stats['rendered'] += 1
    elif 'class="dx-faq"' in s:
        blk = s[s.index('class="dx-faq"'):]; blk = blk[:blk.find('</div></details></div>') + 22] if '</div></details></div>' in blk else blk[:20000]
        faq = [(text(q), text(a)) for q, a in re.findall(r'<details><summary>(.*?)</summary><div class="a">(.*?)</div></details>', blk, re.S)]
        faq = [(re.sub(r'^\d+\.\s*', '', q), a) for q, a in faq]   # "1. Which file events…" -> the question itself
    elif 'class="pq-i"' in s:
        faq = [(text(q), text(a)) for q, a in re.findall(r'<div class="pq-i"><h3><button[^>]*>(.*?)<span class="pq-pm".*?<div class="pq-a"[^>]*><div>(.*?)</div></div></div>', s, re.S)]
    if faq:
        s = put_ld(s, faq); stats['ld'] += 1
    if s != o: p.write_text(s, encoding='utf-8')
print(stats, '| platform FAQ items:', len(PLATFORM_F))
