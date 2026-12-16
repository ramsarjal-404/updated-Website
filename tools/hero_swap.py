"""Swap each page's HTML hero mock-up (<div class="ha" id="heroArt" role="img" aria-label="...">) for its SVG image.

Reads assets/heroes/heroes.json (written by tools/hero_svg.py) for each image's size and where the visual's own box
sits inside it, so the image lands exactly where the HTML was, overhanging cards included. The HTML's aria-label
becomes the image's alt text.  usage: python tools/hero_swap.py <site root> [version]
"""
import sys, pathlib, re, json, html
root = pathlib.Path(sys.argv[1]); ver = sys.argv[2] if len(sys.argv) > 2 else '1'
meta = json.loads((root / 'assets/heroes/heroes.json').read_text(encoding='utf-8'))
OPEN = re.compile(r'<div class="ha(?: [^"]*)?" id="heroArt"[^>]*>')
done = 0
for name, m in meta.items():
    p = root / name; s = p.read_text(encoding='utf-8')
    o = OPEN.search(s)
    if not o:
        print('skip (already swapped or no hero):', name); continue
    # the element's end: balance nested <div>s
    depth, i = 0, o.start()
    for t in re.finditer(r'<(/?)div\b[^>]*>', s[o.start():]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            end = o.start() + t.end(); break
    label = re.search(r'aria-label="([^"]*)"', o.group(0))
    alt = html.unescape(label.group(1)) if label else 'Illustration of the Lepide console'
    cls = re.search(r'class="([^"]*)"', o.group(0)).group(1).replace('ha', 'ha-svg', 1)
    stem = pathlib.Path(name).stem
    fig = (f'<figure class="{cls}" style="--bw:{m["bw"]};--bh:{m["bh"]};--l:{m["l"]};--t:{m["t"]};--W:{m["W"]};--H:{m["H"]}">'
           f'<img src="assets/heroes/{stem}-hero.svg?v={ver}" alt="{html.escape(alt, quote=True)}" width="{m["W"]}" height="{m["H"]}" decoding="async" fetchpriority="high"></figure>')
    # keep the HTML original: the capture scripts put it back temporarily to make a new image after an edit
    src = root / 'tools/hero-src'; src.mkdir(exist_ok=True)
    (src / f'{stem}.html').write_text(s[o.start():end], encoding='utf-8')
    s = s[:o.start()] + fig + s[end:]
    p.write_text(s, encoding='utf-8'); done += 1
print('swapped', done, 'of', len(meta))
