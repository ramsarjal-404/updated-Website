// Screenshots of the new Lepide console (https://lepide-neew-uii.vercel.app).
// usage: node tools/capture-screens.js tools/screens-jobs.json   (needs puppeteer-core and Google Chrome)
// job: {out, path, w, h, scale, steps:[{click:text}|{clickSel:selector}|{type:[selector,text]}|{key:name}|{wait:ms}|{scroll:[selector,y]}],
//       clip: selector | {x,y,width,height} | "main", full}
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const BASE = 'https://lepide-neew-uii.vercel.app';
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function clickText(page, text) {
  const ok = await page.evaluate(t => {
    const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    const all = [...document.querySelectorAll('button, a, [role=button], [role=tab], [role=menuitem], [role=option], [role=row], tr, li, summary, label, span, div')].filter(vis);
    const exact = all.filter(e => (e.innerText || e.getAttribute('aria-label') || '').trim() === t);
    // the innermost exact match is the actual control
    const el = exact.sort((a, b) => a.contains(b) ? 1 : b.contains(a) ? -1 : 0)[0];
    if (!el) return false;
    el.scrollIntoView({ block: 'center' });
    const target = el.closest('button, a, [role=button], [role=tab], [role=menuitem], [role=option], tr, [role=row]') || el;
    target.click(); return true;
  }, text);
  await sleep(1000);
  return ok;
}

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--hide-scrollbars'] });
  for (const j of jobs) {
    const page = await browser.newPage();
    try {
      await page.setViewport({ width: j.w || 1280, height: j.h || 820, deviceScaleFactor: j.scale || 2 });
      await page.evaluateOnNewDocument(() => { try { localStorage.setItem('lepide.theme', 'light'); localStorage.setItem('lepide.dockCollapsed', '1'); } catch (e) {} });
      await page.goto(BASE + j.path, { waitUntil: 'networkidle0', timeout: 60000 });
      await sleep(1500);
      for (const s of j.steps || []) {
        if (s.click) { if (!(await clickText(page, s.click))) console.error('  click not found:', s.click); }
        else if (s.clickSel) { const el = await page.$(s.clickSel); if (el) { await el.click(); await sleep(900); } else console.error('  no sel', s.clickSel); }
        else if (s.type) { const el = await page.$(s.type[0]); if (el) { await el.click(); await el.type(s.type[1], { delay: 20 }); await sleep(900); } else console.error('  no input', s.type[0]); }
        else if (s.typeNth) { const els = await page.$$('input[placeholder="Filter"]'); const el = els[s.typeNth[0]]; if (el) { await el.click(); await el.type(s.typeNth[1], { delay: 20 }); await sleep(900); } else console.error('  no filter input', s.typeNth[0]); }
        else if (s.key) { await page.keyboard.press(s.key); await sleep(700); }
        else if (s.wait) await sleep(s.wait);
        else if (s.scroll) await page.evaluate(([sel, y]) => { const e = document.querySelector(sel); (e || window).scrollTo(0, y); }, s.scroll);
      }
      await sleep(j.settle || 800);
      if (j.clip === 'main') {
        // the page content to the right of the sidebar, from the breadcrumb down to the bottom of the content
        const box = await page.evaluate(() => {
          const main = document.querySelector('main') || document.body;
          const r = main.getBoundingClientRect();
          return { x: Math.max(0, r.left), y: Math.max(0, r.top), width: Math.min(innerWidth, r.right) - Math.max(0, r.left), height: Math.min(innerHeight, r.bottom) - Math.max(0, r.top) };
        });
        await page.screenshot({ path: j.out, clip: box });
      } else if (typeof j.clip === 'string') {
        const el = await page.$(j.clip);
        if (el) await el.screenshot({ path: j.out }); else { console.error('  clip not found', j.clip); await page.screenshot({ path: j.out }); }
      } else if (j.clip) await page.screenshot({ path: j.out, clip: j.clip });
      else await page.screenshot({ path: j.out, fullPage: !!j.full });
      console.log('ok', j.out.split('/').pop(), page.url().replace(BASE, ''));
    } catch (e) { console.error('fail', j.out, e.message); }
    await page.close();
  }
  await browser.close();
})();
