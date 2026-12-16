"""Animated hero SVGs for the module (product) pages: the dashboard, plus the two floating cards that rise in and drift.

Captures three aligned layers of the HTML hero (.ha): the dashboard with the cards hidden, then each card on its own,
on the same canvas, so they stack exactly. Each layer goes HTML -> vector PDF -> SVG with outlined text (as in
tools/hero_svg.py), and the three are merged into one SVG whose own CSS animates the cards. Under reduced motion the
cards simply sit in place.  usage: python tools/hero_svg_anim.py <out dir> page.html [...]   (site served on :8765)
"""
import sys, pathlib, re, time, json
import pymupdf
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:8765/'
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
pages = sys.argv[2:]

ISOLATE = r"""
([sel, hide]) => {
  const el = document.querySelector(sel); if (!el) return null;
  let r = el.getBoundingClientRect(), x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
  el.querySelectorAll('*').forEach(n => { const b = n.getBoundingClientRect(); if (!b.width || !b.height) return;
    const cs = getComputedStyle(n); if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
    x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); });
  const pad = 28; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad;
  const W = Math.ceil(x1 - x0), H = Math.ceil(y1 - y0);
  const b0 = el.getBoundingClientRect(), geo = { bw: b0.width, bh: b0.height, l: b0.left - x0, t: b0.top - y0 };
  const boxes = [...el.querySelectorAll('.ha-float')].map(f => { const b = f.getBoundingClientRect(); return [b.left - x0, b.top - y0, b.width, b.height]; });
  document.getAnimations().forEach(a => { try { a.pause(); } catch (e) {} });
  const st = document.createElement('style');
  st.textContent = `${sel}, ${sel} *, ${sel} *::before, ${sel} *::after{box-shadow:none!important; text-shadow:none!important; filter:none!important;
    backdrop-filter:none!important; -webkit-backdrop-filter:none!important}` + (hide ? `${hide}{visibility:hidden!important}` : '');
  document.head.appendChild(st);
  el.style.cssText += `;position:fixed;left:${b0.left - x0}px;top:${b0.top - y0}px;width:${b0.width}px;height:${b0.height}px;margin:0;transform:none;z-index:2147483647`;
  document.querySelectorAll('body > *').forEach(n => { if (!n.contains(el)) n.style.display = 'none'; });
  let p = el.parentElement; while (p && p !== document.body) { [...p.children].forEach(c => { if (c !== el && !c.contains(el)) c.style.visibility = 'hidden'; }); p.style.background = 'transparent'; p.style.backgroundImage = 'none'; p = p.parentElement; }
  document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent';
  document.querySelectorAll('canvas').forEach(c => { if (!el.contains(c)) c.style.display = 'none'; });
  return { W, H, ...geo, boxes };
}
"""
LAYERS = [('base', '.au-hero .ha .ha-float'), ('f1', '.au-hero .ha .ha-dash, .au-hero .ha .ha-f2'), ('f2', '.au-hero .ha .ha-dash, .au-hero .ha .ha-f1')]


# pages already swapped to an image: put the saved HTML visual back (temporarily, in the browser only) before capturing
RESTORE = r"""(html) => { const f = document.querySelector('.au-hero figure.ha-svg'); if (!f || !html) return false;
  const t = document.createElement('template'); t.innerHTML = html.trim(); f.replaceWith(t.content.firstElementChild); return true; }"""
def restore(pg, name):
    p = pathlib.Path('tools/hero-src') / (pathlib.Path(name).stem + '.html')
    if p.exists(): pg.evaluate(RESTORE, p.read_text(encoding='utf-8')); time.sleep(.4)

def capture(br, name, hide):
    pg = br.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
    pg.emulate_media(media='screen', reduced_motion='reduce')
    pg.goto(BASE + name, wait_until='networkidle'); pg.evaluate('document.fonts.ready'); restore(pg, name); time.sleep(1.5)
    dims = pg.evaluate(ISOLATE, ['.au-hero .ha', hide]); time.sleep(.2)
    pdf = pg.pdf(width=f"{dims['W']}px", height=f"{dims['H']}px", print_background=True, page_ranges='1', margin={k: '0' for k in ('top', 'right', 'bottom', 'left')})
    pg.close()
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    doc.rewrite_images(dpi_threshold=80, dpi_target=60, quality=70, lossy=True, lossless=True, bitonal=False, color=True, gray=True, set_to_gray=False)
    svg = doc[0].get_svg_image(text_as_path=True)
    return dims, re.sub(r'(\d+\.\d{2})\d+', r'\1', svg)


def inner(svg, prefix):
    """the layer's content and defs, with every id made unique to this layer"""
    svg = re.sub(r'\s+xmlns:inkscape="[^"]*"', '', svg); svg = re.sub(r'\s+inkscape:[\w-]+="[^"]*"', '', svg)
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}{m.group(1)}"', svg)
    svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{prefix}{m.group(1)})', svg)
    svg = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{prefix}{m.group(1)}"', svg)
    return re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)


STYLE = '''<style>
.ly{filter:url(#hs)}
.f1,.f2{transform-box:fill-box; transform-origin:center}
@media (prefers-reduced-motion: no-preference){
 .f1{animation:rise 900ms cubic-bezier(.16,1,.3,1) 350ms both, drift 7s ease-in-out 1.3s infinite}
 .f2{animation:rise 900ms cubic-bezier(.16,1,.3,1) 750ms both, drift 7s ease-in-out 4.8s infinite}
}
@keyframes rise{from{opacity:0; transform:translateY(22px) scale(.97)}}
@keyframes drift{50%{transform:translateY(-7px)}}
</style>'''

meta = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    for name in pages:
        parts = {}
        for key, hide in LAYERS:
            dims, svg = capture(br, name, hide); parts[key] = (dims, svg)
        d0 = parts['base'][0]
        assert all(parts[k][0]['W'] == d0['W'] and parts[k][0]['H'] == d0['H'] for k in parts), 'layers differ in size'
        head = re.search(r'<svg[^>]*>', parts['base'][1]).group(0)
        defs = ('<defs><filter id="hs" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="14" stdDeviation="16" '
                'flood-color="#102447" flood-opacity=".28"/></filter></defs>')
        body = ''.join(f'<g class="ly {k}">{inner(parts[k][1], k + "_")}</g>' for k in ('base', 'f1', 'f2'))
        svg = head + STYLE + defs + body + '</svg>'
        dest = out / (pathlib.Path(name).stem + '-hero.svg'); dest.write_text(svg, encoding='utf-8')
        meta[name] = {k: (round(v, 1) if isinstance(v, float) else v) for k, v in d0.items() if k != 'boxes'}
        meta[name]['animated'] = True
        print(name, f"{d0['W']}x{d0['H']}", f'{len(svg) / 1024:.0f} KB')
    br.close()
mf = out / 'heroes.json'
old = json.loads(mf.read_text(encoding='utf-8')) if mf.exists() else {}
for k, v in meta.items():
    old.setdefault(k, {}).update(v)
mf.write_text(json.dumps(old, indent=1, ensure_ascii=False), encoding='utf-8')
