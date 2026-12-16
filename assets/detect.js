/* Lepide Detect page: small working copies of the product. All data is illustrative; names and report columns follow the live page's screenshots. */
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
  const toast = (el, msg) => { $('span', el).textContent = msg; el.classList.add('show'); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove('show'), 3200); };
  const pad = n => String(n).padStart(2, '0');
  const stamp = d => `${pad(d.getDate())}-${pad(d.getMonth() + 1)}-${d.getFullYear()} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;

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

  // ---------- hero art: depth on the pointer, and the anomaly bars answer hover ----------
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
      b.append(tip); tip.textContent = `${b.dataset.v} anomalies · ${b.dataset.d}`;
    }));
  }

  // ---------- 1 · live alert feed ----------
  const app = $('#dtApp');
  if (app) {
    const T = {
      insider: { n: 'Insider threats', i: 'users' }, account: { n: 'Compromised accounts', i: 'key' },
      ransom: { n: 'Ransomware', i: 'file-search' }, brute: { n: 'Brute force attacks', i: 'lock' }, priv: { n: 'Privilege creep', i: 'shield' }
    };
    const AL = [
      { t: 'brute', a: 'Potential brute force attack', u: 'Paul.Allen', s: 'Critical', w: 'ROGSTRIX-SCAR', ev: ['42 failed logons in 2 minutes', 'Logons came from one machine, ROGSTRIX-SCAR', 'Pattern matched the brute force threat model'], r: ['Account locked', 'Admin notified by email'] },
      { t: 'ransom', a: 'Mass file rename', u: 'Lee.Russell', s: 'Critical', w: 'FS01', ev: ['1,204 files renamed in 3 minutes', 'New file extension seen on every file', 'Pattern matched the ransomware threat model'], r: ['Ransomware script run: user session stopped', 'Share access removed for Lee.Russell', 'Admin notified by email'] },
      { t: 'insider', a: 'Sensitive files copied out of hours', u: 'Neal.Gamby', s: 'High', w: 'FS01', ev: ['412 files with sensitive data copied at 02:14', 'Neal normally works 09:00 to 18:00', 'Copy volume 30 times above his normal'], r: ['Admin notified by email', 'Alert added to the investigation queue'] },
      { t: 'priv', a: 'Added to a privileged group', u: 'Ash.Williams', s: 'High', w: 'DMD01', ev: ['Ash.Williams added to Domain Admins', 'Added by an account outside the IT team', 'Third privileged group added this month'], r: ['Change flagged for review', 'Admin notified by email'] },
      { t: 'account', a: 'Logon from a new location', u: 'Kelly.Maxwell', s: 'Medium', w: 'Entra ID', ev: ['Successful sign-in from a country never seen before', 'Previous sign-in was 40 minutes earlier from London', 'Travel between the two is impossible'], r: ['Session revoked', 'Password reset required at next sign-in'] },
      { t: 'insider', a: 'Mass delete behaviors (User)', u: 'Marty.Byrde', s: 'High', w: 'DMD01', ev: ['36 user accounts deleted in 5 minutes', 'Marty deletes about 2 accounts a month', 'Pattern matched the mass delete threat model'], r: ['Admin notified by email', 'Deleted accounts listed for restore'] },
      { t: 'account', a: 'Potential password compromise', u: 'Justin.Hammer', s: 'Medium', w: 'DMD02', ev: ['Password changed from an unknown machine', 'Followed by access to 64 folders he never uses', 'Pattern matched the password compromise model'], r: ['Account disabled', 'Admin notified by email'] },
      { t: 'priv', a: 'Modifications to critical groups', u: 'Lou.Bloom', s: 'Medium', w: 'Entra ID', ev: ['Global Administrators group changed', 'Owner added without a change ticket', 'Group is on the critical list'], r: ['Change flagged for review'] }
    ];
    const SEV = { Critical: 'hi', High: 'hi', Medium: 'med' };
    const SEEN = 6, now = Date.now(); let uid = 0, nextI = SEEN;
    let log = AL.slice(0, SEEN).map((a, i) => ({ ...a, id: ++uid, at: new Date(now - (i + 1) * 131000 - i * i * 19000) }));
    let type = 'all', q = '', sel = null, liveOn = true, inView = false, hover = false, liveT = 0;
    const tree = $('#dtTree'), rowsEl = $('#dtRows'), drawer = $('#dtDrawer'), emptyEl = $('#dtEmpty'), toastEl = $('#dtToast');
    tree.innerHTML = `<button type="button" data-t="all" aria-pressed="true"><span class="tile">${ic('detect')}</span>All threats <em></em></button>` + Object.entries(T).map(([k, v]) => `<button type="button" data-t="${k}" aria-pressed="false"><span class="tile">${ic(v.i)}</span>${v.n} <em></em></button>`).join('');
    const visible = () => log.filter(e => (type === 'all' || e.t === type) && (!q || `${e.a} ${e.u} ${e.w} ${e.s}`.toLowerCase().includes(q)));
    function draw(mode) {
      const v = visible().slice(0, app.clientWidth < 600 ? 4 : 7);
      const c = { all: log.filter(e => !e.ack).length }; log.forEach(e => { if (!e.ack) c[e.t] = (c[e.t] || 0) + 1; });
      $$('button', tree).forEach(b => { $('em', b).textContent = c[b.dataset.t] || 0; });
      rowsEl.innerHTML = v.map((e, i) => `<tr tabindex="0" data-id="${e.id}" aria-label="${esc(e.a)} for ${esc(e.u)}, ${e.s}. Open details." class="${e.id === sel ? 'sel ' : ''}${mode === 'all' ? 'in ' : ''}${mode === e.id ? 'in fresh' : ''}" style="--r:${i}">
        <td data-l="When">${stamp(e.at)}</td><td data-l="Alert" title="${esc(e.a)}"><span>${esc(e.a)}</span></td><td data-l="User" class="who">${esc(e.u)}</td>
        <td data-l="Severity">${e.ack ? '<span class="cx-chip ok">Acknowledged</span>' : `<span class="cx-chip ${SEV[e.s]}">${e.s}</span>`}</td></tr>`).join('');
      const tot = visible().length;
      emptyEl.hidden = !!tot; emptyEl.textContent = tot ? '' : (q ? `No alerts match "${q}".` : 'No results match your search or filters.');
      $('#dtCount').textContent = `${tot} alert${tot === 1 ? '' : 's'}`;
      $('#dtFoot').textContent = `Total alerts: ${tot}`;
    }
    function openDrawer(id, focus) {
      const e = log.find(x => x.id === id); if (!e) return;
      sel = id; draw();
      drawer.innerHTML = `<div class="cx-dh"><h4>${esc(e.a)}</h4><button type="button" class="cx-x" data-close aria-label="Close details">${ic('x')}</button></div>
        <div class="cx-db"><div class="cx-w4">
          <div><small>${ic('user')}Who</small><b>${esc(e.u)}</b></div>
          <div><small>${ic('alert')}Severity</small><b>${e.s}</b><span>${esc(T[e.t].n)}</span></div>
          <div><small>${ic('clock')}When</small><b>${stamp(e.at)}</b></div>
          <div><small>${ic('server')}Where</small><b>${esc(e.w)}</b></div></div>
          <div><div class="dt-sec">What happened</div><ol class="cx-steps">${e.ev.map((s, k) => `<li><i>${k + 1}</i><span>${esc(s)}</span></li>`).join('')}</ol></div>
          <div><div class="dt-sec">Automated response</div><div class="dt-resp">${e.r.map(s => `<div>${ic('check')}${esc(s)}</div>`).join('')}</div></div></div>
        <div class="cx-df"><button type="button" class="cx-btn" data-close>Close</button>${e.ack ? '' : `<button type="button" class="cx-btn pri" data-ack="${e.id}">${ic('check')}Acknowledge</button>`}</div>`;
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
      const a = e.target.closest('[data-ack]');
      if (a) { const ev = log.find(x => x.id === +a.dataset.ack); ev.ack = true; openDrawer(ev.id); toast(toastEl, `${ev.a} acknowledged.`); }
    });
    drawer.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); closeDrawer(); } });
    tree.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      type = b.dataset.t; $$('button', tree).forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      const name = type === 'all' ? 'All threats' : T[type].n;
      $('#dtName').textContent = name;
      $('#dtDesc').textContent = type === 'all' ? 'Alerts raised by your active threat models, newest first.' : `Alerts for ${name.toLowerCase()}, newest first.`;
      if (sel) { sel = null; drawer.classList.remove('open'); }
      draw('all');
    });
    $('#dtQ').addEventListener('input', e => { q = e.target.value.trim().toLowerCase(); draw(); });
    $('#dtAck').addEventListener('click', () => { const v = visible().filter(e => !e.ack); v.forEach(e => e.ack = true); draw(); toast(toastEl, v.length ? `${v.length} alert${v.length === 1 ? '' : 's'} acknowledged.` : 'Nothing left to acknowledge.'); });
    const liveBtn = $('#dtLive');
    const push = () => { const b = AL[nextI++ % AL.length]; const e = { ...b, id: ++uid, at: new Date(), ack: false }; log.unshift(e); if (log.length > 40) log.pop(); draw(e.id); };
    const syncLive = () => {
      const run = liveOn && inView && !hover && !sel && motionOn();
      if (run && !liveT) liveT = setInterval(push, 4600);
      else if (!run && liveT) { clearInterval(liveT); liveT = 0; }
    };
    const res = $('.cx-res', app), hold = v => () => { hover = v; syncLive(); };
    res.addEventListener('pointerenter', hold(true)); res.addEventListener('pointerleave', hold(false));
    res.addEventListener('focusin', hold(true)); res.addEventListener('focusout', hold(false));
    liveBtn.addEventListener('click', () => { liveOn = !liveOn; liveBtn.setAttribute('aria-pressed', String(liveOn)); $('span', liveBtn).textContent = liveOn ? 'Live' : 'Paused'; syncLive(); });
    if (!motionOn()) { liveOn = false; liveBtn.setAttribute('aria-pressed', 'false'); $('span', liveBtn).textContent = 'Paused'; }
    addEventListener('lp-motion-change', syncLive);
    new MutationObserver(syncLive).observe(drawer, { attributes: true, attributeFilter: ['class'] });
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { inView = es[0].isIntersecting; syncLive(); }, { threshold: .35 }).observe(app);
    draw('all');
  }

  // ---------- 2 · anomaly analysis (users and totals from the live page's screenshot) ----------
  const an = $('#anPanel');
  if (an) {
    const base = [2, 1, 1, 1, 1, 2, 4, 14, 30, 38, 40, 36, 30, 34, 38, 36, 30, 22, 10, 6, 4, 3, 2, 2];
    const U = [
      { u: 'LPDE4\\Neal.Gamby', c: 'File Server', n: 528, spikes: { 2: 92 }, why: '412 files with sensitive data copied at 02:00, far outside his normal hours.' },
      { u: 'LPDE4\\Marty.Byrde', c: 'File Server', n: 159, spikes: { 3: 54, 4: 40 }, why: 'Logged in to FS01 at 03:00 and stayed active, which he has never done before.' },
      { u: 'LPDE4\\Kelly.Maxwell', c: 'File Server', n: 132, spikes: { 13: 88 }, why: 'Opened 96 folders she has never used, in a single hour.' },
      { u: 'LPDE4\\Justin.Hammer', c: 'File Server', n: 99, spikes: { 16: 100 }, why: 'Renamed 99 files in 4 minutes, the start of a ransomware-like pattern.' }
    ];
    let cur = 0;
    const chart = i => {
      const p = U[i], max = 100;
      return `<div class="an-chart"><div class="an-ct"><span><b>${esc(p.u.split('\\')[1])}</b> · activity by hour, today</span><span>Learned normal</span></div>
        <div class="an-plot"><span class="an-band" style="--b:42%"></span>${base.map((v, h) => { const x = p.spikes[h]; return `<i class="${x ? 'x' : ''}" style="--h:${Math.max(3, (x || v) / max * 100)}%;--n:${h}" title="${pad(h)}:00"></i>`; }).join('')}</div>
        <div class="an-ax"><span>00:00</span><span>06:00</span><span>12:00</span><span>18:00</span><span>23:00</span></div>
        <div class="an-key"><span><i></i>Normal activity</span><span><i class="x"></i>Anomaly</span><span><i class="b"></i>Learned normal range</span></div>
        <div class="an-why">${ic('alert')}<span>${esc(p.why)}</span></div></div>`;
    };
    const draw = () => {
      an.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>Anomaly analysis</h4><span class="cx-chip info">File Server</span></div>
        <div class="an-head"><span>User</span><span>Component(s)</span><span>Total anomalies</span></div>
        <div class="an-rows" role="group" aria-label="Users">${U.map((p, i) => `<button type="button" aria-pressed="${i === cur}" data-i="${i}"><span><b>${esc(p.u)}</b></span><span>${p.c}</span><em>${p.n}</em></button>`).join('')}</div>
        ${chart(cur)}</div>`;
    };
    an.addEventListener('click', e => { const b = e.target.closest('[data-i]'); if (!b) return; cur = +b.dataset.i; draw(); $(`[data-i="${cur}"]`, an).focus(); });
    draw();
  }

  // ---------- 3 · threat models (names from the console's alert configuration) ----------
  const tm = $('#tmPanel');
  if (tm) {
    const M = [
      ['Potential brute force attack', 'Repeated failed logons against one account', false],
      ['Mass delete behaviors (User)', 'Many user accounts deleted in a short time', true],
      ['Mass delete behaviors (OU)', 'Organizational units removed in bulk', true],
      ['Potential business disruption', 'Changes that could stop critical services', false],
      ['Increased threat surface area', 'Sensitive data suddenly open to more people', true],
      ['Potential password compromises', 'Password changes followed by unusual access', false],
      ['Modifications to critical groups', 'Changes to admin and other critical groups', true],
      ['Mass file modifications', 'Bulk renames or edits that look like ransomware', true]
    ].map(([n, d, on]) => ({ n, d, on }));
    const count = () => { const k = M.filter(m => m.on).length; $('#tmCount').innerHTML = `<b>${k} of ${M.length}</b> threat models active`; };
    tm.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>Threat models</h4><span class="cx-chip" id="tmChip"></span></div><div>${M.map((m, i) => `<div class="tm-row"><span><b>${m.n}</b><small>${m.d}</small></span><span class="cx-chip ${m.on ? 'ok' : 'hi'}" data-st="${i}">${m.on ? 'Enabled' : 'Disabled'}</span><button class="sw" type="button" role="switch" aria-checked="${m.on}" aria-label="${m.n}" data-i="${i}"></button></div>`).join('')}</div></div><div class="cx-toast" role="status"><svg class="ic" aria-hidden="true"><use href="#i-check"/></svg><span></span></div>`;
    const chip = () => { $('#tmChip').textContent = `${M.length} alerts`; };
    tm.addEventListener('click', e => {
      const b = e.target.closest('.sw'); if (!b) return;
      const m = M[+b.dataset.i]; m.on = !m.on;
      b.setAttribute('aria-checked', String(m.on));
      const st = $(`[data-st="${b.dataset.i}"]`, tm); st.className = `cx-chip ${m.on ? 'ok' : 'hi'}`; st.textContent = m.on ? 'Enabled' : 'Disabled';
      count(); toast($('.cx-toast', tm), m.on ? `${m.n} is now watching in the background.` : `${m.n} switched off.`);
    });
    chip(); count();
  }

  // ---------- 4 · workflow builder (steps from the live page's screenshot) ----------
  const wf = $('#wfPanel');
  if (wf) {
    const EV = [
      ['10:02:11', 'Members added to group', 'Entra ID', 'Paul.Allen added to Global Admins', 'Paul.Allen', 1],
      ['10:03:52', 'File read', 'File Server', 'Budget forecast.xlsx', 'Lee.Russell', 0],
      ['10:05:40', 'Password change successful', 'Active Directory', 'svc-backup password changed', 'Paul.Allen', 2],
      ['10:06:05', 'Logon successful', 'Active Directory', 'svc-backup signed in on DMD01', 'svc-backup', 0]
    ];
    wf.innerHTML = `<div class="cx-card"><div class="cx-rhead"><h4>Threat detection workflow</h4><span class="cx-chip info">Select actions</span></div>
      <div class="wf-steps"><div class="wf-step"><i>1</i><span><b>Members added to group</b><small>Entra ID</small></span><span class="cx-chip">Filter applied</span></div><div class="wf-step"><i>2</i><span><b>Password change successful</b><small>Active Directory</small></span><span class="cx-chip">Filter applied</span></div></div>
      <div class="wf-opts"><label><input type="checkbox" id="wfSeq" checked> Send alert only when actions happen in this sequence</label><label><input type="checkbox" id="wfUser" checked> Send alert only when the same user makes all changes</label><label>Delay between first and last action <select id="wfDelay" aria-label="Delay between first and last action"><option value="1">1 minute</option><option value="2">2 minutes</option><option value="5" selected>5 minutes</option><option value="10">10 minutes</option></select></label></div>
      <div class="wf-run"><button class="cx-btn pri" type="button" id="wfTest">${ic('refresh')}Test workflow</button></div>
      <div class="wf-log" id="wfLog" aria-live="polite"><div class="wait">Waiting for events…</div></div></div>`;
    const logEl = $('#wfLog'); let timers = [];
    const run = () => {
      timers.forEach(clearTimeout); timers = []; logEl.innerHTML = '';
      const delay = +$('#wfDelay').value, same = $('#wfUser').checked;
      const gap = 3 + 29 / 60;   // minutes between step 1 and step 2 in the replay
      const fires = delay >= gap;
      const lines = EV.map(([t, a, c, d, u, step]) => `<div data-s="${step}"><span>${t}</span><span>${a} · ${c} · ${d} (${u})</span></div>`);
      const result = fires ? `<div class="res y">Alert raised: privilege escalation path. Paul.Allen made both changes ${'3 min 29 s'} apart${same ? ', as the same user' : ''}.</div>` : `<div class="res n">No alert: the two actions were 3 min 29 s apart, outside the ${delay} minute window.</div>`;
      const stepMs = motionOn() ? 650 : 0;
      lines.forEach((l, i) => timers.push(setTimeout(() => { logEl.insertAdjacentHTML('beforeend', l); const row = logEl.lastElementChild; if (+row.dataset.s) row.classList.add('m'); else row.classList.add('on'); }, i * stepMs)));
      timers.push(setTimeout(() => logEl.insertAdjacentHTML('beforeend', result), lines.length * stepMs + (stepMs ? 250 : 0)));
    };
    $('#wfTest').addEventListener('click', run);
    ['wfDelay', 'wfSeq', 'wfUser'].forEach(id => $('#' + id).addEventListener('change', () => { if (logEl.querySelector('.res')) run(); }));
  }
})();
