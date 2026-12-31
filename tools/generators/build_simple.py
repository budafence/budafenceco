"""Build service-areas/<city>.html on the homepage template (same head scripts, CSS, menu bar,
footer, call bar and JS as index.html) with Austin content. Usage: python3 build_city.py <repo> <config.py> <out>"""
import re, sys, json, html as H

repo, cfg_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
S = "/home/claude/work/gen"
home = open(f"{repo}/index.html").read()
C = {}
exec(open(cfg_path).read(), C)
SLUG, CITY, FAQ = C["SLUG"], C["CITY"], C["FAQ"]
main = open(C["MAIN_FILE"]).read()
SECTION = C.get("SECTION", "service-areas")
PARENT_NAME, PARENT_PATH = ("Services", "/services") if SECTION == "services" else ("Service Areas", "/service-areas")
NAV_D, NAV_M = C.get("NAV_DESKTOP", CITY), C.get("NAV_MOBILE", CITY)
HUB = C.get("HUB", False)
URL = f"https://budafenceco.com{PARENT_PATH}" if HUB else f"https://budafenceco.com/{SECTION}/{SLUG}"
HUBTEXT = "All Services" if SECTION == "services" else "All Service Areas"
URL = C.get("URL", URL)
ROBOTS = C.get("ROBOTS", "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1")

def plain(s): return H.unescape(re.sub(r"<[^>]+>", "", s))

faq_html = "\n                    ".join(f"<details>\n                        <summary>{q}</summary>\n                        <p>{a}</p>\n                    </details>" for q, a in FAQ)
main = main.replace("@@FAQ@@", faq_html)

# ---------- head ----------
title = C["TITLE"]
desc = C["DESC"]
head_start = home[:home.index("<!-- Primary Meta Tags -->")]
meta = f"""<!-- Primary Meta Tags -->
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="author" content="Buda Fence Company">
    <meta name="robots" content="{ROBOTS}">
    <link rel="canonical" href="{URL}">
    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{URL}">
    <meta property="og:title" content="{C['OG_TITLE']}">
    <meta property="og:description" content="{C['OG_DESC']}">
    <meta property="og:image" content="{C['OG_IMAGE']}">
    <meta property="og:image:alt" content="{C.get('OG_ALT', f'Buda Fence Company — fence installation in {CITY}, TX')}">
    <meta property="og:locale" content="en_US">
    <meta property="og:site_name" content="Buda Fence Company">
    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{C['OG_TITLE']}">
    <meta name="twitter:description" content="{C['OG_DESC']}">
    <meta name="twitter:image" content="{C['OG_IMAGE']}">
    <!-- Local SEO -->
    <meta name="geo.region" content="US-TX">
    <meta name="geo.placename" content="{C.get('PLACE', CITY)}, Texas">
    """
