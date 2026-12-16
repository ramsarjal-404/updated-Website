"""Scroll stories ("How Lepide helps": steps on the left, a console on the right that follows the step in view) with still
SVG screenshots in place of the live consoles. Same method as tools/stage_svg.py (review deck: product visuals should be
accurate screenshots, no interaction).

For each step, headless Chrome (reduced motion: the complete still frame) selects that step on a wide screen, the console
shown in the sticky viewer (.st-view) is printed to a vector PDF and turned into an SVG with outlined text. The step's own
console (<div class="st-scene ..."><div class="cx">...</div></div>) is replaced by that image. assets/solutions.js still
copies the active step's .cx into the viewer, so the story keeps working, now with screenshots; on phones each step shows
its screenshot under it. Originals are kept in tools/stage-src/ (<page>-story-<n>.html).

usage: python tools/story_svg.py <site root> page.html [...]      (serve the site first on port 8765)
"""
import sys, pathlib, re, time, json, html as H
import pymupdf
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:8765/'
root = pathlib.Path(sys.argv[1]); pages = [a for a in sys.argv[2:] if not a.startswith('--')]
out = root / 'assets/shots'; out.mkdir(parents=True, exist_ok=True)
src = root / 'tools/stage-src'; src.mkdir(parents=True, exist_ok=True)
VER = str(int(time.time()) % 1000000)

PICK = r"""(k) => { const sc = document.querySelectorAll('.st-scene')[k], it = sc.closest('.st-i'), st = sc.closest('.st');
  it.scrollIntoView({block: 'center'}); return true; }   // the story shows the step in the middle of the screen"""

ISOLATE = r"""(k) => {
  const sc = document.querySelectorAll('.st-scene')[k], it = sc.closest('.st-i'), st = sc.closest('.st'), el = st.querySelector('.st-view');
  document.getAnimations().forEach(a => { try { a.finish(); } catch (e) { try { a.pause(); } catch (e2) {} } });
  let r = el.getBoundingClientRect(), x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
  el.querySelectorAll('*').forEach(n => { const b = n.getBoundingClientRect(); if (!b.width || !b.height) return;
    const cs = getComputedStyle(n); if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
    x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); });
  const pad = 28; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad;
  const W = Math.ceil(x1 - x0), Hh = Math.ceil(y1 - y0), b0 = el.getBoundingClientRect();
  const step = it.querySelector('h3, h4, b, strong'), card = el.querySelector('.cx-rhead h4, h4');
  const geo = { bw: b0.width, bh: b0.height, l: b0.left - x0, t: b0.top - y0, W, H: Hh,
    step: step ? step.textContent.replace(/\s+/g, ' ').trim() : '', card: card ? card.textContent.replace(/\s+/g, ' ').trim() : '' };
  const st2 = document.createElement('style');
  st2.textContent = `[data-cap], [data-cap] *, [data-cap] *::before, [data-cap] *::after{box-shadow:none!important; text-shadow:none!important; filter:none!important;
    backdrop-filter:none!important; -webkit-backdrop-filter:none!important; animation:none!important; transition:none!important; caret-color:transparent!important}`;
  el.dataset.cap = '1'; document.head.appendChild(st2);
  if (document.activeElement) document.activeElement.blur();
  el.style.display = 'block';
  el.style.cssText += `;position:fixed;left:${b0.left - x0}px;top:${b0.top - y0}px;width:${b0.width}px;height:${b0.height}px;margin:0;transform:none;opacity:1;z-index:2147483647`;
  document.querySelectorAll('body > *').forEach(n => { if (!n.contains(el)) n.style.display = 'none'; });
  let p = el.parentElement; while (p && p !== document.body) { [...p.children].forEach(c => { if (c !== el && !c.contains(el)) c.style.visibility = 'hidden'; });
    p.style.background = 'transparent'; p.style.backgroundImage = 'none'; p.style.boxShadow = 'none'; p.style.display = getComputedStyle(p).display; p.style.position = 'static'; p.style.transform = 'none'; p.style.filter = 'none'; p.style.contain = 'none'; p.style.willChange = 'auto'; p.style.overflow = 'visible'; p = p.parentElement; }
  document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent';
  return geo;
}"""

