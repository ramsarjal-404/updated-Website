/* Shapes for the brand-blue areas, on every page.
   - Blue bands: "card that opens". Each band arrives as a rounded card inset from the page edges, opens to full width as it
     reaches the middle of the screen, and closes back into a card as it leaves.
   - Footer: "portal reveal". The blue grows out of a circle in the middle of the visible part of the footer until it fills it.
   Both ease toward their target every frame, so a fast scroll still moves smoothly. Off under reduced motion. */
(() => {
  'use strict';
  const BLUE = 'rgb(28, 69, 153)';
  const motionOn = () => (window.lpMotion ? window.lpMotion.on() : !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const smooth = t => t * t * t * (t * (t * 6 - 15) + 10);   // smootherstep: soft at both ends

  let bands = [], footer = null, raf = 0, last = 0;
  const state = new Map();   // element → current eased value

  function collect() {
    // the home page paints its bands on backdrop layers (.dark-bg) that sit under the dot field: shape those layers only.
    // Other pages paint the blue on the section itself: move it onto a backing layer inside the section and shape that,
    // so the section's own text and logos are never clipped.
    const layers = [...document.querySelectorAll('.dark-bg')];
    if (layers.length) bands = layers.filter(el => getComputedStyle(el).backgroundColor === BLUE);
    else bands = [...document.querySelectorAll('.dark-band')].filter(el => !el.closest('.site-footer') && (el.dataset.bandBg || getComputedStyle(el).backgroundColor === BLUE)).map(sec => {
      let bg = sec.querySelector(':scope > .band-bg');
      if (!bg) {
        bg = document.createElement('span'); bg.className = 'band-bg'; bg.setAttribute('aria-hidden', 'true');
        bg.style.cssText = `position:absolute; inset:0; z-index:-1; background:${BLUE}; pointer-events:none`;
        if (getComputedStyle(sec).position === 'static') sec.style.position = 'relative';
        sec.style.isolation = 'isolate'; sec.style.background = 'transparent'; sec.dataset.bandBg = '1';
        sec.prepend(bg);
      }
      return bg;
    });
    footer = document.querySelector('.site-footer');
    bands.forEach(el => { if (!state.has(el)) state.set(el, 1); el.style.willChange = 'clip-path'; });
    if (footer) { if (!state.has(footer)) state.set(footer, 0); footer.style.willChange = 'clip-path'; }
  }

  // how "closed" a band should be: 1 at the edges of its trip through the screen, 0 while it covers the middle
  function bandTarget(r, vh) {
    const p = clamp((vh - r.top) / (vh + r.height), 0, 1);
    // a wide flat middle: the band stays fully open for the central 40% of its trip
    return smooth(clamp((Math.abs(p - .5) * 2 - .4) / .6, 0, 1));
  }
  // how open the footer portal should be: 0 as it enters, 1 once it has risen into view
  function footerTarget(r, vh) {
    return smooth(clamp((vh - r.top) / Math.max(1, Math.min(r.height, vh * .75)), 0, 1));
  }

  function paintBand(el, k, r) {
    if (k < .002) { el.style.clipPath = ''; el._card = null; return; }
    const narrow = innerWidth < 700;
    const side = k * (narrow ? 10 : Math.min(innerWidth * .06, 88));
    const vert = k * Math.min(64, r.height * .08);
    el._card = { side, vert, round: k * (narrow ? 24 : 48) };   // read by the home page's dot field, so its dust stays inside the card
    el.style.clipPath = `inset(${vert.toFixed(1)}px ${side.toFixed(1)}px round ${(k * (narrow ? 24 : 48)).toFixed(1)}px)`;
  }
  function paintFooter(el, k, r, vh) {
    if (k > .998) { el.style.clipPath = ''; return; }
    const seen = clamp(vh - r.top, 0, r.height);
    const cy = clamp(seen / 2, 0, r.height);   // centred on the part of the footer that is on screen
    const full = Math.hypot(r.width / 2, Math.max(cy, r.height - cy)) + 2;
    const rad = 40 + (full - 40) * k;
    el.style.clipPath = `circle(${rad.toFixed(1)}px at 50% ${cy.toFixed(1)}px)`;
  }

  function frame(now) {
    raf = 0;
    const dt = Math.min(.05, last ? (now - last) / 1000 : .016); last = now;
    const vh = innerHeight, follow = 1 - Math.pow(1 - .09, dt * 60);   // eases about 9% of the way each frame at 60fps: soft, never jumpy
    let busy = false;
    const step = (el, target, paint) => {
      const r = el.getBoundingClientRect();
      if (r.bottom < -vh || r.top > vh * 2) { state.set(el, target); return; }
      let k = state.get(el); k += (target - k) * follow;
      if (Math.abs(target - k) < .001) k = target; else busy = true;
      state.set(el, k); paint(el, k, r, vh);
    };
    bands.forEach(el => step(el, bandTarget(el.getBoundingClientRect(), vh), paintBand));
    if (footer) step(footer, footerTarget(footer.getBoundingClientRect(), vh), paintFooter);
    if (busy) kick();
  }
  function kick() { if (!raf && motionOn()) raf = requestAnimationFrame(frame); }
  function off() { bands.concat(footer || []).forEach(el => { el.style.clipPath = ''; }); }

  function init() {
    collect();
    if (!motionOn()) return off();
    addEventListener('scroll', kick, { passive: true });
    addEventListener('resize', () => { collect(); kick(); });
    // the home page positions its backdrop layers after load; pick them up again once it has
    addEventListener('load', () => { collect(); kick(); });
    new ResizeObserver(() => kick()).observe(document.body);
    window.addEventListener('lp-motion-change', () => { if (motionOn()) kick(); else off(); });
    kick();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
