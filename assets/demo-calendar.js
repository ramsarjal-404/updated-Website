/* Book a demo, after the form: pick a day and a time straight away instead of waiting for an email.
   The next five working days, 9:00 to 16:30 in the visitor's own time zone, in 30-minute slots. Some slots show as
   taken so the picker looks like a real calendar. Concept only: nothing is booked or sent. */
(() => {
  'use strict';
  const cal = document.getElementById('dmCal'); if (!cal) return;
  const $ = s => document.querySelector(s);
  const days = $('#calDays'), slots = $('#calSlots'), ok = $('#calOk'), booked = $('#calBooked'), later = $('#calEmail');
  const tz = (() => { try { return Intl.DateTimeFormat().resolvedOptions().timeZone.replace(/_/g, ' '); } catch (e) { return 'local time'; } })();
  $('#calTz').textContent = tz;
  const fDay = new Intl.DateTimeFormat(undefined, { weekday: 'short' }), fDate = new Intl.DateTimeFormat(undefined, { day: 'numeric', month: 'short' });
  const fLong = new Intl.DateTimeFormat(undefined, { weekday: 'long', day: 'numeric', month: 'long' }), fTime = new Intl.DateTimeFormat(undefined, { hour: 'numeric', minute: '2-digit' });

  // the next five working days, starting tomorrow
  const list = []; const d = new Date(); d.setHours(0, 0, 0, 0);
  while (list.length < 5) { d.setDate(d.getDate() + 1); if (d.getDay() % 6) list.push(new Date(d)); }
  const taken = (day, i) => ((day.getDate() * 7 + i * 13) % 5) === 0;   // a steady pattern, so a day looks the same each visit
  let pickDay = 0, pick = null;

  days.innerHTML = list.map((day, i) => `<label class="cal-day"><input type="radio" name="calDay" value="${i}"${i ? '' : ' checked'}>`
    + `<span><small>${fDay.format(day)}</small><b>${fDate.format(day)}</b></span></label>`).join('');
  const drawSlots = () => {
    const day = list[pickDay], out = [];
    for (let i = 0; i < 16; i++) {
      const t = new Date(day); t.setHours(9, i * 30, 0, 0);
      const off = taken(day, i);
      out.push(`<label class="cal-slot${off ? ' off' : ''}"><input type="radio" name="calSlot" value="${t.toISOString()}"${off ? ' disabled' : ''}>`
        + `<span>${fTime.format(t)}${off ? '<small class="sr-only"> (taken)</small>' : ''}</span></label>`);
    }
    slots.innerHTML = out.join(''); pick = null; ok.disabled = true; ok.querySelector('span').textContent = 'Choose a time';
  };
  drawSlots();
  days.addEventListener('change', e => { pickDay = +e.target.value; drawSlots(); });
  slots.addEventListener('change', e => {
    pick = new Date(e.target.value); ok.disabled = false;
    ok.querySelector('span').textContent = `Book ${fDay.format(pick)} ${fTime.format(pick)}`;
  });
  const email = () => (document.getElementById('fEmail') || {}).value || 'your inbox';
  const show = el => { cal.hidden = true; booked.hidden = true; later.hidden = true; el.hidden = false; el.focus(); };
  ok.addEventListener('click', () => {
    if (!pick) return;
    $('#calWhen').textContent = `${fLong.format(pick)} at ${fTime.format(pick)} (${tz})`;
    $('#calMail').textContent = email();
    show(booked);
  });
  $('#calLater').addEventListener('click', () => { later.querySelector('.calMail2').textContent = email(); show(later); });
  $('#calChange').addEventListener('click', () => { show(cal); slots.querySelector('input:checked')?.focus(); });
  $('#calBack').addEventListener('click', () => { show(cal); days.querySelector('input:checked')?.focus(); });
})();
