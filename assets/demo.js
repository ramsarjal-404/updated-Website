/* Book a demo: a two-step form ("About you", then "Your company") with live validation, a company name guessed from
   the work email, a country picked from the browser's region, a type-to-filter country list and the dialling code
   in front of the phone number. This is a concept page: the form sends nothing anywhere. */
(() => {
  'use strict';
  const form = document.getElementById('dmForm');
  if (!form) return;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // the live page's country list
  const COUNTRIES = "Afghanistan|Albania|Algeria|American Samoa|Andorra|Angola|Anguilla|Antigua and Barbuda|Argentina|Armenia|Aruba|Australia|Austria|Azerbaijan|Bahamas|Bahrain|Bangladesh|Barbados|Belarus|Belgium|Belize|Benin|Bermuda|Bhutan|Bolivia|Botswana|Bouvet Island|Brazil|British Indian Ocean Territory|British Virgin Islands|Brunei|Bulgaria|Burkina Faso|Burundi|Cambodia|Cameroon|Canada|Cape Verde|Cayman Islands|Central African Republic|Chad|Chile|China|Christmas Island|Cocos Islands|Colombia|Comoros|Cook Islands|Costa Rica|Cote d'Ivoire|Croatia|Cuba|Curaçao|Cyprus|Czech Republic|Democratic Republic of the Congo|Denmark|Djibouti|Dominica|Dominican Republic|East Timor|Ecuador|Egypt|El Salvador|Equatorial Guinea|Eritrea|Estonia|Ethiopia|Falkland Islands (Malvinas)|Faroe Islands|Fiji|Finland|France|French Guiana|French Polynesia|French Southern Territories|Gabon|Gambia|Georgia|Germany|Ghana|Gibraltar|Greece|Greenland|Grenada|Guadeloupe|Guam|Guatemala|Guernsey|Guinea|Guinea-Bissau|Guyana|Haiti|Heard Island|Honduras|Hong Kong|Hungary|Iceland|India|Indonesia|Iran|Iraq|Ireland|Isle of Man|Israel|Italy|Jamaica|Japan|Jersey|Jordan|Kazakhstan|Kenya|Kiribati|Kosovo|Kuwait|Kyrgyzstan|Latvia|Lebanon|Lesotho|Liberia|Libya|Liechtenstein|Lithuania|Luxembourg|Macau|Madagascar|Malawi|Malaysia|Maldives|Mali|Malta|Marshall Islands|Martinique|Mauritania|Mauritius|Mayotte|Mexico|Micronesia|Moldova|Monaco|Mongolia|Montenegro|Montserrat|Morocco|Mozambique|Myanmar|Namibia|Nauru|Nepal|Netherlands|New Caledonia|New Zealand|Nicaragua|Niger|Nigeria|Niue|Norfolk Island|North Korea|Northern Marianas|Norway|Oman|Pakistan|Palau|Palestine|Panama|Papua New Guinea|Paraguay|Peru|Philippines|Pitcairn|Poland|Portugal|Puerto Rico|Qatar|Romania|Russia|Rwanda|Réunion|Saint Barthélemy|Saint Helena|Saint Lucia|Saint Martin|Saint Pierre and Miquelon|Samoa|San Marino|Sao Tome & Principe|Saudi Arabia|Senegal|Serbia|Seychelles|Sierra Leone|Singapore|Sint Maarten|Slovakia|Slovenia|Solomon Islands|Somalia|South Africa|South Georgia and the South Sandwich Islands|South Korea|South Sudan|Spain|Sri Lanka|Sudan|Suriname|Svalbard|Swaziland|Sweden|Switzerland|Syria|Taiwan|Tajikistan|Tanzania|Thailand|Timor-Leste|Togo|Tokelau|Tonga|Trinidad and Tobago|Tunisia|Turkey|Turkmenistan|Turks and Caicos|Tuvalu|U.S. Virgin Islands|Uganda|Ukraine|United Arab Emirates|United Kingdom|United States|Uruguay|Uzbekistan|Vanuatu|Vatican City|Venezuela|Vietnam|Western Sahara|Yemen|Zambia|Zimbabwe|Åland Islands".split('|');
  // dialling codes for the countries most demo requests come from; others simply show no prefix
  const DIAL = { 'United States': '+1', 'Canada': '+1', 'United Kingdom': '+44', 'Ireland': '+353', 'Australia': '+61', 'New Zealand': '+64', 'India': '+91', 'Germany': '+49', 'France': '+33', 'Netherlands': '+31', 'Belgium': '+32', 'Spain': '+34', 'Italy': '+39', 'Portugal': '+351', 'Switzerland': '+41', 'Austria': '+43', 'Sweden': '+46', 'Norway': '+47', 'Denmark': '+45', 'Finland': '+358', 'Poland': '+48', 'Czech Republic': '+420', 'Greece': '+30', 'Turkey': '+90', 'Israel': '+972', 'United Arab Emirates': '+971', 'Saudi Arabia': '+966', 'Qatar': '+974', 'South Africa': '+27', 'Nigeria': '+234', 'Kenya': '+254', 'Egypt': '+20', 'Singapore': '+65', 'Malaysia': '+60', 'Philippines': '+63', 'Indonesia': '+62', 'Thailand': '+66', 'Vietnam': '+84', 'Japan': '+81', 'South Korea': '+82', 'China': '+86', 'Hong Kong': '+852', 'Taiwan': '+886', 'Pakistan': '+92', 'Bangladesh': '+880', 'Sri Lanka': '+94', 'Brazil': '+55', 'Mexico': '+52', 'Argentina': '+54', 'Chile': '+56', 'Colombia': '+57', 'Peru': '+51' };
  const lower = COUNTRIES.map(c => c.toLowerCase());
  const canon = v => { const i = lower.indexOf(v.trim().toLowerCase()); return i < 0 ? '' : COUNTRIES[i]; };

  const FREE = /@(gmail|googlemail|yahoo|hotmail|outlook|live|aol|icloud|me|proton(mail)?|gmx|mail|zoho|yandex)\./i;
  const rules = {
    email: v => !v.trim() ? 'Enter your business email.' : !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? 'Enter your business email in the format name@company.com.' : FREE.test(v) ? 'Enter your work email. Personal addresses such as Gmail are not accepted.' : '',
    first: v => v.trim() ? '' : 'Enter your first name.',
    last: v => v.trim() ? '' : 'Enter your last name.',
    company: v => v.trim() ? '' : 'Enter your company name.',
    industry: v => v ? '' : 'Choose your industry.',
    country: v => canon(v) ? '' : v.trim() ? 'Choose your country from the list.' : 'Choose your country.',
    phone: v => { const n = v.replace(/[^\d]/g, '').length; return !n || n >= 6 ? '' : 'Enter a phone number with at least 6 digits, or leave it empty.'; }
  };
  const STEP1 = ['email', 'first', 'last'], STEP2 = ['company', 'industry', 'country', 'phone'];
  const el = n => form.elements[n];
  const touched = new Set();
  const size = $('#fSize');

  const check = (name, show) => {
    const f = el(name), wrap = f.closest('.dm-f'), msg = rules[name](f.value);
    if (f.tagName === 'SELECT') f.classList.toggle('has', !!f.value);
    wrap.classList.toggle('ok', !msg);
    if (show) { wrap.classList.toggle('bad', !!msg); $('em', wrap).textContent = msg; f.setAttribute('aria-invalid', String(!!msg)); }
    return !msg;
  };
  const checkSize = show => { const ok = !!form.elements.size.value; if (show) { size.classList.toggle('bad', !ok); $('em', size).textContent = ok ? '' : 'Choose your company size.'; } return ok; };
  const meter = () => {
    const done = [...STEP1, ...STEP2].filter(n => !rules[n](el(n).value)).length + (form.elements.size.value ? 1 : 0);
    $('#dmBar').style.width = (done / 8 * 100) + '%';
  };
  [...STEP1, ...STEP2].forEach(n => {
    const f = el(n), m = $('em', f.closest('.dm-f')); m.id = f.id + 'Msg'; f.setAttribute('aria-describedby', m.id);
    f.addEventListener('blur', () => { if (f.value || touched.has(n)) { touched.add(n); check(n, true); } meter(); });
    f.addEventListener('input', () => { check(n, touched.has(n)); meter(); Object.values(sums).forEach(sm => { if (!sm.hidden && !form.querySelector('.bad')) sm.hidden = true; }); });
    if (f.tagName === 'SELECT') f.addEventListener('change', () => { touched.add(n); check(n, true); meter(); });
  });
  form.addEventListener('change', e => { if (e.target.name === 'size') { checkSize(true); meter(); } });
  const shake = wrap => { wrap.classList.remove('shake'); void wrap.offsetWidth; wrap.classList.add('shake'); };
  const NAMES = { email: 'business email', first: 'first name', last: 'last name', company: 'company name', size: 'company size', industry: 'industry', country: 'country', phone: 'phone number' };
  const sums = {};
  const summarise = (btnId, names) => {
    let sum = sums[btnId];
    if (!sum) { sum = sums[btnId] = document.createElement('p'); sum.className = 'dm-sum'; sum.setAttribute('role', 'alert'); $('#' + btnId).before(sum); }
    if (!names.length) { sum.hidden = true; return; }
    const list = names.map(n => NAMES[n]);
    const words = list.length === 1 ? list[0] : list.slice(0, -1).join(', ') + ' and ' + list[list.length - 1];
    sum.textContent = (names.length === 1 ? 'Fix your ' : `Fix ${names.length} fields: your `) + words + '.';
    sum.hidden = false;
  };

  // ---------- steps ----------
  const steps = $$('.dm-step', form), sIn = [$('#dmS1'), $('#dmS2')];
  const go = (n, dir) => {
    steps.forEach((s, i) => { const on = i === n - 1; s.classList.toggle('on', on); s.classList.remove('fwd', 'bwd'); if (on && dir) s.classList.add(dir); s.disabled = !on; });
    sIn[0].classList.toggle('on', n === 1); sIn[0].classList.toggle('done', n === 2); sIn[1].classList.toggle('on', n === 2);
    sIn.forEach((s, i) => s.toggleAttribute('aria-current', i === n - 1));
  };
  const toStep2 = () => {
    STEP1.forEach(n => touched.add(n));
    const bad = STEP1.filter(n => !check(n, true));
    summarise('dmNext', bad);
    if (bad.length) { shake(el(bad[0]).closest('.dm-f')); el(bad[0]).focus(); return; }
    // smart defaults: the company from the email's domain, the country from the browser's region
    const co = el('company');
    if (!co.value.trim()) {
      const host = el('email').value.split('@')[1] || '', parts = host.toLowerCase().split('.');
      const base = parts.length > 2 && /^(co|com|org|net|ac|gov)$/.test(parts[parts.length - 2]) ? parts[parts.length - 3] : parts[parts.length - 2];
      if (base) { co.value = base.split(/[-_]/).map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' '); $('#dmGuess').hidden = false; check('company', false); }
    }
    const ct = el('country');
    if (!ct.value) {
      try { const reg = new Intl.Locale(navigator.language).maximize().region; const name = reg && new Intl.DisplayNames(['en'], { type: 'region' }).of(reg); if (name && canon(name)) { ct.value = canon(name); check('country', false); setDial(); } } catch (e) {}
    }
    meter(); go(2, 'fwd');
    // focus the first thing still to fill in, in the order the fields appear
    const next = ['company', 'size', 'industry', 'country', 'phone'].find(n => n === 'size' ? !form.elements.size.value : rules[n](el(n).value));
    (next === 'size' ? form.elements.size[0] : el(next || 'phone')).focus({ preventScroll: true });
  };
  $('#dmNext').addEventListener('click', toStep2);
  STEP1.forEach(n => el(n).addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); toStep2(); } }));
  $('#dmBack').addEventListener('click', () => { go(1, 'bwd'); el('email').focus({ preventScroll: true }); });
  el('company').addEventListener('input', () => { $('#dmGuess').hidden = true; });

  // ---------- country: type to filter ----------
  const ct = el('country'), list = $('#dmCountries'), cWrap = ct.closest('.dm-f');
  let opts = [], act = -1;
  const setDial = () => {
    const code = DIAL[canon(ct.value)] || '', dial = $('#dmDial'), ph = $('.dm-phone');
    dial.textContent = code; ph.classList.toggle('has-dial', !!code);
    ph.style.setProperty('--dw', code ? (dial.getBoundingClientRect().width || code.length * 9) + 'px' : '0px');
  };
  // all: show every country (when the field opens), with the current one highlighted; otherwise filter by what's typed
  const openList = all => {
    const cur = canon(ct.value), q = all ? '' : ct.value.trim().toLowerCase();
    const starts = COUNTRIES.filter(c => c.toLowerCase().startsWith(q)), inside = q ? COUNTRIES.filter(c => !c.toLowerCase().startsWith(q) && c.toLowerCase().includes(q)) : [];
    opts = all ? COUNTRIES.slice() : [...starts, ...inside].slice(0, 60); act = all && cur ? opts.indexOf(cur) : opts.length ? 0 : -1;
    const mark = c => { if (!q) return esc(c); const i = c.toLowerCase().indexOf(q); return esc(c.slice(0, i)) + '<mark>' + esc(c.slice(i, i + q.length)) + '</mark>' + esc(c.slice(i + q.length)); };
    list.innerHTML = opts.length ? opts.map((c, i) => `<li role="option" id="dmC${i}" aria-selected="${i === act}" data-c="${esc(c)}">${mark(c)}</li>`).join('') : '<li class="none" role="option" aria-disabled="true">No country matches</li>';
    list.hidden = false; ct.setAttribute('aria-expanded', 'true'); ct.setAttribute('aria-activedescendant', act >= 0 ? 'dmC' + act : '');
    if (act >= 0) { const li = $('#dmC' + act); list.scrollTop = li.offsetTop - list.clientHeight / 2 + li.offsetHeight / 2; }
  };
  const closeList = () => { list.hidden = true; ct.setAttribute('aria-expanded', 'false'); ct.removeAttribute('aria-activedescendant'); };
  const pick = c => { ct.value = c; closeList(); touched.add('country'); check('country', true); setDial(); meter(); };
  const move = d => { if (!opts.length) return; act = (act + d + opts.length) % opts.length; $$('li', list).forEach((li, i) => li.setAttribute('aria-selected', String(i === act))); const li = $('#dmC' + act); ct.setAttribute('aria-activedescendant', li.id); li.scrollIntoView({ block: 'nearest' }); };
  ct.addEventListener('focus', () => { openList(true); ct.select(); });
  ct.addEventListener('click', () => { if (list.hidden) openList(true); });
  ct.addEventListener('input', () => { openList(false); setDial(); });
  ct.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { e.preventDefault(); list.hidden ? openList(true) : move(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
    else if (e.key === 'Enter') { if (!list.hidden && act >= 0) { e.preventDefault(); pick(opts[act]); } }
    else if (e.key === 'Escape') { closeList(); }
  });
  list.addEventListener('mousedown', e => { const li = e.target.closest('li[data-c]'); if (li) { e.preventDefault(); pick(li.dataset.c); } });
  ct.addEventListener('blur', () => { closeList(); const c = canon(ct.value); if (c) ct.value = c; setDial(); });
  cWrap.addEventListener('focusout', e => { if (!cWrap.contains(e.relatedTarget)) closeList(); });

  // ---------- submit ----------
  form.addEventListener('submit', e => {
    e.preventDefault();
    STEP2.forEach(n => touched.add(n));
    const bad = STEP2.filter(n => !check(n, true)), sizeOk = checkSize(true);
    summarise('dmGo', ['company', 'size', 'industry', 'country', 'phone'].filter(n => n === 'size' ? !sizeOk : bad.includes(n)));
    if (bad.length || !sizeOk) {
      const order = ['company', 'size', 'industry', 'country', 'phone'].find(n => n === 'size' ? !sizeOk : bad.includes(n));
      const target = order === 'size' ? form.elements.size[0] : el(order);
      shake(order === 'size' ? size : target.closest('.dm-f')); target.focus();
      return;
    }
    // concept only: nothing is sent; show the confirmation after a short "sending" moment
    const btn = $('#dmGo'); btn.classList.add('busy'); btn.setAttribute('aria-busy', 'true');
    setTimeout(() => {
      $('#dmName').textContent = el('first').value.trim().split(/\s+/)[0];
      form.hidden = true;
      const done = $('#dmDone'); done.hidden = false; done.focus();
    }, motionOn() ? 1100 : 0);
  });
  go(1, ''); meter();
})();
