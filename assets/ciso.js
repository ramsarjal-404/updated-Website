/* CISO Talks: play an episode on the stage. Nothing loads from YouTube until someone presses play. */
(function(){
  var screen = document.getElementById('ctScreen'), title = document.getElementById('ctTitle'); if (!screen) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function play(id, t, scroll){
    screen.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0" title="' + t.replace(/"/g, '&quot;') + '" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
    title.textContent = t;
    document.querySelectorAll('.ct-nx').forEach(function(n){ n.classList.toggle('on', n.dataset.yt === id); });
    if (scroll){
      var r = screen.getBoundingClientRect();
      if (r.top < 60 || r.bottom > innerHeight) screen.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    }
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest('.ct [data-yt]'); if (!b) return;
    play(b.dataset.yt, b.dataset.title, !b.classList.contains('ct-poster'));
  });
})();
