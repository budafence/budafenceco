"""Batch 2: move a blog post onto the homepage/contact template.
Keeps the article's banner + body markup exactly; swaps head, nav, footer, scripts.
Usage: python3 blog_batch2.py <repo> <slug> [<slug> ...]   (writes repo/blog/<slug>.html)
"""
import re, sys, json, html as H

repo = sys.argv[1]
slugs = sys.argv[2:]
contact = open(f"{repo}/contact.html").read()
blog_index = open(f"{repo}/blog/index.html").read()

def between(s, start, end, incl=True):
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[i:j] if incl else s[i+len(start):j-len(end)]

# ---- pieces reused from the live contact page (same as the homepage) ----
css_all = between(contact, "<style>", "</style>", incl=False)
css_base = css_all[:css_all.index("/* ===== HERO ===== */")]
css_footer = css_all[css_all.index("/* ===== FOOTER ===== */"):]
sticky = between(contact, "<!-- STICKY HEADER -->", "</div>\n  </div>")
nav = between(contact, '<nav role="navigation"', "</nav>")
# mark Blog as the current section instead of Contact
nav = nav.replace('style="color:#dc2626;font-weight:500;transition:color .2s;" href="/contact" aria-current="page"',
                  'style="color:#374151;font-weight:500;transition:color .2s;" href="/contact"')
nav = nav.replace('style="display:block;padding:0.5rem 0.75rem;color:#dc2626;font-weight:500;" href="/contact" role="menuitem" aria-current="page"',
                  'style="display:block;padding:0.5rem 0.75rem;color:#374151;font-weight:500;" href="/contact" role="menuitem"')
nav = nav.replace('style="color:#374151;font-weight:500;transition:color .2s;" href="/blog"',
                  'style="color:#dc2626;font-weight:500;transition:color .2s;" href="/blog" aria-current="page"')
nav = nav.replace('style="display:block;padding:0.5rem 0.75rem;color:#374151;font-weight:500;" href="/blog" role="menuitem"',
                  'style="display:block;padding:0.5rem 0.75rem;color:#dc2626;font-weight:500;" href="/blog" role="menuitem" aria-current="page"')
assert nav.count('aria-current="page"') == 2 and 'href="/blog" aria-current' in nav
footer = between(contact, "<footer", "</footer>")
cta_bar = between(contact, "<!-- Mobile CTA Bar -->", "</div>")
script = between(contact, "<script>\n    document.addEventListener('DOMContentLoaded'", "</script>")
script = script[:script.index("      // ===== FORM SUBMISSION =====")] + """      // ===== PHONE + ESTIMATE CLICK TRACKING =====
      document.querySelectorAll('a[href^="tel:"]').forEach(function(link) {
        link.addEventListener('click', function() {
          if (typeof gtag === 'function') gtag('event', 'phone_call_click', { page: location.pathname });
        });
      });
      document.querySelectorAll('a[href$="/contact"]').forEach(function(link) {
        link.addEventListener('click', function() {
          if (typeof gtag === 'function') gtag('event', 'estimate_click', { page: location.pathname });
        });
      });
    });
  </script>"""

