"""Content audit fix: put back article sections the original import lost (it stopped at the live post's inline
"If you like this, you'll love this" box). Takes the live post's sections after that box from audit/cache/, keeps only
headings, paragraphs, lists, emphasis and links (links to lepide.com pages point to this site's page where there is one),
and inserts them after the box on our page, before the closing call to action.
usage: python -I tools/restore_article.py <site root> page.html [...]
"""
import sys, re, html, pathlib
root = pathlib.Path(sys.argv[1]); local = {p.name for p in root.glob('*.html')}
KEEP = {'h2', 'h3', 'h4', 'p', 'ul', 'ol', 'li', 'strong', 'b', 'em', 'i', 'a', 'br', 'table', 'thead', 'tbody', 'tr', 'th', 'td', 'blockquote'}
def slug(t): return re.sub(r'[^a-z0-9]+', '-', html.unescape(re.sub(r'<[^>]+>', '', t)).lower()).strip('-')[:56]
def link(href):
    m = re.match(r'https://www\.lepide\.com/blog/([^/?#]+)/?$', href)
    if m and f'blog-{m.group(1)}.html' in local: return f'blog-{m.group(1)}.html'
    m = re.match(r'https://www\.lepide\.com/how-to/([^/?#]+?)(\.html)?/?$', href)
    if m and f'how-to-{m.group(1)}.html' in local: return f'how-to-{m.group(1)}.html'
    return href
def clean(frag):
    frag = re.sub(r'(?is)<(script|style|svg|noscript|figure|img|iframe)[^>]*>.*?</\1>|<img[^>]*>', '', frag)
    frag = re.sub(r'(?is)<div class="moresection">.*?</div>', '', frag)          # further inline promo boxes
    def tag(m):
        close, name, attrs = m.group(1), m.group(2).lower(), m.group(3) or ''
        if name not in KEEP: return ''
        if close: return f'</{name}>'
        if name == 'a':
            h = re.search(r'href="([^"]+)"', attrs)
            return f'<a href="{html.escape(link(html.unescape(h.group(1))), quote=True)}">' if h else '<a>'
        return f'<{name}>'
    frag = re.sub(r'<(/?)([a-zA-Z0-9]+)([^>]*)>', tag, frag)
    frag = re.sub(r'<h([234])>(.*?)</h\1>', lambda m: f'<h{m.group(1)} id="{slug(m.group(2))}">{m.group(2).strip()}</h{m.group(1)}>', frag, flags=re.S)
    frag = re.sub(r'<(p|li|strong)>\s*</\1>', '', frag)
    return re.sub(r'\s+', ' ', frag).strip()
for name in sys.argv[2:]:
    live = (root / 'audit/cache' / name).read_text(encoding='utf-8', errors='replace')
    b = live.find('<div class="moresection">'); start = live.find('<div id=', b)
    end = live.find('<aside', start)
    body = clean(live[start:end])
    p = root / name; s = p.read_text(encoding='utf-8')
    anchor = s.find('If you like this, you’ll love this</strong>'); cta = s.find('<aside class="dx-cta"', anchor)
    assert anchor > 0 and cta > 0 and 'How CISOs Should Frame' not in s[anchor:cta]
    s = s[:cta] + body + ' ' + s[cta:]
    p.write_text(s, encoding='utf-8')
    print(name, 'restored', len(re.findall(r'<h2', body)), 'sections,', len(re.findall(r'<p>', body)), 'paragraphs')
