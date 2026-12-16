/* Assessments and ROI calculator: focus mode questions with a live panel.
   - An intro step says how long it takes, what you get and how the score works; it also offers to resume saved progress.
   - One question at a time (big answer tiles, keys A-E / 1-5 while you're in the card, arrows move between answers),
     and it moves on by itself. Progress is saved in this browser.
   - The live panel updates with every answer: score, risk level, radar against the industry average
     (assessments), or the running ROI with editable assumptions (calculator).
   - The result: score, comparison, next steps for the weakest areas, email / PDF / share link.
   Config: <script type="application/json" id="fmData">{kind:"ad"|"ai"|"roi", cats, qs:[[cat, text, opts?]], opts, msgs,
           bench:{overall, cats, note}, recs:[[[step, step], label, href]], how, minutes, sample}</script>
   Scoring follows the live lepide.com assessments, with one change: "Not applicable" (AD) is left out of the score
   instead of counting as zero. AD bands on the 30-point scale: up to 16 High, 17-23 Medium, 24+ Low.
   AI: risk 0-3 per answer ("Not sure" = 3); >=80% Critical, >=60% High, >=30% Moderate, else Low.
   Concept only: the email forms send nothing. */
(function(){
  var cfgEl = document.getElementById('fmData'); if (!cfgEl) return;
  var D = JSON.parse(cfgEl.textContent), N = D.qs.length, a = new Array(N), cur = 0, busy = false, mode = 'intro';
  var $ = function(s, r){ return (r || document).querySelector(s); }, $$ = function(s, r){ return [].slice.call((r || document).querySelectorAll(s)); };
  var esc = function(t){ return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var card = $('#fmCard'), stage = $('#fmStage'), segsEl = $('#fmSegs'), back = $('#fmBack'), count = $('#fmCount'), keys = $('#fmKeys'), sr = $('#fmSr');
  var live = $('#fmLive'), lvlEl = $('#fmLvl'), numEl = $('#fmNum'), mini = $('#fmMini');
  var optsOf = function(i){ return D.qs[i][2] || D.opts; }, catOf = function(i){ return D.qs[i][0]; };
  var LET = 'ABCDE', has = function(i){ return a[i] !== undefined; };
  var nDone = function(){ return a.filter(function(v){ return v !== undefined; }).length; };
  var ROI = D.kind === 'roi', AS = D.assume || {rate:50, base:250000};
  var say = function(t){ if (sr){ sr.textContent = ''; setTimeout(function(){ sr.textContent = t; }, 60); } };

  /* ---------- saved progress (this browser only) and share links ---------- */
  var KEY = 'lepide-fm-' + D.kind;
  var CODE = ROI ? null : (D.kind === 'ai' ? {'0':'0', '1':'1', '2':'2', '3':'3', 'not_sure':'n'} : {'1':'1', '2':'2', '3':'3', 'na':'n'});
  var enc = function(){ return a.map(function(v){ return v === undefined ? '-' : (CODE ? CODE[v] : v); }).join(''); };
  var dec = function(s){
    if (!s || s.length !== N) return null;
    var back = {}; if (CODE) for (var k in CODE) back[CODE[k]] = k;
    var out = s.split('').map(function(ch, i){ if (ch === '-') return undefined; var v = CODE ? back[ch] : ch; return optsOf(i).some(function(o){ return o[0] === v; }) ? v : null; });
    return out.indexOf(null) > -1 ? null : out;
  };
  function save(){ try { localStorage.setItem(KEY, JSON.stringify({a:enc(), assume:AS, t:Date.now()})); } catch (e){} }
  function load(){ try { var s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && s.assume && ROI){ AS.rate = +s.assume.rate || AS.rate; AS.base = +s.assume.base || AS.base; } return s ? dec(s.a) : null; } catch (e){ return null; } }
  function forget(){ try { localStorage.removeItem(KEY); } catch (e){} }

  /* ---------- scoring ---------- */
  function assess(){
    var per = D.cats.map(function(){ return {s:0, n:0}; }), s = 0, n = 0, answered = 0;
    a.forEach(function(v, i){
      if (v === undefined) return; answered++;
      if (D.kind === 'ad' && v === 'na') return;            /* not applicable: left out of the score */
      var x = D.kind === 'ai' ? (v === 'not_sure' ? 3 : +v) : +v;
      per[catOf(i)].s += x; per[catOf(i)].n++; s += x; n++;
    });
    var ready = per.map(function(p){ if (!p.n) return null; var r = p.s / (p.n * 3) * 100; return D.kind === 'ai' ? 100 - r : r; });
    if (!n) return {ready:ready, pct:null, lvl:null, cls:'n', n:answered};
    var pct, lvl, of30 = null;
    if (D.kind === 'ai'){
      var risk = s / (n * 3) * 100; pct = 100 - risk;
      lvl = risk >= 80 ? 'Critical Risk' : risk >= 60 ? 'High Risk' : risk >= 30 ? 'Moderate Risk' : 'Low Risk';
    } else {
      of30 = Math.round(s / (n * 3) * 30); pct = s / (n * 3) * 100;   /* as on the live site: points / maximum */
      lvl = of30 <= 16 ? 'High Risk' : of30 <= 23 ? 'Medium Risk' : 'Low Risk';
    }
    return {ready:ready, pct:pct, lvl:lvl, cls:{'Critical Risk':'r', 'High Risk':'r', 'Moderate Risk':'o', 'Medium Risk':'o', 'Low Risk':'g'}[lvl], n:answered, of30:of30};
  }
  function roi(){
    var A = function(i){ return +a[i]; }, got = function(f, t){ for (var i = f; i <= t; i++) if (!has(i)) return false; return true; };
    var out = {env:null, cost:null, hours:null, risk:null, comp:null, inc:null, total:0};
    if (!got(0, 4)) return out;
    var env = [0.5, 1, 1.5, 2][A(0) - 1] * [1.0, 1.1, 1.25, 1.4][A(1) - 1] * [1.0, 1.1, 1.2, 1.25][A(2) - 1] * [1.0, 1.1, 1.25, 1.5][A(3) - 1] * [1.0, 1.1, 1.25, 1.5][A(4) - 1];
    env = parseFloat(env.toFixed(1)); out.env = env;
    if (got(5, 9)){ out.hours = Math.round(([0, 10, 25, 40][A(5) - 1] + [5, 20, 50, 80][A(6) - 1] + [50, 40, 25, 10][A(7) - 1] + [5, 15, 25, 40][A(8) - 1]) * [1, 1.2, 1.4, 1.6][A(9) - 1] * env); out.cost = out.hours * AS.rate; }
    if (got(10, 14)){ var rp = Math.min(50, [10, 8, 5, 3][A(10) - 1] + [10, 8, 5, 3][A(11) - 1] + [10, 7, 5, 3][A(12) - 1] + [10, 7, 5, 3][A(13) - 1] + [15, 10, 7, 5][A(14) - 1]); out.risk = Math.round(AS.base * env * (rp / 100)); }
    if (got(15, 18)){ var ch = Math.round(([40, 30, 15, 5][A(15) - 1] + [40, 25, 15, 5][A(17) - 1] + [20, 15, 10, 5][A(18) - 1]) * env); out.comp = Math.round(ch * AS.rate * (1 + [0, 0.05, 0.10, 0.20][A(16) - 1])); }
    if (got(19, 19)) out.inc = Math.round([50000, 100000, 150000, 0][A(19) - 1] * env);
    out.total = (out.cost || 0) + (out.risk || 0) + (out.comp || 0) + (out.inc || 0);
    return out;
  }
  var usd = function(v){ return '$' + Math.round(v).toLocaleString('en-US'); };

  /* ---------- numbers glide to their new value ---------- */
  function tween(el, to, fmt){
    var from = +(el.dataset.v || 0); el.dataset.v = to;
    if (reduce || from === to || document.hidden){ el.textContent = fmt(to); return; }
    var t0 = performance.now(), d = 650; cancelAnimationFrame(el._raf);
    (function f(now){ var k = Math.max(0, Math.min(1, (now - t0) / d)), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(from + (to - from) * e); if (k < 1) el._raf = requestAnimationFrame(f); })(t0);
  }

  /* ---------- radar: you (solid) against the industry average (dashed) ---------- */
  function radar(svg, vals, bench){
    var cx = 200, cy = 178, R = 112, n = D.cats.length, pt = function(i, r){ var g = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Math.cos(g) * r, cy + Math.sin(g) * r]; };
    if (!svg.dataset.b){
      var h = '';
      [.25, .5, .75, 1].forEach(function(k){ h += '<polygon class="grid" points="' + D.cats.map(function(_, i){ return pt(i, R * k).join(','); }).join(' ') + '"/>'; });
      D.cats.forEach(function(c, i){
        var p = pt(i, R), l = pt(i, R + 20), an = Math.abs(l[0] - cx) < 4 ? 'middle' : (l[0] > cx ? 'start' : 'end'), w = c.split(' '), lines = [], line = '';
        w.forEach(function(x){ if ((line + ' ' + x).trim().length > 13 && line){ lines.push(line); line = x; } else line = (line + ' ' + x).trim(); }); lines.push(line);
        h += '<line class="axis" x1="' + cx + '" y1="' + cy + '" x2="' + p[0] + '" y2="' + p[1] + '"/><text text-anchor="' + an + '" x="' + l[0] + '" y="' + (l[1] - (lines.length - 1) * 6 + (l[1] > cy + 10 ? 6 : 0)) + '">' + lines.map(function(t, k){ return '<tspan x="' + l[0] + '" dy="' + (k ? 13 : 0) + '">' + esc(t) + '</tspan>'; }).join('') + '</text>';
      });
      h += '<path class="bench"/><path class="area"/>' + D.cats.map(function(){ return '<circle class="pt" r="4"/>'; }).join('');
      svg.innerHTML = h; svg.dataset.b = 1;
    }
    var path = function(vs){ return 'M' + vs.map(function(v, i){ return pt(i, R * Math.max(.04, (v || 0) / 100)).join(','); }).join('L') + 'Z'; };
    var bp = svg.querySelector('.bench'); if (bench) bp.setAttribute('d', path(bench)); else bp.removeAttribute('d');
    var anyv = vals && vals.some(function(v){ return v != null; });
    svg.querySelector('.area').setAttribute('d', anyv ? path(vals) : '');
    $$('.pt', svg).forEach(function(c, i){ var v = vals ? vals[i] : null, p = pt(i, R * Math.max(.04, (v || 0) / 100)); c.setAttribute('cx', p[0]); c.setAttribute('cy', p[1]); c.style.opacity = v == null ? 0 : 1; });
  }

  /* ---------- live panel ---------- */
  function updateLive(){
    var n = nDone();
    live.classList.toggle('started', n > 0);
    if (ROI){
      var r = roi(), rows = [['cost', 'Cost savings', 2], ['risk', 'Risk reduction', 3], ['comp', 'Compliance', 4], ['inc', 'Incident avoidance', 5]];
      tween(numEl, r.total, usd);
      lvlEl.className = 'as-level ' + (n === N ? 'g' : 'n'); lvlEl.textContent = n === N ? 'Complete' : r.env ? 'Environment ×' + r.env : 'Building';
      mini.innerHTML = rows.map(function(x){ var v = r[x[0]]; return '<div class="fm-mrow' + (v == null ? ' wait' : '') + '"><span><i class="k' + x[2] + '"></i>' + x[1] + '</span><b>' + (v == null ? 'after step ' + x[2] : usd(v)) + '</b></div>'; }).join('');
      var parts = [r.cost || 0, r.risk || 0, r.comp || 0, r.inc || 0], sum = parts.reduce(function(p, q){ return p + q; }, 0);
      $$('#fmMix i').forEach(function(el, k){ el.style.width = (sum ? parts[k] / sum * 100 : 0) + '%'; });
      return;
    }
    var s = assess(), B = D.bench;
    if (s.pct == null){ numEl.textContent = '–'; numEl.dataset.v = 0; } else tween(numEl, s.pct, function(v){ return Math.round(v) + '%'; });
    lvlEl.className = 'as-level ' + s.cls; lvlEl.textContent = s.lvl ? s.lvl + (n < N ? ' so far' : '') : 'Not started';
    var cmp = $('#fmCmp');
    if (cmp){ var d = s.pct == null ? null : Math.round(s.pct - B.overall); cmp.innerHTML = 'Industry average <b>' + B.overall + '%</b>' + (d == null ? '' : ' · you are <b class="' + (d >= 0 ? 'up' : 'dn') + '">' + (d >= 0 ? '+' : '') + d + '</b>'); }
    radar($('#fmRadar'), s.ready, B.cats);
    mini.innerHTML = D.cats.map(function(c, k){
      var v = s.ready[k], w = v == null ? 0 : Math.round(v);
      return '<div class="fm-mrow' + (v == null ? ' wait' : '') + '"><span>' + esc(c) + '</span><em><i style="width:' + w + '%" class="' + (v == null ? '' : w < 50 ? 'lo' : w < 75 ? 'mid' : 'hi') + '"></i><u style="left:' + B.cats[k] + '%" title="Industry average ' + B.cats[k] + '%"></u></em><b>' + (v == null ? '–' : w + '%') + '</b></div>';
    }).join('');
  }

  /* ---------- area segments ---------- */
  function drawSegs(){
    segsEl.innerHTML = D.cats.map(function(c, k){
      var mine = D.qs.map(function(q, i){ return q[0] === k ? i : -1; }).filter(function(i){ return i > -1; }), on = mode === 'q' && catOf(cur) === k;
      return '<button type="button" class="fm-seg' + (on ? ' on' : '') + (mine.every(has) ? ' done' : '') + '" data-k="' + k + '" style="flex:' + mine.length + ' 1 0" aria-label="' + esc(c) + ': ' + mine.filter(has).length + ' of ' + mine.length + ' answered"><small>' + esc(c) + '</small><span>' +
        mine.map(function(i){ return '<i class="' + (has(i) ? 'a' : '') + (i === cur && mode === 'q' ? ' c' : '') + '"></i>'; }).join('') + '</span></button>';
    }).join('');
  }

  /* ---------- stage transitions ---------- */
  function swap(html, dir){
    $$('.fm-step:not(.fm-out)', stage).forEach(function(o){ o.classList.add('fm-out'); if (dir < 0) o.classList.add('fm-out-down'); setTimeout(function(){ o.remove(); }, reduce ? 0 : 420); });
    stage.insertAdjacentHTML('beforeend', html);
    var el = stage.lastElementChild; el.classList.add('fm-in'); if (dir < 0) el.classList.add('fm-in-down');
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ el.classList.remove('fm-in', 'fm-in-down'); }); });
    card.classList.toggle('fm-finished', mode === 'done'); card.classList.toggle('fm-intro-on', mode === 'intro');
    back.hidden = mode !== 'q'; keys.hidden = mode !== 'q';
    count.textContent = mode === 'done' ? 'All ' + N + ' answered' : nDone() + ' of ' + N + ' answered';
    drawSegs();
    return el;
  }

  /* ---------- intro ---------- */
  function intro(saved){
    mode = 'intro';
    var n = saved ? saved.filter(function(v){ return v !== undefined; }).length : 0;
    var resume = n ? '<div class="fm-resume" role="status"><b>Welcome back.</b> ' + (n === N ? 'You finished this assessment before.' : 'You’ve answered ' + n + ' of ' + N + ' questions.') +
      '<span><button type="button" class="btn btn-primary" id="fmResume">' + (n === N ? 'See my result' : 'Continue') + '</button><button type="button" class="btn fm-ghost" id="fmFresh">Start over</button></span></div>' : '';
    var get = ROI ? ['Your total annual ROI, and per month', 'Cost, risk, compliance and incident savings', 'Assumptions you can change to match your business', 'A report you can download, email or share'] :
                    ['A score for each of the 5 areas', 'How you compare with the industry average', 'Practical next steps for your weakest areas', 'A report you can download, email or share'];
    var el = swap('<div class="fm-step fm-intro">' + resume + '<span class="k">Before you start</span><h3 class="fm-text">' + N + ' questions, about ' + D.minutes + ' minutes.</h3>' +
      '<ul class="fm-get">' + get.map(function(g){ return '<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>' + g + '</li>'; }).join('') + '</ul>' +
      '<details class="fm-how"><summary>How the score works</summary><p>' + esc(D.how) + '</p></details>' +
      '<div class="fm-acts"><button type="button" class="btn btn-primary fm-start" id="fmStart">' + (ROI ? 'Start calculating' : 'Start the assessment') + ' <span aria-hidden="true">→</span></button><span class="fm-hint">or press <kbd>Enter</kbd></span></div></div>', 1);
    $('#fmStart', el).onclick = function(){ forget(); for (var i = 0; i < N; i++) a[i] = undefined; updateLive(); ask(0, 1); focusFirst(true); };
    if (n){
      $('#fmResume', el).onclick = function(){ for (var i = 0; i < N; i++) a[i] = saved[i]; updateLive(); var nx = nextOpen(-1); if (nx < 0) finish(); else ask(nx, 1); focusFirst(true); };
      $('#fmFresh', el).onclick = function(){ forget(); intro(null); focusFirst(true); };
    }
  }

  /* ---------- one question ---------- */
  function qHTML(i){
    var o = optsOf(i), selIdx = o.findIndex(function(x){ return x[0] === a[i]; });
    return '<div class="fm-step fm-q" data-i="' + i + '"><p class="fm-meta"><span>Question ' + (i + 1) + ' of ' + N + '</span><span aria-hidden="true">·</span><span>' + esc(D.cats[catOf(i)]) + '</span></p>' +
      '<h3 class="fm-text" id="fmQ' + i + '">' + esc(D.qs[i][1]) + '</h3><div class="fm-tiles" role="radiogroup" aria-labelledby="fmQ' + i + '">' +
      o.map(function(x, k){ var sel = k === selIdx, tab = sel || (selIdx < 0 && k === 0); return '<button type="button" class="fm-tile' + (sel ? ' sel' : '') + '" role="radio" aria-checked="' + sel + '" tabindex="' + (tab ? 0 : -1) + '" data-v="' + esc(x[0]) + '"><kbd aria-hidden="true">' + LET[k] + '</kbd><span>' + esc(x[1]) + '</span><svg class="fm-tick" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button>'; }).join('') +
      '</div></div>';
  }
  function ask(i, dir){
    cur = i; mode = 'q'; live.classList.remove('final');
    swap(qHTML(i), dir);
    back.disabled = i === 0;
    say('Question ' + (i + 1) + ' of ' + N + ', ' + D.cats[catOf(i)] + '. ' + D.qs[i][1]);
  }
  function nextOpen(after){ for (var i = after + 1; i < N; i++) if (!has(i)) return i; for (var j = 0; j < N; j++) if (!has(j)) return j; return -1; }
  function pick(v){
    if (busy || mode !== 'q') return;
    busy = true; a[cur] = v; save();
    var q = $('.fm-q:not(.fm-out)', stage);
    $$('.fm-tile', q).forEach(function(t){ var on = t.dataset.v === v; t.classList.toggle('sel', on); t.setAttribute('aria-checked', on); t.tabIndex = on ? 0 : -1; });
    updateLive(); count.textContent = nDone() + ' of ' + N + ' answered'; drawSegs();
    setTimeout(function(){ busy = false; var nx = nextOpen(cur); if (nx < 0) finish(); else ask(nx, 1); focusFirst(); }, reduce ? 120 : 380);
  }
  function focusFirst(force){
    if (!force && !inCard()) return;
    var t = $('.fm-step:not(.fm-out) .fm-tile[tabindex="0"]', stage) || $('.fm-step:not(.fm-out) .btn', stage);
    if (t) t.focus({preventScroll:true});
  }

  /* ---------- the result ---------- */
  function finish(){
    mode = 'done'; save();
    var link = location.href.split('#')[0] + '#r=' + enc(), h, s;
    var share = '<div class="fm-acts fm-out-acts">' + (ROI ? '<a class="btn btn-primary" href="#roiRes">See the full breakdown</a>' : '<button class="btn btn-primary" type="button" id="fmMail">Email me my report</button>') +
      '<button class="btn btn-outline" type="button" id="fmPrint">Download PDF</button><button class="btn btn-outline" type="button" id="fmCopy" data-link="' + esc(link) + '">Copy link to result</button></div>' +
      '<div class="fm-acts fm-small"><button class="btn fm-ghost" type="button" id="fmReview">Review answers</button><button class="btn fm-ghost" type="button" id="fmAgain">' + (ROI ? 'Start again' : 'Retake') + '</button></div>';
    var form = '<form class="as-form fm-form" id="fmForm" novalidate hidden><p class="fm-note">We will email your personalized report to you. Please provide all the information required in the below form.</p>' +
      '<input name="first" type="text" autocomplete="given-name" placeholder="First name" aria-label="First name" required><input name="last" type="text" autocomplete="family-name" placeholder="Last name" aria-label="Last name" required>' +
      '<input class="full" name="email" type="email" autocomplete="email" placeholder="Business email" aria-label="Business email" required><input class="full" name="company" type="text" autocomplete="organization" placeholder="Company" aria-label="Company" required>' +
      '<button class="btn btn-primary" type="submit">Send my report</button></form>';
    if (ROI){
      var r = roi();
      h = '<div class="fm-step fm-sum"><span class="k">Your result</span><p class="fm-big">' + usd(r.total) + '<small>total annual ROI</small></p><p class="fm-month">(' + usd(Math.round(r.total / 12)) + ' per month)</p>' +
          '<p class="fm-msg">This is the combined value of reduced manual effort, lower audit costs, and avoided security risks — specific to your answers.</p>' +
          '<p class="fm-assume">Based on ' + usd(AS.rate) + ' an hour and a ' + usd(AS.base) + ' baseline breach cost. You can change both in the panel.</p>' + share + '</div>';
    } else {
      s = assess();
      var B = D.bench, d = Math.round(s.pct - B.overall);
      var order = D.cats.map(function(_, k){ return k; }).filter(function(k){ return s.ready[k] != null; }).sort(function(x, y){ return s.ready[x] - s.ready[y]; });
      var weak = order.filter(function(k){ return s.ready[k] < 80; }).slice(0, 3), strong = order.filter(function(k){ return s.ready[k] >= 80; });
      var steps = weak.map(function(k){ var rc = D.recs[k], v = Math.round(s.ready[k]);
        return '<article class="fm-rec"><header><b>' + esc(D.cats[k]) + '</b><span class="fm-chip ' + (v < 50 ? 'lo' : 'mid') + '">' + v + '%</span><span class="fm-vs">avg ' + B.cats[k] + '%</span></header><ul>' + rc[0].map(function(t){ return '<li>' + esc(t) + '</li>'; }).join('') + '</ul><a href="' + esc(rc[2]) + '">' + esc(rc[1]) + ' <span aria-hidden="true">→</span></a></article>'; }).join('');
      if (!weak.length) steps = '<p class="fm-msg">Every area scores 80% or more. Keep it that way with regular reviews and automated monitoring.</p>';
      var good = strong.length && weak.length ? '<p class="fm-strong"><b>Strong:</b> ' + strong.map(function(k){ return esc(D.cats[k]); }).join(', ') + '. Keep it up with regular reviews.</p>' : '';
      h = '<div class="fm-step fm-sum"><span class="k">Your result</span><div class="fm-sumtop"><span class="as-level ' + s.cls + '">' + s.lvl + '</span>' + (D.kind === 'ad' ? '<span class="fm-score">' + s.of30 + '/30</span>' : '') + '</div>' +
          '<p class="fm-big">' + Math.round(s.pct) + '%<small>' + (D.kind === 'ai' ? 'AI security readiness · ' + Math.round(100 - s.pct) + '% overall risk' : 'security maturity') + '</small></p>' +
          '<p class="fm-compare"><span class="' + (d >= 0 ? 'up' : 'dn') + '">' + (d >= 0 ? d + ' points above' : -d + ' points below') + '</span> the industry average of ' + B.overall + '%.<sup>*</sup></p>' +
          '<h3 class="fm-h">Overall Result</h3><p class="fm-msg">' + esc(D.msgs[s.lvl]) + '</p>' +
          '<h3 class="fm-h">Your next steps</h3><div class="fm-recs">' + steps + '</div>' + good + share + form +
          '<p class="fm-foot-note"><sup>*</sup>' + esc(B.note) + '</p></div>';
    }
    var el = swap(h, 1);
    live.classList.add('final'); updateLive();
    if (ROI){ var res = $('#roiRes'); if (res){ res.hidden = false; fillRoi(); } }
    say(ROI ? 'Done. Your total annual ROI is ' + usd(roi().total) + '.' : 'Done. ' + s.lvl + ', ' + Math.round(s.pct) + ' percent.');
    wire(el);
  }
  function wire(el){
    $('#fmAgain', el).onclick = restart;
    $('#fmReview', el).onclick = function(){ ask(0, -1); focusFirst(true); };
    $('#fmPrint', el).onclick = function(){ window.print(); };
    var cp = $('#fmCopy', el);
    cp.onclick = function(){
      var url = cp.dataset.link, done = function(){ cp.textContent = 'Link copied'; cp.classList.add('ok'); setTimeout(function(){ cp.textContent = 'Copy link to result'; cp.classList.remove('ok'); }, 2200); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function(){ prompt('Copy this link:', url); });
      else prompt('Copy this link:', url);
    };
    var mail = $('#fmMail', el), form = $('#fmForm', el);
    if (mail) mail.onclick = function(){ form.hidden = false; mail.hidden = true; form.elements.first.focus(); };
    if (form) form.addEventListener('submit', submitForm);
  }
  function submitForm(e){
    e.preventDefault(); var f = e.target;
    var bad = $$('input', f).find(function(i){ return !i.checkValidity(); });
    if (bad){ bad.reportValidity(); return; }
    var first = f.elements.first.value.trim().split(/\s+/)[0];
    f.outerHTML = '<p class="fm-ok" role="status">Thanks, ' + esc(first) + '. Your personalized report is on its way.</p>';
  }
  function restart(){
    for (var i = 0; i < N; i++) a[i] = undefined; forget();
    if (location.hash.indexOf('#r=') === 0) history.replaceState(null, '', location.pathname + location.search);
    var res = $('#roiRes'); if (res) res.hidden = true;
    updateLive(); ask(0, -1);
    card.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'start'}); setTimeout(function(){ focusFirst(true); }, reduce ? 0 : 600);
  }

  /* ROI: the breakdown under the questions, its form and its "start again" */
  function fillRoi(){
    var r = roi(), set = function(id, v, f){ var el = $(id); if (el){ el.dataset.v = 0; tween(el, v || 0, f || usd); } };
    set('#rTotal', r.total); var m = $('#rMonth'); if (m) m.textContent = usd(Math.round(r.total / 12));
    set('#rHours', r.hours, function(x){ return Math.round(x).toLocaleString('en-US'); }); set('#rCost', r.cost); set('#rRisk', r.risk); set('#rComp', r.comp); set('#rInc', r.inc);
    $$('.rRate').forEach(function(x){ x.textContent = usd(AS.rate); });
    var parts = [r.cost, r.risk, r.comp, r.inc], sum = parts.reduce(function(p, q){ return p + q; }, 0) || 1;
    $$('#rMix i').forEach(function(i, k){ i.style.width = (parts[k] / sum * 100) + '%'; });
  }
  var rt = $('#roiRetake'); if (rt) rt.onclick = restart;
  var rf = $('#asForm'); if (rf) rf.addEventListener('submit', submitForm);

  /* ROI assumptions, editable in the panel */
  $$('[data-assume]').forEach(function(inp){
    inp.value = AS[inp.dataset.assume];
    inp.addEventListener('input', function(){
      var v = parseFloat(inp.value); if (!(v > 0)) return;
      AS[inp.dataset.assume] = v; save(); updateLive();
      if (mode === 'done'){ var big = $('.fm-sum .fm-big', stage), r = roi(); if (big) big.firstChild.textContent = usd(r.total); var mo = $('.fm-sum .fm-month', stage); if (mo) mo.textContent = '(' + usd(Math.round(r.total / 12)) + ' per month)'; var as = $('.fm-sum .fm-assume', stage); if (as) as.textContent = 'Based on ' + usd(AS.rate) + ' an hour and a ' + usd(AS.base) + ' baseline breach cost. You can change both in the panel.'; fillRoi(); }
    });
  });

  /* ---------- input ---------- */
  stage.addEventListener('click', function(e){ var t = e.target.closest('.fm-tile'); if (t) pick(t.dataset.v); });
  back.addEventListener('click', function(){ if (cur > 0 && !busy){ ask(cur - 1, -1); focusFirst(true); } });
  segsEl.addEventListener('click', function(e){
    var b = e.target.closest('.fm-seg'); if (!b || busy) return;
    var k = +b.dataset.k, first = -1, open = -1;
    D.qs.forEach(function(q, i){ if (q[0] === k){ if (first < 0) first = i; if (open < 0 && !has(i)) open = i; } });
    var to = open > -1 ? open : first; ask(to, to < cur ? -1 : 1); focusFirst(true);
  });
  /* shortcuts only while you're working in the card, so they never fight screen readers or other fields */
  function inCard(){ var f = document.activeElement; return card.contains(f) || ((!f || f === document.body) && (function(){ var r = card.getBoundingClientRect(); return r.top < innerHeight * .6 && r.bottom > innerHeight * .4; })()); }
  document.addEventListener('keydown', function(e){
    if (e.altKey || e.ctrlKey || e.metaKey || !inCard()) return;
    if (e.target.closest && e.target.closest('input, textarea, select, summary, a')) return;
    if (mode === 'intro' && e.key === 'Enter' && !(e.target.closest && e.target.closest('button'))){ e.preventDefault(); $('#fmStart').click(); return; }
    if (mode !== 'q') return;
    var o = optsOf(cur), k = LET.indexOf(e.key.toUpperCase()); if (k < 0 && /^[1-5]$/.test(e.key)) k = +e.key - 1;
    if (k > -1 && k < o.length){ e.preventDefault(); pick(o[k][0]); return; }
    var tiles = $$('.fm-q:not(.fm-out) .fm-tile', stage), at = tiles.indexOf(document.activeElement);
    if (['ArrowDown', 'ArrowUp', 'ArrowRight'].indexOf(e.key) > -1 && tiles.length){
      if (e.key === 'ArrowRight' && at < 0) return;
      e.preventDefault(); var n = at < 0 ? 0 : (at + (e.key === 'ArrowUp' ? -1 : 1) + tiles.length) % tiles.length;
      tiles.forEach(function(t, i){ t.tabIndex = i === n ? 0 : -1; }); tiles[n].focus();
    }
    if (e.key === 'ArrowLeft' && cur > 0 && at > -1){ e.preventDefault(); ask(cur - 1, -1); focusFirst(true); }
  });
  $$('a[href="#quiz"], a[href="#roi"]').forEach(function(l){ l.addEventListener('click', function(){ setTimeout(function(){ focusFirst(true); }, reduce ? 0 : 700); }); });

  /* ---------- start: a shared result link, saved progress, or a fresh intro ---------- */
  var sample = $('#asSample'); if (sample && D.sample) radar(sample, D.sample, D.bench && D.bench.cats);
  var shared = location.hash.indexOf('#r=') === 0 ? dec(location.hash.slice(3)) : null;
  if (shared && shared.every(function(v){ return v !== undefined; })){
    for (var i = 0; i < N; i++) a[i] = shared[i];
    updateLive(); finish();
    setTimeout(function(){ card.scrollIntoView({block:'start'}); }, 400);
  } else {
    var saved = load(); updateLive(); intro(saved);
  }
})();
