/* Data risk assessment: the three result rings fill when they come into view. */
(function(){
  var rings = document.querySelectorAll('.dr-ring'); if (!rings.length) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  rings.forEach(function(r){
    var v = +r.dataset.v, pr = r.querySelector('.pr'), b = r.querySelector('b span'), C = 2 * Math.PI * 64;
    pr.style.strokeDasharray = C; pr.style.strokeDashoffset = C; if (!reduce) b.textContent = '0';
    var run = function(){
      pr.style.strokeDashoffset = C * (1 - v / 100);
      if (reduce){ b.textContent = v; return; }
      var t0 = performance.now(); (function f(now){ var k = Math.min(1, (now - t0) / 1600), e = 1 - Math.pow(1 - k, 3); b.textContent = Math.round(v * e); if (k < 1) requestAnimationFrame(f); })(t0);
    };
    if (reduce || !('IntersectionObserver' in window)){ run(); return; }
    var io = new IntersectionObserver(function(es){ if (es[0].isIntersecting){ io.disconnect(); run(); } }, {threshold:.5}); io.observe(r);
  });
})();
