"""Feature visuals as still SVG screenshots (review deck, module page: "These should be detailed accurate screenshots of
the product. No need for these to be interactive.").

Each feature section's interactive mock-up (<div class="au-stage ...">) becomes one <figure class="au-shot"><img src="...svg">.
Same method as tools/hero_svg.py: headless Chrome renders the page with reduced motion (the complete still frame),
the visual is lifted out on its own, printed to a vector PDF, and PyMuPDF turns it into an SVG with outlined text.
The image is placed so the visual's own box lands exactly where the HTML was. The original HTML is kept in
tools/stage-src/ so a visual can be put back or recaptured. When Lepide sends real product screenshots, replace the
SVG files in assets/shots/ (same names) or point the <img> at the new file.

usage: python -I tools/stage_svg.py <site root> page.html [...]      (serve the site first on port 8765)
"""
import sys, pathlib, re, time, json, html as H
import pymupdf
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:8765/'
root = pathlib.Path(sys.argv[1]); pages = [a for a in sys.argv[2:] if not a.startswith('--')]
out = root / 'assets/shots'; out.mkdir(parents=True, exist_ok=True)
src = root / 'tools/stage-src'; src.mkdir(parents=True, exist_ok=True)

ISOLATE = r"""
(k) => {
  const el = document.querySelectorAll('.au-stage')[k]; if (!el) return null;
  el.scrollIntoView({block: 'center'});
  el.classList.add('is-in'); el.querySelectorAll('.au-rv').forEach(n => n.classList.add('is-in'));
  // demo-only controls (Clear, Sample text, Replay...) aren't part of the product: leave them out of the screenshot
  const DEMO = /^(clear|sample text|reset|replay|try again|run again|restart|start over|play|pause|try it)$/i;
  el.querySelectorAll('button').forEach(b => { if (DEMO.test(b.textContent.replace(/\s+/g, ' ').trim())) {
    const box = b.parentElement; const all = [...box.querySelectorAll('button')];
    (all.every(x => DEMO.test(x.textContent.replace(/\s+/g, ' ').trim())) && box !== el ? box : b).style.display = 'none'; } });
  el.querySelectorAll('textarea').forEach(t => t.style.resize = 'none');
  el.style.alignSelf = 'start'; el.style.height = 'auto';   // the frame fits what's left once the demo controls are gone
  let r = el.getBoundingClientRect(), x0 = r.left, y0 = r.top, x1 = r.right, y1 = r.bottom;
  el.querySelectorAll('*').forEach(n => { const b = n.getBoundingClientRect(); if (!b.width || !b.height) return;
    const cs = getComputedStyle(n); if (cs.visibility === 'hidden' || +cs.opacity === 0 || cs.position === 'fixed') return;
    x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); });
  const pad = 28; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad;
  const W = Math.ceil(x1 - x0), Hh = Math.ceil(y1 - y0), b0 = el.getBoundingClientRect();
  const sec = el.closest('section'), h2 = (el.closest('.wa-item') && el.closest('.wa-item').querySelector('.wa-h')) || (sec && sec.querySelector('h2'));
  const titles = [...new Set([...el.querySelectorAll('h3,h4,h5')].map(n => n.textContent.replace(/\s+/g, ' ').trim()).filter(t => t.length > 2 && t.length < 60))].slice(0, 3);
  const geo = { bw: b0.width, bh: b0.height, l: b0.left - x0, t: b0.top - y0, W, H: Hh, h2: h2 ? h2.textContent.replace(/\s+/g, ' ').trim() : '', titles };
  document.getAnimations().forEach(a => { try { a.finish(); } catch (e) { try { a.pause(); } catch (e2) {} } });
  const st = document.createElement('style');
  st.textContent = `[data-cap], [data-cap] *, [data-cap] *::before, [data-cap] *::after{box-shadow:none!important; text-shadow:none!important; filter:none!important;
    backdrop-filter:none!important; -webkit-backdrop-filter:none!important; caret-color:transparent!important}`;
  el.dataset.cap = '1'; document.head.appendChild(st);
  if (document.activeElement) document.activeElement.blur();
  el.style.cssText += `;position:fixed;left:${b0.left - x0}px;top:${b0.top - y0}px;width:${b0.width}px;height:${b0.height}px;margin:0;transform:none;opacity:1;z-index:2147483647`;
  document.querySelectorAll('body > *').forEach(n => { if (!n.contains(el)) n.style.display = 'none'; });
  let p = el.parentElement; while (p && p !== document.body) { [...p.children].forEach(c => { if (c !== el && !c.contains(el)) c.style.visibility = 'hidden'; });
    p.style.background = 'transparent'; p.style.backgroundImage = 'none'; p.style.boxShadow = 'none'; p = p.parentElement; }
  document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent';
  return geo;
}
"""