rest = home[home.index("<!-- Favicon -->"):]
head_css_end = rest.index("</style>")
EXTRA_CSS = """
        /* ===== CITY PAGE ===== */
        .crumbs { font-size: .875rem; color: #cbd5e1; margin-bottom: .75rem; }
        .crumbs a { color: #e2e8f0; text-decoration: underline; text-underline-offset: 2px; }
        .crumbs a:hover { color: #fff; }
        .hero-panel-desc a { color: #fca5a5; text-decoration: underline; }
        .container.narrow { max-width: 56rem; }
        .austin-intro, .city-intro { background: #fff; padding: 4rem 0 3rem; }
        .austin-intro p, .city-intro p { font-size: 1.0625rem; color: #334155; margin-top: 1rem; line-height: 1.75; }
        .austin-intro .section-heading, .city-intro .section-heading { text-align: left; }
        .austin-prices, .city-prices { background: #fff; padding: 4.5rem 0; }
        .austin-prices .section-sub, .austin-rules .section-sub, .city-prices .section-sub, .city-rules .section-sub { margin-bottom: 1.75rem; }
        .table-wrap { overflow-x: auto; border: 1px solid #e5e7eb; border-radius: .625rem; }
        .price-table { width: 100%; border-collapse: collapse; font-size: 1rem; }
        .price-table th { background: #1e293b; color: #fff; text-align: left; padding: .85rem 1rem; font-weight: 600; }
        .price-table td { padding: .8rem 1rem; border-top: 1px solid #e5e7eb; color: #1e293b; }
        .price-table td:last-child { font-weight: 600; white-space: nowrap; }
        .price-table tbody tr:nth-child(even) { background: #f9fafb; }
        @media (max-width: 480px) { .price-table td:last-child { white-space: normal; } .price-table td, .price-table th { padding: .7rem .75rem; } }
        .note { margin-top: 1.25rem; color: #334155; font-size: .975rem; line-height: 1.7; }
        .note a, .austin-intro a, .city-intro a, .rule-card a { color: #dc2626; font-weight: 600; }
        .hood-grid { display: grid; gap: 1.25rem; margin-top: 2.5rem; }
        @media (min-width: 640px) { .hood-grid { grid-template-columns: repeat(2, 1fr); } }
        @media (min-width: 1024px) { .hood-grid { grid-template-columns: repeat(3, 1fr); } }
        .hood-card { background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; padding: 1.5rem; }
        .hood-card h3 { font-size: 1.2rem; font-weight: 700; color: #1e293b; }
        .hood-card .hood-places { color: #dc2626; font-weight: 600; font-size: .9rem; margin: .35rem 0 .6rem; }
        .hood-card p { color: #475569; font-size: .95rem; line-height: 1.65; }
        .austin-rules, .city-rules { background: #f9fafb; padding: 4.5rem 0; }
        .rules-grid { display: grid; gap: 1.25rem; }
        @media (min-width: 768px) { .rules-grid { grid-template-columns: repeat(2, 1fr); } }
        .rule-card { background: #fff; border: 1px solid #e5e7eb; border-left: 4px solid #dc2626; border-radius: .5rem; padding: 1.25rem 1.35rem; }
        .rule-card h3 { font-size: 1.1rem; font-weight: 700; color: #1e293b; margin-bottom: .4rem; }
        .rule-card p { color: #475569; font-size: .95rem; line-height: 1.65; }
        .resources-grid .resource-card h3 { margin: 0; }
        .projects-section { background: #f9fafb; padding: 5rem 0; }
        .projects-grid { display: grid; gap: 1.5rem; margin-top: 2.5rem; }
        @media (min-width: 640px) { .projects-grid { grid-template-columns: repeat(2, 1fr); } }
        @media (min-width: 1024px) { .projects-grid { grid-template-columns: repeat(3, 1fr); } }
        .project-card { margin: 0; background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; overflow: hidden; display: flex; flex-direction: column; }
        .project-card img { width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; }
        .project-card figcaption { padding: 1.25rem 1.35rem 1.5rem; display: flex; flex-direction: column; flex: 1; }
        .project-card .project-place { color: #dc2626; font-weight: 700; font-size: .8rem; text-transform: uppercase; letter-spacing: .04em; }
        .project-card h3 { font-size: 1.15rem; font-weight: 700; color: #1e293b; margin: .3rem 0 .5rem; }
        .project-card p { color: #475569; font-size: .95rem; line-height: 1.6; }
        .project-tags { list-style: none; display: flex; flex-wrap: wrap; gap: .4rem; margin: .9rem 0 1rem; padding: 0; }
        .project-tags li { background: #f1f5f9; color: #334155; font-size: .8rem; font-weight: 600; padding: .25rem .6rem; border-radius: 999px; }
        .project-card .card-link { margin-top: auto; color: #dc2626; font-weight: 600; }
        .ranch-list { display: grid; gap: 1rem; margin-top: 1.5rem; }
        @media (min-width: 768px) { .ranch-list { grid-template-columns: repeat(2, 1fr); } }
        .ranch-item { background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; padding: 1.25rem 1.35rem; }
        .ranch-item h3 { font-size: 1.1rem; font-weight: 700; color: #1e293b; margin-bottom: .35rem; }
        .ranch-item p { color: #475569; font-size: .95rem; line-height: 1.65; }
        .review-quote { margin: 0; background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; padding: 1.25rem 1.35rem; }
        .review-quote blockquote { margin: 0; color: #1e293b; font-size: 1rem; line-height: 1.65; }
        .review-quote figcaption { margin-top: .6rem; color: #475569; font-size: .9rem; font-weight: 600; }
        .review-quote figcaption span { color: #dc2626; font-weight: 600; }
        .hood-card h3 a { text-decoration: none; }
        @media (min-width: 1024px) { .hood-grid.hood-grid-4 { grid-template-columns: repeat(2, 1fr); } }
        .compare-table tbody th { background: transparent; color: #1e293b; font-weight: 700; padding: .8rem 1rem; border-top: 1px solid #e5e7eb; text-align: left; vertical-align: top; }
        .compare-table td:last-child { white-space: normal; font-weight: 400; }
        .compare-table td { vertical-align: top; }
        .compare-table a { color: #dc2626; font-weight: 600; }
        @media (max-width: 480px) { .compare-table tbody th { padding: .7rem .75rem; } }
        .hood-card h3 a:hover { color: #dc2626 !important; }
    """
