/* ROI calculator: 20 questions in 5 steps, then the results. The formula is the live lepide.com calculator's.
   Answers are 1-4 (the option's position). Concept only: the report form sends nothing. */
(function(){
  var root = document.getElementById('roi'); if (!root) return;
  var $ = function(s, r){ return (r || document).querySelector(s); }, $$ = function(s, r){ return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var pages = $$('.roi-page', root), steps = $$('.roi-steps li', root), qs = $$('.as-q', root), cur = 0;
  var prev = $('#roiPrev'), next = $('#roiNext'), bar = $('#asBar'), cnt = $('#asCnt');
  var answered = function(q){ return !!$('input:checked', q); };

  function update(){
    var n = qs.filter(answered).length;
    bar.style.width = (n / qs.length * 100) + '%'; cnt.textContent = n + ' of ' + qs.length + ' answered';
    pages.forEach(function(p, i){
      p.hidden = i !== cur;
      var mine = $$('.as-q', p), link = $('#asArea' + i);
      steps[i].className = i === cur ? 'on' : (mine.every(answered) ? 'done' : '');
      if (link){
        var open = mine.filter(function(q){ return !answered(q); }).length, st = $('.dots', link);
        link.classList.toggle('done', !open); st.className = 'dots ' + (open ? 'left' : 'ok'); st.textContent = open ? open + ' left' : '✓';
      }
    });
    qs.forEach(function(q){ q.classList.toggle('ok', answered(q)); if (answered(q)) q.classList.remove('miss'); });
    prev.disabled = cur === 0;
    /* Next is never dead: until the step is complete it says what's left, and clicking it shows where */
    var left = $$('.as-q', pages[cur]).filter(function(q){ return !answered(q); }).length, last = cur === pages.length - 1;
    next.classList.toggle('wait', left > 0); next.setAttribute('aria-disabled', left > 0 ? 'true' : 'false');
    next.textContent = left ? 'Answer ' + left + ' more question' + (left > 1 ? 's' : '') : (last ? 'Calculate ROI' : 'Next step');
  }
  function jump(q){
    q.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'center'});
    var first = $('input', q); setTimeout(function(){ first.focus({preventScroll:true}); }, reduce ? 0 : 450);
  }
  function show(i){
    cur = i; update();
    var top = root.getBoundingClientRect().top;
    if (top < 0 || top > innerHeight * .5) root.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'start'});
  }
  function flag(list){ list.forEach(function(q){ q.classList.remove('miss'); void q.offsetWidth; q.classList.add('miss'); }); jump(list[0]); }
  root.addEventListener('change', function(ev){
    update();
    /* bring the next unanswered question on this step into view */
    var here = $$('.as-q', pages[cur]), q = ev.target.closest('.as-q'), nx = here.slice(here.indexOf(q) + 1).find(function(x){ return !answered(x); });
    if (nx && !reduce && nx.getBoundingClientRect().top > innerHeight * .8) nx.scrollIntoView({behavior:'smooth', block:'center'});
  });
  prev.addEventListener('click', function(){ if (cur > 0) show(cur - 1); });
  next.addEventListener('click', function(){
    var open = $$('.as-q', pages[cur]).filter(function(q){ return !answered(q); });
    if (open.length){ flag(open); return; }
    if (cur < pages.length - 1){ show(cur + 1); return; }
    /* last step: every question across all steps must be answered (steps can be reached from the side panel) */
    var gap = pages.findIndex(function(p){ return $$('.as-q', p).some(function(q){ return !answered(q); }); });
    if (gap > -1){ show(gap); flag($$('.as-q', pages[gap]).filter(function(q){ return !answered(q); })); return; }
    results();
  });
  $$('.as-areas a', root).forEach(function(a, i){ a.addEventListener('click', function(ev){ ev.preventDefault(); show(i); }); });
  update();

  function ans(n){ return +(($('input[name="q' + n + '"]:checked', root) || {}).value || 1); }
  function calc(){
    var A = {}; for (var i = 1; i <= 20; i++) A[i] = ans(i);
    var env = [0.5, 1, 1.5, 2][A[1] - 1] * [1.0, 1.1, 1.25, 1.4][A[2] - 1] * [1.0, 1.1, 1.2, 1.25][A[3] - 1] * [1.0, 1.1, 1.25, 1.5][A[4] - 1] * [1.0, 1.1, 1.25, 1.5][A[5] - 1];
    env = parseFloat(env.toFixed(1));
    var timeSub = [0, 10, 25, 40][A[6] - 1] + [5, 20, 50, 80][A[7] - 1] + [50, 40, 25, 10][A[8] - 1] + [5, 15, 25, 40][A[9] - 1];
    var timeSaved = Math.round(timeSub * [1, 1.2, 1.4, 1.6][A[10] - 1] * env);
    var cost = timeSaved * 50;
    var riskPct = Math.min(50, [10, 8, 5, 3][A[11] - 1] + [10, 8, 5, 3][A[12] - 1] + [10, 7, 5, 3][A[13] - 1] + [10, 7, 5, 3][A[14] - 1] + [15, 10, 7, 5][A[15] - 1]);
    var risk = Math.round(250000 * env * (riskPct / 100));
    var compHours = Math.round(([40, 30, 15, 5][A[16] - 1] + [40, 25, 15, 5][A[18] - 1] + [20, 15, 10, 5][A[19] - 1]) * env);
    var comp = Math.round(compHours * 50 * (1 + [0, 0.05, 0.10, 0.20][A[17] - 1]));
    var inc = Math.round([50000, 100000, 150000, 0][A[20] - 1] * env);
    var total = cost + risk + comp + inc;
    return {hours:timeSaved, cost:cost, risk:risk, comp:comp, inc:inc, total:total, month:Math.round(total / 12)};
  }
  var usd = function(v){ return '$' + Math.round(v).toLocaleString('en-US'); };
  function count(el, to, fmt){
    if (reduce){ el.textContent = fmt(to); return; }
    var t0 = performance.now(), d = 1100;
    (function f(now){ var k = Math.min(1, (now - t0) / d), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(to * e); if (k < 1) requestAnimationFrame(f); })(t0);
  }
  var res = $('#roiRes');
  function results(){
    var r = calc();
    res.hidden = false;
    count($('#rTotal'), r.total, usd); $('#rMonth').textContent = usd(r.month);
    count($('#rHours'), r.hours, function(v){ return Math.round(v).toLocaleString('en-US'); });
    count($('#rCost'), r.cost, usd); count($('#rRisk'), r.risk, usd); count($('#rComp'), r.comp, usd); count($('#rInc'), r.inc, usd);
    var parts = [r.cost, r.risk, r.comp, r.inc], sum = parts.reduce(function(a, b){ return a + b; }, 0) || 1;
    $$('#rMix i').forEach(function(i, k){ i.style.width = '0'; requestAnimationFrame(function(){ requestAnimationFrame(function(){ i.style.width = (parts[k] / sum * 100) + '%'; }); }); });
    res.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'start'});
    $('#roiResTitle').focus({preventScroll:true});
  }
  $('#roiRetake').addEventListener('click', function(){
    qs.forEach(function(q){ q.classList.remove('miss'); $$('input', q).forEach(function(i){ i.checked = false; }); });
    res.hidden = true; show(0);
  });
  var form = $('#asForm');
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var bad = $$('input', form).find(function(i){ return !i.checkValidity(); });
    if (bad){ bad.reportValidity(); return; }
    var first = form.elements.first.value.trim().split(/\s+/)[0];
    form.innerHTML = '<p class="ok" role="status">Thanks, ' + first.replace(/[<>&]/g, '') + '. Your personalized ROI report is on its way.</p>';
  });
})();