OPEN = r"""(k) => { const el = document.querySelectorAll('.au-stage')[k]; el.scrollIntoView({block: 'center'});
  if (el.getBoundingClientRect().height > 8) return;
  const item = el.closest('.wa-item, [role="tabpanel"], details'); if (!item) return;
  if (item.tagName === 'DETAILS') { item.open = true; return; }
  const b = item.querySelector('button[aria-controls]') || document.querySelector(`[aria-controls="${item.id}"]`); if (b) b.click();
  setTimeout(() => el.scrollIntoView({block: 'center'}), 400); }"""

TABS = r"""([k, j]) => { const el = document.querySelectorAll('.au-stage')[k], sec = el.closest('section');
  const tl = sec && [...sec.querySelectorAll('[role=tablist]')].find(t => !el.contains(t) && !t.closest('.au-stage'));
  if (!tl) return { n: 0, label: '' };
  const tabs = [...tl.querySelectorAll('[role=tab]')]; if (tabs[j]) tabs[j].click();
  return { n: tabs.length, label: tabs[j] ? tabs[j].textContent.replace(/\s+/g, ' ').trim() : '' }; }"""

def stages(s):
    """(start, end) of each <div class="au-stage ...">, balancing nested divs."""
    res = []
    for o in re.finditer(r'<div class="au-stage\b[^"]*"[^>]*>', s):
        depth = 0
        for t in re.finditer(r'<(/?)div\b[^>]*>', s[o.start():]):
            depth += -1 if t.group(1) else 1
            if depth == 0: res.append((o.start(), o.start() + t.end())); break
    return res

