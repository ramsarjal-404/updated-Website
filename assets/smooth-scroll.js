/* Smooth, inertial page scrolling (Lenis), so every scroll-driven animation on the page glides instead of stepping
   with each mouse-wheel notch. Touch keeps the phone's own native scrolling. Off under reduced motion.
   Lenis moves the real window scroll, so every existing scroll listener and IntersectionObserver keeps working. */
(() => {
  'use strict';
  if (!window.Lenis) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !reduce.matches);
  const html = document.documentElement;
  let lenis = null, raf = 0;

  function loop(t) { lenis.raf(t); raf = requestAnimationFrame(loop); }
  function start() {
    if (lenis || !motionOn()) return;
    html.style.scrollBehavior = 'auto';   // CSS smooth scrolling would fight the inertia
    lenis = new Lenis({ lerp: 0.085, wheelMultiplier: 0.9, smoothWheel: true, anchors: { offset: -96 } });
    raf = requestAnimationFrame(loop);
    window.lpLenis = lenis;
  }
  function stop() {
    if (!lenis) return;
    cancelAnimationFrame(raf); lenis.destroy(); lenis = null; window.lpLenis = null; html.style.scrollBehavior = '';
  }

  // the mobile menu drawer locks the page: pause the inertia while it is open
  new MutationObserver(() => { if (!lenis) return; html.classList.contains('nv-open') ? lenis.stop() : lenis.start(); })
    .observe(html, { attributes: true, attributeFilter: ['class'] });

  reduce.addEventListener?.('change', () => (motionOn() ? start() : stop()));
  window.addEventListener('lp-motion-change', () => (motionOn() ? start() : stop()));
  start();
})();
