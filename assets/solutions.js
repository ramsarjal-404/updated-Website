/* Solutions pages and Compare. Scroll reveals, hero depth and the platform list come from suite.js.
   Every console and score here is illustrative. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const ic = n => `<svg class="ic" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const fmt = n => Math.round(n).toLocaleString('en-US');
  const seen = (el, fn, opt = { threshold: .25 }) => {
    if (!('IntersectionObserver' in window)) return fn();
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.disconnect(); fn(); } }), opt); io.observe(el);
  };
  const tween = (from, to, ms, step) => {
    if (!motionOn()) return step(to);
    const t0 = performance.now();
    const f = now => { const k = Math.max(0, Math.min(1, (now - t0) / ms)), v = from + (to - from) * (1 - Math.pow(1 - k, 3)); step(v); if (k < 1) requestAnimationFrame(f); };
    requestAnimationFrame(f);
  };

  // ---------- hero: the risk score falls as each finding is fixed, then the alert card lands ----------
  const ring = $('.sp-ring');
  if (ring) {
    const items = $$('.sp-list li'), b = $('b', ring), fg = $('.fg', ring), pc = $('.sp-pc'), bar = $('.sp-prog i'), alert = $('.sp-alert');
    const A = +ring.dataset.a, B = +ring.dataset.b, n = items.length;
    let score = A, timers = [];
    const paint = v => { score = v; b.textContent = Math.round(v); fg.style.setProperty('--v', v.toFixed(1)); ring.classList.toggle('warn', v <= 60 && v > 35); ring.classList.toggle('ok', v <= 35); };
    const fix = i => {
      const li = items[i], c = $('.sp-n', li);
      li.classList.add('done'); $('.sp-st', li).textContent = 'Fixed';
      tween(+c.dataset.a, +c.dataset.b, 700, v => { c.textContent = fmt(v); });
      tween(score, A - (A - B) * (i + 1) / n, 800, paint);
      pc.textContent = `${i + 1} of ${n} fixed`; bar.style.setProperty('--p', `${(i + 1) / n * 100}%`);
    };
    const reset = () => {
      items.forEach(li => { li.classList.remove('done'); $('.sp-st', li).textContent = 'Open'; const c = $('.sp-n', li); c.textContent = fmt(+c.dataset.a); });
      paint(A); pc.textContent = `0 of ${n} fixed`; bar.style.setProperty('--p', '0%'); alert.classList.remove('show');
    };
    const play = () => {
      timers.forEach(clearTimeout); timers = []; reset();
      items.forEach((_, i) => timers.push(setTimeout(() => fix(i), 1100 + i * 1150)));
      timers.push(setTimeout(() => alert.classList.add('show'), 1100 + n * 1150));
      timers.push(setTimeout(play, 1100 + n * 1150 + 7000));   // replays while the hero is on screen
    };
    if (!motionOn()) { items.forEach((_, i) => fix(i)); alert.classList.add('show'); }
    else if ('IntersectionObserver' in window) new IntersectionObserver(es => { if (es[0].isIntersecting) play(); else { timers.forEach(clearTimeout); timers = []; } }).observe(ring);
    else play();
  }

  // ---------- scenes: what each console does once it is shown ----------
  function run(card, bag) {
    if (!card) return;
    const ty = card.dataset.sc, later = (fn, ms) => bag.push(setTimeout(fn, ms));
    if (ty === 'events' && motionOn()) {
      const feed = $('.sc-feed', card);
      bag.push(setInterval(() => { const last = feed.lastElementChild; last.classList.remove('new'); void last.offsetWidth; last.classList.add('new'); feed.prepend(last); }, 1900));
    }
    if (ty === 'state') {
      const dates = ['6 months ago', '3 months ago', 'last month', 'today'];
      $('input', card).addEventListener('input', e => {
        const v = +e.target.value; $('.sc-date', card).textContent = dates[v]; $('.cx-chip', card).textContent = v === 3 ? 'Today' : 'Snapshot';
        $$('.ws-kpi b', card).forEach(x => { const a = +x.dataset.o, z = +x.dataset.v; x.textContent = Math.round(a + (z - a) * v / 3); });
      });
    }
    if (ty === 'alert') {
      const st = $$('.sc-steps li', card);
      if (!motionOn()) st.forEach(li => li.classList.add('ok'));
      else st.forEach((li, i) => later(() => li.classList.add('ok'), 600 + i * 750));
    }
    if (ty === 'behavior' || ty === 'fix' || ty === 'report') {
      const btn = $('.sc-act', card);
      btn.addEventListener('click', () => {
        btn.disabled = true;
        if (ty === 'fix') {
          const rows = $$('.sc-fx', card);
          rows.forEach((r, i) => later(() => { r.classList.add('gone'); $('.cx-chip', r).textContent = btn.dataset.done; }, motionOn() ? i * 260 : 0));
          later(() => { btn.innerHTML = `${ic('check')}Done`; $('.sc-msg', card).textContent = `${rows.length} permissions removed`; const c = $('.cx-rhead .cx-chip', card); c.textContent = 'Least privilege'; c.className = 'cx-chip ok sp'; }, motionOn() ? rows.length * 260 : 0);
        } else if (ty === 'behavior') {
          const l = $('.ws-lock', card), s = $('small', l); l.classList.add('ok'); $('i', l).innerHTML = ic('check'); if (s.dataset.after) s.textContent = s.dataset.after; btn.remove();
        } else { btn.innerHTML = `${ic('check')}${btn.dataset.done}`; }
      });
    }
  }

  // ---------- how Lepide helps: the console beside the steps follows the step in view ----------
  const wide = matchMedia('(min-width: 1001px)');
  $$('.st').forEach(st => {
    const items = $$('.st-i', st), view = $('.st-view', st), count = $('.st-count b', st), list = $('.st-items', st);
    let cur = -1, bag = [];
    const clear = () => { bag.forEach(x => { clearTimeout(x); clearInterval(x); }); bag = []; };
    const show = i => {
      if (i === cur) return; cur = i; clear();
      items.forEach((it, k) => it.classList.toggle('on', k === i));
      view.innerHTML = $('.st-scene .cx', items[i]).innerHTML;
      view.classList.remove('in'); void view.offsetWidth; view.classList.add('in');
      count.textContent = String(i + 1).padStart(2, '0');
      list.style.setProperty('--fill', `${(i + 1) / items.length * 100}%`);
      run($('.cx-card', view), bag);
    };
    const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => {
      if (!wide.matches) return;
      const hit = es.filter(e => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top)[0];
      if (hit) show(items.indexOf(hit.target));
    }, { rootMargin: '-42% 0px -48% 0px' }) : null;
    items.forEach((it, i) => it.addEventListener('click', e => { if (wide.matches && !e.target.closest('a')) show(i); }));
    // narrow screens keep each console under its own step and start it when it scrolls in
    items.forEach(it => { const sc = $('.st-scene .cx', it); seen(sc, () => { if (!wide.matches) { sc.classList.add('in'); run($('.cx-card', sc), []); } }); });
    document.documentElement.classList.add('st-js');
    if (io) items.forEach(it => io.observe(it));
    show(0);
  });

  // ---------- spotlight console ----------
  $$('.sc-live').forEach(c => seen(c, () => { c.classList.add('in'); run($('.cx-card', c), []); }));

  // ---------- who it helps: a spotlight that follows the pointer ----------
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) $$('.lu-c').forEach(c => c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect(); c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }));

  // ---------- Compare: the other platform's name rolls, the five dimensions fill ----------
  const roll = $('.vs-roll');
  if (roll) {
    const names = $$('span', roll), dims = $('.vs-dims');
    let k = 0, t = 0;
    const next = () => {
      roll.classList.add('go');
      const a = names[k]; k = (k + 1) % names.length; const b = names[k];
      a.classList.remove('on'); a.classList.add('out'); b.classList.remove('out'); b.classList.add('on');
      setTimeout(() => a.classList.remove('out'), 520);
      dims.classList.remove('scan'); void dims.offsetWidth; dims.classList.add('scan');
    };
    names[0].classList.add('on'); dims.classList.add('scan');
    const start = () => { if (!t && motionOn()) t = setInterval(next, 2400); }, stop = () => { clearInterval(t); t = 0; };
    if ('IntersectionObserver' in window) new IntersectionObserver(es => (es[0].isIntersecting ? start() : stop())).observe(roll); else start();
  }

  // ---------- FAQ (questions and answers from the live page) ----------
  const raw = $('#slData'), fq = $('#cvFaq');
  const D = raw ? JSON.parse(raw.textContent) : {};
  if (fq && D.faq && D.faq.length) {
    const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    if (!fq.querySelector('.fq-i')) fq.innerHTML = D.faq.map(([q, a], i) => `<div class="fq-i${i === 0 ? ' open' : ''}"><h3 style="margin:0"><button class="fq-q" type="button" aria-expanded="${i === 0}" aria-controls="cfA${i}" id="cfQ${i}">${esc(q)}<span class="fq-pm" aria-hidden="true"></span></button></h3><div class="fq-a" id="cfA${i}" role="region" aria-labelledby="cfQ${i}"><div><p>${esc(a)}</p></div></div></div>`).join('');
    fq.addEventListener('click', e => {
      const b = e.target.closest('.fq-q'); if (!b) return;
      const it = b.closest('.fq-i'), open = !it.classList.contains('open');
      $$('.fq-i.open', fq).forEach(o => { if (o !== it) { o.classList.remove('open'); $('.fq-q', o).setAttribute('aria-expanded', 'false'); } });
      it.classList.toggle('open', open); b.setAttribute('aria-expanded', String(open));
    });
  }
})();
