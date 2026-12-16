"""Turn a page's HTML hero mock-up (.au-hero .ha) into a static SVG image with outlined text.

Why: the mock-ups are HTML, so crawlers read their sample data (names, numbers, labels) as page content.
As an <img src="...svg" alt="..."> they are one image with a clear description, and they look the same.

How: headless Chrome (the installed one, via Playwright) renders the page, lets the hero's animation settle,
isolates the visual, prints just that box to a vector PDF, and PyMuPDF converts the PDF to SVG with every
glyph turned into a path (no web fonts needed inside the SVG).

usage: python tools/hero_svg.py <site root> <out dir> page.html [page.html ...]
       (serve the site first: python -m http.server 8765)
"""
import sys, pathlib, re, time
import pymupdf
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:8765/'
root, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
pages = sys.argv[3:]

ISOLATE = r"""
(sel) => {
  const el = document.querySelector(sel); if (!el) return null;
  // the visual's full extent, including cards that hang outside its box
  let r = el.getBoundingClientRect(), x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
  el.querySelectorAll('*').forEach(n => { const b = n.getBoundingClientRect(); if (!b.width || !b.height) return;
    const cs = getComputedStyle(n); if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
    x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); });
  const pad = 28; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad;   // room for soft shadows
  const W = Math.ceil(x1 - x0), H = Math.ceil(y1 - y0);
  // where the visual's own box sits inside the image, so the page can place the image exactly where the HTML was
  const b0 = el.getBoundingClientRect();
  const geo = { bw: b0.width, bh: b0.height, l: b0.left - x0, t: b0.top - y0 };
  // alt text from what the visual shows: its card titles
  const titles = [...new Set([...el.querySelectorAll('h1,h2,h3,h4,h5,b,strong')].filter(n => n.closest('[class*="head"], [class*="title"], [class*="-h"], h4, h5') || /^H\d$/.test(n.tagName))
    .map(n => n.textContent.replace(/\s+/g, ' ').trim()).filter(t => t.length > 3 && t.length < 48 && !/^\d/.test(t)))].slice(0, 4);
  // freeze every running animation where it is, then lift the visual out on its own
  document.getAnimations().forEach(a => { try { a.pause(); } catch (e) {} });
  // soft shadows, blurs and masks print as bitmaps: drop them so the SVG stays vector (one SVG shadow is added later)
  const st = document.createElement('style');
  st.textContent = `${sel}, ${sel} *, ${sel} *::before, ${sel} *::after{box-shadow:none!important; text-shadow:none!important; filter:none!important;
    backdrop-filter:none!important; -webkit-backdrop-filter:none!important}`;
  document.head.appendChild(st);
  const box = el.getBoundingClientRect();
  el.style.cssText += `;position:fixed;left:${box.left - x0}px;top:${box.top - y0}px;width:${box.width}px;height:${box.height}px;margin:0;transform:none;z-index:2147483647`;
  document.querySelectorAll('body > *').forEach(n => { if (!n.contains(el)) n.style.display = 'none'; });
  // hide everything else on the path to the visual, keep the visual
  let p = el.parentElement; while (p && p !== document.body) { [...p.children].forEach(c => { if (c !== el && !c.contains(el)) c.style.visibility = 'hidden'; }); p.style.background = 'transparent'; p.style.backgroundImage = 'none'; p.style.boxShadow = 'none'; p = p.parentElement; }
  document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent';
  document.querySelectorAll('canvas').forEach(c => { if (!el.contains(c)) c.style.display = 'none'; });
  return { W, H, ...geo, titles };
}
"""


# pages already swapped to an image: put the saved HTML visual back (temporarily, in the browser only) before capturing
RESTORE = r"""(html) => { const f = document.querySelector('.au-hero figure.ha-svg'); if (!f || !html) return false;
  const t = document.createElement('template'); t.innerHTML = html.trim(); f.replaceWith(t.content.firstElementChild); return true; }"""
def restore(pg, name):
    p = pathlib.Path('tools/hero-src') / (pathlib.Path(name).stem + '.html')
    if p.exists(): pg.evaluate(RESTORE, p.read_text(encoding='utf-8')); time.sleep(.4)
import json
mf = out / 'heroes.json'
meta = json.loads(mf.read_text(encoding='utf-8')) if mf.exists() else {}
skip = '--force' not in sys.argv
pages = [n for n in pages if n != '--force']
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    for name in pages:
        if skip and name in meta and (out / (pathlib.Path(name).stem + '-hero.svg')).exists():
            continue                                   # done in an earlier run (use --force to redo)
        pg = br.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
        pg.emulate_media(media='screen', reduced_motion='reduce')   # pages show their complete still frame under reduced motion
        for attempt in range(4):                       # the dev server can drop a connection under load: try again
            try:
                pg.goto(BASE + name, wait_until='load', timeout=60000); break
            except Exception as e:
                if attempt == 3: raise
                print('  retry', name, str(e).splitlines()[0][:80], flush=True); time.sleep(3)
        pg.evaluate('document.fonts.ready')
        restore(pg, name)
        time.sleep(3)                               # let the hero's entrance animation finish
        dims = pg.evaluate(ISOLATE, '.au-hero .ha')
        if not dims:
            print(name, 'no hero visual'); pg.close(); continue
        time.sleep(.3)
        pdf = pg.pdf(width=f"{dims['W']}px", height=f"{dims['H']}px", print_background=True, page_ranges='1',
                     margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
        pg.close()
        doc = pymupdf.open(stream=pdf, filetype='pdf')
        # Chrome prints soft shadows and blurs as big bitmaps; they are blurry anyway, so store them small
        doc.rewrite_images(dpi_threshold=80, dpi_target=60, quality=70, lossy=True, lossless=True, bitonal=False, color=True, gray=True, set_to_gray=False)
        svg = doc[0].get_svg_image(text_as_path=True)
        # shorter numbers: 2 decimals is far below a pixel at this size
        svg = re.sub(r'(\d+\.\d{2})\d+', r'\1', svg)
        # one soft shadow for the whole visual, drawn by SVG (vector, a few bytes)
        svg = re.sub(r'(<svg[^>]*>)', r'\1<defs><filter id="hs" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#102447" flood-opacity=".28"/></filter></defs><g filter="url(#hs)">', svg, count=1)
        svg = svg.replace('</svg>', '</g></svg>')
        svg = re.sub(r'\s+xmlns:inkscape="[^"]*"', '', svg); svg = re.sub(r'\s+inkscape:[\w-]+="[^"]*"', '', svg)
        dest = out / (pathlib.Path(name).stem + '-hero.svg')
        dest.write_text(svg, encoding='utf-8')
        meta[name] = {k: (round(v, 1) if isinstance(v, float) else v) for k, v in dims.items()}
        mf.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding='utf-8')   # saved after every page
        print(name, f"{dims['W']}x{dims['H']}", f'{len(svg)/1024:.0f} KB', 'raster parts:', svg.count('<image'), '|', '; '.join(dims['titles']), flush=True)
    br.close()
