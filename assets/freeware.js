/* Free tool pages: the root-cause trace in the hero.
   The diagram and its story come from <script type="application/json" id="ftTrace">:
   { left:[[label, sub] x4], hub:[label, sub], right:[label, sub], loop:ms,
     steps:[{at:ms, s:"status line", n:{n0:"scan"|"bad"|"good"|"", hub:..., r:...}, l:{l0:"hot"|"bad"|"good"|"", lr:...}, t:{n0:"new sub", hub:..., r:...}}] }
   Steps play in order, then the story starts again. It only runs while the diagram is on screen;
   with reduced motion it shows the finished state. */
(function(){
  var data = document.getElementById('ftTrace'), box = document.getElementById('ftTraceBox');
  if (!data || !box) return;
  var D = JSON.parse(data.textContent), NS = 'http://www.w3.org/2000/svg';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var svg = box.querySelector('svg'), status = box.querySelector('.ft-status span');
  var el = function(tag, attrs, parent){ var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); (parent || svg).appendChild(e); return e; };
  var nodes = {}, lines = {}, subs = {}, base = {};

  /* lines first, so the boxes sit on top of them */
  var LY = [70, 160, 250, 340];
  LY.forEach(function(y, i){ lines['l' + i] = el('path', {'class':'ln', d:'M158 ' + y + ' C 210 ' + y + ', 210 200, 262 200'}); });
  lines.lr = el('path', {'class':'ln', d:'M392 200 L 452 200'});
  var node = function(id, x, y, w, h, lab, cls){
    var g = el('g', {'class':'nd' + (cls ? ' ' + cls : '')}); el('rect', {x:x, y:y, width:w, height:h, rx:h > 50 ? 14 : 12}, g);
    var t = el('text', {x:x + 16, y:y + h / 2 - 3}, g); t.textContent = lab[0];
    var s = el('text', {'class':'s', x:x + 16, y:y + h / 2 + 14}, g); s.textContent = lab[1];
    nodes[id] = g; subs[id] = s; base[id] = {cls:g.getAttribute('class'), sub:lab[1]};
  };
  D.left.forEach(function(lab, i){ node('n' + i, 6, LY[i] - 24, 152, 48, lab); });
  node('hub', 262, 168, 130, 64, D.hub, 'hub');
  node('r', 452, 176, 142, 48, D.right);

  var timers = [], on = false;
  var reset = function(){
    for (var id in nodes){ nodes[id].setAttribute('class', base[id].cls); subs[id].textContent = base[id].sub; }
    for (var l in lines) lines[l].setAttribute('class', 'ln');
    status.textContent = D.idle || 'Ready';
  };
  var apply = function(st){
    if (st.s) status.textContent = st.s;
    var k;
    for (k in (st.n || {})) nodes[k].setAttribute('class', base[k].cls + (st.n[k] ? ' ' + st.n[k] : ''));
    for (k in (st.l || {})) lines[k].setAttribute('class', 'ln' + (st.l[k] ? ' ' + st.l[k] : ''));
    for (k in (st.t || {})) subs[k].textContent = st.t[k];
  };
  var play = function(){
    if (!on) return; reset();
    D.steps.forEach(function(st){ timers.push(setTimeout(function(){ apply(st); }, st.at)); });
    timers.push(setTimeout(play, D.loop || 10000));
  };
  var stop = function(){ timers.forEach(clearTimeout); timers = []; };
  if (reduce){ reset(); D.steps.forEach(apply); return; }
  reset();
  new IntersectionObserver(function(es){
    var v = es[0].isIntersecting;
    if (v && !on){ on = true; play(); } else if (!v && on){ on = false; stop(); }
  }, {threshold:.35}).observe(box);
})();