head_rest = rest[:head_css_end] + EXTRA_CSS + rest[head_css_end:rest.index("<!-- LocalBusiness Schema -->")]
home_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', home, re.S)
biz = json.loads(home_blocks[0])
service = {
    "@context": "https://schema.org", "@type": "Service", "@id": URL + "#service",
    "name": C["SERVICE_NAME"], "serviceType": C.get("SERVICE_TYPE", "Fence installation"),
    "url": URL, "provider": {"@id": "https://budafenceco.com/#organization"},
    "areaServed": C["AREAS"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": C.get("CATALOG", f"{CITY} fence services"), "itemListElement": C["OFFERS"]},
}
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://budafenceco.com/"},
    {"@type": "ListItem", "position": 2, "name": PARENT_NAME, "item": "https://budafenceco.com" + PARENT_PATH},
    {"@type": "ListItem", "position": 3, "name": C.get("CRUMB", f"{CITY}, TX"), "item": URL}]}
if HUB: crumbs["itemListElement"] = crumbs["itemListElement"][:2]
webpage = {"@context": "https://schema.org", "@type": "CollectionPage" if HUB else "WebPage", "@id": URL + "#webpage", "url": URL,
           "name": plain(title), "description": plain(desc), "about": {"@id": "https://budafenceco.com/#organization" if HUB else URL + "#service"},
           "isPartOf": {"@type": "WebSite", "name": "Buda Fence Company", "url": "https://budafenceco.com"},
           "dateModified": "2026-12-01", "inLanguage": "en-US",
           **({"image": C["IMAGES"]} if C.get("IMAGES") else {})}
def block(d, label): return f'<!-- {label} -->\n    <script type="application/ld+json">\n    {json.dumps(d, ensure_ascii=False)}\n    </script>'
_bl = [block(biz, "LocalBusiness Schema (identical to homepage)")] + ([] if HUB else [block(service, "Service Schema")])
_bl += [block(d, "ItemList Schema") for d in C.get("EXTRA_SCHEMA", [])]
_bl += [block(webpage, "WebPage Schema"), block(faq, "FAQ Schema"), block(crumbs, "Breadcrumb Schema")]
if C.get("SIMPLE"):
    _bl = [block(biz, "LocalBusiness Schema (identical to homepage)")] + [block(d, "Page Schema") for d in C.get("EXTRA_SCHEMA", [])]
schemas = "\n    ".join(_bl)

# ---------- body: homepage sticky header + nav + footer + scripts ----------
after_schemas = home[home.index("</head>"):]
body_top = after_schemas[:after_schemas.index('<main id="main-content">')]
body_bottom = after_schemas[after_schemas.index("</main>") + len("</main>"):]
# site-fix block lives just before </head> on the homepage; keep it
site_fix_css = re.search(r"  <!-- site-fix:start -->.*?<!-- site-fix:end -->\n", home[:home.index("</head>")], re.S).group(0)
# menu bar: Service Areas is the current section, not Home
body_top = body_top.replace('<a style="color:#dc2626;font-weight:500;" href="/" aria-current="page">Home</a>',
                            '<a style="color:#374151;font-weight:500;transition:color .2s;" href="/">Home</a>')
if C.get("SIMPLE"):
    body_top = re.sub(r'<a style="display:block;padding:0.5rem 0.75rem;color:#dc2626;font-weight:500;" href="/" role="menuitem" aria-current="page">Home</a>',
                      '<a style="display:block;padding:0.5rem 0.75rem;color:#374151;font-weight:500;" href="/" role="menuitem">Home</a>', body_top)
    if C.get("NAV_TOP"):
        _t, _l = C["NAV_TOP"]
        _d = f'<a style="color:#374151;font-weight:500;transition:color .2s;" href="{_t}">{_l}</a>'
        assert _d in body_top, "top nav link not found"
        body_top = body_top.replace(_d, f'<a style="color:#dc2626;font-weight:500;" href="{_t}" aria-current="page">{_l}</a>')
        _m = f'<a style="display:block;padding:0.5rem 0.75rem;color:#374151;font-weight:500;" href="{_t}" role="menuitem">{_l}</a>'
        assert _m in body_top, "top mobile link not found"
        body_top = body_top.replace(_m, f'<a style="display:block;padding:0.5rem 0.75rem;color:#dc2626;font-weight:500;" href="{_t}" role="menuitem" aria-current="page">{_l}</a>')

