"""Render the console SVGs (assets/heroes, assets/shots) to 2x WebP, which the pages use. Re-run after editing an SVG.
   Needs the preview server on localhost:8765. Usage: python tools/console/rasterize.py . [file.svg ...]"""
import sys, os, io, re
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve()
files = sorted(list((root / 'assets/heroes').glob('*.svg')) + list((root / 'assets/shots').glob('*.svg')))
only = sys.argv[2:]  # optional names to limit to
if only: files = [f for f in files if f.name in only]
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    pg = b.new_page(base_url='http://localhost:8765/', device_scale_factor=2, viewport={'width': 1000, 'height': 800})
    for f in files:
        head = f.read_text(encoding='utf8')[:600]
        w = float(re.search(r'<svg[^>]*\swidth="([0-9.]+)', head).group(1))
        h = float(re.search(r'<svg[^>]*\sheight="([0-9.]+)', head).group(1))
        pg.set_viewport_size({'width': int(w) + 2, 'height': int(h) + 2})
        rel = f.relative_to(root).as_posix()
        pg.goto(f'http://localhost:8765/{rel}?r=1')
        # settle any built-in animation at its resting state, and let the page background stay transparent
        pg.evaluate("""() => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'style'); s.textContent = '*{animation:none !important; transition:none !important}'; document.documentElement.appendChild(s); }""")
        pg.wait_for_timeout(120)
        png = pg.screenshot(omit_background=True, type='png', clip={'x': 0, 'y': 0, 'width': w, 'height': h})
        im = Image.open(io.BytesIO(png)).convert('RGBA')
        out = f.with_suffix('.webp')
        im.save(out, 'WEBP', quality=88, method=6)
        print(f.relative_to(root), im.size, round(out.stat().st_size / 1024), 'KB')
    b.close()
