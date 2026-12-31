const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('http://localhost:8766/gallery.html');
const before=await p.$eval('#lightbox-img',e=>e.getAttribute('src'));
await p.click('.gallery-img');await p.waitForTimeout(300);
const r=await p.evaluate(()=>({active:document.getElementById('lightbox').classList.contains('active'),src:document.getElementById('lightbox-img').getAttribute('src'),h3:getComputedStyle(document.querySelector('.footer-section h3')).fontWeight}));
await p.keyboard.press('Escape');await p.waitForTimeout(200);
const after=await p.evaluate(()=>({active:document.getElementById('lightbox').classList.contains('active'),src:document.getElementById('lightbox-img').getAttribute('src')}));
console.log(JSON.stringify({before,r,after}));await b.close();})();
