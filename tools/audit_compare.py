"""Content audit, step 3: compare each local page's copy with its live page (audit/cache/), sentence by sentence.

For both sides: title, meta description, H1, headings, and body copy from content elements, ignoring site chrome
(header, nav, menus, footer, cookie bars, scripts). Local pages also contribute the copy in their JSON data blocks
(FAQs and "what we audit" points rendered by script). A live sentence is "missing" when its normalised text no longer
appears anywhere in the local page; a local sentence is "added" when it isn't on the live page.
Writes audit/results.json.   usage: python -I tools/audit_compare.py <site root>
"""
import sys, re, json, html, pathlib, unicodedata
from html.parser import HTMLParser

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
DROP = {'script', 'style', 'svg', 'noscript', 'template', 'iframe', 'select'}
INVISIBLE = {'script', 'style', 'svg', 'noscript', 'template'}
CHROME_TAGS = {'header', 'nav', 'footer', 'aside'}
CHROME_RE = re.compile(r'(^|[\s_-])(menu|nav|navbar|mega|footer|header|cookie|breadcrumb|sidebar|newsletter|subscribe|share|skip|topbar|top-bar|chatbot|widget|popup|modal|nv|rel-an-pol-blogs|relposts-heading|newrightsectionadded|stickynav|banner_imgs|scrollsticky)([\s_-]|$)', re.I)
BLOCK = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'td', 'th', 'dt', 'dd', 'blockquote', 'figcaption', 'summary', 'caption'}


class Extract(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []; self.skip = 0; self.inv = 0; self.all = []; self.blocks = []; self.cur = None; self.title = ''; self.in_title = False; self.meta = ''; self.h1 = []; self.heads = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'meta' and (a.get('name') or '').lower() == 'description': self.meta = a.get('content') or ''
        if tag == 'title': self.in_title = True
        if tag in VOID: return
        cls = ' '.join(filter(None, [a.get('class'), a.get('id'), a.get('role')]))
        chrome = tag in DROP or tag in CHROME_TAGS or (cls and CHROME_RE.search(cls)) or a.get('aria-hidden') == 'true' or 'hidden' in a
        self.stack.append((tag, bool(chrome), tag in INVISIBLE))
        if chrome: self.skip += 1
        if tag in INVISIBLE: self.inv += 1
        if tag in BLOCK and not self.skip and self.cur is None: self.cur = [tag, []]

    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag in VOID: return
        # pop to the matching tag (tolerates sloppy HTML)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, ch, iv in self.stack[i:]:
                    if ch: self.skip -= 1
                    if iv: self.inv -= 1
                del self.stack[i:]; break
        if self.cur and tag == self.cur[0]:
            txt = clean(' '.join(self.cur[1]))
            if txt:
                self.blocks.append(txt)
                if tag == 'h1': self.h1.append(txt)
                if tag in ('h2', 'h3'): self.heads.append(txt)
            self.cur = None

    def handle_data(self, d):
        if self.in_title: self.title += d
        elif self.cur is not None and not self.skip: self.cur[1].append(d)
        if not self.inv and not self.in_title: self.all.append(d)   # every visible word, chrome included


def clean(s): return re.sub(r'\s+', ' ', s).strip()


def norm(s):
    s = unicodedata.normalize('NFKC', html.unescape(s)).lower()
    s = s.translate(str.maketrans({'’': "'", '‘': "'", '“': '"', '”': '"', '–': '-', '—': '-', ' ': ' ', '…': '...'}))
    s = re.sub(r'[^a-z0-9%$£€#+&/ ]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def sentences(blocks):
    out = []
    for b in blocks:
        for sn in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"(])', b):
            sn = sn.strip()
            if len(norm(sn)) >= 28: out.append(sn)
    return out


def parse(text):
    e = Extract()
    try: e.feed(text); e.close()
    except Exception: pass
    return e


def local_extra(text):
    """copy that our pages keep in JSON data blocks (FAQs, 'what we audit' points)"""
    out = []
    for m in re.finditer(r'<script type="application/json" id="(?:cvData|slData|[a-zA-Z]+Data)">(.*?)</script>', text, re.S):
        try: data = json.loads(m.group(1))
        except Exception: continue
        def walk(v):
            if isinstance(v, str):
                if len(v) > 20 and ' ' in v: out.append(re.sub(r'<[^>]+>', ' ', v))
            elif isinstance(v, list): [walk(x) for x in v]
            elif isinstance(v, dict): [walk(x) for k, x in v.items() if k not in ('rows', 'kpis', 'a', 'b', 'scene', 'lock')]
        walk(data)
    return out


def main(root):
    root = pathlib.Path(root); m = json.loads((root / 'audit/map.json').read_text(encoding='utf-8'))
    res = {}
    for page, url in m.items():
        cf = root / 'audit/cache' / (pathlib.Path(page).stem + '.html'); lp = root / page
        if not cf.exists() or not lp.exists(): continue
        L = parse(cf.read_text(encoding='utf-8', errors='replace'))
        ltxt = lp.read_text(encoding='utf-8')
        N = parse(ltxt)
        n_blocks = N.blocks + local_extra(ltxt)
        live_s, new_s = sentences(L.blocks), sentences(n_blocks)
        # a sentence counts as present if its words appear anywhere visible on the other side (any element, any markup)
        new_all = ' ' + norm(' '.join(N.all + n_blocks + [N.title, N.meta])) + ' '
        live_all = ' ' + norm(' '.join(L.all + [L.title, L.meta])) + ' '
        missing = [s for s in dict.fromkeys(live_s) if norm(s) not in new_all]
        added = [s for s in dict.fromkeys(new_s) if norm(s) not in live_all]
        lc = sum(len(norm(s)) for s in live_s) or 1
        res[page] = {
            'url': url,
            'title': [clean(L.title), clean(N.title)], 'title_same': norm(L.title) == norm(N.title),
            'meta': [clean(L.meta), clean(N.meta)], 'meta_same': norm(L.meta) == norm(N.meta),
            'h1': [L.h1[:1], N.h1[:1]], 'h1_same': bool(L.h1 and N.h1 and norm(L.h1[0]) == norm(N.h1[0])),
            'live_sentences': len(live_s), 'missing': missing, 'added': added,
            'missing_share': round(sum(len(norm(s)) for s in missing) / lc, 3),
        }
    (root / 'audit/results.json').write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding='utf-8')
    print('compared', len(res))


if __name__ == '__main__':
    main(sys.argv[1])
