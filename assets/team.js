/* Meet the Team: groups rise in as they scroll into view; a name tag trails the cursor over the faces;
   clicking a face opens that person's bio beside the grid (one at a time; click again, the close button or Esc to close). */
(function(){
  var root = document.querySelector('.tm'); if (!root) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
  var groups = [].slice.call(root.querySelectorAll('.tm-g')), tiles = [].slice.call(root.querySelectorAll('.tm-t')), open = null;

  if ('IntersectionObserver' in window && !reduce){
    var io = new IntersectionObserver(function(es){ es.forEach(function(en){ if (en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); } }); }, { rootMargin: '0px 0px -12% 0px' });
    groups.forEach(function(g){ io.observe(g); });
  } else groups.forEach(function(g){ g.classList.add('in'); });

  function close(focus){
    if (!open) return; var t = open, g = t.closest('.tm-g'), info = document.getElementById(t.getAttribute('aria-controls'));
    t.setAttribute('aria-pressed', 'false'); info.hidden = true; g.classList.remove('open'); open = null; if (focus) t.focus();
  }
  function show(t){
    if (open === t){ close(true); return; } close(false);
    var g = t.closest('.tm-g'), info = document.getElementById(t.getAttribute('aria-controls'));
    t.setAttribute('aria-pressed', 'true'); info.hidden = false; g.classList.add('open'); open = t;
    var r = info.getBoundingClientRect();
    if (r.top < 80 || r.bottom > innerHeight) info.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'nearest' });
  }
  tiles.forEach(function(t){ t.addEventListener('click', function(){ show(t); }); });
  root.addEventListener('click', function(e){ var x = e.target.closest('.tm-x'); if (x) close(true); });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape') close(true); });

  // the trailing name tag (mouse only)
  if (!fine) return;
  var tag = root.querySelector('.tm-tag'), tb = tag.querySelector('b'), ts = tag.querySelector('small'), x = 0, y = 0, tx = 0, ty = 0, raf = 0, on = false;
  function loop(){ x += (tx - x) * .2; y += (ty - y) * .2; tag.style.transform = 'translate3d(' + (x + 18) + 'px,' + (y + 18) + 'px,0)';
    if (on || Math.abs(tx - x) > .5) raf = requestAnimationFrame(loop); else raf = 0; }
  tiles.forEach(function(t){
    t.addEventListener('mouseenter', function(e){ tb.textContent = t.dataset.n; ts.textContent = t.dataset.r; if (!on){ x = tx = e.clientX; y = ty = e.clientY; } on = true; tag.classList.add('on'); if (!raf) loop(); });
    t.addEventListener('mouseleave', function(){ on = false; tag.classList.remove('on'); });
    t.addEventListener('mousemove', function(e){ tx = e.clientX; ty = e.clientY; if (!on){ on = true; tag.classList.add('on'); } if (!raf) loop(); });
  });
  addEventListener('scroll', function(){ if (on){ on = false; tag.classList.remove('on'); } }, { passive: true });
})();
