"""Site-wide fixes, safe to re-run (each block is replaced, never duplicated):
 - mobile hamburger menu scrolls inside itself so every link is reachable above the bottom call bar
 - the second (scroll) header is hidden on phones so it never covers the hamburger button
 - the hidden "skip to content" link no longer peeks out as a red line at the top
Usage: python3 sitewide_fix.py <repo> <file> [<file> ...]
"""
import re, sys

CSS = """<!-- site-fix:start -->
  <style>
    /* Hidden "skip to content" link: fully off-screen until a keyboard user tabs to it */
    .skip-link { top: -100px !important; }
    .skip-link:focus { top: 0 !important; }
    @media (max-width: 767px) {
      /* Phones: the scroll header has no menu button, so keep the main bar (logo, Free Quote, menu) instead */
      .sticky-header { display: none !important; }
      /* Phones: the open menu scrolls inside itself so every link can be reached */
      #mobile-menu.active { overflow-y: auto !important; -webkit-overflow-scrolling: touch; overscroll-behavior: contain; }
    }
  </style>
  <!-- site-fix:end -->"""

JS = """<!-- site-fix:start -->
  <script>
    /* Mobile menu: size the open menu to the screen and leave room for the bottom call bar */
    (function () {
      var btn = document.getElementById('mobile-menu-button') || document.querySelector('[aria-controls="mobile-menu"]');
      var menu = document.getElementById('mobile-menu');
      if (!btn || !menu) return;
      function fit() {
        var open = menu.classList.contains('active') || (!menu.classList.contains('hidden') && window.getComputedStyle(menu).display !== 'none');
        if (!open || window.innerWidth >= 768) {
          menu.style.maxHeight = ''; menu.style.paddingBottom = ''; menu.style.overflowY = ''; return;
        }
        var top = Math.max(0, menu.getBoundingClientRect().top);
        var bar = document.querySelector('.mobile-cta-bar');
        var barH = bar && window.getComputedStyle(bar).display !== 'none' ? bar.offsetHeight : 0;
        menu.style.maxHeight = Math.max(240, window.innerHeight - top) + 'px';
        menu.style.overflowY = 'auto';
        menu.style.paddingBottom = (barH + 16) + 'px';
      }
      btn.addEventListener('click', function () { setTimeout(fit, 0); setTimeout(fit, 350); });
      menu.addEventListener('click', function () { setTimeout(fit, 0); setTimeout(fit, 350); });
      window.addEventListener('resize', fit);
      window.addEventListener('orientationchange', function () { setTimeout(fit, 250); });
    })();
  </script>
  <!-- site-fix:end -->"""

repo = sys.argv[1]
for rel in sys.argv[2:]:
    p = f"{repo}/{rel}"
    h = open(p).read()
    h = re.sub(r"\s*<!-- site-fix:start -->.*?<!-- site-fix:end -->", "", h, flags=re.S)
    assert h.count("</head>") == 1 and h.count("</body>") == 1, rel
    h = h.replace("</head>", "  " + CSS + "\n</head>", 1)
    h = h.replace("</body>", "  " + JS + "\n</body>", 1)
    # broken footer logo: the white version was never uploaded; use the logo every other page uses
    h = h.replace('src="/images/buda-fence-logo-white.webp"', 'src="/images/buda-fence-logo.webp"')
    h = h.replace('src="../images/buda-fence-logo-white.webp"', 'src="/images/buda-fence-logo.webp"')
    open(p, "w").write(h)
    print("fixed", rel)
