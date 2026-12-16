/* Resource library: topic tabs and search filter the shelf instantly, and the count says what's showing. */
(function(){
  var grid = document.getElementById('libGrid'); if (!grid) return;
  var items = [].slice.call(grid.querySelectorAll('.lib-it')), tabs = [].slice.call(document.querySelectorAll('.lib-tabs button'));
  var input = document.getElementById('libQ'), count = document.getElementById('libCount'), empty = document.getElementById('libEmpty');
  var noun = grid.dataset.noun || 'item', nouns = grid.dataset.nouns || noun + 's', q = '';
  // the tab marked pressed in the markup is the starting topic (All on most pages)
  var pressed = document.querySelector('.lib-tabs button[aria-pressed="true"]'), topic = pressed ? pressed.dataset.f : 'all';
  var sticky = !!document.querySelector('.lib-tabs[data-sticky]');  // tabs that can't be toggled off (no All tab)
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // sliding segment: a pill (.ind) that follows the pressed tab
  var track = document.querySelector('.lib-tabs'), ind = track && track.querySelector('.ind');
  function slide(center){
    if (!ind) return;
    var b = track.querySelector('[aria-pressed="true"]'); if (!b) return;
    var x = b.getBoundingClientRect().left - track.getBoundingClientRect().left - track.clientLeft + track.scrollLeft;  // sub-pixel exact
    ind.style.width = b.getBoundingClientRect().width + 'px'; ind.style.transform = 'translateX(' + x + 'px)';
    if (center && track.scrollWidth > track.clientWidth) track.scrollTo({ left: b.offsetLeft - (track.clientWidth - b.offsetWidth) / 2, behavior: reduce ? 'auto' : 'smooth' });
  }
  if (ind){ addEventListener('resize', function(){ slide(); }); (document.fonts ? document.fonts.ready : Promise.resolve()).then(function(){ slide(); }); }
  // optional paging: data-page="9" on the grid shows that many, and #libMore loads the next batch
  var page = +grid.dataset.page || 0, limit = page || Infinity, more = document.getElementById('libMore'), from = 0;
  function apply(keep){
    var shown = 0, match = 0;
    if (!keep){ limit = page || Infinity; from = 0; }
    items.forEach(function(it){
      var ok = (topic === 'all' || it.dataset.topic === topic) && (!q || it.dataset.t.indexOf(q) > -1);
      if (ok) match++;
      ok = ok && match <= limit;
      it.hidden = !ok;
      if (ok){ if (!reduce && shown >= from){ it.style.animation = 'none'; void it.offsetWidth; it.style.animation = ''; it.style.animationDelay = Math.min(shown - from, 12) * 25 + 'ms'; } shown++; }
    });
    if (more) more.hidden = match <= limit;
    shown = match;
    if (count) count.textContent = shown + ' ' + (shown === 1 ? noun : nouns) + (topic !== 'all' && !sticky ? ' in ' + topic : '') + (q ? ' matching “' + q + '”' : '');
    if (empty) empty.hidden = shown > 0;
  }
  tabs.forEach(function(b){
    b.addEventListener('click', function(){
      topic = (!sticky && b.getAttribute('aria-pressed') === 'true' && b.dataset.f !== 'all') ? 'all' : b.dataset.f;
      tabs.forEach(function(x){ x.setAttribute('aria-pressed', x.dataset.f === topic ? 'true' : 'false'); });
      apply(); slide(true);
    });
  });
  if (input) input.addEventListener('input', function(){ q = input.value.trim().toLowerCase(); apply(); });
  if (more) more.addEventListener('click', function(){
    from = limit; limit += page; apply(true);
    var next = items.filter(function(it){ return !it.hidden; })[from]; if (next) { var l = next.querySelector('a') || next; if (l.focus) l.focus({ preventScroll: true }); }
  });
  apply(); slide();
})();
