/* Use Cases page: search with live results, area filter chips and sort. Markup from tools/use_cases_layout.py */
(() => {
  const find = document.getElementById('ucFind'), dataEl = document.getElementById('ucData');
  if (!find || !dataEl) return;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const DATA = JSON.parse(dataEl.textContent);
  const grid = document.getElementById('ucGrid');
  const icons = {};
  $$('.uc-card', grid).forEach(a => { icons[a.getAttribute('href')] = $('.uc-ic', a); });
  DATA.forEach(d => { d.nn = norm(d.n); d.na = norm(d.a); d.nd = norm(d.d); d.nk = norm(d.k); });

  // ---------- search ----------
  const input = $('#ucQ'), drop = $('.uc-drop', find), list = $('#ucRes'), none = $('.uc-none', find);
  const clear = $('.uc-clear', find), key = $('.uc-k', find);
  let hits = [], sel = -1;

  const score = (d, q, words) => {
    if (d.nn === q) return 100;
    if (d.nn.startsWith(q)) return 90;
    if ((' ' + d.nn).includes(' ' + q)) return 80;
    if (d.nn.includes(q)) return 70;
    if (!words.every(w => (d.nn + ' ' + d.na + ' ' + d.nd + ' ' + d.nk).includes(w))) return 0;
    if (words.every(w => d.na.includes(w))) return 50;
    if (words.every(w => d.nd.includes(w))) return 40;
    return 30;
  };
  const mark = (name, q) => {
    const i = norm(name).indexOf(q);
    if (!q || i < 0 || norm(name).length !== name.length) return esc(name);
    return esc(name.slice(0, i)) + '<mark>' + esc(name.slice(i, i + q.length)) + '</mark>' + esc(name.slice(i + q.length));
  };
  const setSel = i => {
    sel = i;
    $$('li', list).forEach((li, j) => li.setAttribute('aria-selected', j === i));
    const li = list.children[i];
    if (li) { input.setAttribute('aria-activedescendant', li.id); li.scrollIntoView({ block: 'nearest' }); }
    else input.removeAttribute('aria-activedescendant');
  };
  const open = on => { drop.hidden = !on; find.classList.toggle('open', on); input.setAttribute('aria-expanded', on); };
  const run = () => {
    const raw = input.value.trim(), q = norm(raw), words = q.split(' ').filter(Boolean);
    clear.hidden = !raw; if (key) key.hidden = !!raw;
    if (!q) { open(false); list.innerHTML = ''; hits = []; return; }
    hits = DATA.map(d => [score(d, q, words), d]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).slice(0, 8).map(x => x[1]);
    list.innerHTML = hits.map((d, i) => `<li id="ucR${i}" role="option" aria-selected="false"><a href="${esc(d.h)}" tabindex="-1"><span class="ic"></span><span class="uc-tx"><b>${mark(d.n, q)}</b><small>${esc(d.a)} · ${esc(d.d)}</small></span><kbd class="uc-enter" aria-hidden="true">↵</kbd></a></li>`).join('');
    $$('li', list).forEach((li, i) => {
      const ic = icons[hits[i].h], slot = $('.ic', li);
      if (ic) { const c = ic.cloneNode(true); c.querySelectorAll('img').forEach(im => { im.loading = 'eager'; }); slot.replaceWith(c); } else slot.hidden = true;
    });
    none.hidden = hits.length > 0; if (!hits.length) $('b', none).textContent = raw;
    open(true); setSel(hits.length ? 0 : -1);
  };
  input.addEventListener('input', run);
  input.addEventListener('focus', () => { if (input.value.trim()) run(); });
  input.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown' && hits.length) { e.preventDefault(); setSel((sel + 1) % hits.length); }
    else if (e.key === 'ArrowUp' && hits.length) { e.preventDefault(); setSel((sel - 1 + hits.length) % hits.length); }
    else if (e.key === 'Enter' && sel >= 0 && hits[sel]) { e.preventDefault(); location.href = hits[sel].h; }
    else if (e.key === 'Escape') { if (input.value) { input.value = ''; run(); } else input.blur(); }
  });
  clear.addEventListener('click', () => { input.value = ''; run(); input.focus(); });
  list.addEventListener('mousemove', e => {
    const li = e.target.closest('li'); if (!li) return;
    const i = [...list.children].indexOf(li); if (i !== sel) setSel(i);
  });
  document.addEventListener('pointerdown', e => { if (!find.contains(e.target)) open(false); });
  find.addEventListener('focusout', e => {
    if (!find.contains(e.relatedTarget)) setTimeout(() => { if (!find.contains(document.activeElement)) open(false); }, 0);
  });
  document.addEventListener('keydown', e => {
    const a = document.activeElement;
    if (e.key === '/' && !e.metaKey && !e.ctrlKey && !/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) && !a.isContentEditable) { e.preventDefault(); input.focus(); }
  });
  $$('.uc-try button').forEach(b => b.addEventListener('click', () => { input.value = b.dataset.q; input.focus(); run(); }));

  // ---------- filter + sort ----------
  const chips = $$('.uc-chips button'), sort = $('#ucSort'), count = $('.uc-count span');
  const items = $$('li[data-area]', grid), ask = $('.uc-ask-li', grid);
  const byName = (a, b) => $('.uc-card > b', a).textContent.localeCompare($('.uc-card > b', b).textContent);
  const apply = area => {
    chips.forEach(c => c.setAttribute('aria-pressed', c.dataset.area === area));
    const on = chips.find(c => c.dataset.area === area), row = on && on.parentElement;
    if (row && row.scrollWidth > row.clientWidth) row.scrollTo({ left: on.offsetLeft - row.offsetLeft - 8, behavior: 'smooth' });
    let n = 0;
    items.forEach(li => { const on = area === 'all' || li.dataset.area === area; li.hidden = !on; n += on; });
    count.textContent = n;
  };
  const order = () => {
    const sorted = sort.value === 'az' ? [...items].sort(byName) : [...items].sort((a, b) => a.dataset.i - b.dataset.i);
    sorted.forEach(li => grid.appendChild(li)); grid.appendChild(ask);
  };
  chips.forEach(c => c.addEventListener('click', () => {
    apply(c.dataset.area);
    history.replaceState(null, '', c.dataset.area === 'all' ? location.pathname : '#' + c.dataset.area);
    const bar = $('.uc-bar');
    if (grid.getBoundingClientRect().top < bar.getBoundingClientRect().bottom + 10)
      scrollTo({ top: scrollY + $('.uc-head').getBoundingClientRect().top - 110, behavior: 'smooth' });
  }));
  sort.addEventListener('change', order);
  const fromHash = () => { const h = location.hash.slice(1); if (chips.some(c => c.dataset.area === h)) apply(h); };
  fromHash(); addEventListener('hashchange', fromHash);
})();