# ---- plain CSS for the utility classes the article bodies already use (replaces the Tailwind CDN) ----
ARTICLE_CSS = r"""
    /* ===== BLOG ARTICLE (replaces the Tailwind script; same look, no extra download) ===== */
    h1, h2, h3, h4, h5, h6 { font-size: inherit; font-weight: inherit; }
    ol, ul { list-style: none; }
    table { border-collapse: collapse; }
    .bg-buda-primary { background-color: #1e293b; } .text-buda-primary { color: #1e293b; }
    .bg-white { background-color: #fff; } .bg-gray-50 { background-color: #f9fafb; } .bg-gray-100 { background-color: #f3f4f6; } .bg-yellow-50 { background-color: #fefce8; }
    .text-white { color: #fff; } .text-gray-300 { color: #d1d5db; } .text-gray-700 { color: #374151; } .text-gray-800 { color: #1f2937; }
    .text-red-300 { color: #fca5a5; } .text-blue-600 { color: #2563eb; } .text-green-700 { color: #15803d; }
    .text-sm { font-size: .875rem; line-height: 1.25rem; } .text-base { font-size: 1rem; line-height: 1.5rem; } .text-lg { font-size: 1.125rem; line-height: 1.75rem; }
    .text-xl { font-size: 1.25rem; line-height: 1.75rem; } .text-2xl { font-size: 1.5rem; line-height: 2rem; } .text-3xl { font-size: 1.875rem; line-height: 2.25rem; }
    .text-left { text-align: left; } .text-center { text-align: center; } .uppercase { text-transform: uppercase; } .tracking-wide { letter-spacing: .025em; }
    .font-bold { font-weight: 700; } .font-semibold { font-weight: 600; }
    .mx-auto { margin-left: auto; margin-right: auto; } .max-w-3xl { max-width: 48rem; } .w-full { width: 100%; }
    .px-4 { padding-left: 1rem; padding-right: 1rem; } .px-8 { padding-left: 2rem; padding-right: 2rem; }
    .py-3 { padding-top: .75rem; padding-bottom: .75rem; } .py-5 { padding-top: 1.25rem; padding-bottom: 1.25rem; } .py-12 { padding-top: 3rem; padding-bottom: 3rem; }
    .p-5 { padding: 1.25rem; } .p-6 { padding: 1.5rem; } .p-8 { padding: 2rem; } .pt-2 { padding-top: .5rem; } .pt-6 { padding-top: 1.5rem; } .pl-6 { padding-left: 1.5rem; }
    .mb-1 { margin-bottom: .25rem; } .mb-2 { margin-bottom: .5rem; } .mb-3 { margin-bottom: .75rem; } .mb-4 { margin-bottom: 1rem; } .mb-6 { margin-bottom: 1.5rem; } .mb-8 { margin-bottom: 2rem; }
    .mt-6 { margin-top: 1.5rem; } .mt-8 { margin-top: 2rem; } .my-8 { margin-top: 2rem; margin-bottom: 2rem; }
    .space-y-2 > * + * { margin-top: .5rem; } .space-y-3 > * + * { margin-top: .75rem; }
    .flex { display: flex; } .flex-col { flex-direction: column; } .justify-center { justify-content: center; } .gap-4 { gap: 1rem; } .gap-6 { gap: 1.5rem; }
    .grid { display: grid; } .grid-cols-1 { grid-template-columns: repeat(1, minmax(0, 1fr)); }
    .list-disc { list-style-type: disc; } .list-decimal { list-style-type: decimal; } .list-outside { list-style-position: outside; }
    .rounded-lg { border-radius: .5rem; } .shadow-md { box-shadow: 0 4px 6px -1px rgba(0,0,0,.1), 0 2px 4px -2px rgba(0,0,0,.1); }
    .border { border: 1px solid #e5e7eb; } .border-2 { border-width: 2px; border-style: solid; } .border-b { border-bottom: 1px solid #e5e7eb; } .border-t { border-top: 1px solid #e5e7eb; } .border-l-4 { border-left: 4px solid #e5e7eb; }
    .border-gray-200 { border-color: #e5e7eb; } .border-white { border-color: #fff; } .border-buda-secondary { border-color: #dc2626; } .border-yellow-400 { border-color: #facc15; }
    .divide-y > * + * { border-top: 1px solid #e5e7eb; } .divide-gray-200 > * + * { border-color: #e5e7eb; }
    .overflow-x-auto { overflow-x: auto; } .border-collapse { border-collapse: collapse; }
    .transition { transition: color .15s, background-color .15s, border-color .15s; }
    .hover\:underline:hover { text-decoration: underline; } .hover\:text-buda-primary:hover { color: #1e293b; }
    .hover\:bg-white:hover { background-color: #fff; } .hover\:bg-red-700:hover { background-color: #b91c1c; }
    a.text-blue-600 { color: #2563eb; }
    @media (min-width: 640px) { .sm\:px-6 { padding-left: 1.5rem; padding-right: 1.5rem; } .sm\:flex-row { flex-direction: row; } }
    @media (min-width: 768px) { .md\:text-4xl { font-size: 2.25rem; line-height: 2.5rem; } .md\:p-12 { padding: 3rem; } .md\:grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (min-width: 1024px) { .lg\:px-8 { padding-left: 2rem; padding-right: 2rem; } }
"""

