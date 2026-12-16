/* Self-assessment pages (AD security, AI readiness): progress, scoring and results, all in the browser.
   Config: <script type="application/json" id="asData">{kind:"ad"|"ai", cats:[{name, label}], sample:[5 values]}</script>
   The questions are in the page as fieldsets (.as-q) with radio buttons; data-c is the category index.
   Scoring follows the live lepide.com assessments:
   - ad: answers score 1-3 ("na" scores 0); each area is points / 6; total out of 30:
         10-16 High Risk, 17-23 Medium Risk, 24-30 Low Risk.
   - ai: answers are risk 0-3 ("not_sure" counts as 3); area risk = points / 6; overall risk = total / 30:
         >=80% Critical, >=60% High, >=30% Moderate, else Low. Readiness = 100 - risk.
   Concept only: the report form sends nothing. */
(function(){
  var cfg = document.getElementById('asData'); if (!cfg) return;
  var D = JSON.parse(cfg.textContent), $ = function(s, r){ return (r || document).querySelector(s); }, $$ = function(s, r){ return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, NS = 'http://www.w3.org/2000/svg';
  var esc = function(t){ return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
  var esc = function(t){ return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
  var labels = D.cats.map(function(c){ return c.label || c.name; });

  /* ---------- radar ---------- */
  function radar(svg, vals){
    var cx = 200, cy = 186, R = 118, n = vals.length, pt = function(i, r){ var a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; };
    if (!svg.dataset.built){
      var h = '';
      [.25, .5, .75, 1].forEach(function(k){ h += '<polygon class="grid" points="' + vals.map(function(_, i){ return pt(i, R * k).join(','); }).join(' ') + '"/>'; });
      vals.forEach(function(_, i){ var p = pt(i, R); h += '<line class="axis" x1="' + cx + '" y1="' + cy + '" x2="' + p[0] + '" y2="' + p[1] + '"/>'; });
      labels.forEach(function(l, i){
        var p = pt(i, R + 22), anchor = Math.abs(p[0] - cx) < 4 ? 'middle' : (p[0] > cx ? 'start' : 'end');
        var words = l.split(' '), lines = [], cur = '';
        words.forEach(function(w){ if ((cur + ' ' + w).trim().length > 13 && cur){ lines.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); }); lines.push(cur);
        var y0 = p[1] - (lines.length - 1) * 7 + (p[1] > cy + 10 ? 6 : 0);
        h += '<text text-anchor="' + anchor + '" x="' + p[0] + '" y="' + y0 + '">' + lines.map(function(t, k){ return '<tspan x="' + p[0] + '" dy="' + (k ? 14 : 0) + '">' + esc(t) + '</tspan>'; }).join('') + '</text>';
      });
      h += '<path class="area"/><g class="pts"></g>';
      svg.innerHTML = h; svg.dataset.built = 1;
    }
    var ps = vals.map(function(v, i){ return pt(i, R * Math.max(.04, v / 100)); });
    svg.querySelector('.area').setAttribute('d', 'M' + ps.map(function(p){ return p.join(','); }).join('L') + 'Z');
    svg.querySelector('.pts').innerHTML = ps.map(function(p){ return '<circle class="pt" r="4" cx="' + p[0] + '" cy="' + p[1] + '"/>'; }).join('');
  }
  var sample = $('#asSample'); if (sample) radar(sample, D.sample);

  /* ---------- progress ---------- */
  var qs = $$('.as-q'), total = qs.length, go = $('#asGo'), bar = $('#asBar'), cnt = $('#asCnt');
  var hint = $('.as-side .hint');
  function answered(q){ return !!$('input:checked', q); }
  /* jump to a question: scroll it to the middle and put focus on its first option */
  function jump(q){
    q.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'center'});
    var first = $('input', q); setTimeout(function(){ first.focus({preventScroll:true}); }, reduce ? 0 : 450);
  }
  function progress(){
    var n = qs.filter(answered).length, left = total - n, firstOpen = qs.find(function(q){ return !answered(q); });
    bar.style.width = (n / total * 100) + '%';
    cnt.textContent = n + ' of ' + total + ' answered';
    /* the button is never dead: until everything is answered it says what's left, and clicking it shows where */
    go.classList.toggle('wait', left > 0); go.setAttribute('aria-disabled', left > 0 ? 'true' : 'false');
    go.textContent = left ? 'Answer ' + left + ' more question' + (left > 1 ? 's' : '') : 'Submit Assessment';
    if (hint){
      hint.innerHTML = left ? 'Next up: <button type="button" class="as-link">question ' + (qs.indexOf(firstOpen) + 1) + '</button>' : 'All answered. Submit to see your results.';
      var b = $('.as-link', hint); if (b) b.onclick = function(){ jump(firstOpen); };
    }
    D.cats.forEach(function(_, c){
      var mine = qs.filter(function(q){ return +q.dataset.c === c; }), link = $('#asArea' + c);
      if (!link) return;
      var open = mine.filter(function(q){ return !answered(q); }).length, st = $('.dots', link);
      link.classList.toggle('done', !open);
      st.className = 'dots ' + (open ? 'left' : 'ok');
      st.textContent = open ? open + ' left' : '✓';
    });
    qs.forEach(function(q){ q.classList.toggle('ok', answered(q)); if (answered(q)) q.classList.remove('miss'); });
  }
  /* the area links jump to that area's first unanswered question (or its first one) */
  D.cats.forEach(function(_, c){
    var link = $('#asArea' + c); if (!link) return;
    link.addEventListener('click', function(ev){
      ev.preventDefault();
      var mine = qs.filter(function(q){ return +q.dataset.c === c; });
      jump(mine.find(function(q){ return !answered(q); }) || mine[0]);
    });
  });
  qs.forEach(function(q, i){
    q.addEventListener('change', function(){
      progress();
      var next = qs.slice(i + 1).find(function(x){ return !answered(x); });
      if (next && !reduce){ var r = next.getBoundingClientRect(); if (r.top > innerHeight * .8) next.scrollIntoView({behavior:'smooth', block:'center'}); }
    });
  });
  progress();

  /* ---------- scoring ---------- */
  function score(){
    var per = D.cats.map(function(){ return 0; }), sum = 0;
    qs.forEach(function(q){
      var v = ($('input:checked', q) || {}).value, s;
      if (D.kind === 'ai') s = v === 'not_sure' ? 3 : (+v || 0); else s = v === 'na' ? 0 : (+v || 0);
      per[+q.dataset.c] += s; sum += s;
    });
    if (D.kind === 'ai'){
      var riskPct = sum / 30 * 100, lvl = riskPct >= 80 ? 'Critical Risk' : riskPct >= 60 ? 'High Risk' : riskPct >= 30 ? 'Moderate Risk' : 'Low Risk';
      return {lvl:lvl, cls:{'Critical Risk':'r', 'High Risk':'r', 'Moderate Risk':'o', 'Low Risk':'g'}[lvl], ready:per.map(function(p){ return 100 - p / 6 * 100; }),
              big:[[Math.round(riskPct) + '%', 'Overall risk'], [Math.round(100 - riskPct) + '%', 'AI security readiness']]};
    }
    var l2 = sum <= 16 ? 'High Risk' : sum <= 23 ? 'Medium Risk' : 'Low Risk';
    return {lvl:l2, cls:{'High Risk':'r', 'Medium Risk':'o', 'Low Risk':'g'}[l2], ready:per.map(function(p){ return p / 6 * 100; }),
            big:[[sum + '/30', 'Your score'], [Math.round(sum / 30 * 100) + '%', 'Security maturity']]};
  }

  /* ---------- results ---------- */
  var res = $('#asRes');
  go.addEventListener('click', function(){
    var open = qs.filter(function(q){ return !answered(q); });
    if (open.length){
      /* mark every unanswered question and take the person to the first one */
      open.forEach(function(q){ q.classList.remove('miss'); void q.offsetWidth; q.classList.add('miss'); });
      jump(open[0]);
      return;
    }
    var r = score();
    $('#asLevel').className = 'as-level ' + r.cls; $('#asLevel').textContent = r.lvl;
    $('#asBig').innerHTML = r.big.map(function(b){ return '<div><b>' + b[0] + '</b><span>' + b[1] + '</span></div>'; }).join('');
    $('#asMsg').textContent = D.msgs[r.lvl];
    $('#asRows').innerHTML = D.cats.map(function(c, i){ var v = Math.round(r.ready[i]); return '<div class="as-row ' + (v < 50 ? 'lo' : v < 75 ? 'mid' : '') + '"><div class="l"><span>' + esc(c.name) + '</span><span>' + v + '%</span></div><div class="t"><i data-w="' + v + '"></i></div></div>'; }).join('');
    res.hidden = false;
    radar($('#asRadar'), D.cats.map(function(){ return 0; }));
    requestAnimationFrame(function(){ requestAnimationFrame(function(){
      radar($('#asRadar'), r.ready);
      $$('#asRows i').forEach(function(i){ i.style.width = i.dataset.w + '%'; });
    }); });
    res.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'start'});
    $('#asResTitle').focus({preventScroll:true});
  });
  $('#asRetake').addEventListener('click', function(){
    qs.forEach(function(q){ q.classList.remove('miss'); $$('input', q).forEach(function(i){ i.checked = false; }); });
    progress(); res.hidden = true; $('#quiz').scrollIntoView({behavior: reduce ? 'auto' : 'smooth'});
  });
  var form = $('#asForm');
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var bad = $$('input', form).find(function(i){ return !i.checkValidity(); });
    if (bad){ bad.reportValidity(); return; }
    var first = form.elements.first.value.trim().split(/\s+/)[0];
    form.innerHTML = '<p class="ok" role="status">Thanks, ' + first.replace(/[<>&]/g, '') + '. Your personalized report is on its way.</p>';
  });
})();
