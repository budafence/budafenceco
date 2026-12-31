"""Replace a page's top menu bar with the homepage's menu bar (same look, pinned, hover dropdowns,
scrolling phone menu). Self-contained: own class names + ids so the page's old menu code finds nothing.
Usage: python3 nav_unify.py <repo> <file> [<file> ...]   (re-runnable)
"""
import re, sys

repo = sys.argv[1]
RED, GREY = "#dc2626", "#374151"

def section(path):
    p = "/" + path.replace(".html", "").replace("/index", "").rstrip("/")
    if p in ("", "/index"): p = "/"
    if p == "/about": return p, "about"
    if p.startswith("/services"): return p, "services"
    if p.startswith("/service-areas"): return p, "areas"
    if p.startswith("/gallery"): return p, "gallery"
    if p.startswith("/blog"): return p, "blog"
    if p.startswith("/contact"): return p, "contact"
    return p, "home"

def build_nav(path):
    cur, sec = section(path)
    def top(label, href, key):
        on = sec == key
        return (f'<a style="color:{RED if on else GREY};font-weight:500;transition:color .2s;" href="{href}"'
                + (' aria-current="page"' if cur == href else "") + f'>{label}</a>')
    def dd_link(href, label, extra=""):
        cs = ' aria-current="page"' if cur == href else ""
        st = extra + (f"color:{RED};" if cur == href and "color" not in extra else "")
        return f'<a href="{href}" role="menuitem"{cs}' + (f' style="{st}"' if st else "") + f'>{label}</a>'
    def m_top(label, href, key):
        on = sec == key
        return (f'<a style="display:block;padding:0.5rem 0.75rem;color:{RED if on else GREY};font-weight:500;" href="{href}" role="menuitem"'
                + (' aria-current="page"' if cur == href else "") + f'>{label}</a>')
    def m_sub(href, label, color="#4b5563", bold=False):
        c = RED if cur == href else color
        return (f'<a style="display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:{c};' + ("font-weight:600;" if bold else "")
                + f'" href="{href}" role="menuitem"' + (' aria-current="page"' if cur == href else "") + f'>{label}</a>')
    svc = [("/services", "All Services", "font-weight:600;"), ("/services/deck-construction", "Deck Construction", ""),
           ("/services/wood-fence-installation", "Wood Fence Installation", ""), ("/services/metal-fence-installation", "Metal Fence Installation", ""),
           ("/services/chain-link-fence-installation", "Chain Link Fence Installation", ""), ("/services/fence-repair", "Fence Repair", "")]
    areas = [("/service-areas", "All Service Areas", f"color:{RED};font-weight:600;"), ("/service-areas/austin", "Austin", ""),
             ("/service-areas/buda", "Buda", ""), ("/service-areas/kyle", "Kyle", ""), ("/service-areas/dripping-springs", "Dripping Springs", "")]
    msvc = [("/services", "All Services"), ("/services/deck-construction", "Deck Construction"), ("/services/wood-fence-installation", "Wood Fence"),
            ("/services/metal-fence-installation", "Metal Fence"), ("/services/chain-link-fence-installation", "Chain Link"), ("/services/fence-repair", "Fence Repair")]
    nl = "\n"
    return f'''<!-- site-nav:start (same menu bar as the homepage) -->
  <nav class="site-nav" role="navigation" aria-label="Main navigation">
    <div class="sn-wrap">
      <div style="display:flex;align-items:center;">
        <a href="/" aria-label="Buda Fence Company Home">
          <img src="/images/buda-fence-logo.webp" alt="Buda Fence Company" style="height:3rem;width:auto;" width="97" height="48" loading="eager">
        </a>
      </div>
      <div class="sn-desktop">
        {top("Home", "/", "home")}
        {top("About", "/about", "about")}
        <div class="sn-dd">
          <button style="color:{RED if sec == "services" else GREY};font-weight:500;" aria-haspopup="true" aria-expanded="false">Services <span aria-hidden="true">▾</span></button>
          <div class="sn-dd-menu" role="menu">
            {(nl + "            ").join(dd_link(h, l, e) for h, l, e in svc)}
          </div>
        </div>
        <div class="sn-dd">
          <button style="color:{RED if sec == "areas" else GREY};font-weight:500;" aria-haspopup="true" aria-expanded="false">Service Areas <span aria-hidden="true">▾</span></button>
          <div class="sn-dd-menu" role="menu">
            {(nl + "            ").join(dd_link(h, l, e) for h, l, e in areas)}
          </div>
        </div>
        {top("Gallery", "/gallery", "gallery")}
        {top("Blog", "/blog", "blog")}
        {top("Contact", "/contact", "contact")}
      </div>
      <div class="sn-desktop">
        <a href="tel:5127107116" style="color:#1e293b;font-weight:600;">(512) 710-7116</a>
        <a href="/contact" style="background:#dc2626;color:#fff;padding:0.5rem 1rem;border-radius:0.375rem;font-weight:600;">Free Quote</a>
      </div>
      <div class="sn-mobile-only">
        <a href="/contact" style="background:#dc2626;color:#fff;padding:0.5rem 1rem;border-radius:0.25rem;font-size:0.875rem;font-weight:600;">Free Quote</a>
        <button id="sn-menu-button" style="padding:0.5rem;" aria-label="Toggle mobile menu" aria-expanded="false" aria-controls="sn-menu">
          <svg style="width:1.5rem;height:1.5rem;color:#374151;" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path></svg>
        </button>
      </div>
    </div>
    <div id="sn-menu" class="sn-mobile-menu" role="menu">
      <div style="padding:0.5rem;">
        {m_top("Home", "/", "home")}
        {m_top("About", "/about", "about")}
        <div style="padding:0.5rem 0.75rem;" role="group" aria-label="Services">
          <p style="color:#111827;font-weight:600;margin-bottom:0.5rem;" aria-hidden="true">Services</p>
          {(nl + "          ").join(m_sub(h, l) for h, l in msvc)}
        </div>
        <div style="padding:0.5rem 0.75rem;" role="group" aria-label="Service Areas">
          <p style="color:#111827;font-weight:600;margin-bottom:0.5rem;" aria-hidden="true">Service Areas</p>
          {m_sub("/service-areas", "All Service Areas", RED, True)}
          {(nl + "          ").join(m_sub(h, l) for h, l, e in areas[1:])}
        </div>
        {m_top("Gallery", "/gallery", "gallery")}
        {m_top("Blog", "/blog", "blog")}
        {m_top("Contact", "/contact", "contact")}
        <div style="border-top:1px solid #e5e7eb;padding:0.5rem 0.75rem;margin-top:0.5rem;">
          <a href="tel:5127107116" style="display:block;padding:0.5rem 0;color:#dc2626;font-weight:600;">(512) 710-7116</a>
        </div>
      </div>
    </div>
  </nav>
  <!-- site-nav:end -->'''

