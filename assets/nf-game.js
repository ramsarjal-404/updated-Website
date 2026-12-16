/* 404 page: Shield catch. Catch red threats with the Lepide shield, let blue files through to the users they belong to.
   Canvas on a brand-blue panel; HUD and overlays are plain DOM. Styles in notfound.css. Pauses when off screen or in a background tab. */
(() => {

  const host = document.querySelector('.nfg'); if (!host) return;
  const kind = 'shield';
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const TOUCH = matchMedia('(hover: none)').matches;
  const cv = document.createElement('canvas'), ctx = cv.getContext('2d'); host.appendChild(cv);
  const hud = document.createElement('div'); hud.className = 'nfg-hud'; hud.innerHTML = '<span class="h"></span><span class="s"></span>'; host.appendChild(hud);
  const hudL = hud.firstChild, hudR = hud.lastChild;
  const ov = document.createElement('div'); ov.className = 'nfg-ov'; host.appendChild(ov);

  let W = 0, H = 0;
  function size() { const r = host.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = Math.round(W * d); cv.height = Math.round(H * d); ctx.setTransform(d, 0, 0, d, 0, 0); }
  new ResizeObserver(size).observe(host); size();
  let inView = true; new IntersectionObserver((es) => { inView = es[0].isIntersecting; }).observe(host);
  const getBest = () => { try { return +localStorage.getItem('nfg-' + kind) || 0; } catch (e) { return 0; } };
  const setBest = (v) => { try { localStorage.setItem('nfg-' + kind, v); } catch (e) {} };

  const SKY = '#A6D9F5', RED = '#FF6B6B', FONT = getComputedStyle(document.body).fontFamily;
  const parts = [];
  function burst(x, y, c, n = 20) { if (RM) n = 6; for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, s = 50 + Math.random() * 170; parts.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s, l: 1, c, r: 1.4 + Math.random() * 2.2 }); } }
  function drawParts(dt) {
    for (let i = parts.length - 1; i >= 0; i--) { const p = parts[i]; p.l -= dt * 1.5; if (p.l <= 0) { parts.splice(i, 1); continue; }
      p.x += p.vx * dt; p.y += p.vy * dt; p.vx *= .95; p.vy = p.vy * .95 + 140 * dt; ctx.globalAlpha = p.l; ctx.fillStyle = p.c; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill(); }
    ctx.globalAlpha = 1;
  }
  function dots(gap = 22, a = .14) { ctx.fillStyle = `rgba(166,217,245,${a})`; for (let y = gap / 2; y < H; y += gap) for (let x = gap / 2; x < W; x += gap) ctx.fillRect(x - .8, y - .8, 1.6, 1.6); }
  let flash = 0;
  function drawFlash(dt) { if (flash <= 0) return; ctx.fillStyle = `rgba(255,90,90,${flash * .22})`; ctx.fillRect(0, 0, W, H); flash = Math.max(0, flash - dt * 2.2); }
  function rr(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  function show(html, lite) { ov.innerHTML = html; ov.classList.remove('off'); ov.classList.toggle('lite', !!lite); const b = ov.querySelector('button'); if (b) b.onclick = (e) => { e.stopPropagation(); G.start(); }; }
  const hide = () => ov.classList.add('off');
  const local = (e) => { const r = host.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };

  /* ---------- 2. Shield catch ---------- */
  function shield() {
    // the real Lepide shield and mark, as on the homepage hero
    let md = ''; const k0 = 1 / 911, x0 = -455.5 * k0, y0 = -462.5 * k0;
    for (const bx of [0, 272.2, 544.4]) for (const by of [0, 496]) md += `M${x0 + bx * k0} ${y0 + by * k0}L${x0 + (bx + 187.5) * k0} ${y0 + (by + 429) * k0}H${x0 + (bx + 366.4) * k0}L${x0 + (bx + 180.8) * k0} ${y0 + by * k0}Z`;
    const MARK = new Path2D(md), SH = new Path2D('M60 6L106 22V62C106 94 86 116 60 126C34 116 14 94 14 62V22Z'), SH_IN = new Path2D('M60 16L98 29.4V62C98 88.6 81.6 103.7 60 112.6C38.4 103.7 22 88.6 22 62V29.4Z');
    let items = [], texts = [], rings = [], lives = 3, score = 0, run = false, spawnT = 0, el = 0, best = getBest(), bestCombo = 0, saved = 0, caught = 0, wave = 1, waveT = 0;
    let sx = 0, tx = 0, vx = 0, dir = 0, field = 0, pop = 0, shake = 0, combo = 0, floorHit = 0, floorOk = 0, endT = 0, newBest = false;
    const sc = () => Math.max(.78, Math.min(1, W / 500));
    const sy = () => H - 74 * sc();
    const floorY = () => H - 18;
    const mult = () => Math.min(5, 1 + Math.floor(combo / 4));
    const hudUp = () => { hudL.textContent = ''; hudR.textContent = run ? `Wave ${wave} · Score ${score}` : `Best ${best}`; };
    const say = (x, y, txt, c, big) => texts.push({ x, y, txt, c, l: 1, big });
    function hurt(x, y, why) {
      lives--; combo = 0; flash = 1; shake = .35; burst(x, y, RED, 26); say(x, y - 18, why, '#FF9A9A'); hudUp();
      if (lives <= 0) over();
    }
    function over() {
      run = false; endT = performance.now(); host.style.touchAction = ''; newBest = score > best; if (newBest) { best = score; setBest(best); } hudUp();
      show(`<span class="nfg-k">${newBest ? 'New best score' : 'Shield down'}</span><div class="nfg-big">${score}</div>
        <p>${caught} threats stopped, ${saved} files delivered, best combo ×${Math.max(1, Math.min(5, 1 + Math.floor(bestCombo / 4)))}. The page you wanted still isn't here, but the links below are.</p>
        <button class="nfg-btn" type="button">Play again</button>`);
    }
    show(`<span class="nfg-k">Error 404 · page not found</span><div class="nfg-big">404</div><p>Catch the red threats with the Lepide shield. Let the blue files through: they belong to real users. Catch in a row to build a combo.</p><button class="nfg-btn" type="button">Raise the shield</button><span class="nfg-hint">${TOUCH ? 'Drag your finger to move' : 'Move with your mouse or the arrow keys'}</span>`);
    hudUp();

    function drawShield(x, y, t) {
      const k = .62 * sc(), tilt = Math.max(-.32, Math.min(.32, vx / 2400)), sq = 1 - pop * .12;
      ctx.save(); ctx.translate(x, y);
      // force field over the shield: always faint, bright for a moment on every catch
      const fr = 74 * k * 1.25;
      ctx.lineCap = 'round';
      for (let i = 0; i < 3; i++) { ctx.strokeStyle = `rgba(166,217,245,${(.12 + field * .7) * (1 - i * .3)})`; ctx.lineWidth = 2.2 - i * .6; ctx.beginPath(); ctx.arc(0, -4 * k, fr + i * 7 + field * 8, Math.PI * 1.13, Math.PI * 1.87); ctx.stroke(); }
      ctx.rotate(tilt); ctx.scale(k * (1 + pop * .08), k * sq); ctx.translate(-60, -66);
      ctx.shadowColor = `rgba(166,217,245,${.55 + field * .4})`; ctx.shadowBlur = 26 + field * 20;
      const g = ctx.createLinearGradient(14, 6, 106, 126); g.addColorStop(0, '#FFFFFF'); g.addColorStop(1, '#D3E6F6'); ctx.fillStyle = g; ctx.fill(SH); ctx.shadowBlur = 0;
      const gi = ctx.createLinearGradient(22, 16, 98, 112); gi.addColorStop(0, '#3C8FDA'); gi.addColorStop(.55, '#1C4599'); gi.addColorStop(1, '#143A86'); ctx.fillStyle = gi; ctx.fill(SH_IN);
      ctx.save(); ctx.translate(60, 63); ctx.scale(46, 46); ctx.fillStyle = '#fff'; ctx.fill(MARK); ctx.restore();
      // gloss: a soft light band that slides across now and then
      ctx.save(); ctx.clip(SH_IN); const p = ((t / 1000) % 4) / 1.4, bx = -60 + p * 220;
      const gl = ctx.createLinearGradient(bx - 30, 0, bx + 30, 40); gl.addColorStop(0, 'rgba(255,255,255,0)'); gl.addColorStop(.5, 'rgba(255,255,255,.28)'); gl.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = gl; ctx.fillRect(0, 0, 120, 130); ctx.restore();
      ctx.restore();
    }
    function drawThreat(it, t) {
      for (let i = 0; i < it.tr.length; i++) { const [px, py] = it.tr[i], a = (i + 1) / it.tr.length; ctx.fillStyle = `rgba(255,107,107,${a * .35})`; ctx.beginPath(); ctx.arc(px, py, it.r * a * .8, 0, 6.283); ctx.fill(); }
      ctx.save(); ctx.translate(it.x, it.y); ctx.rotate(it.s);
      ctx.fillStyle = '#FF6B6B'; for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283; ctx.beginPath(); ctx.arc(Math.cos(a) * it.r * 1.18, Math.sin(a) * it.r * 1.18, it.r * .24, 0, 6.283); ctx.fill(); }
      const g = ctx.createRadialGradient(-it.r * .35, -it.r * .35, 1, 0, 0, it.r); g.addColorStop(0, '#FFB4B4'); g.addColorStop(1, '#E5484D');
      ctx.shadowColor = 'rgba(255,90,90,.85)'; ctx.shadowBlur = 18; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, it.r, 0, 6.283); ctx.fill(); ctx.shadowBlur = 0;
      ctx.rotate(-it.s); ctx.fillStyle = '#fff'; ctx.fillRect(-1.6, -it.r * .55, 3.2, it.r * .66); ctx.fillRect(-1.6, it.r * .25, 3.2, 3.2);
      ctx.restore();
    }
    function drawFile(it) {
      ctx.save(); ctx.translate(it.x, it.y); ctx.rotate(Math.sin(it.s) * .18); const s = it.r / 12;
      ctx.scale(s, s); ctx.shadowColor = 'rgba(166,217,245,.6)'; ctx.shadowBlur = 12;
      ctx.fillStyle = '#E8F4FD'; ctx.beginPath(); ctx.moveTo(-10, -13); ctx.lineTo(4, -13); ctx.lineTo(10, -7); ctx.lineTo(10, 13); ctx.lineTo(-10, 13); ctx.closePath(); ctx.fill(); ctx.shadowBlur = 0;
      ctx.fillStyle = '#A6D9F5'; ctx.beginPath(); ctx.moveTo(4, -13); ctx.lineTo(10, -7); ctx.lineTo(4, -7); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#1C4599'; ctx.fillRect(-6, -3, 12, 2.2); ctx.fillRect(-6, 2, 12, 2.2); ctx.fillRect(-6, 7, 7, 2.2);
      ctx.restore();
    }
    function spawn() {
      const bad = Math.random() < Math.min(.72, .58 + wave * .02), s = sc();
      const kind = !bad ? 'file' : wave >= 3 && Math.random() < .28 ? 'zig' : wave >= 2 && Math.random() < .3 ? 'fast' : 'orb';
      const base = Math.min(400, 125 + el * 4 + wave * 10 + Math.random() * 40) * (H / 520) * (kind === 'fast' ? 1.45 : 1);
      const x = 28 + Math.random() * (W - 56);
      items.push({ kind, bad, x, bx: x, y: -24, v: base, s: Math.random() * 6.28, r: (kind === 'fast' ? 8.5 : 11) * s, tr: [], ph: Math.random() * 6.28, amp: 30 + Math.random() * 40 });
    }
    host.addEventListener('pointermove', (e) => { tx = local(e)[0]; });
    host.addEventListener('pointerdown', (e) => { tx = local(e)[0]; });
    addEventListener('keyup', (e) => { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') dir = 0; });
    return {
      start() { items = []; texts = []; rings = []; lives = 3; score = 0; el = 0; wave = 1; waveT = 1.4; combo = 0; bestCombo = 0; saved = 0; caught = 0; spawnT = 1; run = true; sx = tx = W / 2; vx = 0; host.style.touchAction = 'none'; hide(); hudUp(); },
      key(k) {
        if (k === 'ArrowLeft') { dir = -1; return run; } if (k === 'ArrowRight') { dir = 1; return run; }
        if (!run && (k === 'Enter' || k === ' ') && !ov.classList.contains('off') && performance.now() - endT > 900) { this.start(); return true; } return false;
      },
      tap() {},
      frame(dt, t) {
        ctx.save();
        if (shake > 0) { ctx.translate((Math.random() - .5) * shake * 18, (Math.random() - .5) * shake * 18); shake = Math.max(0, shake - dt * 1.6); }
        dots();
        // ripples in the dot field from each catch
        for (let i = rings.length - 1; i >= 0; i--) { const g = rings[i]; g.a += dt * 1.3; if (g.a >= 1) { rings.splice(i, 1); continue; } ctx.strokeStyle = `rgba(166,217,245,${(1 - g.a) * .4})`; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.arc(g.x, g.y, 14 + g.a * 120, 0, 6.283); ctx.stroke(); }
        // the floor: your data. Glows red when a threat lands, blue when a file arrives safely
        const fy = floorY();
        const fg = ctx.createLinearGradient(0, fy - 30, 0, H); fg.addColorStop(0, 'rgba(0,0,0,0)'); fg.addColorStop(1, floorHit > 0 ? `rgba(255,90,90,${floorHit * .45})` : `rgba(166,217,245,${.08 + floorOk * .25})`); ctx.fillStyle = fg; ctx.fillRect(0, fy - 30, W, H - fy + 30);
        floorHit = Math.max(0, floorHit - dt * 1.8); floorOk = Math.max(0, floorOk - dt * 2);
        ctx.strokeStyle = 'rgba(166,217,245,.4)'; ctx.setLineDash([4, 6]); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(0, fy); ctx.lineTo(W, fy); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = 'rgba(166,217,245,.7)'; ctx.font = `800 10.5px ${FONT}`; ctx.textAlign = 'right'; ctx.fillText('YOUR DATA', W - 16, fy + 12); ctx.textAlign = 'left';

        if (run) {
          el += dt;
          if (dir) tx = sx + dir * 70; tx = Math.max(32, Math.min(W - 32, tx));
          const nx = sx + (tx - sx) * Math.min(1, dt * 16); vx = vx * .8 + ((nx - sx) / Math.max(dt, .001)) * .2; sx = nx;
          if (caught >= wave * 10 + (wave - 1) * 4) { wave++; waveT = 1.6; say(W / 2, H * .42, 'Wave ' + wave, '#FFFFFF', true); hudUp(); }
          spawnT -= dt; if (spawnT <= 0) { spawn(); if (wave >= 4 && Math.random() < .25) spawn(); spawnT = Math.max(.36, 1.05 - el * .011 - wave * .03); }
          const k = .62 * sc(), top = sy() - 60 * k, half = 46 * k;
          for (let i = items.length - 1; i >= 0; i--) {
            const it = items[i]; it.y += it.v * dt; it.s += dt * (it.bad ? 2.4 : 3);
            if (it.kind === 'zig') { it.ph += dt * 3.2; it.x = Math.max(16, Math.min(W - 16, it.bx + Math.sin(it.ph) * it.amp)); }
            if (it.bad) { it.tr.push([it.x, it.y]); if (it.tr.length > (it.kind === 'fast' ? 12 : 7)) it.tr.shift(); }
            if (it.y + it.r > top && it.y - it.r < top + 34 * k && Math.abs(it.x - sx) < half + it.r) {
              items.splice(i, 1);
              if (it.bad) { combo++; bestCombo = Math.max(bestCombo, combo); caught++; const m = mult(); score += m; field = 1; pop = 1; rings.push({ x: it.x, y: top, a: 0 }); burst(it.x, top, SKY, 22); burst(it.x, top, '#fff', 8); say(it.x, top - 14, m > 1 ? `+${m}  ×${m}` : '+1', SKY); hudUp(); }
              else hurt(it.x, top, 'That was a user’s file');
              if (!run) break; continue;
            }
            if (it.y > fy) {
              items.splice(i, 1);
              if (it.bad) { floorHit = 1; hurt(it.x, fy, 'Threat got through'); if (!run) break; }
              else { saved++; floorOk = 1; burst(it.x, fy, SKY, 8); say(it.x, fy - 12, 'Delivered', 'rgba(166,217,245,.9)'); }
            }
          }
        } else { sx += (W / 2 - sx) * Math.min(1, dt * 4); vx *= .9; }
        field = Math.max(0, field - dt * 2.4); pop = Math.max(0, pop - dt * 5);
        for (const it of items) it.bad ? drawThreat(it, t) : drawFile(it);
        drawShield(sx, sy(), t);
        drawParts(dt);
        // floating text
        for (let i = texts.length - 1; i >= 0; i--) { const q = texts[i]; q.l -= dt * (q.big ? .7 : 1.2); if (q.l <= 0) { texts.splice(i, 1); continue; } q.y -= dt * (q.big ? 8 : 34);
          ctx.globalAlpha = Math.min(1, q.l * 1.6); ctx.fillStyle = q.c; ctx.textAlign = 'center'; ctx.font = q.big ? `800 ${Math.round(34 * sc())}px ${FONT}` : `800 13px ${FONT}`; ctx.fillText(q.txt, q.x, q.y); }
        ctx.globalAlpha = 1; ctx.textAlign = 'left';
        // lives as small shields, combo meter
        if (run) {
          for (let i = 0; i < 3; i++) { ctx.save(); ctx.translate(18 + i * 20, 12); ctx.scale(.13, .13); ctx.fillStyle = i < lives ? '#fff' : 'rgba(166,217,245,.25)'; ctx.fill(SH); ctx.restore(); }
          const m = mult(); if (combo > 1) { ctx.font = `800 12px ${FONT}`; ctx.fillStyle = SKY; ctx.fillText(`COMBO ×${m}`, 82, 26); const w = 52, p = (combo % 4) / 4; ctx.fillStyle = 'rgba(166,217,245,.2)'; ctx.fillRect(82, 32, w, 3); ctx.fillStyle = SKY; ctx.fillRect(82, 32, m >= 5 ? w : w * p, 3); }
        }
        drawFlash(dt);
        ctx.restore();
      },
    };
  }

  const G = shield();
  addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || !inView) return;
    const a = document.activeElement; if (a && /^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(a.tagName) && !(a.tagName === 'BUTTON' && host.contains(a))) return;
    const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (G.key(k)) e.preventDefault();
  });
  host.addEventListener('pointerdown', (e) => { const [x, y] = local(e); G.tap(x, y); });
  let last = performance.now();
  (function loop(t) { const dt = Math.min(.05, (t - last) / 1000); last = t; if (inView && !document.hidden) { ctx.clearRect(0, 0, W, H); G.frame(dt, t); } requestAnimationFrame(loop); })(last);
})();
