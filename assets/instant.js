/* The live demo: a work email is all it asks. The demo opens in a new tab straight away and the link is emailed
   as a backup. Concept only: nothing is sent.
   DEMO is where "the live demo" lives. It is the new Lepide console prototype; change it here if that moves. */
(() => {
  'use strict';
  const DEMO = 'https://lepide-neew-uii.vercel.app/';
  const form = document.getElementById('iaForm'); if (!form) return;
  const input = document.getElementById('iaEmail'), em = document.getElementById('iaEmailErr'), wrap = input.closest('.dm-f');
  const done = document.getElementById('iaDone');
  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const FREE = /@(gmail|googlemail|yahoo|hotmail|outlook|live|aol|icloud|me|proton(mail)?|gmx|mail|zoho|yandex)\./i;
  const msgFor = v => (!v ? 'Enter your work email.' : !EMAIL.test(v) ? 'Enter your work email in the format name@company.com.'
    : FREE.test(v) ? 'Enter your work email. Personal addresses such as Gmail are not accepted.' : '');
  const check = show => {
    const msg = msgFor(input.value.trim());
    if (show || wrap.classList.contains('bad')) { wrap.classList.toggle('bad', !!msg); em.textContent = msg; input.setAttribute('aria-invalid', String(!!msg)); }
    wrap.classList.toggle('ok', !msg);
    return !msg;
  };
  input.addEventListener('input', () => check(false));
  input.addEventListener('blur', () => { if (input.value.trim()) check(true); });
  done.querySelector('.ia-open').href = DEMO;
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!check(true)) { input.focus(); return; }
    const win = window.open(DEMO, '_blank');   // inside the click, so browsers allow it ('noopener' would hide whether it opened)
    if (win) win.opener = null;
    document.getElementById('iaMail').textContent = input.value.trim();
    done.querySelector('.ia-opened').hidden = !win;
    form.hidden = true; done.hidden = false; done.focus();
  });
  document.getElementById('iaAgain').addEventListener('click', () => { done.hidden = true; form.hidden = false; input.focus(); input.select(); });
})();