CSS = """<!-- site-nav-css:start -->
  <style>
    /* Menu bar — identical to the homepage on every page */
    html { overflow-x: visible !important; } /* lets the bar stay pinned (page sideways-scroll is still blocked by body) */
    nav.site-nav { background-color: #fff; box-shadow: 0 1px 3px rgba(0,0,0,.1); position: -webkit-sticky; position: sticky; top: 0; z-index: 90; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; font-size: 16px; line-height: 1.6; color: #1e293b; text-align: left; letter-spacing: normal; }
    nav.site-nav *, nav.site-nav *::before, nav.site-nav *::after { box-sizing: border-box; margin: 0; padding: 0; max-width: none; }
    nav.site-nav a { text-decoration: none; color: inherit; }
    nav.site-nav img { max-width: 100%; height: auto; display: block; }
    nav.site-nav svg { display: inline; vertical-align: baseline; }
    nav.site-nav button { font-family: inherit; font-size: inherit; line-height: inherit; cursor: pointer; border: none; background: none; text-transform: none; -webkit-appearance: none; appearance: none; }
    nav.site-nav #sn-menu-button { font-size: 13.3333px; line-height: normal; } /* same box as the homepage button */
    nav.site-nav p { font-size: inherit; line-height: inherit; }
    nav.site-nav .sn-wrap { max-width: 1280px; margin: 0 auto; padding: 1rem 1.5rem; display: flex; justify-content: space-between; align-items: center; }
    nav.site-nav .sn-desktop { display: none; }
    @media (min-width: 768px) { nav.site-nav .sn-desktop { display: flex; align-items: center; gap: 2rem; } }
    nav.site-nav .sn-mobile-only { display: flex; align-items: center; gap: 0.5rem; }
    @media (min-width: 768px) { nav.site-nav .sn-mobile-only { display: none !important; } }
    nav.site-nav .sn-dd { position: relative; }
    nav.site-nav .sn-dd button { padding: 0; margin: 0; }
    nav.site-nav .sn-dd-menu { position: absolute; top: 100%; left: 0; background-color: #fff; box-shadow: 0 10px 15px -3px rgba(0,0,0,.1); border-radius: .5rem; padding: .5rem 0; min-width: max-content; z-index: 50; opacity: 0; visibility: hidden; transform: translateY(-10px); transition: all .2s ease; }
    nav.site-nav .sn-dd:hover .sn-dd-menu, nav.site-nav .sn-dd-menu.sn-open { opacity: 1; visibility: visible; transform: translateY(0); }
    nav.site-nav .sn-dd-menu a { display: block; padding: .5rem 1rem; white-space: nowrap; color: #374151; transition: background-color .2s ease; }
    nav.site-nav .sn-dd-menu a:hover, nav.site-nav .sn-dd-menu a:focus { background-color: #f3f4f6; color: #dc2626; }
    nav.site-nav .sn-mobile-menu { display: none; background-color: #fff; border-top: 1px solid #e5e7eb; }
    nav.site-nav .sn-mobile-menu.sn-open { display: block; overflow-y: auto; -webkit-overflow-scrolling: touch; overscroll-behavior: contain; }
    @media (min-width: 768px) { nav.site-nav .sn-mobile-menu { display: none !important; } }
  </style>
  <!-- site-nav-css:end -->"""

