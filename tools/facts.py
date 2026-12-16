# Company facts, kept in one place. Pages copied from the live site disagreed; these are the best-sourced values:
#   satisfaction  98%  (Support page and the customer support reference guide; job pages said 99%)
#   offices       Austin, Flimwell (UK) and Noida  (the addresses on Contact us)
#   customers     "thousands"  (most pages)
#   partners      64  (partners.html)
#   Gartner       4.5 on Gartner Peer Insights  (the live free tool pages), linked to the product's reviews
# normalize() rewrites the variants; the builders run it on every page and `python3 -I tools/facts.py <site root>`
# applies it once to all pages. The pricing page's own figures are left as they are.
import sys, pathlib

FACTS = {
    'satisfaction': '98%',
    'offices': 'Austin, Flimwell and Noida',
    'gartner_score': '4.5',
    'gartner_url': 'https://www.gartner.com/reviews/market/data-center-others/vendor/lepide/product/lepide-data-security-platform',
}
F = FACTS
REPLACE = [
    ('99% customer satisfaction', f'{F["satisfaction"]} customer satisfaction'),
    ('With Offices in Texas, London and New Delhi', f'With offices in {F["offices"]}'),
    ('across our offices in Austin, London and Noida', f'across our offices in {F["offices"]}'),
    ('<li><small>Reviews</small><span>Gartner Peer Insights<span class="stars" aria-hidden="true">★★★★★</span></span></li>',
     f'<li><small>Reviews</small><a href="{F["gartner_url"]}" aria-label="Rated {F["gartner_score"]} out of 5 on Gartner Peer Insights">'
     f'{F["gartner_score"]}<span class="stars" aria-hidden="true">★</span> on Gartner Peer Insights</a></li>'),
]

def normalize(doc, fname=''):
    for old, new in REPLACE:
        doc = doc.replace(old, new)
    return doc

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name == 'index.backup-before-ai-era.html': continue
        s = p.read_text(encoding='utf-8'); t = normalize(s, p.name)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('pages updated', n)
