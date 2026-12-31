const { chromium, devices } = require('playwright');
const fs = require('fs');
const base = process.argv[2], pages = process.argv.slice(3);
const twcss = fs.readFileSync(process.env.TWCSS, 'utf8');
const twjs = `(function(){var s=document.createElement('style');s.textContent=${JSON.stringify(twcss)};(document.head||document.documentElement).appendChild(s);window.tailwind={};})();`;
async function setup(ctx){ await ctx.route(/googletagmanager|google-analytics|fonts\.g/, r=>r.abort()); await ctx.route(/cdn\.tailwindcss\.com/, r=>r.fulfill({contentType:'application/javascript',body:twjs})); }
(async()=>{
  const b = await chromium.launch(); let fails=0;
  const sizes = [['iPad portrait', {...devices['iPad Mini']}], ['iPad landscape', {...devices['iPad Mini landscape']}], ['tablet 820', {...devices['iPad Mini'], viewport:{width:820,height:1180}}], ['laptop 1024 mouse', {viewport:{width:1024,height:768}}]];
  for (const [label, opts] of sizes) {
    const ctx = await b.newContext(opts); await setup(ctx);
    for (const path of pages) {
      const p = await ctx.newPage(); const perr=[]; p.on('pageerror',e=>perr.push(e.message));
      await p.goto(base+path,{waitUntil:'load'});
      const o={label,path};
      o.hscroll = await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);
      const burger = p.locator('#sn-menu-button, #mobile-menu-button, button[aria-controls="mobile-menu"]').first();
      const burgerVisible = await burger.isVisible().catch(()=>false);
      const touch = !!opts.hasTouch;
      if (burgerVisible) {
        o.mode='hamburger';
        touch ? await burger.tap() : await burger.click(); await p.waitForTimeout(300);
        o.ok = await p.evaluate(()=>{const m=document.getElementById('sn-menu')||document.getElementById('mobile-menu'); const a=[...m.querySelectorAll('a')].filter(x=>x.offsetParent!==null); return a.length>=15;});
      } else {
        o.mode='desktop nav';
        const res={};
        for (const [name,href] of [['Services','/services/fence-repair'],['Service Areas','/service-areas/kyle']]) {
          const trig = p.locator(`nav button:has-text("${name}")`).first();
          if (!(await trig.count())) { res[name]='no trigger'; continue; }
          if (touch) await trig.tap(); else { await trig.hover(); await p.waitForTimeout(300); if (!(await p.locator(`nav a[href="${href}"]`).first().isVisible())) await trig.click(); }
          await p.waitForTimeout(350);
          const link = p.locator(`nav a[href="${href}"]`).filter({visible:true}).first();
          res[name] = await link.count() ? await link.evaluate(a=>{const r=a.getBoundingClientRect(); const h=document.elementFromPoint(r.left+5,r.top+r.height/2); return !!h && (h===a||a.contains(h));}) : false;
          await p.mouse.click(5, 700).catch(()=>{}); await p.waitForTimeout(200);
        }
        o.dropdowns=res; o.ok = Object.values(res).every(v=>v===true);
      }
      o.jsErrors=perr.length;
      const ok = o.ok && !o.hscroll && !perr.length; if(!ok) fails++;
      console.log((ok?'PASS ':'FAIL ')+JSON.stringify(o));
      await p.close();
    }
    await ctx.close();
  }
  console.log(fails? fails+' failed':'ALL PASS'); await b.close();
})();
