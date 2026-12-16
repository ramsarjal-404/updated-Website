/* Lepide Auditor page: small working copies of the product. All data is illustrative; names and report columns follow the live page's screenshots. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const root = document.documentElement;
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const syncMotion = () => root.classList.toggle('motion-on', motionOn());
  syncMotion(); addEventListener('lp-motion-change', syncMotion);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const ic = n => `<svg class="ic" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const P = 'https://www.lepide.com/imagesrd/platforms-icon/';
  const SRC = {
    ad: { n: 'Active Directory', i: P + 'ms-window.svg' }, fs: { n: 'File Server', i: P + 'server.svg' }, entra: { n: 'Entra ID', i: P + 'entra-id.svg' },
    ex: { n: 'Exchange', i: P + 'exchange.svg' }, m365: { n: 'Microsoft 365', i: P + '365.svg' }, sp: { n: 'SharePoint', i: P + 'sharepoint.svg' }
  };
  const toast = (el, msg) => { $('span', el).textContent = msg; el.classList.add('show'); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove('show'), 3200); };

  // ---------- scroll reveals ----------
  const rv = $$('.au-rv');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; e.target.classList.remove('rv-wait'); e.target.classList.add('is-in'); io.unobserve(e.target); }), { threshold: .08, rootMargin: '0px 0px -6% 0px' });
    // after load (when a refresh has restored the scroll), hide only what is still off screen, ready to fade in
    const arm = () => rv.forEach(el => { const r = el.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) { el.classList.add('is-in'); return; } el.classList.add('rv-wait'); io.observe(el); });
    if (document.readyState === 'complete') arm(); else addEventListener('load', arm, { once: true });
  } else rv.forEach(el => el.classList.add('is-in'));

  // ---------- platform list: the row you're on lights up; at rest, this page's product does ----------
  const plList = $('#plList');
  if (plList) {
    const rows = $$('.pb-row', plList), home = $('.pb-row.here', plList);
    const light = (row, active) => { rows.forEach(r => r.classList.toggle('is-on', r === row)); plList.classList.toggle('is-active', active); };
    rows.forEach(r => { r.addEventListener('pointerenter', () => light(r, true)); r.addEventListener('focus', () => light(r, true)); });
    plList.addEventListener('pointerleave', () => { if (!plList.contains(document.activeElement)) light(home, false); });
    plList.addEventListener('focusout', e => { if (!plList.contains(e.relatedTarget)) light(home, false); });
  }

  // ---------- hero art: depth on the pointer, and the failed-logons bars answer hover ----------
  const art = $('#heroArt');
  if (art) {
    const hero = art.closest('section');
    if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
      hero.addEventListener('pointermove', e => {
        if (!motionOn()) return;
        const r = hero.getBoundingClientRect();
        art.style.setProperty('--px', ((e.clientX - r.left) / r.width - .5).toFixed(3));
        art.style.setProperty('--py', ((e.clientY - r.top) / r.height - .5).toFixed(3));
      });
      hero.addEventListener('pointerleave', () => { art.style.setProperty('--px', 0); art.style.setProperty('--py', 0); });
    }
    const tip = $('#haTip'), bars = $$('#haLogons .ha-bars i');
    bars.forEach(b => b.addEventListener('pointerenter', () => {
      bars.forEach(x => x.classList.toggle('on', x === b));
      b.append(tip); tip.textContent = `${b.dataset.v} failed · ${b.dataset.d}`;
    }));
  }

  // ---------- reusable report: sortable columns, a filter per column, a real empty state ----------
  function report(el, cfg) {
    if (!el) return;   // the visual is a still screenshot now (tools/stage_svg.py)
    let sort = -1, dir = 1; const f = cfg.cols.map(() => '');
    el.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>${esc(cfg.title)}</h4><span class="cx-chip info">${esc(cfg.source)}</span><span class="cx-chip sp cnt"></span></div>
      <div class="cx-tw"><table class="cx-t"><thead><tr>${cfg.cols.map((c, i) => `<th scope="col"${cfg.w && cfg.w[i] ? ` style="width:${cfg.w[i]}"` : ''}><button type="button" data-s="${i}">${esc(c)} <em></em></button></th>`).join('')}</tr>
      <tr class="flt">${cfg.cols.map((c, i) => `<th><input data-f="${i}" type="text" placeholder="Filter" aria-label="Filter ${esc(c)}" autocomplete="off"></th>`).join('')}</tr></thead><tbody></tbody></table><div class="cx-empty" hidden></div></div>
      <div class="cx-foot"><span class="tot"></span><span class="cx-pg" aria-hidden="true"><i>1</i></span></div></div>`;
    const tb = $('tbody', el), empty = $('.cx-empty', el), cnt = $('.cnt', el), tot = $('.tot', el);
    const cellText = v => (v && v.t !== undefined ? v.t : v);
    const draw = anim => {
      let rows = cfg.rows.filter(r => r.every((v, i) => String(cellText(v)).toLowerCase().includes(f[i].toLowerCase())));
      if (sort >= 0) rows = rows.slice().sort((a, b) => String(cellText(a[sort])).localeCompare(String(cellText(b[sort])), undefined, { numeric: true }) * dir);
      tb.innerHTML = rows.map((r, ri) => `<tr class="${anim ? 'in' : ''}" style="--r:${ri}">${r.map((v, i) => `<td data-l="${esc(cfg.cols[i])}" title="${esc(cellText(v))}">${v && v.h ? v.h : esc(v)}</td>`).join('')}</tr>`).join('');
      const q = f.map((v, i) => v && `${cfg.cols[i]} "${v}"`).filter(Boolean).join(', ');
      empty.hidden = !!rows.length; empty.textContent = rows.length ? '' : `No records match ${q}.`;
      cnt.textContent = `${rows.length} record${rows.length === 1 ? '' : 's'}`;
      tot.textContent = `Total records: ${rows.length}`;
    };
    el.addEventListener('input', e => { const i = e.target.dataset.f; if (i !== undefined) { f[i] = e.target.value; draw(false); } });
    el.addEventListener('click', e => {
      const b = e.target.closest('[data-s]'); if (!b) return;
      const i = +b.dataset.s; if (sort === i) dir = -dir; else { sort = i; dir = 1; }
      $$('[data-s] em', el).forEach((m, k) => m.textContent = k === i ? (dir > 0 ? '↑' : '↓') : '');
      $$('th', el).forEach(t => t.removeAttribute('aria-sort'));
      b.parentElement.setAttribute('aria-sort', dir > 0 ? 'ascending' : 'descending');
      draw(false);
    });
    draw(true);
  }
  function tabs(list, cb) {
    const items = $$('[role=tab]', list);
    const pick = (i, focus) => { items.forEach((t, k) => { t.setAttribute('aria-selected', String(k === i)); t.tabIndex = k === i ? 0 : -1; }); if (focus) items[i].focus(); cb(i); };
    items.forEach((t, i) => {
      t.addEventListener('click', () => pick(i));
      t.addEventListener('keydown', e => {
        const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!d) return;
        e.preventDefault(); pick((i + d + items.length) % items.length, true);
      });
    });
    pick(0);
  }

  // ---------- 1 · audit trail ----------
  const app = $('#trailApp');
  if (app) {
    const EV = [
      { s: 'ad', who: 'lpde4\\Marty.Byrde', op: 'Group membership changed', obj: 'Domain Admins', path: 'lpde4.local/Users/Domain Admins', what: 'Lou.Bloom added to the group', where: 'DMD01', from: 'ROGSTRIX-SCAR', b: 'Members: 4', a: 'Members: 5 (added Lou.Bloom)', risk: 'hi' },
      { s: 'fs', who: 'lpde4\\Marty.Byrde', op: 'File copied', obj: 'Statement.csv', path: '\\\\FS01\\Finance\\Statement.csv', what: 'Copied to \\\\FS01\\Public', where: 'FS01', from: 'FIN-LT-014', b: '\\\\FS01\\Finance\\Statement.csv', a: '\\\\FS01\\Public\\Statement.csv', risk: 'med' },
      { s: 'entra', who: 'James.Robinson', op: 'User created', obj: 'svc-reporting', path: 'Entra ID/Users/svc-reporting', what: 'New cloud account created', where: 'Entra ID', from: '81.2.69.160', b: 'No account', a: 'Enabled, member of Reports-RW' },
      { s: 'fs', who: 'lpde4\\Marty.Byrde', op: 'Folder moved', obj: 'Manchester Office', path: '\\\\FS01\\Sites\\Manchester Office', what: 'Moved into the Archive share', where: 'FS01', from: 'FIN-LT-014', b: '\\\\FS01\\Sites\\Manchester Office', a: '\\\\FS01\\Archive\\Manchester Office' },
      { s: 'ex', who: 'lpde4\\Ash.Williams', op: 'Mailbox permission added', obj: 'ceo@lpde4.com', path: 'Exchange/Mailboxes/ceo', what: 'Full Access given to Ash.Williams', where: 'EXCH02', from: 'IT-WS-007', b: 'Full Access: none', a: 'Full Access: Ash.Williams', risk: 'hi' },
      { s: 'ad', who: 'lpde4\\Neal.Gamby', op: 'Organizational unit deleted', obj: 'OU=Contractors', path: 'lpde4.local/Contractors', what: 'OU and 12 child objects deleted', where: 'DMD01', from: 'IT-WS-011', b: 'OU=Contractors (12 objects)', a: 'Deleted', risk: 'hi', restore: true },
      { s: 'm365', who: 'Lee.Russell', op: 'Sharing link created', obj: 'Q3 Forecast.xlsx', path: 'OneDrive/Lee.Russell/Q3 Forecast.xlsx', what: 'Anyone-with-the-link access', where: 'Microsoft 365', from: '81.2.69.144', b: 'Shared with: Finance', a: 'Shared with: anyone with the link', risk: 'med' },
      { s: 'fs', who: 'lpde4\\Neal.Gamby', op: 'Folder created', obj: 'New Folder', path: '\\\\FS01\\Projects\\New Folder', what: 'Created in Projects', where: 'FS01', from: 'IT-WS-011', b: 'No folder', a: '\\\\FS01\\Projects\\New Folder' },
      { s: 'sp', who: 'Lou.Bloom', op: 'Document deleted', obj: 'Supplier contract.docx', path: 'SharePoint/Legal/Contracts', what: 'Sent to the recycle bin', where: 'SharePoint', from: '81.2.69.192', b: 'Legal/Contracts/Supplier contract.docx', a: 'Deleted', restore: true, risk: 'med' },
      { s: 'entra', who: 'Ash.Williams', op: 'Group created', obj: 'Contractors-Ext', path: 'Entra ID/Groups/Contractors-Ext', what: 'New security group', where: 'Entra ID', from: '81.2.69.160', b: 'No group', a: 'Security group, 3 members' },
      { s: 'ad', who: 'lpde4\\Paul.Allen', op: 'Password reset', obj: 'Kelly.Maxwell', path: 'lpde4.local/Users/Kelly.Maxwell', what: 'Password reset by an administrator', where: 'DMD01', from: 'IT-WS-004', b: 'Last set 142 days ago', a: 'Last set today' },
      { s: 'ex', who: 'lpde4\\Lou.Bloom', op: 'Forwarding rule created', obj: 'lou.bloom@lpde4.com', path: 'Exchange/Mailboxes/lou.bloom', what: 'Forwards all mail outside the company', where: 'EXCH02', from: 'SALES-LT-021', b: 'No forwarding', a: 'Forward to: external address', risk: 'hi' },
      { s: 'fs', who: 'lpde4\\Lee.Russell', op: 'File moved', obj: 'Sketch UK.txt', path: '\\\\FS01\\Design\\Sketch UK.txt', what: 'Moved to the UK folder', where: 'FS01', from: 'DES-WS-002', b: '\\\\FS01\\Design\\Sketch UK.txt', a: '\\\\FS01\\Design\\UK\\Sketch UK.txt' },
      { s: 'sp', who: 'Marty.Byrde', op: 'Permissions changed', obj: 'Board Papers', path: 'SharePoint/Exec/Board Papers', what: 'Everyone given read access', where: 'SharePoint', from: '81.2.69.144', b: 'Exec only', a: 'Everyone: Read', risk: 'hi' },
      { s: 'm365', who: 'Paul.Allen', op: 'Team member added', obj: 'Finance Team', path: 'Microsoft 365/Teams/Finance Team', what: 'Guest user added', where: 'Microsoft 365', from: '81.2.69.11', b: 'Guests: 0', a: 'Guests: 1' }
    ];
    const pad = n => String(n).padStart(2, '0');
    const stamp = d => `${pad(d.getDate())}-${pad(d.getMonth() + 1)}-${d.getFullYear()} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
    const now = Date.now(); let uid = 0;
    const SEEN = 8, live0 = EV.slice(SEEN);   // the rest arrive live
    let log = EV.slice(0, SEEN).map((e, i) => ({ ...e, id: ++uid, t: new Date(now - (i + 1) * 97000 - i * i * 21000) }));
    let src = 'all', q = '', sel = null, nextI = 0, liveOn = true, inView = false, hover = false, liveT = 0;
    const tree = $('#trTree'), rowsEl = $('#trRows'), drawer = $('#trDrawer'), emptyEl = $('#trEmpty'), toastEl = $('#trToast');
    const counts = () => { const c = { all: log.length }; log.forEach(e => c[e.s] = (c[e.s] || 0) + 1); return c; };
    tree.innerHTML = `<button type="button" data-src="all" aria-pressed="true"><span class="tile">${ic('folder')}</span>All sources <em></em></button>` + Object.entries(SRC).map(([k, v]) => `<button type="button" data-src="${k}" aria-pressed="false"><span class="tile"><img src="${v.i}" alt="" width="18" height="18"></span>${v.n} <em></em></button>`).join('');
    const visible = () => log.filter(e => (src === 'all' || e.s === src) && (!q || `${e.who} ${e.op} ${e.obj} ${e.where} ${e.what}`.toLowerCase().includes(q)));
    function draw(mode) {
      const v = visible().slice(0, app.clientWidth < 600 ? 4 : 7), c = counts();
      $$('button', tree).forEach(b => { $('em', b).textContent = c[b.dataset.src] || 0; });
      rowsEl.innerHTML = v.map((e, i) => `<tr tabindex="0" data-id="${e.id}" aria-label="${esc(e.op)}: ${esc(e.obj)}, by ${esc(e.who)}. Open details." class="${e.id === sel ? 'sel ' : ''}${mode === 'all' ? 'in ' : ''}${mode === e.id ? 'in fresh' : ''}" style="--r:${i}">
        <td data-l="When">${stamp(e.t)}</td><td data-l="Who" class="who" title="${esc(e.who)}">${esc(e.who)}</td><td data-l="Operation" title="${esc(e.op)}">${e.restored ? '<span class="cx-chip ok">Restored</span>' : e.risk ? `<span class="cx-chip ${e.risk}">${esc(e.op)}</span>` : esc(e.op)}</td>
        <td data-l="Object" title="${esc(e.obj)}"><span><img src="${SRC[e.s].i}" alt="${SRC[e.s].n}" width="16" height="16">${esc(e.obj)}</span></td></tr>`).join('');
      const tot = visible().length;
      emptyEl.hidden = !!tot;
      emptyEl.textContent = tot ? '' : (q ? `No events match "${q}".` : 'No results match your search or filters.');
      $('#trCount').textContent = `${tot} record${tot === 1 ? '' : 's'}`;
      $('#trFoot').textContent = `Total records: ${tot}`;
    }
    function openDrawer(id, focus) {
      const e = log.find(x => x.id === id); if (!e) return;
      sel = id; draw();
      drawer.innerHTML = `<div class="cx-dh"><h4>${esc(e.op)}</h4><button type="button" class="cx-x" data-close aria-label="Close details">${ic('x')}</button></div>
        <div class="cx-db"><div class="cx-w4">
          <div><small>${ic('user')}Who</small><b>${esc(e.who)}</b></div>
          <div><small>${ic('file-search')}What</small><b>${esc(e.obj)}</b><span>${esc(e.what)}</span></div>
          <div><small>${ic('clock')}When</small><b>${stamp(e.t)}</b></div>
          <div><small>${ic('server')}Where</small><b>${esc(e.where)}</b><span>From ${esc(e.from)}</span></div></div>
          <div class="cx-diff" aria-label="Before and after"><div class="b"><small>Before</small><span>${esc(e.b)}</span></div><div class="a"><small>After</small><span>${esc(e.a)}</span></div></div>
          <div><span class="cx-chip info">${esc(SRC[e.s].n)}</span> ${e.restored ? '<span class="cx-chip ok">Restored</span>' : e.risk === 'hi' ? '<span class="cx-chip hi">High risk</span>' : e.risk === 'med' ? '<span class="cx-chip med">Review</span>' : ''}</div></div>
        <div class="cx-df">${e.restore && !e.restored ? `<button type="button" class="cx-btn" data-close>Close</button><button type="button" class="cx-btn pri" data-restore="${e.id}">${ic('restore')}Restore object</button>` : `<button type="button" class="cx-btn" data-close>Close</button>`}</div>`;
      drawer.classList.add('open');
      if (focus) $('.cx-x', drawer).focus();
    }
    function closeDrawer() {
      const id = sel; sel = null; drawer.classList.remove('open'); draw();
      const row = $(`tr[data-id="${id}"]`, rowsEl); if (row) row.focus({ preventScroll: true });
    }
    rowsEl.addEventListener('click', e => { const tr = e.target.closest('tr'); if (tr) openDrawer(+tr.dataset.id); });
    rowsEl.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('tr')) { e.preventDefault(); openDrawer(+e.target.dataset.id, true); } });
    drawer.addEventListener('click', e => {
      if (e.target.closest('[data-close]')) return closeDrawer();
      const r = e.target.closest('[data-restore]');
      if (r) { const ev = log.find(x => x.id === +r.dataset.restore); ev.restored = true; openDrawer(ev.id); toast(toastEl, `${ev.obj} restored. The change is on the audit trail.`); }
    });
    drawer.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); closeDrawer(); } });
    tree.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      src = b.dataset.src;
      $$('button', tree).forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      const name = src === 'all' ? 'All environment changes' : `All ${SRC[src].n} changes`;
      $('#trName').textContent = name; $('#trCrumb').textContent = name;
      $('#trDesc').textContent = src === 'all' ? 'Shows all the changes happening across your environment.' : `Shows all the changes related to ${SRC[src].n}.`;
      if (sel) { sel = null; drawer.classList.remove('open'); }
      draw('all');
    });
    $('#trQ').addEventListener('input', e => { q = e.target.value.trim().toLowerCase(); draw(); });
    $('#trExport').addEventListener('click', () => toast(toastEl, 'In Lepide this exports the report. Nothing is exported in this demo.'));
    $('#trGen').addEventListener('click', () => { if (sel) { sel = null; drawer.classList.remove('open'); } draw('all'); toast(toastEl, `Report generated: ${visible().length} records.`); });
    // live: a new event every few seconds while the section is in view. Holding the pointer over it, or opening an event, holds the list still.
    const liveBtn = $('#trLive');
    const pushEvent = () => {
      if (!live0.length && nextI >= EV.length) nextI = 0;
      const base = EV[(SEEN + nextI++) % EV.length] || EV[0];
      const e = { ...base, id: ++uid, t: new Date(), restored: false };
      log.unshift(e); if (log.length > 40) log.pop();
      draw(e.id);
    };
    const stopLive = () => { clearInterval(liveT); liveT = 0; };
    const syncLive = () => {
      const run = liveOn && inView && !hover && !sel && motionOn();
      if (run && !liveT) liveT = setInterval(pushEvent, 3800);
      else if (!run) stopLive();
    };
    const hold = v => () => { hover = v; syncLive(); };
    const res = $('.cx-res', app);
    res.addEventListener('pointerenter', hold(true)); res.addEventListener('pointerleave', hold(false));
    res.addEventListener('focusin', hold(true)); res.addEventListener('focusout', hold(false));
    liveBtn.addEventListener('click', () => { liveOn = !liveOn; liveBtn.setAttribute('aria-pressed', String(liveOn)); $('span', liveBtn).textContent = liveOn ? 'Live' : 'Paused'; syncLive(); });
    if (!motionOn()) { liveOn = false; liveBtn.setAttribute('aria-pressed', 'false'); $('span', liveBtn).textContent = 'Paused'; }
    addEventListener('lp-motion-change', syncLive);
    new MutationObserver(syncLive).observe(drawer, { attributes: true, attributeFilter: ['class'] });
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { inView = es[0].isIntersecting; syncLive(); }, { threshold: .35 }).observe(app);
    draw('all');
  }

  // ---------- 2 · change reports (columns and rows from the live page's screenshots) ----------
  const CH = [
    { title: 'All file server interactions', source: 'File Server', cols: ['When', 'Who', 'Object name', 'Operation'], w: ['31%', '26%', '23%'], rows: [
      ['19-03-2025 12:07:00', 'lpde4\\Marty.Byrde', 'Statement.csv', 'File copied'], ['19-03-2025 12:07:12', 'lpde4\\Marty.Byrde', 'Manchester Office', 'Folder moved'], ['19-03-2025 12:07:17', 'lpde4\\Neal.Gamby', 'New Folder', 'Folder created'], ['19-03-2025 12:07:32', 'lpde4\\Lee.Russell', 'Sketch UK.txt', 'File moved'], ['19-03-2025 12:08:04', 'lpde4\\Ash.Williams', 'Payroll 2025.xlsx', 'File renamed'], ['19-03-2025 12:08:41', 'lpde4\\Lou.Bloom', 'Old Budgets', 'Folder deleted']] },
    { title: 'Failed logons', source: 'Active Directory', cols: ['Who', 'When', 'Where', 'Reason'], w: ['31%', '21%', '11%'], rows: [
      ['kelly.maxwell@lpde4.local', '16-04-2024 22:20', 'DMD01', { t: 'User name does not exist', h: '<span class="cx-chip hi">User name does not exist</span>' }], ['neal.gamby@lpde4.local', '19-04-2024 06:10', 'DMD01', { t: 'Bad password', h: '<span class="cx-chip med">Bad password</span>' }], ['neal.gamby@lpde4.local', '19-04-2024 06:10', 'DMD01', { t: 'Bad password', h: '<span class="cx-chip med">Bad password</span>' }], ['neal.gamby@lpde4.local', '16-04-2024 22:20', 'DMD01', { t: 'Expired password', h: '<span class="cx-chip">Expired password</span>' }], ['paul.allen@lpde4.local', '20-04-2024 08:02', 'DMD02', { t: 'Account locked', h: '<span class="cx-chip hi">Account locked</span>' }], ['lee.russell@lpde4.local', '20-04-2024 09:47', 'DMD01', { t: 'Bad password', h: '<span class="cx-chip med">Bad password</span>' }]] },
    { title: 'All Entra ID changes', source: 'Entra ID', cols: ['Component', 'Who', 'When', 'Operation'], w: ['19%', '26%', '29%'], rows: [
      ['Entra ID', 'James.Robinson', '27-09-2022 08:19:31', 'User created'], ['Entra ID', 'Ash.Williams', '19-04-2022 02:30:31', 'Group created'], ['Entra ID', 'Lou.Bloom', '15-05-2022 12:17:01', 'Group member added'], ['Entra ID', 'Paul.Allen', '20-11-2022 08:30:52', 'User modified'], ['Entra ID', 'Marty.Byrde', '02-12-2022 14:05:19', 'Role assigned'], ['Entra ID', 'James.Robinson', '11-01-2023 09:41:27', 'Policy updated']] }
  ];
  const chTabs = $('#chTabs');
  if (chTabs) tabs(chTabs, i => report($('#chPanel'), CH[i]));

  // ---------- 3 · state in time: move the date, the counts, sparklines and report all follow ----------
  const MONTHS = ['1 Jun 2026', '1 Jul 2026', '1 Aug 2026', '1 Sep 2026', '1 Oct 2026', 'Today'];
  const SHORT = ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Today'];
  const ST = [
    { key: 'shares', icon: 'folder', label: 'Open shares', noun: 'shares open to everyone', source: 'File Server', title: 'Open shares', cols: ['Share folder', 'Owner', 'Open to', 'Open through'], w: ['24%', '22%', '28%'], rows: [
      { from: 0, c: ['Budget forecast', 'lpde4\\Lee.Russell', 'NT AUTHORITY\\Everyone', 'Directly applied'] }, { from: 0, c: ['Shareholders', 'lpde4\\Lee.Russell', 'NT AUTHORITY\\Everyone', 'Directly applied'] }, { from: 1, c: ['Projections', 'lpde4\\Neal.Gamby', 'NT AUTHORITY\\Everyone', 'Directly applied'] }, { from: 2, c: ['Marketing plan', 'lpde4\\Administrator', 'NT AUTHORITY\\Everyone', 'Directly applied'] }, { from: 3, c: ['HR records', 'lpde4\\Ash.Williams', 'BUILTIN\\Users', 'Inherited'] }, { from: 0, to: 2, c: ['Old Projects', 'lpde4\\Paul.Allen', 'NT AUTHORITY\\Everyone', 'Inherited'] }, { from: 4, c: ['Supplier contracts', 'lpde4\\Lou.Bloom', 'NT AUTHORITY\\Everyone', 'Directly applied'] }] },
    { key: 'inactive', icon: 'users', label: 'Inactive users', noun: 'inactive user accounts', source: 'Active Directory', title: 'Inactive users', cols: ['Object path', 'SAM name', 'Last logon', 'Inactive'], w: ['30%', '20%', '28%'], rows: [
      { from: 0, c: ['lpde4/Offices/Users/Ash.W', 'Ash.Williams', 'Never', 'N/A'] }, { from: 0, c: ['lpde4/Offices/Users/Lou.B', 'Lou.Bloom', '19-04-2024 02:03:31', { days: 442 }] }, { from: 1, c: ['lpde4/Offices/Users/Paul.A', 'Paul.Allen', '15-05-2023 12:17:01', { days: 416 }] }, { from: 3, c: ['lpde4/Offices/Users/Rob.D', 'Rob.Dexter', '27-09-2023 08:36:31', { days: 282 }] }, { from: 4, c: ['lpde4/Contractors/Sam.K', 'Sam.Keller', '02-07-2026 10:12:44', { days: 124 }] }] },
    { key: 'pwd', icon: 'key', label: 'Passwords never expire', noun: 'accounts whose password never expires', source: 'Active Directory', title: 'Users whose password never expires', cols: ['Object name', 'Object type', 'Email address', 'Password last set'], w: ['22%', '16%', '32%'], rows: [
      { from: 0, c: ['Jayde Ashton', 'User', 'jayde.ashton@lpde4.com', '17-10-2022 16:15:26'] }, { from: 0, c: ['Lee Russell', 'User', 'lee.russell@lpde4.com', '21-01-2023 11:38:12'] }, { from: 0, c: ['Neal Gamby', 'User', 'neal.gamby@lpde4.com', '04-10-2022 15:46:32'] }, { from: 0, to: 4, c: ['Charles Dunn', 'User', 'charles.dunn@lpde4.com', '19-01-2024 11:04:37'] }, { from: 2, c: ['svc-backup', 'Service', 'svc-backup@lpde4.com', '02-08-2026 09:21:10'] }, { from: 3, c: ['svc-reporting', 'Service', 'svc-reporting@lpde4.com', '14-09-2026 13:02:55'] }] }
  ];
  const kpis = $('#stKpis');
  if (kpis) {
    const range = $('#stRange'), read = $('#stRead'), panel = $('#stPanel'), ticks = $('#stTicks');
    let cur = 0, at = 5;
    const live = (r, m) => r.from <= m && (r.to === undefined || m <= r.to);
    const count = (st, m) => st.rows.filter(r => live(r, m)).length;
    kpis.innerHTML = ST.map((s, i) => `<button class="st-kpi" role="tab" type="button" aria-selected="${i === 0}" aria-controls="stPanel"${i ? ' tabindex="-1"' : ''}><small>${ic(s.icon)}${s.label}</small><b>0</b><span class="st-spark" aria-hidden="true">${MONTHS.map((_, m) => { const max = Math.max(...MONTHS.map((__, x) => count(s, x))); return `<i style="--h:${Math.round(count(s, m) / max * 100)}"></i>`; }).join('')}</span></button>`).join('');
    ticks.innerHTML = SHORT.map((m, i) => `<button type="button" data-m="${i}" aria-label="Show ${MONTHS[i]}">${m}</button>`).join('');
    const render = anim => {
      range.style.setProperty('--p', at / 5 * 100 + '%');
      range.setAttribute('aria-valuetext', MONTHS[at]);
      $$('button', ticks).forEach((b, i) => b.classList.toggle('on', i === at));
      $$('.st-kpi', kpis).forEach((k, i) => { $('b', k).textContent = count(ST[i], at); $$('.st-spark i', k).forEach((b, m) => b.classList.toggle('on', m <= at)); });
      const s = ST[cur], n = count(s, at), first = count(s, 0), d = n - first;
      read.innerHTML = `<b>${MONTHS[at]}:</b> ${n} ${s.noun}${at === 0 ? '' : d === 0 ? ', same as June' : d > 0 ? `, ${d} more than June` : `, ${-d} fewer than June`}`;
      const rows = s.rows.filter(r => live(r, at)).map(r => r.c.map(v => {
        if (v && v.days) { const days = v.days - (5 - at) * 30; return `${days} days`; }
        return v;
      }));
      const fresh = s.rows.filter(r => live(r, at));
      report(panel, { title: s.title, source: s.source, cols: s.cols, w: s.w, rows: rows.map((c, i) => { const isNew = at > 0 && fresh[i].from === at; return isNew ? [{ t: c[0], h: `${esc(c[0])} <span class="cx-chip med">New</span>` }, ...c.slice(1)] : c; }) });
      if (!anim) $$('tr.in', panel).forEach(t => t.classList.remove('in'));
    };
    tabs(kpis, i => { cur = i; render(true); });
    range.addEventListener('input', () => { at = +range.value; render(false); });
    ticks.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { at = +b.dataset.m; range.value = at; render(true); } });
  }

  // ---------- 4 · IT operations ----------
  const LOCK = [
    { u: 'Marty.Byrde', w: '23-11-2023 02:36:56', f: 'ROGSTRIX-SCAR', t: ['<b>5 bad passwords</b> sent from ROGSTRIX-SCAR in 2 minutes', 'The domain lockout threshold was reached on <b>DMD01</b>', '<b>Source found:</b> a saved credential on ROGSTRIX-SCAR is still using the old password'] },
    { u: 'Ash.Williams', w: '23-11-2023 02:33:16', f: 'ROGSTRIX-SCAR', t: ['<b>5 bad passwords</b> sent from ROGSTRIX-SCAR in 4 minutes', 'The domain lockout threshold was reached on <b>DMD01</b>', '<b>Source found:</b> a mapped drive on ROGSTRIX-SCAR is retrying with an expired password'] },
    { u: 'Lou.Bloom', w: '23-11-2023 02:30:12', f: 'ROGSTRIX-SCAR', t: ['<b>5 bad passwords</b> sent from ROGSTRIX-SCAR in 1 minute', 'The domain lockout threshold was reached on <b>DMD02</b>', '<b>Source found:</b> a scheduled task on ROGSTRIX-SCAR runs under this account'] },
    { u: 'Paul.Allen', w: '23-11-2023 02:30:02', f: 'ROGSTRIX-SCAR', t: ['<b>5 bad passwords</b> sent from ROGSTRIX-SCAR in 3 minutes', 'The domain lockout threshold was reached on <b>DMD01</b>', '<b>Source found:</b> an old mobile profile is still signing in from this machine'] }
  ];
  const DEL = [
    { n: 'OU=Contractors', k: 'Organizational unit', w: 'lpde4\\Neal.Gamby', t: '05-11-2026 09:12:40' }, { n: 'Kelly.Maxwell', k: 'User', w: 'lpde4\\Paul.Allen', t: '04-11-2026 17:48:03' }, { n: 'SG-Finance-Read', k: 'Security group', w: 'lpde4\\Ash.Williams', t: '04-11-2026 11:20:16' }, { n: 'Default Domain Policy link', k: 'Group Policy', w: 'lpde4\\Marty.Byrde', t: '03-11-2026 08:05:51' }
  ];
  const PW = [{ u: 'Marty.Byrde', d: 2 }, { u: 'Neal.Gamby', d: 5 }, { u: 'Lee.Russell', d: 9 }, { u: 'Ash.Williams', d: 13 }, { u: 'Lou.Bloom', d: 21 }];
  let pwDays = 7, openLock = -1;
  const opPanel = $('#opPanel');
  const opToast = '<div class="cx-toast" role="status"><svg class="ic" aria-hidden="true"><use href="#i-check"/></svg><span></span></div>';
  const OP = [
    () => {
      opPanel.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>Account lockouts</h4><span class="cx-chip info">Active Directory</span></div><div class="cx-tw"><table class="cx-t"><thead><tr><th style="width:20%">Username</th><th style="width:27%">When</th><th style="width:21%" class="cx-hide-sm">From</th><th>Why</th></tr></thead><tbody>${LOCK.map((l, i) => `<tr><td data-l="Username">${l.u}</td><td data-l="When">${l.w}</td><td data-l="From">${l.f}</td><td data-l="Why"><button class="cx-inv" type="button" data-lock="${i}" aria-expanded="${openLock === i}">${ic('lock')}${openLock === i ? 'Hide trace' : 'Investigate'}</button></td></tr>${openLock === i ? `<tr class="cx-trace"><td colspan="4"><ol class="cx-steps">${l.t.map((s, k) => `<li class="${k === 2 ? 'end' : ''}"><i>${k === 2 ? ic('check') : k + 1}</i><span>${s}</span></li>`).join('')}</ol></td></tr>` : ''}`).join('')}</tbody></table></div><div class="cx-foot"><span>Total records: ${LOCK.length}</span></div></div>`;
    },
    () => {
      opPanel.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>Deleted objects</h4><span class="cx-chip info">Active Directory</span></div><div class="cx-tw"><table class="cx-t"><thead><tr><th style="width:32%">Object</th><th style="width:25%">Deleted by</th><th style="width:21%" class="cx-hide-sm">Type</th><th>Action</th></tr></thead><tbody>${DEL.map((d, i) => `<tr><td data-l="Object" title="${esc(d.n)}">${esc(d.n)}</td><td data-l="Deleted by" title="${esc(d.t)}">${esc(d.w)}</td><td data-l="Type">${d.k}</td><td data-l="Action">${d.ok ? '<span class="cx-chip ok">Restored</span>' : `<button class="cx-btn sm" type="button" data-del="${i}">${ic('restore')}Restore</button>`}</td></tr>`).join('')}</tbody></table></div><div class="cx-foot"><span>${DEL.filter(d => d.ok).length} of ${DEL.length} restored</span></div>${opToast}</div>`;
    },
    () => {
      opPanel.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>Password reminders</h4><span class="cx-chip info">Active Directory</span><div class="cx-seg sp" role="group" aria-label="Remind users before expiry">${[14, 7, 3, 1].map(n => `<button type="button" data-days="${n}" aria-pressed="${n === pwDays}">${n} day${n > 1 ? 's' : ''}</button>`).join('')}</div></div><div class="cx-tw"><table class="cx-t"><thead><tr><th style="width:32%">User</th><th style="width:30%">Password expires</th><th>Reminder</th></tr></thead><tbody>${PW.map(p => { const send = p.d - pwDays; return `<tr><td data-l="User">${p.u}</td><td data-l="Password expires">In ${p.d} days</td><td data-l="Reminder">${send <= 0 ? '<span class="cx-chip ok">Sends today</span>' : `<span class="cx-chip">Sends in ${send} day${send > 1 ? 's' : ''}</span>`}</td></tr>`; }).join('')}</tbody></table></div><div class="cx-foot"><span>${PW.filter(p => p.d <= pwDays).length} of ${PW.length} users are reminded today</span></div></div>`;
    }
  ];
  if (opPanel) {
    let opCur = 0;
    tabs($('#opTabs'), i => { opCur = i; OP[i](); });
    opPanel.addEventListener('click', e => {
      const l = e.target.closest('[data-lock]'), d = e.target.closest('[data-del]'), p = e.target.closest('[data-days]');
      if (l) { const i = +l.dataset.lock; openLock = openLock === i ? -1 : i; OP[0](); $(`[data-lock="${i}"]`, opPanel).focus(); }
      if (d) { const it = DEL[+d.dataset.del]; it.ok = true; OP[1](); toast($('.cx-toast', opPanel), `${it.n} restored, with its original attributes.`); }
      if (p) { pwDays = +p.dataset.days; OP[2](); $(`[data-days="${pwDays}"]`, opPanel).focus(); }
    });
  }

  // ---------- 5 · compliance: pick a regulation, see what's in scope (columns from the live page's screenshot) ----------
  const REGS = ['GDPR', 'HIPAA', 'PCI', 'SOX', 'CCPA', 'GLBA', 'FISMA'];
  const CP = [
    ['lpde4\\Marty.Byrde', 'File copied', 'Credit card (Diners)', ['CCPA', 'GDPR', 'PCI']], ['lpde4\\Neal.Gamby', 'Folder moved', 'Credit card (Amex)', ['CCPA', 'GDPR', 'PCI']], ['lpde4\\Neal.Gamby', 'Folder created', 'No sensitive content', []], ['lpde4\\Lee.Russell', 'File moved', 'Protected health info', ['HIPAA', 'GDPR', 'CCPA']], ['lpde4\\Ash.Williams', 'File modified', 'Financial statement', ['SOX', 'GLBA']], ['lpde4\\Lou.Bloom', 'Permissions changed', 'Government record', ['FISMA']]
  ];
  const cp = $('#cpPanel');
  if (cp) {
    let reg = 'All';
    const toastHtml = opToast;
    const draw = () => {
      const hits = CP.filter(r => reg === 'All' ? r[3].length : r[3].includes(reg)).length;
      cp.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>All file server interactions</h4><span class="cx-chip info">File Server</span><button class="cx-btn sm sp" type="button" data-exp>${ic('download')}Export for audit</button></div>
        <div class="cx-regs" role="group" aria-label="Regulation">${['All', ...REGS].map(r => `<button type="button" data-reg="${r}" aria-pressed="${r === reg}">${r}</button>`).join('')}</div>
        <div class="cx-tw"><table class="cx-t cx-cp"><thead><tr><th style="width:27%">Who</th><th style="width:22%">Operation</th><th style="width:25%">Content type</th><th>Compliance</th></tr></thead><tbody>${CP.map(r => { const hit = reg === 'All' ? true : r[3].includes(reg); return `<tr class="${reg === 'All' ? '' : hit ? 'hit' : 'dim'}"><td data-l="Who">${esc(r[0])}</td><td data-l="Operation">${r[1]}</td><td data-l="Content type">${r[2]}</td><td data-l="Compliance"><span class="cx-tags">${r[3].length ? r[3].map(t => `<span class="cx-chip ${t === reg ? 'on' : ''}">${t}</span>`).join('') : '<span class="cx-chip">N/A</span>'}</span></td></tr>`; }).join('')}</tbody></table></div>
        <div class="cx-foot"><span aria-live="polite">${reg === 'All' ? `${hits} of ${CP.length} events touch regulated content` : `${hits} of ${CP.length} events in scope for ${reg}`}</span></div>${toastHtml}</div>`;
    };
    cp.addEventListener('click', e => {
      const b = e.target.closest('[data-reg]');
      if (b) { reg = b.dataset.reg; draw(); $(`[data-reg="${reg}"]`, cp).focus(); }
      if (e.target.closest('[data-exp]')) toast($('.cx-toast', cp), `In Lepide this exports the ${reg === 'All' ? 'full' : reg} report. Nothing is exported in this demo.`);
    });
    draw();
  }
})();

/* All coverage logo wall: the tiles near the cursor rise and lean toward it, like a magnifier moving over the wall. */
(() => {
  const wall = document.getElementById('cvWall');
  if (!wall || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const tiles = [...wall.children];
  wall.addEventListener('pointermove', e => {
    if (!motionOn()) return;
    tiles.forEach(t => {
      const r = t.getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
      const d = Math.hypot(dx, dy), k = Math.max(0, 1 - d / 260);
      t.style.setProperty('--s', (1 + k * .12).toFixed(3));
      t.style.setProperty('--tx', (dx / (d || 1) * k * 6).toFixed(1) + 'px');
      t.style.setProperty('--ty', (dy / (d || 1) * k * 6 - k * 6).toFixed(1) + 'px');
    });
  });
  wall.addEventListener('pointerleave', () => tiles.forEach(t => ['--s', '--tx', '--ty'].forEach(p => t.style.removeProperty(p))));
})();

/* still screenshots switched by the tabs beside them (tools/stage_svg.py): one image per tab, the selected tab's image shows */
(() => {
  document.querySelectorAll('.au-shot[data-tabs]').forEach(fig => {
    const sec = fig.closest('section'), imgs = [...fig.querySelectorAll('img')];
    const tl = sec && [...sec.querySelectorAll('[role=tablist]')].find(t => !fig.contains(t)); if (!tl) return;
    const tabs = [...tl.querySelectorAll('[role=tab]')];
    const pick = (i, focus) => { tabs.forEach((t, k) => { t.setAttribute('aria-selected', String(k === i)); t.tabIndex = k === i ? 0 : -1; });
      imgs.forEach((im, k) => { im.hidden = k !== i; }); if (focus) tabs[i].focus(); };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => pick(i));
      t.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!d) return;
        e.preventDefault(); pick((i + d + tabs.length) % tabs.length, true); });
    });
  });
})();