JS = """<!-- site-nav-js:start -->
  <script>
    /* Menu bar behaviour — same as the homepage */
    (function () {
      var nav = document.querySelector('nav.site-nav');
      if (!nav) return;
      var btn = document.getElementById('sn-menu-button');
      var menu = document.getElementById('sn-menu');
      function fit() {
        if (!menu.classList.contains('sn-open') || window.innerWidth >= 768) { menu.style.maxHeight = ''; menu.style.paddingBottom = ''; return; }
        var top = Math.max(0, menu.getBoundingClientRect().top);
        var bar = document.querySelector('.mobile-cta-bar');
        var barH = bar && window.getComputedStyle(bar).display !== 'none' ? bar.offsetHeight : 0;
        menu.style.maxHeight = Math.max(240, window.innerHeight - top) + 'px';
        menu.style.paddingBottom = (barH + 16) + 'px';
      }
      function setMenu(open) {
        menu.classList.toggle('sn-open', open);
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
        document.body.style.overflow = open ? 'hidden' : '';
        setTimeout(fit, 0);
      }
      btn.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); setMenu(!menu.classList.contains('sn-open')); });
      menu.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
      document.addEventListener('click', function (e) { if (menu.classList.contains('sn-open') && !menu.contains(e.target) && !btn.contains(e.target)) setMenu(false); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('sn-open')) { setMenu(false); btn.focus(); } });
      window.addEventListener('resize', fit);
      window.addEventListener('orientationchange', function () { setTimeout(fit, 250); });

      var dds = nav.querySelectorAll('.sn-dd');
      function closeAll() { nav.querySelectorAll('.sn-dd-menu.sn-open').forEach(function (m) { m.classList.remove('sn-open'); }); nav.querySelectorAll('.sn-dd button').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); }); }
      dds.forEach(function (dd) {
        var b = dd.querySelector('button'), m = dd.querySelector('.sn-dd-menu'), items = m.querySelectorAll('a');
        function open(focusFirst) { closeAll(); m.classList.add('sn-open'); b.setAttribute('aria-expanded', 'true'); if (focusFirst && items.length) items[0].focus(); }
        b.addEventListener('click', function (e) { e.preventDefault(); if (m.classList.contains('sn-open')) closeAll(); else open(false); });
        b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowDown') { e.preventDefault(); open(true); } });
        items.forEach(function (it, i) {
          it.addEventListener('keydown', function (e) {
            if (e.key === 'ArrowDown') { e.preventDefault(); if (i < items.length - 1) items[i + 1].focus(); }
            if (e.key === 'ArrowUp') { e.preventDefault(); if (i > 0) items[i - 1].focus(); else b.focus(); }
            if (e.key === 'Escape') { e.preventDefault(); closeAll(); b.focus(); }
            if (e.key === 'Tab') closeAll();
          });
        });
      });
      document.addEventListener('click', function (e) { if (!nav.contains(e.target)) closeAll(); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });
    })();
  </script>
  <!-- site-nav-js:end -->"""

for rel in sys.argv[2:]:
    p = f"{repo}/{rel}"
    h = open(p).read()
    for tag in ("site-nav-css", "site-nav-js"):
        h = re.sub(rf"\s*<!-- {tag}:start -->.*?<!-- {tag}:end -->", "", h, flags=re.S)
    if "<!-- site-nav:start" in h:
        h = re.sub(r"<!-- site-nav:start.*?<!-- site-nav:end -->", "@@NAV@@", h, count=1, flags=re.S)
    else:
        m = re.search(r"(?:<!--[^>]*?(?:Navigation|NAVIGATION|Nav)[^>]*?-->\s*)?<nav[ >](?:(?!</nav>).)*?id=\"mobile-menu\".*?</nav>", h, re.S)
        assert m, rel
        # the match must start at the FIRST <nav> on the page (the main bar), not a breadcrumb
        assert h.find("<nav") >= m.start(), rel
        h = h[:m.start()] + "@@NAV@@" + h[m.end():]
    assert 'id="mobile-menu"' not in h, rel + " still has old mobile menu"
    h = h.replace("@@NAV@@", build_nav(rel), 1)
    h = h.replace("</head>", "  " + CSS + "\n</head>", 1)
    h = h.replace("</body>", "  " + JS + "\n</body>", 1)
    open(p, "w").write(h)
    print("menu bar unified:", rel)
