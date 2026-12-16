# The products, in one order with one function label each: the order follows the workflow on the home page
# (find, record, govern, fix, watch), then Lepide AI. normalize() puts the menu's product list and the footer's
# Platform column in this order with these labels; `python3 -I tools/products.py <site root>` applies it to every page.
import re, sys, pathlib

PRODUCTS = [  # page, name, function
    ('lepide-identify.html', 'Lepide Identify', 'Data classification'),
    ('lepide-auditor.html', 'Lepide Auditor', 'Auditing and reporting'),
    ('lepide-trust.html', 'Lepide Trust', 'Permissions analysis'),
    ('lepide-protect.html', 'Lepide Protect', 'Access remediation'),
    ('lepide-detect.html', 'Lepide Detect', 'Threat detection and response'),
    ('lepide-ai.html', 'Lepide AI', 'AI security analytics'),
]

def normalize(doc):
    # menu: <div class="nv-prs"> holds one <a class="nv-pr ..."> per product
    a = doc.find('<div class="nv-prs">')
    if a >= 0:
        a += len('<div class="nv-prs">')
        items = {}
        pos = a
        while doc.startswith('<a class="nv-pr', pos):
            end = doc.index('</a>', pos) + 4
            href = re.search(r'href="([^"]+)"', doc[pos:end]).group(1)
            items[href] = doc[pos:end]; pos = end
        if set(items) == {p for p, _, _ in PRODUCTS}:
            out = []
            for n, (page, name, fn) in enumerate(PRODUCTS):
                it = re.sub(r'style="--n:\d+"', f'style="--n:{n}"', items[page], count=1)
                it = re.sub(r'<small>[^<]*</small>', f'<small>{fn}</small>', it, count=1)
                out.append(it)
            doc = doc[:a] + ''.join(out) + doc[pos:]
    # footer: the Platform column
    m = re.search(r'(<div class="f-col"><h4>Platform</h4><a href="lepide-platform\.html"[^>]*>Overview</a>)(.*?)(</div>)', doc)
    if m:
        hrefs = re.findall(r'<a href="([^"]+)"', m.group(2))
        if set(hrefs) == {p for p, _, _ in PRODUCTS}:
            cur = {h: a for a, h in re.findall(r'(<a href="([^"]+)"[^>]*>[^<]*</a>)', m.group(2))}
            doc = doc[:m.start(2)] + ''.join(cur[p] for p, _, _ in PRODUCTS) + doc[m.end(2):]
    return doc

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name == 'index.backup-before-ai-era.html': continue
        s = p.read_text(encoding='utf-8'); t = normalize(s)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('pages updated', n)
