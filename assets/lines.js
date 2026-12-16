/* The Lepide line system: the layout grid made visible, like a technical drawing, on structured blocks only.
   Full-bleed hairlines, dashed dividers and + marks where lines cross. Not on FAQs or the closing CTA.
   Lines fade in as a block scrolls into view and never move after that. On phones only the hairlines stay.
   Styles: the "line system" block in assets/site.css (inline on the homepage). */
(() => {
  const el = (cls, css, p) => { const d = document.createElement('i'); d.className = cls; Object.assign(d.style, css); p.appendChild(d); return d; };
  const px = (v) => Math.round(v) + 'px';
  const hosts = new Set();
  function layer(host) {
    let L = host.querySelector(':scope > .ln-layer');
    if (!L) { L = document.createElement('div'); L.className = 'ln-layer'; L.setAttribute('aria-hidden', 'true'); host.prepend(L); host.classList.add('ln-host'); if (getComputedStyle(host).position === 'static') host.style.position = 'relative'; hosts.add(host); }
    L.textContent = ''; return L;
  }
  const narrow = () => innerWidth < 760;
  // an open grid: hairlines above and below, dashed dividers between items in each row, + where lines cross
  function grid(host, items, bleed) {
    if (!host || !items.length) return; const L = layer(host), hr = host.getBoundingClientRect(), H = hr.height;
    const x0 = bleed ? -hr.left : 0, x1 = bleed ? document.documentElement.clientWidth - 1 - hr.left : hr.width;
    el('ln-h solid', { left: px(x0), width: px(x1 - x0), top: '0' }, L); el('ln-h solid', { left: px(x0), width: px(x1 - x0), top: px(H - 1) }, L);
    if (narrow()) return;
    const rows = {}; items.forEach((it) => { const r = it.getBoundingClientRect(); (rows[Math.round(r.top)] ||= []).push(r); });
    const keys = Object.keys(rows).map(Number).sort((a, b) => a - b);
    keys.forEach((k, ri) => {
      const rs = rows[k].sort((a, b) => a.left - b.left), prevB = ri ? Math.max(...rows[keys[ri - 1]].map((r) => r.bottom)) : 0;
      const top = ri === 0 ? 0 : (prevB + k) / 2 - hr.top, nextT = keys[ri + 1], bot = nextT == null ? H : (Math.max(...rs.map((r) => r.bottom)) + nextT) / 2 - hr.top;
      if (ri > 0) el('ln-h', { left: '0', width: px(hr.width), top: px(top) }, L);
      for (let i = 1; i < rs.length; i++) { const x = (rs[i - 1].right + rs[i].left) / 2 - hr.left; el('ln-v', { left: px(x), top: px(top), height: px(bot - top) }, L); el('ln-plus', { left: px(x), top: px(top) }, L); el('ln-plus', { left: px(x), top: px(bot) }, L); }
    });
    [[0, 0], [hr.width, 0], [0, H], [hr.width, H]].forEach(([x, y]) => el('ln-plus', { left: px(x), top: px(y) }, L));
  }
  // corner + marks only (tables keep their own dashed rules)
  function corners(host) { if (!host) return; const L = layer(host), r = host.getBoundingClientRect(); [[0, 0], [r.width, 0], [0, r.height], [r.width, r.height]].forEach(([x, y]) => el('ln-plus', { left: px(x), top: px(y) }, L)); }
  // homepage hero: faint guide lines through the globe's centre and viewfinder corners round it
  function hero(f) {
    if (!f) return; const L = layer(f), w = f.clientWidth, h = f.clientHeight, cx = w / 2, cy = h / 2, R = Math.min(w, h * 1.1) * .62 * .8, s = narrow() ? 12 : 16;
    const hl = Math.max(0, cx - R - 60); el('ln-h', { left: px(hl), width: px(Math.min(w, cx + R + 60) - hl), top: px(cy) }, L); el('ln-v', { left: px(cx), top: px(Math.max(0, cy - R - 40)), height: px(Math.min(h, 2 * R + 80)) }, L);
    [[cx - R, cy - R, 'Top', 'Left'], [cx + R - s, cy - R, 'Top', 'Right'], [cx - R, cy + R - s, 'Bottom', 'Left'], [cx + R - s, cy + R - s, 'Bottom', 'Right']].forEach(([l, t, a, b]) => { const c = el('ln-cor', { left: px(l), top: px(t), width: px(s), height: px(s) }, L); c.style['border' + a + 'Width'] = '1px'; c.style['border' + b + 'Width'] = '1px'; });
  }
  const $ = (s) => document.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  function build() {
    const st = $('#problem .stats'); if (st) grid(st, $$('.stat', st), true);
    const kp = $('.wl-kpi'); if (kp) grid(kp, $$('li', kp), false);
    hero($('#heroField'));
    $$('.au-trail-note').forEach((n) => grid(n, $$(':scope > span', n), false));
    $$('.pb-list').forEach((n) => grid(n, $$(':scope > li', n), true));
    $$('.dx-outcomes').forEach((n) => grid(n, $$(':scope > li', n), false));
    $$('.dx-cmp').forEach(corners);
    hosts.forEach((h) => io.observe(h));
  }
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { const L = e.target.querySelector(':scope > .ln-layer'); L && L.classList.add('ln-in'); } }), { threshold: .15 });
  let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(build, 120); });
  if (document.readyState === 'complete') build(); else addEventListener('load', build);
  document.fonts?.ready?.then(build);
})();
