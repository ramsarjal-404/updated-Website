# Restyles the News page cards: a glossy cover from tools/news_covers.py bleeding into a tinted card body,
# with a category pill and the date on one row. Plain string edits (an HTML parser would lowercase the SVG
# gradient tags); cards already restyled are left alone, so it is safe to re-run.
# usage: python3 -I tools/news_pitch.py <site root>
import sys, pathlib, re, datetime
root = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(root / 'tools'))
import news_covers as NC
p = root / 'news.html'; h = p.read_text(encoding='utf-8')

def short(d):
    try: return datetime.datetime.strptime(d.strip(), '%B %d, %Y').strftime('%b %-d, %Y')
    except ValueError: return d.strip()

def card(m):
    cls, href, rest = m.group(1), m.group(2), m.group(3)
    cov = NC.COVERS.get(href)
    if not cov: return m.group(0)
    fn, tint, cat = cov; lead = cls == 'ar-lead'
    cover = f'<span class="ar-img ar-fb np-cov" aria-hidden="true">{fn(u="p" + fn.__name__[:3] + ("L" if lead else "C"))}</span>'
    if lead:
        mm = re.search(r'<span class="ar-meta">([^<]+)</span>', rest)
        row = f'<span class="np-row"><span class="np-pill">{cat}</span><span class="np-date">({short(mm.group(1))})</span></span>'
        body = rest[rest.index('<div>'):]
        body = re.sub(r'<span class="lib-new">.*?</span>', '', body, count=1).replace('<div>', '<div>' + row, 1)
        body = body.replace(mm.group(0), '')
        return f'<a class="ar-lead np np-{tint}" href="{href}">{cover}{body}</a>'
    head, after = rest.split('>', 1)                       # data-* attributes stay on the card
    mm = re.search(r'<span class="ar-meta">(.*?)<span aria-hidden="true">·</span>(.*?)</span>', after)
    row = f'<span class="np-row"><span class="np-pill">{cat}</span><span class="np-date">({short(mm.group(1))})</span></span>'
    after = after[after.index('<p class="lib-tt">'):]
    after = re.sub(r'<p class="lib-tt">.*?</p>', row, after, count=1).replace(mm.group(0), f'<span class="ar-meta">{mm.group(2)}</span>')
    return f'<a class="lib-it ar-card np np-{tint}" href="{href}"{head}>{cover}{after}</a>'

h = re.sub(r'<a class="(lib-it ar-card|ar-lead)" href="([^"]+)"(.*?)</a>', card, h, flags=re.S)
if 'news-cards.css' not in h:
    h = re.sub(r'(<link[^>]*covers\.css[^>]*>)', r'\1\n<link rel="stylesheet" href="assets/news-cards.css?v=1">', h, count=1)
p.write_text(h, encoding='utf-8'); print('news cards:', h.count(' np np-'))
