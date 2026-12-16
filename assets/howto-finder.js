/* How-to guides finder (how-to.html): search first, faceted filters and learning paths.
   It reads the guide list that tools/build_index.py writes into the page (the "All guides" post index), so a rebuild
   keeps it working; that plain list stays in the page for search engines and as the no-JavaScript fallback.
   Learning-path progress is kept only in this browser (localStorage); nothing is sent anywhere. */
(() => {
  'use strict';
  const pi = document.getElementById('all-guides');
  if (!pi) return;
  const rows = [...pi.querySelectorAll('.pi-row')];
  if (!rows.length) return;

  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // ---------------------------------------------------------------- the guides, from the page
  const G = rows.map((li, i) => {
    const a = li.querySelector('a');
    const minSpan = [...li.querySelectorAll('.pi-meta > span')].find(x => /min read/i.test(x.textContent));
    const mins = +((minSpan?.textContent.match(/(\d+)\s*min/) || [])[1] || 0);
    return { i, li, u: a.getAttribute('href'), t: li.querySelector('.pi-t').textContent.trim(),
             x: (li.querySelector('.pi-d')?.textContent || '').trim(), tp: li.dataset.topic || 'Other', d: li.dataset.date || '', m: mins };
  });
  // tasks come from the verb each title starts with, so new guides sort themselves
  const TASKS = [
    ['Audit and track changes', /^(how to )?(audit|track|monitor|view|investigate|detect)/i],
    ['Find and report', /^(how to )?(find|get|list|check|identify|export|search|report|powershell|what)/i],
    ['Configure and secure', /^(how to )?(enable|disable|set ?up|setup|use|delegate|change|configure|create|reset|remove|block|prevent|restrict)/i],
  ];
  const OTHER_TASK = 'Learn the concepts';
  G.forEach(g => { const t = TASKS.find(([, re]) => re.test(g.t)); g.task = t ? t[0] : OTHER_TASK; });
  const by = (key) => { const c = {}; G.forEach(g => { c[g[key]] = (c[g[key]] || 0) + 1; }); return c; };
  const SYSTEMS = Object.entries(by('tp')).sort((a, b) => b[1] - a[1]).map(([k]) => k);
  const TASKNAMES = [...TASKS.map(([k]) => k), OTHER_TASK].filter(k => G.some(g => g.task === k));
  const LEN = { '3 min or less': g => g.m <= 3, '4 to 6 min': g => g.m >= 4 && g.m <= 6, '7 min or more': g => g.m >= 7 };

  // ---------------------------------------------------------------- search: every word must match; title beats system beats summary
  const SYN = { gpo: ['gpo', 'group policy'], gp: ['group policy', 'gpo'], ad: ['active directory', ' ad '], m365: ['microsoft 365', 'office 365'],
    o365: ['office 365', 'microsoft 365'], exchange: ['exchange', 'mailbox'], mailbox: ['mailbox', 'exchange'], deleted: ['delet'], delete: ['delet'],
    login: ['logon', 'login', 'sign-in'], logins: ['logon', 'login', 'sign-in'], logon: ['logon', 'login', 'sign-in'], logons: ['logon', 'login', 'sign-in'],
    users: ['user'], permissions: ['permission'], failed: ['fail'], ps: ['powershell'], entra: ['entra', 'azure ad'], azure: ['azure', 'entra'] };
  const words = q => q.toLowerCase().split(/\s+/).filter(w => w.length > 1);
  function score(g, q) {
    const ws = words(q); if (!ws.length) return 1;
    const T = ' ' + g.t.toLowerCase() + ' ', X = ' ' + g.x.toLowerCase() + ' ', P = g.tp.toLowerCase(); let s = 0;
    for (const w of ws) {
      let best = 0;
      for (const a of (SYN[w] || [w])) { let v = 0; if (T.includes(a)) v = T.includes(' ' + a.trim()) ? 4 : 3; if (P.includes(a.trim())) v = Math.max(v, 2) + (v ? 1 : 0); if (!v && X.includes(a)) v = 1; best = Math.max(best, v); }
      if (!best) return 0; s += best;
    }
    return s;
  }
  function hl(text, q) {
    let h = esc(text);
    const alts = words(q).flatMap(w => SYN[w] || [w]).map(a => a.trim()).filter(Boolean).sort((a, b) => b.length - a.length);
    if (!alts.length) return h;
    const re = new RegExp('(' + alts.map(a => esc(a).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')', 'ig');
    return h.replace(/(<[^>]+>)|([^<]+)/g, (m, tag, txt) => tag || txt.replace(re, '<mark>$1</mark>'));
  }

  // ---------------------------------------------------------------- learning-path progress (this browser only)
  const KEY = 'lepide-howto-done';
  let done = {}; try { done = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { done = {}; }
  const saveDone = () => { try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) {} };

  // ---------------------------------------------------------------- state, shareable in the URL
  const st = { q: '', sys: new Set(), task: new Set(), len: new Set(), sort: 'auto', shown: 20 };
  try {
    const p = new URLSearchParams(location.search);
    st.q = p.get('q') || '';
    (p.get('system') || '').split(',').filter(v => SYSTEMS.includes(v)).forEach(v => st.sys.add(v));
    (p.get('task') || '').split(',').filter(v => TASKNAMES.includes(v)).forEach(v => st.task.add(v));
    (p.get('time') || '').split(',').filter(v => v in LEN).forEach(v => st.len.add(v));
    if (['new', 'short', 'az', 'match'].includes(p.get('sort'))) st.sort = p.get('sort');
  } catch (e) {}
  function writeUrl() {
    try {
      const p = new URLSearchParams(location.search);
      const set = (k, v) => v ? p.set(k, v) : p.delete(k);
      set('q', st.q); set('system', [...st.sys].join(',')); set('task', [...st.task].join(',')); set('time', [...st.len].join(',')); set('sort', st.sort === 'auto' ? '' : st.sort);
      const qs = p.toString(); history.replaceState(history.state, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
    } catch (e) {}
  }

  // ---------------------------------------------------------------- build the interface
  const ICON_SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>';
  const TRY = ['Who deleted a user', 'Track GPO changes', 'Mailbox permissions', 'Inactive users', 'File access', 'Failed logons'];
  const heroWrap = $('.lib-hero .wrap');
  const search = document.createElement('div');
  search.className = 'hf-search';
  search.setAttribute('role', 'search');
  search.innerHTML = `<label class="hf-box">${ICON_SEARCH}<span class="sr-only">Search ${G.length} how-to guides</span>
      <input id="hfQ" type="search" placeholder="What do you need to do? Try “who deleted a user”" autocomplete="off" aria-controls="hfList" aria-describedby="hfKeys">
      <kbd aria-hidden="true">/</kbd></label>
    <p class="hf-keys" id="hfKeys"><span class="sr-only">Press slash to search from anywhere on the page; press the down arrow to jump to the results.</span></p>
    <div class="hf-try"><span>Try</span>${TRY.map(t => `<button type="button" data-q="${esc(t)}">${esc(t)}</button>`).join('')}</div>`;
  (heroWrap || pi.parentElement).appendChild(search);
  const q = $('#hfQ'); q.value = st.q;

  // learning paths: one per system, quickest guides first
  const PATHS = SYSTEMS.map(sys => ({ sys, g: G.filter(g => g.tp === sys).sort((a, b) => a.m - b.m || b.d.localeCompare(a.d)) }));
  let openPath = null;
  const paths = document.createElement('section');
  paths.className = 'hf-paths';
  paths.setAttribute('aria-labelledby', 'hfPathsT');
  paths.innerHTML = `<div class="hf-sh"><h2 id="hfPathsT">Learning paths</h2><p>Work through one system step by step, quickest guides first. Tick off each guide as you go; your progress stays in this browser.</p></div>
    <div class="hf-pcards"></div><div class="hf-track" id="hfTrack" hidden></div>`;

  const browse = document.createElement('section');
  browse.className = 'hf-browse';
  browse.setAttribute('aria-labelledby', 'hfAllT');
  browse.innerHTML = `<div class="hf-sh"><h2 id="hfAllT">All guides</h2></div>
    <div class="hf-grid">
      <aside class="hf-side" id="hfSide" aria-label="Filter guides" data-lenis-prevent></aside>
      <div class="hf-main">
        <div class="hf-bar">
          <p class="hf-count" aria-live="polite"></p>
          <button type="button" class="hf-ftog" aria-expanded="false" aria-controls="hfSide">Filters<span class="hf-fn" hidden></span></button>
          <label class="pi-sortw hf-sortw"><span class="sr-only">Sort guides</span><select class="pi-sort" id="hfSort">
            <option value="auto">Best match</option><option value="new">Newest first</option><option value="short">Shortest first</option><option value="az">A to Z</option></select></label>
        </div>
        <div class="hf-pills"></div>
        <ol class="pi-list hf-list" id="hfList" aria-labelledby="hfAllT"></ol>
        <div class="hf-empty" hidden><p class="hf-empty-t"></p><p><button type="button" class="pi-clear" data-clear>Clear search and filters</button> <a class="pi-site" href="search.html">Search all of Lepide</a></p></div>
        <div class="hf-more"></div>
      </div>
    </div>`;
  pi.parentElement.insertBefore(paths, pi);
  pi.parentElement.insertBefore(browse, pi);
  pi.hidden = true;                       // the plain list stays for search engines and as the fallback
  const hubs = $('.tp-row', pi);          // topic hub links move into the sidebar
  $('#hfSort').value = st.sort;

  // ---------------------------------------------------------------- filters + results
  const pass = (g, skip) =>
    (skip === 'sys' || !st.sys.size || st.sys.has(g.tp)) &&
    (skip === 'task' || !st.task.size || st.task.has(g.task)) &&
    (skip === 'len' || !st.len.size || [...st.len].some(k => LEN[k](g))) &&
    (!st.q || score(g, st.q) > 0);
  const fieldset = (key, title, opts, test) => `<fieldset><legend>${title}</legend>${opts.map(o => {
      const n = G.filter(g => pass(g, key) && test(g, o)).length, on = st[key].has(o);
      return `<label class="${n || on ? '' : 'is-zero'}"><input type="checkbox" data-k="${key}" value="${esc(o)}"${on ? ' checked' : ''}><span>${esc(o)}</span><em>${n}</em></label>`; }).join('')}</fieldset>`;

  function rowHtml(g) {
    const li = g.li.cloneNode(true);
    li.removeAttribute('hidden'); li.removeAttribute('data-t');
    li.querySelector('.pi-t').innerHTML = hl(g.t, st.q);
    const d = li.querySelector('.pi-d'); if (d) d.innerHTML = hl(g.x, st.q);
    if (done[g.u]) li.querySelector('.pi-meta').insertAdjacentHTML('beforeend', '<span class="hf-done">✓ Done</span>');
    return li.outerHTML;
  }

  function draw(opts = {}) {
    $('#hfSide').innerHTML = fieldset('sys', 'System', SYSTEMS, (g, o) => g.tp === o)
      + fieldset('task', 'Task', TASKNAMES, (g, o) => g.task === o)
      + fieldset('len', 'Reading time', Object.keys(LEN), (g, o) => LEN[o](g))
      + `<button type="button" class="hf-clear" data-clear>Clear all filters</button>`
      + (hubs ? `<nav class="hf-hubs" aria-label="Topic hubs"><h3>Topic hubs</h3>${$$('a', hubs).map(a => `<a href="${esc(a.getAttribute('href'))}">${esc(a.textContent)}</a>`).join('')}</nav>` : '');
    const sort = st.sort === 'auto' ? (st.q ? 'match' : 'new') : st.sort;
    $('#hfSort option[value="auto"]').textContent = st.q ? 'Best match' : 'Newest first';   // the default follows the search
    const r = G.filter(g => pass(g)).sort(
      sort === 'match' ? (a, b) => score(b, st.q) - score(a, st.q) || b.d.localeCompare(a.d)
      : sort === 'short' ? (a, b) => a.m - b.m || b.d.localeCompare(a.d)
      : sort === 'az' ? (a, b) => a.t.localeCompare(b.t)
      : (a, b) => b.d.localeCompare(a.d));
    const list = $('#hfList'), shown = r.slice(0, st.shown);
    list.innerHTML = shown.map(rowHtml).join('');
    const active = [...['sys', 'task', 'len'].flatMap(k => [...st[k]].map(v => [k, v]))];
    $('.hf-pills', browse).innerHTML = (st.q ? `<button type="button" class="hf-pill" data-k="q">“${esc(st.q)}”<span aria-hidden="true">×</span><span class="sr-only">Remove search</span></button>` : '')
      + active.map(([k, v]) => `<button type="button" class="hf-pill" data-k="${k}" data-v="${esc(v)}">${esc(v)}<span aria-hidden="true">×</span><span class="sr-only">Remove filter</span></button>`).join('')
      + (active.length + (st.q ? 1 : 0) > 1 ? `<button type="button" class="hf-pill-clear" data-clear>Clear all</button>` : '');
    const fn = active.length; const badge = $('.hf-fn', browse); badge.hidden = !fn; badge.textContent = fn;
    const label = sort === 'match' ? 'best match first' : sort === 'short' ? 'shortest first' : sort === 'az' ? 'A to Z' : 'newest first';
    $('.hf-count', browse).textContent = r.length === G.length ? `All ${G.length} guides, ${label}` : `${r.length} of ${G.length} guides, ${label}`;
    const empty = $('.hf-empty', browse); empty.hidden = !!r.length;
    if (!r.length) $('.hf-empty-t', browse).textContent = st.q ? `No guide matches “${st.q}” with these filters.` : 'No guide matches these filters.';
    $('.hf-more', browse).innerHTML = r.length > st.shown
      ? `<button type="button" class="hf-morebtn">Show ${Math.min(20, r.length - st.shown)} more <span>${r.length - st.shown} left</span></button>` : '';
    if (!opts.keepUrl) writeUrl();
  }

  // ---------------------------------------------------------------- learning paths
  function drawPaths() {
    $('.hf-pcards', paths).innerHTML = PATHS.map(p => {
      const d = p.g.filter(g => done[g.u]).length, mins = p.g.reduce((s, g) => s + g.m, 0), pct = Math.round(d / p.g.length * 100);
      return `<button type="button" class="hf-pcard" data-sys="${esc(p.sys)}" aria-expanded="${openPath === p.sys}" aria-controls="hfTrack">
        <span class="hf-pk">${esc(p.sys)}</span><b>${p.g.length} guides</b><span class="hf-pm">About ${mins} min</span>
        <span class="hf-prog" aria-hidden="true"><i style="width:${pct}%"></i></span>
        <span class="hf-ps">${d === p.g.length ? 'Complete ✓' : d ? `${d} of ${p.g.length} done` : 'Start path'}</span></button>`; }).join('');
    const tr = $('#hfTrack');
    if (!openPath) { tr.hidden = true; tr.innerHTML = ''; return; }
    const p = PATHS.find(x => x.sys === openPath), d = p.g.filter(g => done[g.u]).length, next = p.g.find(g => !done[g.u]);
    tr.hidden = false;
    tr.innerHTML = `<div class="hf-th"><div><h3>${esc(p.sys)} path</h3>
        <p>${d} of ${p.g.length} done${next ? ` · Next up: <a href="${esc(next.u)}">${esc(next.t)}</a>` : ' · All done. Nice work.'}</p></div>
        <button type="button" class="hf-close" data-close aria-label="Close the ${esc(p.sys)} path">×</button></div>
      <ol class="hf-steps">${p.g.map((g, i) => `<li class="${done[g.u] ? 'is-done' : ''}">
        <button type="button" class="hf-tick" data-u="${esc(g.u)}" aria-pressed="${!!done[g.u]}"><span aria-hidden="true">${done[g.u] ? '✓' : i + 1}</span><span class="sr-only">Mark “${esc(g.t)}” as ${done[g.u] ? 'not done' : 'done'}</span></button>
        <a href="${esc(g.u)}">${esc(g.t)}</a><span class="hf-sm">${g.m} min</span></li>`).join('')}</ol>`;
  }

  // ---------------------------------------------------------------- events
  let typing;
  q.addEventListener('input', () => { clearTimeout(typing); typing = setTimeout(() => { st.q = q.value.trim(); st.shown = 20; draw(); }, 120); });
  q.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { const a = $('#hfList a'); if (a) { e.preventDefault(); a.focus(); } }
    if (e.key === 'Enter') { e.preventDefault(); clearTimeout(typing); st.q = q.value.trim(); st.shown = 20; draw(); browse.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  $$('.hf-try button', search).forEach(b => b.addEventListener('click', () => {
    q.value = b.dataset.q; st.q = b.dataset.q; st.shown = 20; draw(); browse.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }));
  // on this page "/" searches the guides (the header button still opens site-wide search); runs before nav.js's own "/" shortcut
  addEventListener('keydown', e => {
    if (e.key !== '/' || e.metaKey || e.ctrlKey || e.altKey) return;
    const t = e.target; if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    if (document.documentElement.classList.contains('nv-open')) return;
    e.preventDefault(); e.stopImmediatePropagation();
    q.focus({ preventScroll: true }); q.select(); q.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }, true);
  // arrow keys move through the results like a list
  $('#hfList').addEventListener('keydown', e => {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    const links = $$('#hfList a'), i = links.indexOf(document.activeElement); if (i < 0) return;
    e.preventDefault();
    if (e.key === 'ArrowUp' && i === 0) { q.focus(); return; }
    links[Math.max(0, Math.min(links.length - 1, i + (e.key === 'ArrowDown' ? 1 : -1)))].focus();
  });
  browse.addEventListener('change', e => {
    const c = e.target;
    if (c.dataset.k) { c.checked ? st[c.dataset.k].add(c.value) : st[c.dataset.k].delete(c.value); st.shown = 20; draw();
      const again = $(`#hfSide input[data-k="${c.dataset.k}"][value="${CSS.escape(c.value)}"]`); if (again) again.focus(); }
    if (c.id === 'hfSort') { st.sort = c.value; draw(); }
  });
  browse.addEventListener('click', e => {
    const pill = e.target.closest('.hf-pill');
    if (pill) { if (pill.dataset.k === 'q') { st.q = ''; q.value = ''; } else st[pill.dataset.k].delete(pill.dataset.v); st.shown = 20; draw(); $('.hf-count', browse).focus?.(); return; }
    if (e.target.closest('[data-clear]')) { st.q = ''; q.value = ''; ['sys', 'task', 'len'].forEach(k => st[k].clear()); st.shown = 20; draw(); return; }
    if (e.target.closest('.hf-morebtn')) { const before = st.shown; st.shown += 20; draw({ keepUrl: true }); $$('#hfList a')[before]?.focus(); return; }
    const tog = e.target.closest('.hf-ftog');
    if (tog) { const open = !browse.classList.contains('is-filters'); browse.classList.toggle('is-filters', open); tog.setAttribute('aria-expanded', open); }
  });
  paths.addEventListener('click', e => {
    const card = e.target.closest('.hf-pcard');
    if (card) { openPath = openPath === card.dataset.sys ? null : card.dataset.sys; drawPaths(); if (openPath) $('#hfTrack').scrollIntoView({ behavior: 'smooth', block: 'nearest' }); return; }
    if (e.target.closest('[data-close]')) { const sys = openPath; openPath = null; drawPaths(); $(`.hf-pcard[data-sys="${CSS.escape(sys)}"]`, paths)?.focus(); return; }
    const tick = e.target.closest('.hf-tick');
    if (tick) { const u = tick.dataset.u; done[u] ? delete done[u] : (done[u] = 1); saveDone(); drawPaths(); draw({ keepUrl: true });
      $(`.hf-tick[data-u="${CSS.escape(u)}"]`, paths)?.focus(); }
  });
  // coming back with the back button: pick up progress ticked in another tab
  addEventListener('pageshow', () => { try { done = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {} drawPaths(); draw({ keepUrl: true }); });

  drawPaths();
  draw({ keepUrl: true });
  // the older post-index script also reads the address on load and rewrites it with only its own fields; put ours back afterwards
  if (location.search) setTimeout(writeUrl, 0);
})();
