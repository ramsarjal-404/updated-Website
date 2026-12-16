/* Pricing: the three FAQs, the platform picker that updates each package, and "Let's talk pricing" carrying the chosen
   package and platforms into the quote form (demo.js runs the form itself). */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);

  // ---------- FAQ ----------
  $$('.pq button').forEach(b => b.addEventListener('click', () => {
    const it = b.closest('.pq-i'), open = !it.classList.contains('open');
    $$('.pq-i.open').forEach(o => { if (o !== it) { o.classList.remove('open'); $('button', o).setAttribute('aria-expanded', 'false'); } });
    it.classList.toggle('open', open); b.setAttribute('aria-expanded', String(open));
  }));

  // ---------- platforms and packages (platform list from the live page) ----------
  const PLATS = ['Active Directory', 'Microsoft Entra ID', 'Exchange', 'File Server', 'Microsoft 365', 'SharePoint', 'Microsoft Teams', 'Copilot', 'Google Workspace', 'Nutanix', 'SQL', 'Dropbox', 'NetApp', 'OneDrive'];
  const box = $('#prPlats');
  if (!box) return;
  const on = new Set(['Active Directory', 'File Server']);
  box.innerHTML = PLATS.map(p => `<button type="button" aria-pressed="${on.has(p)}" data-p="${p}"><i aria-hidden="true"></i>${p}</button>`).join('');
  const plural = n => n === 1 ? '1 platform' : `${n} platforms`;
  const sync = changed => {
    const n = on.size;
    $('#prSel').innerHTML = n ? `<b>${plural(n)}</b> selected: ${[...on].join(', ')}` : 'Pick at least one platform to compare.';
    // each card's big figure is the coverage you've picked; Advanced is File Server only
    $$('[data-cov]').forEach(c => {
      const fs = c.hasAttribute('data-fs'), hasFs = on.has('File Server');
      const html = fs ? (hasFs ? '<b>File Server</b><span>only</span>' : '<b>Needs File Server</b>') : (n ? `<b>${n}</b><span>${n === 1 ? 'platform' : 'platforms'} covered</span>` : '<b>0</b><span>pick a platform</span>');
      if (c.innerHTML === html) return;
      c.innerHTML = html; c.classList.toggle('warn', fs && !hasFs);
      if (changed && motionOn()) { c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); }
    });
  };
  box.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const p = b.dataset.p; on.has(p) ? on.delete(p) : on.add(p);
    b.setAttribute('aria-pressed', String(on.has(p))); sync(true);
  });
  sync(false);

  // ---------- "Let's talk pricing": take the package and platforms up to the form ----------
  const head = $('#dmForm .dm-head'), card = $('#dmCard');
  const pick = document.createElement('div'); pick.className = 'pr-pick'; pick.id = 'prPick'; pick.hidden = true; pick.setAttribute('role', 'status');
  head.append(pick);
  $$('.pk-go').forEach(btn => btn.addEventListener('click', () => {
    const pkg = btn.closest('.pk').dataset.pkg;
    const plats = pkg === 'Advanced' ? ['File Server'] : [...on];
    pick.innerHTML = `<span>Quote for <b>${pkg}</b>${plats.length ? ` · ${plats.join(', ')}` : ''}</span><button type="button" aria-label="Remove the package from the request">✕</button>`;
    pick.hidden = false;
    card.scrollIntoView({ behavior: motionOn() ? 'smooth' : 'auto', block: 'center' });
    card.classList.remove('flash'); void card.offsetWidth; card.classList.add('flash');
    setTimeout(() => { const f = $('#dmForm .dm-step.on input'); if (f) f.focus({ preventScroll: true }); }, motionOn() ? 600 : 0);
  }));
  pick.addEventListener('click', e => { if (e.target.closest('button')) { pick.hidden = true; } });
})();
