/* Free tool pages: the download panel at #GetFreeware.
   The live site emails the download link after a short form. This prototype checks the fields and shows the
   "check your inbox" state; nothing is sent. Every "Download free tool" button on the page scrolls here and
   puts the cursor in the first field; arriving from another page with #GetFreeware does the same. */
(() => {
  'use strict';
  const sec = document.getElementById('GetFreeware'), form = document.getElementById('ftForm');
  if (!sec || !form) return;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !reduce.matches);
  const done = document.getElementById('ftDone'), sum = $('.ft-sum', form), go = $('.ft-go', form);
  const fields = $$('.ft-f', form), firstInput = $('input', form);

  /* arriving at the panel */
  const focusTarget = () => (form.hidden ? done : firstInput).focus({ preventScroll: true });
  const arrive = () => {
    focusTarget();   // focus first, without scrolling, so keyboard and screen reader users are in the form at once
    if (window.lpLenis && motionOn()) window.lpLenis.scrollTo(sec, { offset: -96 });
    else sec.scrollIntoView({ block: 'start', behavior: motionOn() ? 'smooth' : 'auto' });
  };
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href*="#GetFreeware"]');
    if (!a || a.pathname !== location.pathname || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    history.replaceState(null, '', '#GetFreeware');
    arrive();
  });
  if (location.hash === '#GetFreeware') addEventListener('load', () => setTimeout(focusTarget, 80));

  /* field checks: each message names the field and says how to fix it */
  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const FREE = /@(gmail|googlemail|yahoo|hotmail|outlook|live|icloud|aol|proton|protonmail|gmx|mail)\./i;
  const rules = {
    ftName: v => (v ? '' : 'Enter your full name.'),
    ftEmail: v => (!v ? 'Enter your business email.'
      : !EMAIL.test(v) ? 'Enter your business email in the format name@company.com.'
      : FREE.test(v) ? 'Enter your work email. Personal addresses such as Gmail are not accepted.' : ''),
    ftCo: v => (v ? '' : 'Enter your company name.'),
  };
  const check = (f, show) => {
    const el = $('input', f), msg = rules[el.id](el.value.trim());
    if (show || f.classList.contains('bad')) {
      f.classList.toggle('bad', !!msg);
      $('em', f).textContent = msg;
      el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    }
    return msg;
  };
  fields.forEach(f => {
    const el = $('input', f);
    el.addEventListener('input', () => {
      check(f, false);
      if (!sum.hidden && !fields.some(x => x.classList.contains('bad'))) sum.hidden = true;
    });
    el.addEventListener('blur', () => { if (el.value.trim()) check(f, true); });
  });

  /* the summary above the fields lists what to fix, each item jumps to its field */
  const summarise = bad => {
    sum.textContent = '';
    const p = document.createElement('p');
    p.textContent = bad.length === 1 ? 'Fix 1 field to get your download link:' : `Fix ${bad.length} fields to get your download link:`;
    const ul = document.createElement('ul');
    bad.forEach(f => {
      const el = $('input', f), li = document.createElement('li'), a = document.createElement('a');
      a.href = '#' + el.id; a.textContent = $('em', f).textContent;
      a.addEventListener('click', ev => { ev.preventDefault(); el.focus(); });
      li.append(a); ul.append(li);
    });
    sum.append(p, ul);
    sum.hidden = false;
  };

  form.addEventListener('submit', e => {
    e.preventDefault();
    const bad = fields.filter(f => check(f, true));
    if (bad.length) { summarise(bad); $('input', bad[0]).focus(); return; }
    sum.hidden = true;
    const label = $('span', go), was = label.textContent;
    label.textContent = 'Sending…'; go.setAttribute('aria-busy', 'true'); go.disabled = true;
    setTimeout(() => {
      const first = $('#ftName').value.trim().split(/\s+/)[0];
      $('[data-name-out]', done).textContent = first ? ', ' + first : '';
      $('[data-email-out]', done).textContent = $('#ftEmail').value.trim();
      label.textContent = was; go.removeAttribute('aria-busy'); go.disabled = false;
      form.hidden = true; done.hidden = false; done.focus();
    }, motionOn() ? 900 : 0);
  });
  $('.ft-redo', done).addEventListener('click', () => {
    done.hidden = true; form.hidden = false;
    const em = $('#ftEmail'); em.focus(); em.select();
  });
})();