def blocks(s):
    """(start, end) of the .cx inside each .st-scene, balancing nested divs."""
    res = []
    for o in re.finditer(r'<div class="st-scene\b[^"]*"[^>]*>\s*(<div class="cx"[^>]*>)', s):
        a = o.start(1); depth = 0
        for t in re.finditer(r'<(/?)div\b[^>]*>', s[a:]):
            depth += -1 if t.group(1) else 1
            if depth == 0: res.append((a, a + t.end())); break
    return res

meta_f = out / 'shots.json'; meta = json.loads(meta_f.read_text(encoding='utf-8')) if meta_f.exists() else {}
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    for name in pages:
        p = root / name; s = p.read_text(encoding='utf-8'); n = len(blocks(s))
        if not n: print(name, 'no live story consoles'); continue
        shots = []
        for k in range(n):
            pg = br.new_page(viewport={'width': 1440, 'height': 1000}, device_scale_factor=1)
            pg.emulate_media(media='screen', reduced_motion='reduce')
            for attempt in range(4):
                try: pg.goto(BASE + name, wait_until='load', timeout=60000); break
                except Exception:
                    if attempt == 3: raise
                    time.sleep(3)
            pg.evaluate('document.fonts.ready'); time.sleep(1.2)
            pg.evaluate(PICK, k); time.sleep(1.6)
            g = pg.evaluate(ISOLATE, k); time.sleep(.4)
            pdf = pg.pdf(width=f"{g['W']}px", height=f"{g['H']}px", print_background=True, page_ranges='1', margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
            pg.close()
            doc = pymupdf.open(stream=pdf, filetype='pdf')
            doc.rewrite_images(dpi_threshold=80, dpi_target=60, quality=70, lossy=True, lossless=True, bitonal=False, color=True, gray=True, set_to_gray=False)
            svg = doc[0].get_svg_image(text_as_path=True)
            svg = re.sub(r'(\d+\.\d{2})\d+', r'\1', svg)
            svg = re.sub(r'(<svg[^>]*>)', r'\1<defs><filter id="hs" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#102447" flood-opacity=".18"/></filter></defs><g filter="url(#hs)">', svg, count=1)
            svg = svg.replace('</svg>', '</g></svg>')
            file = f'{pathlib.Path(name).stem}-story-{k + 1}.svg'
            (out / file).write_text(svg, encoding='utf-8')
            shots.append((file, g))
            print(name, k + 1, f"{g['W']}x{g['H']}", f'{len(svg)/1024:.0f} KB', 'raster:', svg.count('<image'), '|', g['step'], '|', g['card'], flush=True)
        s = p.read_text(encoding='utf-8')
        for (a, b), (file, g) in reversed(list(zip(blocks(s), shots))):
            old = s[a:b]
            (src / file.replace('.svg', '.html')).write_text(old, encoding='utf-8')
            what = g['card'] or g['step'] or 'Lepide console'
            alt = f"Screenshot of the Lepide console: {what}" + (f" ({g['step'].rstrip('.')})" if g['step'] and g['step'] != what else '')
            bw, bh = g['bw'], g['bh']
            img = (f'<figure class="au-shot st-shot"><img src="assets/shots/{file}?v={VER}" alt="{H.escape(alt, quote=True)}" width="{g["W"]}" height="{g["H"]}" decoding="async"'
                   f' style="--sw:{g["W"]/bw:.4f};--sl:{g["l"]/bw:.4f};--st:{g["t"]/bw:.4f};--sb:{(g["H"]-bh-g["t"])/bw:.4f}"></figure>')
            s = s[:a] + '<div class="cx">' + img + '</div>' + s[b:]
            meta[file] = {'page': name, 'alt': alt, **{q: (round(v, 1) if isinstance(v, float) else v) for q, v in g.items() if q in ('W', 'H', 'bw', 'bh', 'l', 't')}}
        p.write_text(s, encoding='utf-8')
        meta_f.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding='utf-8')
    br.close()
print('done')
