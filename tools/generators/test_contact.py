import sys, asyncio
from playwright.async_api import async_playwright
SITE = sys.argv[1]; OUT = sys.argv[2]
page_html = open(SITE + '/contact.html', encoding='utf-8').read()

async def new_page(browser, w, h, mobile):
    ctx = await browser.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile)
    page = await ctx.new_page()
    async def handler(route):
        url = route.request.url
        if url.startswith('https://budafenceco.com/contact'):
            await route.fulfill(status=200, content_type='text/html', body=page_html)
        elif 'formspree.io' in url:
            await route.fallback()
        else:
            await route.fulfill(status=204, body='')   # block images, analytics loader
    await page.route('**/*', handler)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    await page.goto('https://budafenceco.com/contact')
    return ctx, page, errors

async def fill(page):
    await page.fill('#first-name', 'Test'); await page.fill('#last-name', 'Person')
    await page.fill('#phone', '5125550123'); await page.fill('#email', 'test@example.com')
    await page.fill('#property-address', '123 Main St, Buda, TX 78610')
    await page.select_option('#project-type', 'Fence Repair'); await page.select_option('#lead-source', 'Google search')

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        # Mobile layout + hamburger
        ctx, page, errs = await new_page(b, 390, 844, True)
        vis = await page.evaluate("[...document.querySelectorAll('a')].filter(a=>a.textContent.trim()==='Free Quote' && a.offsetParent!==null).length")
        print('mobile: visible Free Quote buttons =', vis)
        await page.screenshot(path=OUT + '/mobile-top.png')
        await page.click('#mobile-menu-button')
        print('mobile: menu opens =', await page.evaluate("document.getElementById('mobile-menu').classList.contains('active')"))
        await page.screenshot(path=OUT + '/mobile-menu.png')
        await page.keyboard.press('Escape')
        print('mobile: Escape closes =', not await page.evaluate("document.getElementById('mobile-menu').classList.contains('active')"))
        hscroll = await page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
        print('mobile: horizontal scroll =', hscroll)
        await page.locator('#lead-source').scroll_into_view_if_needed()
        await page.screenshot(path=OUT + '/mobile-form.png')
        print('mobile: page errors =', errs); await ctx.close()

        # Desktop layout + dropdown
        ctx, page, errs = await new_page(b, 1280, 900, False)
        vis = await page.evaluate("[...document.querySelectorAll('a')].filter(a=>a.textContent.trim()==='Free Quote' && a.offsetParent!==null).length")
        print('desktop: visible Free Quote buttons =', vis)
        await page.click('[data-dropdown-trigger] >> nth=0')
        print('desktop: Services dropdown opens =', await page.evaluate("document.querySelector('.dropdown-menu').classList.contains('active')"))
        await page.screenshot(path=OUT + '/desktop-top.png')
        print('desktop: page errors =', errs); await ctx.close()

        # Form: Formspree accepts
        ctx, page, errs = await new_page(b, 390, 844, True)
        sent = {}
        async def ok(route):
            sent['body'] = route.request.post_data; sent['accept'] = route.request.headers.get('accept')
            await route.fulfill(status=200, content_type='application/json', body='{"ok":true}')
        await page.route('https://formspree.io/**', ok)
        await fill(page); await page.click('#form-submit-btn'); await page.wait_for_timeout(800)
        print('success: thank-you shown =', await page.is_visible('#form-success'), '| form hidden =', not await page.is_visible('#estimate-form'))
        print('success: sent as JSON request =', sent.get('accept'), '| lead_source in body =', 'Google search' in (sent.get('body') or ''))
        print('success: GA lead event =', await page.evaluate("JSON.stringify((window.dataLayer||[]).filter(x=>x[0]==='event').map(x=>[x[1],x[2]&&x[2].lead_source]))"))
        await page.screenshot(path=OUT + '/mobile-success.png'); await ctx.close()

        # Form: Formspree refuses (e.g. wants a captcha) -> falls back to normal submit
        ctx, page, errs = await new_page(b, 390, 844, True)
        calls = []
        async def refuse(route):
            calls.append((route.request.method, route.request.headers.get('accept'), route.request.is_navigation_request()))
            if route.request.is_navigation_request():
                await route.fulfill(status=200, content_type='text/html', body='<p>formspree page</p>')
            else:
                await route.fulfill(status=403, content_type='application/json', body='{"error":"captcha"}')
        await page.route('https://formspree.io/**', refuse)
        await fill(page); await page.click('#form-submit-btn'); await page.wait_for_timeout(1500)
        print('fallback: requests to Formspree =', calls)
        print('fallback: browser now on =', page.url)
        await ctx.close(); await b.close()
asyncio.run(main())