else:
    body_top = body_top.replace(f'<button style="color:#374151;font-weight:500;" aria-haspopup="true" aria-expanded="false" data-dropdown-trigger>{PARENT_NAME}',
                                f'<button style="color:#dc2626;font-weight:500;" aria-haspopup="true" aria-expanded="false" data-dropdown-trigger>{PARENT_NAME}')
    if HUB:
        _d = f'<a href="{PARENT_PATH}" role="menuitem" style="font-weight:600;">{HUBTEXT}</a>'
        assert _d in body_top, "desktop hub link not found"
        body_top = body_top.replace(_d, f'<a href="{PARENT_PATH}" role="menuitem" aria-current="page" style="color:#dc2626;font-weight:600;">{HUBTEXT}</a>')
    else:
        _d = f'<a href="/{SECTION}/{SLUG}" role="menuitem">{NAV_D}</a>'
        assert _d in body_top, "desktop menu link not found"
        body_top = body_top.replace(_d, f'<a href="/{SECTION}/{SLUG}" role="menuitem" aria-current="page" style="color:#dc2626;">{NAV_D}</a>')
    body_top = re.sub(r'<a style="display:block;padding:0.5rem 0.75rem;color:#dc2626;font-weight:500;" href="/" role="menuitem" aria-current="page">Home</a>',
                      '<a style="display:block;padding:0.5rem 0.75rem;color:#374151;font-weight:500;" href="/" role="menuitem">Home</a>', body_top)
    _href, _txt = (PARENT_PATH, HUBTEXT) if HUB else (f"/{SECTION}/{SLUG}", NAV_M)
    _m = f'<a style="display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#4b5563;" href="{_href}" role="menuitem">{_txt}</a>'
    assert _m in body_top, "phone menu link not found"
    body_top = body_top.replace(_m, f'<a style="display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#dc2626;font-weight:600;" href="{_href}" role="menuitem" aria-current="page">{_txt}</a>')
assert 'href="/" aria-current' not in body_top

page = head_start + meta + head_rest + schemas + "\n" + site_fix_css + body_top.replace("</head>", "", 1) + main.strip() + body_bottom
page = page.replace("</head>", "", 0)
# make sure exactly one </head>
if page.count("</head>") == 0:
    page = page.replace("<body", "</head>\n<body", 1)
import os
def responsive(tag):
    """Give plain /images/x.webp tags the same srcset/sizes/width/height/lazy treatment as the rest of the site."""
    m = re.search(r'\ssrc="/images/([^"]+?)\.(webp|jpe?g|png)"', tag)
    if not m or "srcset=" in tag or "logo" in tag: return tag
    stem = re.sub(r"-(\d{3,4})(w)?$", "", m.group(1))
    import glob as _g
    vs = sorted((int(re.search(r"-(\d+)w\.webp$", p).group(1)), p[len(repo) + 1:]) for p in _g.glob(f"{repo}/images/{stem}-*w.webp") if re.fullmatch(re.escape(stem) + r"-\d+w\.webp", os.path.basename(p)))
    vs = [v for v in vs if v[0] <= 800] or vs[:1]
    if not vs: return tag
    from PIL import Image
    W, Hh = Image.open(f"{repo}/{vs[-1][1]}").size
    t = re.sub(r'\s(width|height|loading|decoding|sizes)="[^"]*"', "", tag)
    t = re.sub(r'\ssrc="[^"]*"', f' src="/{vs[-1][1]}" srcset="{", ".join(f"/{p} {w}w" for w, p in vs)}" sizes="(min-width: 1024px) 400px, 50vw" width="{W}" height="{Hh}"', t, count=1)
    return re.sub(r"\s*/?>$", ' loading="lazy" decoding="async">', t)
mstart, mend = page.index("<main"), page.index("</main>")
page = page[:mstart] + re.sub(r"<img\b[^>]*>", lambda mm: responsive(mm.group(0)), page[mstart:mend]) + page[mend:]
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S): json.loads(b)
assert page.count("<main") == 1 and page.count("</html>") == 1 and page.count("</head>") == 1
assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', page), 'control character in page'
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from clarity_snip import add_clarity
page = add_clarity(page)
open(out_path, "w").write(page)
print("built", out_path, len(page), "bytes")