def card_image(slug):
    m = re.search(r'<img class="blog-card-image" src="([^"]+)"[^>]*>\s*</div>\s*<div class="p-6">(?:(?!</article>).)*?href="/blog/' + re.escape(slug) + '"', blog_index, re.S)
    return "https://budafenceco.com" + m.group(1) if m else "https://budafenceco.com/images/og-image.webp"

MONTHS = {m: i for i, m in enumerate("January February March April May June July August September October November December".split(), 1)}
def card_date(slug, post):
    m = re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2}), (20\d\d)', post[post.index("<header"):post.index("</header>")])
    if m: return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"
    return None

def build(slug):
    path = f"{repo}/blog/{slug}.html"
    post = open(path).read()
    title = re.search(r"<title>(.*?)</title>", post, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', post).group(1)
    url = f"https://budafenceco.com/blog/{slug}"
    old_ld = re.findall(r'<script type="application/ld\+json">.*?</script>', post, re.S)
    for b in old_ld: json.loads(re.sub(r'^<script[^>]*>|</script>$', '', b))
    banner_main = between(post, "<header", "</main>")
    h1 = H.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", banner_main, re.S).group(1))).strip()
    banner_main = banner_main.replace('<main class="py-12">', '<main id="main-content" class="py-12">', 1)
    assert 'id="main-content"' in banner_main
    published = card_date(slug, post)
    image = card_image(slug)
    posting = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": h1,
        "description": H.unescape(desc),
        "image": image,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "url": url,
        "dateModified": "2026-12-01",
        "author": {"@type": "Organization", "@id": "https://budafenceco.com/#organization", "name": "Buda Fence Company", "url": "https://budafenceco.com/"},
        "publisher": {"@type": "Organization", "@id": "https://budafenceco.com/#organization", "name": "Buda Fence Company",
                      "logo": {"@type": "ImageObject", "url": "https://budafenceco.com/images/buda-fence-logo.webp"}},
        "inLanguage": "en-US",
    }
    if published: posting = {**{k: posting[k] for k in list(posting)[:7]}, "datePublished": published, **{k: posting[k] for k in list(posting)[7:]}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://budafenceco.com/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://budafenceco.com/blog"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}
    ld = "\n  ".join(old_ld + [
        '<script type="application/ld+json">\n' + json.dumps(posting, indent=2, ensure_ascii=False) + "\n  </script>",
        '<script type="application/ld+json">\n' + json.dumps(crumbs, indent=2, ensure_ascii=False) + "\n  </script>"])
    t = H.escape(H.unescape(title), quote=True); d = H.escape(H.unescape(desc), quote=True)
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Google Analytics -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-HNRJYMYZ44"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-HNRJYMYZ44');
  </script>
  <!-- Primary Meta Tags -->
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="author" content="Buda Fence Company">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <link rel="canonical" href="{url}">
  <!-- Open Graph -->
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:image" content="{image}">
  <meta property="og:locale" content="en_US">
  <meta property="og:site_name" content="Buda Fence Company">
{f'  <meta property="article:published_time" content="{published}">' + chr(10) if published else ''}  <meta property="article:modified_time" content="2026-12-01">
  <!-- Favicon -->
  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png">
  <link rel="preconnect" href="https://www.googletagmanager.com">

  <style>{css_base}{css_footer.rstrip()}
{ARTICLE_CSS}  </style>

  <!-- Schema Markup -->
  {ld}
</head>
<body class="bg-gray-100">
  <a href="#main-content" class="skip-link">Skip to main content</a>

  {sticky}

  <!-- Navigation -->
  {nav}

    <!-- Article -->
    {banner_main}

  <!-- Footer -->
  {footer}

  {cta_bar}

  <!-- JavaScript -->
  {script}
</body>
</html>
"""
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', out, re.S): json.loads(b)
    assert "cdn.tailwindcss" not in out and "BudaFenceLogo" not in out
    open(path, "w").write(out)
    print(slug, "ok", len(out), "bytes; published", published, "image", image)

for s in slugs: build(s)
