/* Careers: split view on careers.html and tabs + share on job pages (markup from tools/careers_layout.py). */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const fmt = {}; const clock = tz => (fmt[tz] ||= new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: tz })).format(new Date());

  // ---------- split view ----------
  const cj = $('[data-cj]');
  if (cj) {
    const wide = matchMedia('(min-width: 901px)');
    const pane = $('.cj-d', cj), links = $$('.cj-i', cj), rows = $$('.cj-list li', cj);
    const q = $('[data-cj-q]', cj), chips = $$('.cj-chipbar button', cj), count = $('.cj-count', cj), empty = $('.cj-empty', cj);
    let team = '', cur = null;
    cj.classList.add('cj-js');
    const tick = () => $$('[data-zone]', pane).forEach(e => { $('b', e).textContent = clock(e.dataset.zone); });
    const show = (id, push) => {
      const t = $('#cj-' + id); if (!t) return;
      cur = id;
      links.forEach(a => a.setAttribute('aria-current', a.dataset.role === id));
      pane.replaceChildren(t.content.cloneNode(true));
      pane.scrollTop = 0; pane.classList.remove('in'); void pane.offsetWidth; pane.classList.add('in');
      tick();
      const jb = $$('[data-jump]', pane), secs = $$('[data-sec]', pane);
      const mark = k => jb.forEach(b => b.setAttribute('aria-current', b.dataset.jump === k));
      jb.forEach(b => b.addEventListener('click', () => {
        const t = $('[data-sec="' + b.dataset.jump + '"]', pane), top = $('.cj-top', pane).offsetHeight;
        pane.scrollTo({ top: t.offsetTop - top + 1, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
        mark(b.dataset.jump);
      }));
      pane.onscroll = () => {
        const top = $('.cj-top', pane).offsetHeight + 8; let k = secs[0] && secs[0].dataset.sec;
        secs.forEach(sc => { if (sc.offsetTop - pane.scrollTop <= top) k = sc.dataset.sec; });
        if (pane.scrollTop + pane.clientHeight >= pane.scrollHeight - 4 && secs.length) k = secs[secs.length - 1].dataset.sec;
        mark(k);
      };
      if (push) { const u = new URL(location.href); u.searchParams.set('role', id); history.replaceState(null, '', u); }
    };
    const filter = () => {
      const v = (q.value || '').trim().toLowerCase(); let n = 0, first = null;
      rows.forEach(li => { const ok = (!team || li.dataset.team === team) && (!v || li.dataset.q.includes(v)); li.hidden = !ok; if (ok) { n++; first ||= li; } });
      count.innerHTML = `<b>${n}</b> open role${n === 1 ? '' : 's'}`;
      empty.hidden = n > 0;
      if (first && !rows.some(li => !li.hidden && $('.cj-i', li).dataset.role === cur)) show($('.cj-i', first).dataset.role, false);
    };
    links.forEach(a => a.addEventListener('click', e => {
      if (!wide.matches || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
      e.preventDefault(); show(a.dataset.role, true);
      if (pane.getBoundingClientRect().top < 0) pane.scrollIntoView({ block: 'start' });
    }));
    chips.forEach(b => b.addEventListener('click', () => { team = b.dataset.team; chips.forEach(x => x.setAttribute('aria-pressed', x === b)); filter(); }));
    q.addEventListener('input', filter);
    q.addEventListener('keydown', e => { if (e.key === 'Escape') { q.value = ''; filter(); } });
    $('[data-cj-clear]', cj).addEventListener('click', () => { q.value = ''; team = ''; chips.forEach((x, i) => x.setAttribute('aria-pressed', i === 0)); filter(); q.focus(); });
    const want = new URLSearchParams(location.search).get('role');
    show($('#cj-' + want) ? want : links[0].dataset.role, false);
    setInterval(tick, 30000);
  }

  // ---------- job page tabs ----------
  const bar = $('.cj-tabs');
  if (bar) {
    const btns = $$('button', bar), panels = btns.map(b => document.getElementById(b.getAttribute('aria-controls')));
    const art = bar.parentElement;
    bar.hidden = false; art.classList.add('cj-tabbed');
    const sel = (i, focus, hash) => {
      btns.forEach((b, k) => { const on = k === i; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; panels[k].hidden = !on; });
      if (focus) btns[i].focus();
      if (hash) history.replaceState(null, '', '#' + panels[i].id);
      const top = bar.getBoundingClientRect().top;
      if (hash && top < 0) art.scrollIntoView({ block: 'start' });
    };
    btns.forEach((b, i) => b.addEventListener('click', () => sel(i, false, true)));
    bar.addEventListener('keydown', e => {
      const i = btns.indexOf(document.activeElement); if (i < 0) return;
      const n = { ArrowRight: (i + 1) % btns.length, ArrowLeft: (i - 1 + btns.length) % btns.length, Home: 0, End: btns.length - 1 }[e.key];
      if (n !== undefined) { e.preventDefault(); sel(n, true, true); }
    });
    const start = panels.findIndex(p => '#' + p.id === location.hash);
    sel(start < 0 ? 0 : start, false, false);
  }

  // ---------- share ----------
  const share = $('[data-share]');
  if (share) share.addEventListener('click', async () => {
    const out = $('.cj-copied'), url = location.href.split('#')[0], title = document.title;
    try {
      if (navigator.share) { await navigator.share({ title, url }); return; }
      await navigator.clipboard.writeText(url); out.textContent = 'Link copied';
    } catch (e) { if (e && e.name === 'AbortError') return; out.textContent = url; }
    setTimeout(() => { out.textContent = ''; }, 3000);
  });
})();
