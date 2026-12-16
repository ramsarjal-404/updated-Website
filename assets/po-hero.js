/* Platform Overview hero (styles in assets/po-hero.css): the prompt types itself once, then the visitor can switch
   the AI tool or the policy, send again, or limit who can open the file. Everything happens in the page; nothing is sent. */
(() => {
  'use strict';
  const el = document.querySelector('.ph'); if (!el) return;
  const $ = s => el.querySelector(s), $$ = s => [...el.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const txt = $('.pr-txt span'), use = $('#prUse'), data = $('#prData'), FULL = txt.textContent;
  const ic = n => `<svg class="ic" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  let tool = 'ChatGPT', pol = 'block', fixed = false, T = [];
  const OUT = {
    allow: () => `<b class="ok">${ic('check')}Sent to ${tool}</b><p>The prompt and file go through, and the activity is recorded.</p>`,
    warn: () => `<b class="warn">${ic('alert')}Are you sure?</b><p>The employee sees what was found and decides whether to send it.</p>`,
    block: () => `<b class="bad">${ic('lock')}Blocked and reported</b><p>Nothing reaches ${tool}. Your administrator sees who, what and when.</p>`,
  };
  const drawUse = () => { use.innerHTML = OUT[pol](); };
  const drawData = () => {
    data.innerHTML = fixed
      ? `<b class="ok">${ic('check')}12 people can open this file</b><p>Only Finance, who need it.</p><button type="button" class="pr-fix">Undo</button>`
      : `<b>${ic('users')}214 people can open this file</b><p>Most have never used it.</p><button type="button" class="pr-fix">Limit it to Finance</button>`;
  };
  data.addEventListener('click', e => { if (e.target.closest('.pr-fix')) { fixed = !fixed; drawData(); $('.pr-fix').focus({ preventScroll: true }); } });
  const clear = () => { T.forEach(clearTimeout); T = []; };
  const later = (f, ms) => T.push(setTimeout(f, ms));
  const send = ms => {
    clear(); txt.textContent = FULL; if (calm) return drawUse();
    el.classList.add('wait'); el.classList.remove('scan'); void el.offsetWidth; el.classList.add('scan');
    later(() => { drawUse(); el.classList.remove('wait'); }, ms);
  };
  const tools = $$('.pr-tools button');
  tools.forEach(b => b.addEventListener('click', () => { tools.forEach(x => x.setAttribute('aria-pressed', x === b)); tool = b.textContent.trim(); send(700); }));
  const opts = $$('.pr-seg button');
  const pick = b => { opts.forEach(x => { x.setAttribute('aria-checked', x === b); x.tabIndex = x === b ? 0 : -1; }); pol = b.dataset.v; send(450); };
  opts.forEach((b, i) => {
    b.addEventListener('click', () => pick(b));
    b.addEventListener('keydown', e => { const d = { ArrowLeft: -1, ArrowUp: -1, ArrowRight: 1, ArrowDown: 1 }[e.key]; if (!d) return; e.preventDefault(); const n = opts[(i + d + opts.length) % opts.length]; pick(n); n.focus(); });
  });
  $('.pr-send').addEventListener('click', () => send(900));
  drawUse(); drawData();
  // first visit: type the prompt, then scan the file and show the result
  if (!calm) {
    el.classList.add('wait'); txt.textContent = '';
    [...FULL].forEach((_, i) => later(() => { txt.textContent = FULL.slice(0, i + 1); }, 500 + i * 26));
    later(() => send(900), 500 + FULL.length * 26 + 250);
  }
})();
