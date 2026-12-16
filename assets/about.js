/* About Us: the mission lights up with scroll, sections rise in, the numbers count up, the video loads only when played. */
(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  var m = document.querySelector('[data-scrub]');
  if (m){
    var W = [].slice.call(m.children), ticking = false;
    function scrub(){ ticking = false; var r = m.getBoundingClientRect(), vh = innerHeight;
      var p = reduce ? 1 : Math.max(0, Math.min(1, (vh * .9 - r.top) / (r.height + vh * .4))), n = Math.round(p * W.length);
      W.forEach(function(w, i){ w.classList.toggle('on', i < n); }); }
    addEventListener('scroll', function(){ if (!ticking){ ticking = true; requestAnimationFrame(scrub); } }, { passive: true });
    addEventListener('resize', scrub); scrub();
  }

  function count(el){
    var to = +el.dataset.to, suf = el.dataset.suf, t0 = 0;
    if (reduce){ el.textContent = el.dataset.end; return; }
    function f(t){ if (!t0) t0 = t; var p = Math.min((t - t0) / 1400, 1); p = 1 - Math.pow(1 - p, 3);
      el.textContent = p < 1 ? Math.round(to * p).toLocaleString() + suf : el.dataset.end; if (p < 1) requestAnimationFrame(f); }
    el.textContent = '0' + suf; requestAnimationFrame(f);
  }
  var els = [].slice.call(document.querySelectorAll('.ab-rv, .ab-stats'));
  if (!('IntersectionObserver' in window) || reduce) els.forEach(function(x){ x.classList.add('in'); });
  else {
    var io = new IntersectionObserver(function(es){ es.forEach(function(en){ if (!en.isIntersecting) return; var t = en.target;
      t.classList.add('in'); [].forEach.call(t.querySelectorAll('.ab-n'), count); io.unobserve(t); }); }, { threshold: .25 });
    els.forEach(function(x){ io.observe(x); });
  }

  document.addEventListener('click', function(e){
    var b = e.target.closest('.ab-vb'); if (!b) return;
    b.parentNode.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0" title="The story behind Lepide" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
  });
})();
