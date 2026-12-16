"""Knowledgebase clean-ups, run after tools/build_kb.py (safe to run again):
1. Pointer pages, whose whole article is "Please refer to the following ..." plus one link, forward to that article:
   a canonical link and an instant refresh, so old addresses still work. Every link to a pointer page on the site
   goes straight to the real article, and tools/build_index.py leaves pointer pages out of search and listings.
2. KB pages that share a search description get their own: a pointer page uses its article's description, other
   pages put their title in front of the shared text.
usage: python3 -I tools/kb_pointers.py <site root>"""
import re, sys, html, pathlib, collections

root = pathlib.Path(sys.argv[1])
pages = sorted(p for p in root.glob('*.html') if not p.name.startswith(('preview-', 'index.backup')))
kb = [p for p in pages if p.name.startswith('kb-')]
txt = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
DESC = re.compile(r'<meta name="description" content="([^"]*)">')

def clip(s, n=155):
    s = s.strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:–-') + '…'

# ---------------------------------------------------------------- 1. find the pointer pages
stubs = {}
for p in kb:
    s = p.read_text(encoding='utf-8')
    a = re.search(r'<article class="co-prose kb-prose">(.*?)<aside class="kb-help"', s, re.S)
    if not a: continue
    body = a.group(1)
    links = set(re.findall(r'href="(kb-[^"#]+\.html)', body))
    if len(txt(body).split()) < 45 and len(links) == 1 and re.search(r'refer to', body, re.I):
        target = links.pop()
        if (root / target).exists() and target != p.name: stubs[p.name] = target
# a pointer to a pointer goes to the end of the chain
for k in list(stubs):
    seen = {k}
    while stubs[k] in stubs and stubs[k] not in seen: seen.add(stubs[k]); stubs[k] = stubs[stubs[k]]

def desc_of(name):
    m = DESC.search((root / name).read_text(encoding='utf-8'))
    return m.group(1) if m else ''

# ---------------------------------------------------------------- 2. no two KB pages share a description (before pointer pages copy their article's)
by = collections.defaultdict(list)
for p in kb:
    if p.name in stubs: continue
    d = desc_of(p.name)
    if d: by[d].append(p)
fixed = 0
for d, ps in by.items():
    if len(ps) < 2: continue
    for p in ps:
        s = p.read_text(encoding='utf-8')
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        title = txt(h1.group(1)) if h1 else p.stem
        new = html.escape(clip(f'{title}: {html.unescape(d)}'), quote=True)
        s = DESC.sub(lambda m: f'<meta name="description" content="{new}">', s, count=1)
        p.write_text(s, encoding='utf-8'); fixed += 1

changed = 0
for name, target in stubs.items():
    p = root / name; s = p.read_text(encoding='utf-8'); o = s
    head_add = (f'<link rel="canonical" href="{target}">\n'
                f'<meta http-equiv="refresh" content="0; url={target}">\n')
    if 'http-equiv="refresh"' not in s:
        s = re.sub(r'(<meta name="description" content="[^"]*">\n?)', lambda m: m.group(1) + head_add, s, count=1)
    td = desc_of(target)
    if td: s = DESC.sub(lambda m: f'<meta name="description" content="{td}">', s, count=1)
    if s != o: p.write_text(s, encoding='utf-8'); changed += 1

# ---------------------------------------------------------------- 3. links to pointer pages go straight to the article
relinked = 0
for p in pages:
    if p.name in stubs: continue
    s = p.read_text(encoding='utf-8'); o = s
    for name, target in stubs.items():
        s = s.replace(f'href="{name}"', f'href="{target}"').replace(f'href="{name}#', f'href="{target}#')
    # a page never lists itself, and a list never shows the same article twice
    def tidy_list(m):
        seen, out = set(), []
        for li in re.findall(r'<li\b.*?</li>', m.group(2), re.S):
            h = re.search(r'href="([^"#]+)', li)
            h = h.group(1) if h else li
            if h == p.name or h in seen: continue
            seen.add(h); out.append(li)
        return m.group(1) + ''.join(out) + m.group(3)
    if s != o:
        s = re.sub(r'(<nav class="kb-rel"[^>]*>.*?<ul>)(.*?)(</ul>)', tidy_list, s, flags=re.S)
        p.write_text(s, encoding='utf-8'); relinked += 1

print(f'pointer pages {len(stubs)} (updated {changed}); pages relinked {relinked}; descriptions made unique {fixed}')
