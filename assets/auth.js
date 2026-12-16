/* Portal sign-in pages: a Show/Hide button on password fields, and the password is cleared as soon as the form is
   sent (these concept pages never send or keep it). Validation and the done panel come from assets/company.js. */
(() => {
  'use strict';
  document.querySelectorAll('.au-eye').forEach(btn => {
    const input = document.getElementById(btn.getAttribute('aria-controls'));
    btn.addEventListener('click', () => {
      const show = input.type === 'password';
      input.type = show ? 'text' : 'password';
      btn.textContent = show ? 'Hide' : 'Show';
      btn.setAttribute('aria-pressed', String(show));
      btn.setAttribute('aria-label', show ? 'Hide password' : 'Show password');
      input.focus();
    });
    btn.setAttribute('aria-label', 'Show password');
  });
  document.querySelectorAll('form.au-form').forEach(form => {
    form.addEventListener('submit', () => {
      // company.js hides the form once it is valid; then the password is wiped
      setTimeout(() => {
        if (!form.hidden) return;
        form.querySelectorAll('input[type="password"], .au-pw input').forEach(i => { i.value = ''; i.type = 'password'; });
        form.querySelectorAll('.au-eye').forEach(b => { b.textContent = 'Show'; b.setAttribute('aria-pressed', 'false'); });
      }, 1500);
    });
  });
})();
