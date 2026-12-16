/* Company, partner and legal pages (assets/company.css). Each part runs only when its markup is on the page:
   scroll reveals, the sticky jump bar and table of contents that follow the section in view, type-to-filter tiles,
   careers tabs, office clocks and the support desk status, the partner locator, and the forms. The forms are a
   concept: they validate as you type and end on a confirmation, but send nothing anywhere. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const norm = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

  // ---------- reveal on scroll ----------
  const rv = $$('.co-rv');
  if (rv.length) {
    if (!('IntersectionObserver' in window) || !motionOn()) rv.forEach(el => el.classList.add('in'));
    else {
      const io = new IntersectionObserver(es => es.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      rv.forEach(el => io.observe(el));
    }
  }

  // ---------- scrollspy for the jump bar and the table of contents ----------
  const spy = (links, onChange) => {
    const pairs = links.map(a => [a, document.getElementById(decodeURIComponent(a.hash.slice(1)))]).filter(p => p[1]);
    if (!pairs.length) return;
    let cur = null;
    const update = () => {
      const line = innerHeight * 0.32;
      let pick = pairs[0];
      for (const p of pairs) {
        if (p[1].hidden || p[1].offsetParent === null) continue;
        if (p[1].getBoundingClientRect().top - line <= 0) pick = p;
      }
      if (pick !== cur) {
        cur = pick;
        pairs.forEach(([a]) => a.classList.toggle('on', a === pick[0]));
        if (onChange) onChange(pick[0]);
      }
    };
    let raf = 0;
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; update(); }); }, { passive: true });
    addEventListener('resize', update);
    update();
  };
  const jump = $('.co-jump nav');
  if (jump) spy($$('a[href^="#"]', jump), a => {
    // keep the active chip visible on narrow screens
    const l = a.offsetLeft - jump.offsetLeft, r = l + a.offsetWidth;
    if (l < jump.scrollLeft || r > jump.scrollLeft + jump.clientWidth) jump.scrollTo({ left: l - 12, behavior: motionOn() ? 'smooth' : 'auto' });
  });
  const toc = $('.co-toc');
  if (toc) {
    // phones: a bar that names the current section and opens the list (the list itself is hidden there until opened)
    const list = $('ol', toc);
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'co-toc-btn'; btn.setAttribute('aria-expanded', 'false');
    if (list) { list.id = list.id || 'tocList'; btn.setAttribute('aria-controls', list.id); }
    btn.innerHTML = '<span class="k">On this page</span><span class="cur"></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
    const h = $('h2', toc); (h || toc.firstChild) && toc.insertBefore(btn, h ? h.nextSibling : toc.firstChild);
    const cur = $('.cur', btn);
    const setOpen = on => { toc.classList.toggle('open', on); btn.setAttribute('aria-expanded', String(on)); };
    btn.addEventListener('click', () => setOpen(!toc.classList.contains('open')));
    toc.addEventListener('click', e => { if (e.target.closest('ol a')) setOpen(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && toc.classList.contains('open')) { setOpen(false); btn.focus(); } });
    document.addEventListener('click', e => { if (toc.classList.contains('open') && !toc.contains(e.target)) setOpen(false); });
    const first = $('ol a', toc); if (first) cur.textContent = first.textContent;
    spy($$('a[href^="#"]', toc), a => { cur.textContent = a.textContent; });
    const bar = $('.co-progress i', toc), doc = $('.co-prose');
    if (bar && doc) {
      const prog = () => {
        const r = doc.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, (innerHeight * 0.5 - r.top) / r.height));
        bar.style.width = (p * 100).toFixed(1) + '%';
      };
      addEventListener('scroll', prog, { passive: true }); prog();
    }
  }

  // ---------- type to filter tiles (Platforms, Use cases) ----------
  const filterIn = $('[data-filter]');
  if (filterIn) {
    const groups = $$('.co-group');
    const empty = $('.co-empty');
    const tiles = $$('.co-tiles li');
    tiles.forEach(li => { const b = $('b', li); li.dataset.name = b.textContent; li.dataset.q = norm(li.textContent); });
    const apply = () => {
      const q = norm(filterIn.value.trim());
      let total = 0;
      tiles.forEach(li => {
        const hit = !q || li.dataset.q.includes(q);
        li.hidden = !hit;
        const b = $('b', li), name = li.dataset.name;
        if (hit && q) {
          const i = norm(name).indexOf(q);
          b.innerHTML = i < 0 ? esc(name) : esc(name.slice(0, i)) + '<mark>' + esc(name.slice(i, i + q.length)) + '</mark>' + esc(name.slice(i + q.length));
        } else b.textContent = name;
      });
      groups.forEach(g => {
        const n = $$('.co-tiles li', g).filter(li => !li.hidden).length;
        total += n;
        g.hidden = n === 0;
        const c = $('.co-n', g); if (c) c.textContent = n + (n === 1 ? ' item' : ' items');
        const chip = jump && $(`a[href="#${g.id}"] small`, jump); if (chip) chip.textContent = n;
        const link = jump && $(`a[href="#${g.id}"]`, jump); if (link) link.hidden = n === 0;
      });
      if (empty) { empty.classList.toggle('on', total === 0); $('b', empty).textContent = filterIn.value.trim(); }
    };
    filterIn.addEventListener('input', apply);
    filterIn.addEventListener('keydown', e => { if (e.key === 'Escape') { filterIn.value = ''; apply(); } });
  }

  // ---------- careers tabs ----------
  const tabs = $('.co-tabs[role="tablist"]');
  if (tabs) {
    const btns = $$('button', tabs), jobs = $$('.co-jobs li');
    const show = btn => {
      btns.forEach(b => { const on = b === btn; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; });
      const f = btn.dataset.dept;
      jobs.forEach(li => { li.hidden = f !== 'all' && li.dataset.dept !== f; });
    };
    btns.forEach(b => b.addEventListener('click', () => show(b)));
    tabs.addEventListener('keydown', e => {
      const i = btns.indexOf(document.activeElement); if (i < 0) return;
      let n = null;
      if (e.key === 'ArrowRight') n = btns[(i + 1) % btns.length];
      if (e.key === 'ArrowLeft') n = btns[(i - 1 + btns.length) % btns.length];
      if (n) { e.preventDefault(); n.focus(); show(n); }
    });
  }

  // ---------- local clocks (offices, job locations) and the support desk status ----------
  const clocks = $$('[data-tz]');
  const desk = $$('[data-desk]');
  if (clocks.length || desk.length) {
    const fmt = {};
    const tick = () => {
      const now = new Date();
      clocks.forEach(el => {
        const tz = el.dataset.tz;
        try {
          fmt[tz] = fmt[tz] || new Intl.DateTimeFormat('en-GB', { timeZone: tz, hour: '2-digit', minute: '2-digit', hour12: false });
          const t = fmt[tz].format(now);
          const out = $('.t', el) || el;
          if (out.textContent !== t) out.textContent = t;
        } catch (e) { /* unknown zone: leave the static text */ }
      });
      // the 24x5 desk runs Monday to Friday, UK time
      desk.forEach(el => {
        let day = 1;
        try { day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/London', weekday: 'short' }).format(now)); } catch (e) {}
        const open = day >= 1 && day <= 5;
        const dot = $('.dot', el), txt = $('.s', el);
        if (dot) dot.className = 'dot ' + (open ? 'live' : 'off');
        if (txt) txt.textContent = open ? 'Desk open now' : 'Back on Monday';
      });
    };
    tick(); setInterval(tick, 15000);
  }

  // ---------- forms ----------
  const COUNTRIES = window.LP_COUNTRIES || [];
  $$('select[data-countries]').forEach(sel => {
    const frag = document.createDocumentFragment();
    COUNTRIES.forEach(c => { const o = document.createElement('option'); o.textContent = c; frag.appendChild(o); });
    sel.appendChild(frag);
    // default to the browser's region when it is in the list
    try {
      const region = new Intl.Locale(navigator.language).maximize().region;
      const name = region && new Intl.DisplayNames(['en'], { type: 'region' }).of(region);
      const alias = { 'United States': 'United States', 'United Kingdom': 'United Kingdom', 'Türkiye': 'Turkey', 'Czechia': 'Czech Republic' };
      const want = alias[name] || name;
      const hit = COUNTRIES.find(c => c === want);
      if (hit) { sel.value = hit; sel.classList.add('has'); }
    } catch (e) {}
  });

  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const FREE = /@(gmail|googlemail|yahoo|hotmail|outlook|live|icloud|aol|proton|protonmail|gmx|mail)\./i;
  // the field's own label, as words for a sentence: "Company Name*" -> "company name", "Phone No.*" -> "phone number"
  const fieldName = el => {
    const lab = el.id && document.querySelector(`label[for="${el.id}"]`);
    let t = (lab ? lab.textContent : el.name || 'this field').replace(/\*/g, '').trim();
    t = t.replace(/^No\. of /i, 'number of ').replace(/Phone No\.?$/i, 'phone number').replace(/Email ID$/i, 'email');
    return t.split(/\s+/).map(w => (/^[A-Z][a-z]+$/.test(w) ? w.toLowerCase() : w)).join(' ');
  };
  const whose = n => (/^(partner|end user|details|description|competitors)/i.test(n) ? 'the ' : 'your ');
  const check = (f, show) => {
    const el = $('input, select, textarea', f);
    if (!el) return true;
    const v = el.value.trim(), n = fieldName(el), w = whose(n);
    let msg = '';
    if (el.required && !v) msg = /\?$/.test(n) ? `Answer "${n.charAt(0).toUpperCase() + n.slice(1)}"` + '.' : el.tagName === 'SELECT' ? `Choose ${w}${n}.` : `Enter ${w}${n}.`;
    else if (v && el.type === 'email' && !EMAIL.test(v)) msg = `Enter ${w}${n} in the format name@company.com.`;
    else if (v && el.type === 'email' && el.dataset.business !== undefined && FREE.test(v)) msg = 'Enter your work email. Personal addresses such as Gmail are not accepted.';
    else if (v && el.type === 'tel' && v.replace(/\D/g, '').length < 6) msg = `Enter ${w}${n} with at least 6 digits.`;
    else if (v && el.minLength > 0 && v.length < el.minLength) msg = `Add a little more detail to ${w}${n} (at least ${el.minLength} characters).`;
    f.classList.toggle('ok', !msg && !!v);
    if (show || f.classList.contains('bad')) {
      f.classList.toggle('bad', !!msg);
      const em = $('em', f); if (em) em.textContent = msg;
      el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    }
    return !msg;
  };
  const checkChips = (fs, show) => {
    const ok = !!$('input:checked', fs);
    if (show || fs.classList.contains('bad')) {
      fs.classList.toggle('bad', !ok);
      const lg = $('legend', fs), n = lg ? lg.textContent.replace(/\*/g, '').trim().toLowerCase() : 'one option';
      const em = $('em', fs); if (em) em.textContent = ok ? '' : `Choose ${whose(n)}${n}.`;
    }
    return ok;
  };
  // the summary at the top of a form: what to fix, each item jumps to its field
  const summarise = (form, bad) => {
    let sum = $('.co-sum', form);
    if (!sum) {
      sum = document.createElement('div'); sum.className = 'co-sum'; sum.setAttribute('role', 'alert'); sum.tabIndex = -1;
      const after = $('.co-req', form) || $('h2, h3', form);
      after ? after.after(sum) : form.prepend(sum);
    }
    sum.textContent = '';
    if (!bad.length) { sum.hidden = true; return; }
    const p = document.createElement('p');
    p.textContent = bad.length === 1 ? 'Fix 1 field to continue:' : `Fix ${bad.length} fields to continue:`;
    const ul = document.createElement('ul');
    bad.forEach(f => {
      const target = $('input, select, textarea', f), li = document.createElement('li'), a = document.createElement('a');
      a.href = '#' + (target.id || ''); a.textContent = $('em', f)?.textContent || 'Check this field.';
      a.addEventListener('click', ev => { ev.preventDefault(); target.focus(); });
      li.append(a); ul.append(li);
    });
    sum.append(p, ul); sum.hidden = false;
  };

  // reason chips: each choice can show a hint that points to a faster route (support line, demo booking, partner form)
  $$('form.co-form').forEach(form => {
    const hints = $$('[data-route-for]', form); if (!hints.length) return;
    form.addEventListener('change', e => {
      if (e.target.name !== 'reason') return;
      hints.forEach(h => { h.hidden = h.dataset.routeFor !== e.target.value; });
    });
  });
  $$('form.co-form').forEach(form => {
    const fields = $$('.dm-f', form), chips = $$('.dm-size[data-req]', form);
    fields.forEach(f => {
      const el = $('input, select, textarea', f); if (!el) return;
      const id = el.id + 'Err', em = $('em', f);
      if (em) { em.id = id; el.setAttribute('aria-describedby', id); }
      el.addEventListener('input', () => { if (el.tagName === 'SELECT') el.classList.toggle('has', !!el.value); check(f, false); counter(f); const sm = $('.co-sum', form); if (sm && !sm.hidden && !$('.bad', form)) sm.hidden = true; });
      el.addEventListener('change', () => { if (el.tagName === 'SELECT') el.classList.toggle('has', !!el.value); check(f, false); });
      el.addEventListener('blur', () => { if (el.value.trim()) check(f, true); });
      if (el.tagName === 'SELECT' && el.value) el.classList.add('has');
    });
    chips.forEach(fs => fs.addEventListener('change', () => checkChips(fs, true)));
    function counter(f) {
      const c = $('.co-count', f), t = $('textarea', f);
      if (c && t) c.textContent = t.value.length + (t.maxLength > 0 ? ' / ' + t.maxLength : '');
    }
    fields.forEach(counter);

    form.addEventListener('submit', e => {
      e.preventDefault();
      let first = null;
      fields.forEach(f => { if (!check(f, true) && !first) first = f; });
      chips.forEach(fs => { if (!checkChips(fs, true) && !first) first = fs; });
      const allBad = [...fields, ...chips].filter(x => x.classList.contains('bad'));
      summarise(form, allBad);
      if (first) {
        const el = $('input, select, textarea', first); if (el) el.focus({ preventScroll: true });
        first.scrollIntoView({ block: 'center', behavior: motionOn() ? 'smooth' : 'auto' });
        if (motionOn()) { first.classList.remove('shake'); void first.offsetWidth; first.classList.add('shake'); }
        return;
      }
      const go = $('button[type="submit"]', form);
      go.classList.add('busy'); go.setAttribute('aria-busy', 'true');
      setTimeout(() => {
        const done = document.getElementById(form.dataset.done);
        const name = $('[data-name]', form);
        if (done) {
          const slot = $('[data-name-out]', done);
          if (slot && name && name.value.trim()) slot.textContent = name.value.trim().split(/\s+/)[0];
          form.hidden = true; done.hidden = false; done.focus();
          done.closest('.dm-card')?.scrollIntoView({ block: 'start', behavior: motionOn() ? 'smooth' : 'auto' });
        }
      }, motionOn() ? 900 : 0);
    });
  });
  $$('[data-reset]').forEach(b => b.addEventListener('click', () => {
    const form = document.getElementById(b.dataset.reset), done = b.closest('.dm-done');
    if (!form || !done) return;
    form.reset();
    $$('.dm-f, .dm-size', form).forEach(f => f.classList.remove('ok', 'bad'));
    $$('select', form).forEach(s => s.classList.toggle('has', !!s.value));
    $('button[type="submit"]', form).classList.remove('busy');
    done.hidden = true; form.hidden = false; $('input, select, textarea', form).focus();
  }));

  // ---------- partner locator ----------
  const finder = $('#coFinder');
  if (finder && window.LP_PARTNERS) {
    const DATA = window.LP_PARTNERS;
    const list = $('#coPartners'), sel = $('#coCountry'), q = $('#coPartnerQ'), res = $('#coResult'), more = $('#coMore'), empty = $('#coNone');
    const typeBtns = $$('#coType button');
    const PAGE = 12;
    let shown = PAGE, type = 'all';
    const counts = {};
    DATA.forEach(p => { counts[p.country] = (counts[p.country] || 0) + 1; });
    Object.keys(counts).sort().forEach(c => {
      const o = document.createElement('option'); o.value = c; o.textContent = `${c} (${counts[c]})`; sel.appendChild(o);
    });
    try {
      const region = new Intl.Locale(navigator.language).maximize().region;
      const name = region && new Intl.DisplayNames(['en'], { type: 'region' }).of(region);
      const alias = { 'Türkiye': 'Turkey', 'Czechia': 'Czech Republic', 'Hong Kong SAR China': 'Hong Kong', 'Macao SAR China': 'Macau' };
      const want = alias[name] || name;
      if (want && counts[want]) sel.value = want;
    } catch (e) {}
    const I = {
      web: '<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>',
      tel: '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
      mail: '<svg aria-hidden="true" viewBox="0 0 24 24"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>'
    };
    const host = u => u.replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/\/$/, '');
    const card = (p, i) => {
      const init = p.name.replace(/[^A-Za-z0-9 ]/g, '').split(/\s+/).filter(Boolean).slice(0, 2).map(w => w[0]).join('').toUpperCase();
      const logo = p.logo ? `<img src="${esc(p.logo)}" alt="" loading="lazy" onerror="this.replaceWith(document.createTextNode('${init}'))">` : init;
      const lines = [];
      if (p.web) lines.push(`<li><a href="${esc(p.web)}" target="_blank" rel="noopener">${I.web}${esc(host(p.web))}</a></li>`);
      if (p.tel) lines.push(`<li><a href="tel:${esc(p.tel.split(/[,/]/)[0].replace(/[^\d+]/g, ''))}">${I.tel}${esc(p.tel)}</a></li>`);
      if (p.mail) lines.push(`<li><a href="mailto:${esc(p.mail)}">${I.mail}${esc(p.mail)}</a></li>`);
      return `<li style="--i:${i % PAGE}"><article class="co-partner${p.type === 'Distributor' ? ' dist' : ''}">
        <header><span class="lg">${logo}</span><div><h3>${esc(p.name)}</h3><div class="tags"><span class="tag${p.type === 'Distributor' ? ' d' : ''}">${esc(p.type)}</span><span class="tag">${esc(p.country)}</span></div></div></header>
        ${p.address ? `<address>${esc(p.address)}</address>` : ''}
        <ul>${lines.join('')}</ul></article></li>`;
    };
    const render = () => {
      const c = sel.value, t = type, s = norm(q.value.trim());
      const hits = DATA.filter(p => (!c || p.country === c) && (t === 'all' || p.type === t) &&
        (!s || norm([p.name, p.address, p.country, p.web].join(' ')).includes(s)));
      // distributors first, then resellers, then Lepide's own offices; by name within each
      const rank = t => ({ Distributor: 0, Reseller: 1 }[t] ?? 2);
      hits.sort((a, b) => rank(a.type) - rank(b.type) || a.name.localeCompare(b.name));
      list.innerHTML = hits.slice(0, shown).map(card).join('');
      const where = c ? ` in <b>${esc(c)}</b>` : ' worldwide';
      res.innerHTML = `<b>${hits.length}</b> ${hits.length === 1 ? 'partner' : 'partners'}${where}`;
      more.hidden = hits.length <= shown;
      empty.hidden = hits.length > 0;
    };
    sel.addEventListener('change', () => { shown = PAGE; render(); });
    q.addEventListener('input', () => { shown = PAGE; render(); });
    typeBtns.forEach(b => b.addEventListener('click', () => {
      type = b.dataset.type; typeBtns.forEach(x => x.setAttribute('aria-pressed', x === b)); shown = PAGE; render();
    }));
    $('button', more).addEventListener('click', () => { shown += PAGE; render(); });
    $('#coReset')?.addEventListener('click', () => { sel.value = ''; q.value = ''; type = 'all'; typeBtns.forEach(x => x.setAttribute('aria-pressed', x.dataset.type === 'all')); shown = PAGE; render(); });
    render();
  }
})();
