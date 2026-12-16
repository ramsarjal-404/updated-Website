/* Coverage pages: one script for every platform page. Each page carries its own content in
   <script type="application/json" id="cvData"> (the "what we audit" tabs, their console scenes and the FAQ).
   Scroll reveals, the hero art and the platform list come from suite.js. All console data is illustrative. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const ic = n => `<svg class="ic" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const raw = $('#cvData'); if (!raw) return;
  const D = JSON.parse(raw.textContent);

  // ---------- capabilities: the agentless/agent switch flips on its own ----------
  const mode = $('.cb-mode');
  if (mode) {
    let t = 0;
    const tick = () => { if (!motionOn()) return; mode.classList.toggle('flip'); $$('span', mode).forEach((s, i) => s.classList.toggle('on', mode.classList.contains('flip') ? i === 1 : i === 0)); };
    const start = () => { if (!t) t = setInterval(tick, 2600); }, stop = () => { clearInterval(t); t = 0; };
    if ('IntersectionObserver' in window) new IntersectionObserver(es => (es[0].isIntersecting ? start() : stop())).observe(mode); else start();
  }

  // ---------- level up: a spotlight that follows the pointer ----------
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) $$('.lu-c').forEach(c => c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect(); c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }));

  // ---------- what we audit: a vertical accordion; the points are in the HTML, the open topic gets its console scene ----------
  const items = $$('.wa-item');
  let scene = null, timer = 0;
  const SC = {
    events: s => {
      const rows = s.rows.map(r => `<div class="ws-row"><time>${esc(r[0])}</time><span><b>${esc(r[1])}</b><small>${esc(r[2])}</small></span><span class="cx-chip">${esc(r[3])}</span></div>`);
      return { html: `<div class="cx-card"><div class="cx-rhead"><h4>${esc(s.title)}</h4><span class="cx-chip info sp">Live</span></div><div id="wsFeed">${rows.slice(0, 5).join('')}</div></div>`,
        run: () => { let k = 5; timer = setInterval(() => { const f = $('#wsFeed'); if (!f) return; f.insertAdjacentHTML('afterbegin', rows[k % rows.length].replace('ws-row', 'ws-row new')); k++; while (f.children.length > 5) f.lastElementChild.remove(); }, 1800); } };
    },
    state: s => ({ html: `<div class="cx-card"><div class="cx-rhead"><h4>${esc(s.title)}</h4><span class="cx-chip info sp" id="wsWhen">Today</span></div>
        <div class="ws-kpis">${s.kpis.map(k => `<div class="ws-kpi"><small>${esc(k[0])}</small><b class="${k[2] ? 'hi' : ''}" data-v="${k[1]}" data-o="${k[3] || k[1]}">${k[1]}</b></div>`).join('')}</div>
        <label class="ws-snap">Report date: <b id="wsDate">today</b><input type="range" min="0" max="3" value="3" id="wsRange" aria-label="Report date"></label></div>`,
      run: () => {
        const dates = ['6 months ago', '3 months ago', 'last month', 'today'];
        $('#wsRange').addEventListener('input', e => {
          const v = +e.target.value; $('#wsDate').textContent = dates[v]; $('#wsWhen').textContent = v === 3 ? 'Today' : 'Snapshot';
          $$('.ws-kpi b', scene).forEach(b => { const a = +b.dataset.o, z = +b.dataset.v; b.textContent = Math.round(a + (z - a) * v / 3); });
        });
      } }),
    behavior: s => ({ html: `<div class="cx-card"><div class="cx-rhead"><h4>${esc(s.title)}</h4><span class="cx-chip hi sp">Lockout</span></div>
        ${s.rows.map(r => `<div class="ws-row"><time>${esc(r[0])}</time><span><b>${esc(r[1])}</b><small>${esc(r[2])}</small></span><span class="cx-chip ${r[3] === 'Failed' ? 'hi' : 'ok'}">${esc(r[3])}</span></div>`).join('')}
        <div class="ws-lock" id="wsLock"><i>${ic('lock')}</i><span><b>${esc(s.lock[0])}</b><small>${esc(s.lock[1])}</small></span><button class="cx-btn sm pri" type="button" id="wsUnlock">${ic('key')}Unlock</button></div></div>`,
      run: () => { $('#wsUnlock').addEventListener('click', e => { const l = $('#wsLock'); l.classList.add('ok'); $('i', l).innerHTML = ic('check'); $('small', l).textContent = 'Unlocked just now'; e.currentTarget.remove(); }); } }),
    diff: s => ({ html: `<div class="cx-card"><div class="cx-rhead"><h4>${esc(s.title)}</h4><span class="cx-chip info sp">Compare</span></div>
        <div class="ws-diff"><div><h5>${esc(s.left)}</h5>${s.a.map(r => `<p class="${r[1] === 'del' ? 'del' : r[1] === 'mod' ? 'mod' : ''}">${esc(r[0])}</p>`).join('')}</div><div><h5>${esc(s.right)}</h5>${s.b.map(r => `<p class="${r[1] || ''}">${esc(r[0])}</p>`).join('')}</div></div></div>`, run: () => {} })
  };
  // open topic i (or close everything with i = -1); only the open topic carries a live scene, so the scene ids stay unique
  const show = i => {
    clearInterval(timer); timer = 0; scene = null;
    items.forEach((it, k) => {
      const open = k === i, btn = $('.wa-h button', it), body = $('.wa-body', it);
      it.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); body.hidden = !open;
      const sc = $('.wa-scene', it), pts = $('.wa-pts', it), shot = $('.au-shot', it);   // a still screenshot (tools/stage_svg.py) replaces the live scene
      if (!open) { if (sc) sc.innerHTML = ''; return; }
      if (sc) { const tab = D.tabs[k], s = SC[tab.scene.type](tab.scene); scene = sc; sc.innerHTML = s.html; s.run(); }
      [pts, sc || shot].filter(Boolean).forEach(el => { el.classList.remove('in'); void el.offsetWidth; el.classList.add('in'); });
    });
  };
  items.forEach((it, i) => $('.wa-h button', it).addEventListener('click', () => show(it.classList.contains('open') ? -1 : i)));
  if (items.length) show(0);

  // ---------- FAQ (questions and answers from the live page) ----------
  const fq = $('#cvFaq');
  if (fq && D.faq) {
    if (!fq.querySelector('.fq-i')) fq.innerHTML = D.faq.map(([q, a], i) => `<div class="fq-i${i === 0 ? ' open' : ''}"><h3 style="margin:0"><button class="fq-q" type="button" aria-expanded="${i === 0}" aria-controls="cfA${i}" id="cfQ${i}">${esc(q)}<span class="fq-pm" aria-hidden="true"></span></button></h3><div class="fq-a" id="cfA${i}" role="region" aria-labelledby="cfQ${i}"><div><p>${esc(a)}</p></div></div></div>`).join('');
    fq.addEventListener('click', e => {
      const b = e.target.closest('.fq-q'); if (!b) return;
      const it = b.closest('.fq-i'), open = !it.classList.contains('open');
      $$('.fq-i.open', fq).forEach(o => { if (o !== it) { o.classList.remove('open'); $('.fq-q', o).setAttribute('aria-expanded', 'false'); } });
      it.classList.toggle('open', open); b.setAttribute('aria-expanded', String(open));
    });
  }
})();