VER = str(int(time.time()) % 1000000)
meta_f = out / 'shots.json'; meta = json.loads(meta_f.read_text(encoding='utf-8')) if meta_f.exists() else {}
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    for name in pages:
        p = root / name; s = p.read_text(encoding='utf-8')
        if '--redo' in sys.argv:                      # put the saved HTML visuals back first, then capture again
            def back(m):
                f = re.search(r'assets/shots/([^"?]+?)[a-j]?\.svg', m.group(0)).group(1)
                return (src / (f + '.html')).read_text(encoding='utf-8')
            s = re.sub(r'<figure class="au-shot .*?</figure>', back, s, flags=re.S); p.write_text(s, encoding='utf-8')
        n = len(stages(s))
        if not n: print(name, 'no interactive visuals left'); continue
        shots = []
        for k in range(n):
          # a visual switched by tabs beside it (Auditor: "Sample change reports", "IT operations tasks"): one screenshot per tab
          ntab = 0; caps = []
          for j in range(64):
            if j and j >= ntab: break
            pg = br.new_page(viewport={'width': 1440, 'height': 1000}, device_scale_factor=1)
            pg.emulate_media(media='screen', reduced_motion='reduce')
            for attempt in range(4):
                try: pg.goto(BASE + name, wait_until='load', timeout=60000); break
                except Exception as e:
                    if attempt == 3: raise
                    time.sleep(3)
            pg.evaluate('document.fonts.ready'); time.sleep(1.5)
            # a visual inside a closed tab or accordion item ("What we audit"): open that item first
            pg.evaluate(OPEN, k); time.sleep(1.2)
            tl = pg.evaluate(TABS, [k, j]); ntab = tl['n']; time.sleep(1.4)
            g = pg.evaluate(ISOLATE, k); time.sleep(.4)
            pdf = pg.pdf(width=f"{g['W']}px", height=f"{g['H']}px", print_background=True, page_ranges='1', margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
            pg.close()
            doc = pymupdf.open(stream=pdf, filetype='pdf')
            doc.rewrite_images(dpi_threshold=80, dpi_target=60, quality=70, lossy=True, lossless=True, bitonal=False, color=True, gray=True, set_to_gray=False)
            svg = doc[0].get_svg_image(text_as_path=True)
            svg = re.sub(r'(\d+\.\d{2})\d+', r'\1', svg)
            svg = re.sub(r'(<svg[^>]*>)', r'\1<defs><filter id="hs" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#102447" flood-opacity=".22"/></filter></defs><g filter="url(#hs)">', svg, count=1)
            svg = svg.replace('</svg>', '</g></svg>')
            file = f'{pathlib.Path(name).stem}-{k + 1}{"abcdefghij"[j] if ntab > 1 else ""}.svg'
            (out / file).write_text(svg, encoding='utf-8')
            caps.append((file, g, tl['label']))
            print(name, k + 1, tl['label'], f"{g['W']}x{g['H']}", f'{len(svg)/1024:.0f} KB', 'raster:', svg.count('<image'), '|', g['h2'], '|', '; '.join(g['titles']), flush=True)
          shots.append(caps)
        # swap, last first so earlier offsets stay valid
        s = p.read_text(encoding='utf-8')
        for idx, ((a, b), caps) in reversed(list(enumerate(zip(stages(s), shots)))):
            old = s[a:b]
            (src / f'{pathlib.Path(name).stem}-{idx + 1}.html').write_text(old, encoding='utf-8')
            cls = ' '.join(c for c in re.search(r'class="([^"]*)"', old).group(1).split() if c not in ('au-stage', 'is-in'))
            style = re.search(r'style="([^"]*)"', old.split('>', 1)[0])
            imgs = []
            for j, (file, g, label) in enumerate(caps):
                what = g['h2'].rstrip('.') or 'Feature'
                alt = f"Screenshot of the Lepide console: {what}" + (f" ({', '.join(g['titles'])})" if g['titles'] else '')
                bw, bh = g['bw'], g['bh']
                imgs.append(f'<img src="assets/shots/{file}?v={VER}" alt="{H.escape(alt, quote=True)}" width="{g["W"]}" height="{g["H"]}" loading="lazy" decoding="async"'
                            f' style="--sw:{g["W"]/bw:.4f};--sl:{g["l"]/bw:.4f};--st:{g["t"]/bw:.4f};--sb:{(g["H"]-bh-g["t"])/bw:.4f}"{" hidden" if j else ""}>')
                meta[file] = {'page': name, 'alt': alt, 'tab': label, **{q: (round(v, 1) if isinstance(v, float) else v) for q, v in g.items() if q in ('W', 'H', 'bw', 'bh', 'l', 't')}}
            tabs = ' data-tabs' if len(caps) > 1 else ''
            fig = f'<figure class="au-shot {cls}"{tabs}{f" style=\"{style.group(1)}\"" if style else ""}>{"".join(imgs)}</figure>'
            s = s[:a] + fig + s[b:]
        p.write_text(s, encoding='utf-8')
        meta_f.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding='utf-8')
    br.close()

css = root / 'assets/auditor.css'; c = css.read_text(encoding='utf-8')
if '.au-shot img' not in c:
    c += '''
/* feature visuals as still screenshots (tools/stage_svg.py): the image is a little larger than the visual's box
   (room for its shadow), so it is pulled out by that margin and the visual lands exactly where the HTML was */
.au-shot{margin:0; min-width:0}
.au-shot img[hidden]{display:none}
.au-shot img{display:block; width:calc(var(--sw) * 100%); max-width:none; height:auto; margin:calc(var(--st) * -100%) 0 calc(var(--sb) * -100%) calc(var(--sl) * -100%)}
'''
    css.write_text(c, encoding='utf-8')
print('done')
