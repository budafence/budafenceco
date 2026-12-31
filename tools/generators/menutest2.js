const { chromium, devices } = require('playwright');
const BTN = '#sn-menu-button, #mobile-menu-button, button[aria-controls="mobile-menu"]';
const fs = require('fs');
const base = process.argv[2], pages = process.argv.slice(3);
const twcss = fs.readFileSync(process.env.TWCSS, 'utf8');
const twjs = `(function(){var s=document.createElement('style');s.textContent=${JSON.stringify(twcss)};(document.head||document.documentElement).appendChild(s);window.tailwind={};})();`;
async function setup(ctx) {
  await ctx.route(/googletagmanager|google-analytics|fonts\.g/, r => r.abort());
  await ctx.route(/cdn\.tailwindcss\.com/, r => r.fulfill({ contentType: 'application/javascript', body: twjs }));
}
async function lastReachable(p) {
  return p.evaluate(async () => {
    const m = (document.getElementById('sn-menu') || document.getElementById('mobile-menu')); const links = [...m.querySelectorAll('a')];
    const bad = [];
    const visible = links.filter(a => a.offsetParent !== null);
    for (const a of visible) {
      const ar = a.getBoundingClientRect(), mr = m.getBoundingClientRect();
      m.scrollTop += (ar.top - mr.top) - m.clientHeight / 2; await new Promise(r => setTimeout(r, 20));
      const r = a.getBoundingClientRect();
      const hit = document.elementFromPoint(r.left + Math.min(10, r.width / 2), r.top + r.height / 2);
      if (!(hit && (hit === a || a.contains(hit))) || r.bottom > innerHeight) bad.push(a.textContent.trim());
    }
    return { links: visible.length, unreachable: bad, menuScrolls: m.scrollHeight > m.clientHeight };
  });
}
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ ...devices['iPhone 13'] }); await setup(ctx);
  const dctx = await b.newContext({ viewport: { width: 1280, height: 800 } }); await setup(dctx);
  let fails = 0;
  for (const path of pages) {
    const p = await ctx.newPage();
    const perr = []; p.on('pageerror', e => perr.push(e.message));
    await p.goto(base + path, { waitUntil: 'load' });
    const out = { path };
    out.hscroll = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    out.skip = await p.evaluate(() => { const s = document.querySelector('.skip-link'); return s ? s.getBoundingClientRect().bottom <= 0 : 'none'; });
    out.logos = await p.evaluate(async () => { const srcs=[...document.querySelectorAll('nav img, footer img')].map(i=>i.currentSrc||i.src); const r = await Promise.all(srcs.map(s=>fetch(s).then(x=>x.ok).catch(()=>false))); return r.every(Boolean); });
    await p.tap(BTN); await p.waitForTimeout(300);
    out.atTop = await lastReachable(p);
    await p.tap(BTN).catch(() => {}); await p.waitForTimeout(200);
    out.closed = await p.evaluate(() => !['active','sn-open'].some(c => (document.getElementById('sn-menu') || document.getElementById('mobile-menu')).classList.contains(c)) && document.body.style.overflow === '');
    await p.evaluate(() => window.scrollTo(0, 1500)); await p.waitForTimeout(500);
    out.burgerAfterScroll = await p.evaluate(() => { const btn = document.querySelector('#sn-menu-button, #mobile-menu-button, [aria-controls="mobile-menu"]'); const r = btn.getBoundingClientRect(); const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return r.top >= 0 && !!hit && (hit === btn || btn.contains(hit)) ? 'tappable' : (r.top < 0 ? 'scrolled away' : 'COVERED'); });
    if (out.burgerAfterScroll === 'tappable') { await p.tap(BTN); await p.waitForTimeout(300); out.afterScroll = await lastReachable(p); }
    out.jsErrors = perr;
    await p.close();
    const d = await dctx.newPage(); await d.goto(base + path, { waitUntil: 'load' });
    out.desktopMenuHidden = await d.evaluate(() => getComputedStyle((document.getElementById('sn-menu') || document.getElementById('mobile-menu'))).display === 'none');
    const trig = d.locator('nav button:has-text("Services")').first();
    if (await trig.count()) { await trig.hover(); await d.waitForTimeout(350); if (!(await d.locator('nav a[href="/services/fence-repair"]').first().isVisible())) await trig.click(); await d.waitForTimeout(350); out.dropdown = await d.evaluate(() => [...document.querySelectorAll('nav a[href="/services/fence-repair"]')].some(a => { const r = a.getBoundingClientRect(); return r.width > 0 && getComputedStyle(a).visibility !== 'hidden' && parseFloat(getComputedStyle(a.closest('[role=menu],div')).opacity || 1) > 0.5; })); }
    await d.close();
    const ok = out.jsErrors.length === 0 && !out.hscroll && out.skip !== false && out.logos && out.atTop.unreachable.length === 0 && out.closed && out.burgerAfterScroll !== 'COVERED' && (!out.afterScroll || out.afterScroll.unreachable.length === 0) && out.desktopMenuHidden && out.dropdown !== false;
    if (!ok) fails++;
    console.log((ok ? 'PASS ' : 'FAIL ') + JSON.stringify(out));
  }
  console.log(fails ? fails + ' page(s) failed' : 'ALL PASS');
  await b.close();
})();
