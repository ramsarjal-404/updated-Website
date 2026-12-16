"""Inline SVGs that repeat on a page reuse the same internal ids (clip paths, gradients), which is invalid HTML and can
make a copy render without its clip or colours. fix() renames the ids inside every repeat and its own references.
Run on all pages:  python3 -I tools/svg_ids.py <site root>   (safe to run again; build_detail.py calls fix() too)"""
import re, sys, pathlib

SVG = re.compile(r'<svg\b.*?</svg>', re.S | re.I)

def fix(doc):
    seen = set(re.findall(r'\sid="([^"]+)"', re.sub(SVG, '', doc)))   # ids outside SVGs keep their names
    def one(m):
        block = m.group(0)
        ids = re.findall(r'\sid="([^"]+)"', block)
        clash = [i for i in ids if i in seen]
        for i in clash:
            n = 2
            while f'{i}-{n}' in seen or f'{i}-{n}' in ids: n += 1
            new = f'{i}-{n}'
            block = re.sub(r'(\sid=")' + re.escape(i) + '"', r'\g<1>' + new + '"', block)
            block = block.replace(f'url(#{i})', f'url(#{new})').replace(f'href="#{i}"', f'href="#{new}"')
            ids = [new if x == i else x for x in ids]
        seen.update(ids)
        return block
    return SVG.sub(one, doc)

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name.startswith(('preview-', 'index.backup')): continue
        s = p.read_text(encoding='utf-8'); t = fix(s)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('pages fixed', n)
