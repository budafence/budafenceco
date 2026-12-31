"""Build service-areas/austin.html on the homepage template (same head scripts, CSS, menu bar,
footer, call bar and JS as index.html) with Austin content. Usage: python3 build_austin.py <repo> <out>"""
import re, sys, json, html as H

repo, out_path = sys.argv[1], sys.argv[2]
S = "/home/claude/work/gen"
home = open(f"{repo}/index.html").read()
main = open(f"{S}/austin_main.html").read().replace("Closest to our Buda shop.", "Closest to our Buda base.")
URL = "https://budafenceco.com/service-areas/austin"

FAQ = [
    ("How much does a fence cost in Austin, TX?",
     'A Western Red Cedar privacy fence from Buda Fence Company costs <strong>$30 per linear foot with wood posts or $33 with steel posts</strong>. Board-on-board is $42 per foot and horizontal cedar is $39 per foot, both with steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100–$5,250. See the <a href="/blog/fence-installation-cost-austin">full Austin cost guide</a>.'),
    ("How tall can a fence be in Austin?",
     'The City of Austin allows a <strong>6-foot</strong> fence along a property line, measured from natural grade. Where the ground changes by at least 1 foot along the fence, that section can be <strong>7 feet</strong>. Fences up to 8 feet are allowed only in limited cases, such as next to commercial property. Your HOA may set a lower limit.'),
    ("Do I need a permit to build a fence in Austin?",
     'Most backyard fences of 6 feet or less do not need a City of Austin permit. You do need one if the fence is in a floodplain, is taller than 7 feet anywhere, or is taller than 6 feet along a public street. When your fence needs a permit, <strong>we pull it for you</strong>. Details are in our <a href="/blog/austin-fence-permit-guide">Austin fence permit guide</a>.'),
    ("Who installs cedar fences in Austin?",
     'Buda Fence Company installs <a href="/services/wood-fence-installation">Western Red Cedar fences</a> across South, Southwest, Central and East Austin, Sunset Valley, Westlake and Lake Travis. We build privacy, board-on-board and horizontal styles, recommend galvanized steel posts, and back every fence with up to a 10-year warranty.'),
    ("Who does fence repair in Austin?",
     'We do. Buda Fence Company <a href="/services/fence-repair">repairs fences in Austin</a> — rotted or leaning posts, storm and tree damage, broken pickets and sagging gates. Post replacement is $175 per post, with discounts when several posts are replaced at once. If replacing makes more sense than repairing, we\'ll tell you.'),
    ("Can you build a fence on rocky ground in West Austin?",
     'Yes. Southwest Austin, Westlake and the Lake Travis area often have limestone just below the surface. When we hit rock, we <strong>drill or jackhammer</strong> the post holes to the proper depth instead of setting posts short. Rock and steep slopes add work, so we account for them in your written quote.'),
    ("What does Austin's Safe Fencing rule mean for my new fence?",
     'For residential fences built since July 31, 2023, Austin prohibits spikes above the top rail, pickets above the top rail spaced between 2 and 9 inches apart, razor wire, and barbed wire on top of fences 6 feet or taller. If you replace more than half of an existing fence, the new fence must comply. Flat-top wood, metal and chain link designs meet the rule, and that\'s how we build in Austin.'),
    ("Do you serve Westlake, Bee Cave, Lakeway and Sunset Valley?",
     'Yes. We build fences in West Lake Hills, Rollingwood, Bee Cave, Lakeway and Sunset Valley. Each is its own city with its own fence rules, and many neighborhoods there have HOAs, so we check both before we build.'),
    ("How soon can you install a fence in Austin?",
     'We are typically booked about a month out. Smaller projects — 250 linear feet or less — can often be scheduled within 1–2 weeks. A crew builds about 100 feet a day, so most backyard fences take 1–2 days. Call <a href="tel:5127107116">(512) 710-7116</a> to get on the schedule.'),
]

def plain(s): return H.unescape(re.sub(r"<[^>]+>", "", s))

faq_html = "\n                    ".join(f"<details>\n                        <summary>{q}</summary>\n                        <p>{a}</p>\n                    </details>" for q, a in FAQ)
main = main.replace("@@FAQ@@", faq_html)

# ---------- head ----------
title = "Austin, TX Fence Company &amp; Installation | Buda Fence Co."
desc = "Austin fence company serving South, Central &amp; East Austin, Westlake and Bee Cave. Cedar, metal &amp; chain link fences and repair. Free estimates: (512) 710-7116."
head_start = home[:home.index("<!-- Primary Meta Tags -->")]
meta = f"""<!-- Primary Meta Tags -->
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="author" content="Buda Fence Company">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <link rel="canonical" href="{URL}">
    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{URL}">
    <meta property="og:title" content="Austin Fence Company &amp; Installation | Buda Fence Company">
    <meta property="og:description" content="Cedar, metal and chain link fence installation and repair across Austin. Written quotes, permits pulled, up to a 10-year warranty.">
    <meta property="og:image" content="https://budafenceco.com/images/austin-og-image.webp">
    <meta property="og:image:alt" content="Buda Fence Company — fence installation in Austin, TX">
    <meta property="og:locale" content="en_US">
    <meta property="og:site_name" content="Buda Fence Company">
    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Austin Fence Company &amp; Installation | Buda Fence Company">
    <meta name="twitter:description" content="Cedar, metal and chain link fence installation and repair across Austin. Free written estimates.">
    <meta name="twitter:image" content="https://budafenceco.com/images/austin-og-image.webp">
    <!-- Local SEO -->
    <meta name="geo.region" content="US-TX">
    <meta name="geo.placename" content="Austin, Texas">
    """
rest = home[home.index("<!-- Favicon -->"):]
head_css_end = rest.index("</style>")
EXTRA_CSS = """
        /* ===== AUSTIN PAGE ===== */
        .crumbs { font-size: .875rem; color: #cbd5e1; margin-bottom: .75rem; }
        .crumbs a { color: #e2e8f0; text-decoration: underline; text-underline-offset: 2px; }
        .crumbs a:hover { color: #fff; }
        .hero-panel-desc a { color: #fca5a5; text-decoration: underline; }
        .container.narrow { max-width: 56rem; }
        .austin-intro { background: #fff; padding: 4rem 0 3rem; }
        .austin-intro p { font-size: 1.0625rem; color: #334155; margin-top: 1rem; line-height: 1.75; }
        .austin-intro .section-heading { text-align: left; }
        .austin-prices { background: #fff; padding: 4.5rem 0; }
        .austin-prices .section-sub, .austin-rules .section-sub { margin-bottom: 1.75rem; }
        .table-wrap { overflow-x: auto; border: 1px solid #e5e7eb; border-radius: .625rem; }
        .price-table { width: 100%; border-collapse: collapse; font-size: 1rem; }
        .price-table th { background: #1e293b; color: #fff; text-align: left; padding: .85rem 1rem; font-weight: 600; }
        .price-table td { padding: .8rem 1rem; border-top: 1px solid #e5e7eb; color: #1e293b; }
        .price-table td:last-child { font-weight: 600; white-space: nowrap; }
        .price-table tbody tr:nth-child(even) { background: #f9fafb; }
        @media (max-width: 480px) { .price-table td:last-child { white-space: normal; } .price-table td, .price-table th { padding: .7rem .75rem; } }
        .note { margin-top: 1.25rem; color: #334155; font-size: .975rem; line-height: 1.7; }
        .note a, .austin-intro a, .rule-card a { color: #dc2626; font-weight: 600; }
        .hood-grid { display: grid; gap: 1.25rem; margin-top: 2.5rem; }
        @media (min-width: 640px) { .hood-grid { grid-template-columns: repeat(2, 1fr); } }
        @media (min-width: 1024px) { .hood-grid { grid-template-columns: repeat(3, 1fr); } }
        .hood-card { background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; padding: 1.5rem; }
        .hood-card h3 { font-size: 1.2rem; font-weight: 700; color: #1e293b; }
        .hood-card .hood-places { color: #dc2626; font-weight: 600; font-size: .9rem; margin: .35rem 0 .6rem; }
        .hood-card p { color: #475569; font-size: .95rem; line-height: 1.65; }
        .austin-rules { background: #f9fafb; padding: 4.5rem 0; }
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
    """
head_rest = rest[:head_css_end] + EXTRA_CSS + rest[head_css_end:rest.index("<!-- LocalBusiness Schema -->")]
home_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', home, re.S)
biz = json.loads(home_blocks[0])
service = {
    "@context": "https://schema.org", "@type": "Service", "@id": URL + "#service",
    "name": "Fence installation and repair in Austin, TX", "serviceType": "Fence installation",
    "url": URL, "provider": {"@id": "https://budafenceco.com/#organization"},
    "areaServed": [{"@type": "City", "name": "Austin", "sameAs": "https://en.wikipedia.org/wiki/Austin,_Texas"}] +
                  [{"@type": "Place", "name": n + ", Austin, TX"} for n in ["South Austin", "Southwest Austin", "Central Austin", "East Austin", "Circle C Ranch", "Shady Hollow", "Oak Hill", "Travis Country"]] +
                  [{"@type": "City", "name": n + ", TX"} for n in ["Sunset Valley", "West Lake Hills", "Rollingwood", "Bee Cave", "Lakeway"]],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Austin fence services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cedar privacy fence installation"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "30.00", "priceCurrency": "USD", "unitText": "linear foot"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cedar privacy fence with steel posts"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "33.00", "priceCurrency": "USD", "unitText": "linear foot"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Metal fence installation"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Chain link fence installation"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Fence post replacement"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "175.00", "priceCurrency": "USD", "unitText": "post"}},
    ]},
}
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://budafenceco.com/"},
    {"@type": "ListItem", "position": 2, "name": "Service Areas", "item": "https://budafenceco.com/service-areas"},
    {"@type": "ListItem", "position": 3, "name": "Austin, TX", "item": URL}]}
webpage = {"@context": "https://schema.org", "@type": "WebPage", "@id": URL + "#webpage", "url": URL,
           "name": plain(title), "description": plain(desc), "about": {"@id": URL + "#service"},
           "isPartOf": {"@type": "WebSite", "name": "Buda Fence Company", "url": "https://budafenceco.com"},
           "dateModified": "2026-12-01", "inLanguage": "en-US",
           "image": [f"https://budafenceco.com/images/{n}-800.webp" for n in ["austin-downtown-cedar-privacy-fence", "austin-downtown-black-chain-link-fence", "south-austin-horizontal-cedar-fence"]]}
def block(d, label): return f'<!-- {label} -->\n    <script type="application/ld+json">\n    {json.dumps(d, ensure_ascii=False)}\n    </script>'
schemas = "\n    ".join([block(biz, "LocalBusiness Schema (identical to homepage)"), block(service, "Austin Service Schema"),
                         block(webpage, "WebPage Schema"), block(faq, "FAQ Schema"), block(crumbs, "Breadcrumb Schema")])

# ---------- body: homepage sticky header + nav + footer + scripts ----------
after_schemas = home[home.index("</head>"):]
body_top = after_schemas[:after_schemas.index('<main id="main-content">')]
body_bottom = after_schemas[after_schemas.index("</main>") + len("</main>"):]
# site-fix block lives just before </head> on the homepage; keep it
site_fix_css = re.search(r"  <!-- site-fix:start -->.*?<!-- site-fix:end -->\n", home[:home.index("</head>")], re.S).group(0)
# menu bar: Service Areas is the current section, not Home
body_top = body_top.replace('<a style="color:#dc2626;font-weight:500;" href="/" aria-current="page">Home</a>',
                            '<a style="color:#374151;font-weight:500;transition:color .2s;" href="/">Home</a>')
body_top = body_top.replace('<button style="color:#374151;font-weight:500;" aria-haspopup="true" aria-expanded="false" data-dropdown-trigger>Service Areas',
                            '<button style="color:#dc2626;font-weight:500;" aria-haspopup="true" aria-expanded="false" data-dropdown-trigger>Service Areas')
body_top = body_top.replace('<a href="/service-areas/austin" role="menuitem">Austin</a>', '<a href="/service-areas/austin" role="menuitem" aria-current="page" style="color:#dc2626;">Austin</a>')
body_top = re.sub(r'<a style="display:block;padding:0.5rem 0.75rem;color:#dc2626;font-weight:500;" href="/" role="menuitem" aria-current="page">Home</a>',
                  '<a style="display:block;padding:0.5rem 0.75rem;color:#374151;font-weight:500;" href="/" role="menuitem">Home</a>', body_top)
body_top = body_top.replace('<a style="display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#4b5563;" href="/service-areas/austin" role="menuitem">Austin</a>', '<a style="display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#dc2626;font-weight:600;" href="/service-areas/austin" role="menuitem" aria-current="page">Austin</a>')
assert 'href="/" aria-current' not in body_top

page = head_start + meta + head_rest + schemas + "\n" + site_fix_css + body_top.replace("</head>", "", 1) + main.strip() + body_bottom
page = page.replace("</head>", "", 0)
# make sure exactly one </head>
if page.count("</head>") == 0:
    page = page.replace("<body", "</head>\n<body", 1)
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S): json.loads(b)
assert page.count("<main") == 1 and page.count("</html>") == 1 and page.count("</head>") == 1
assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', page), 'control character in page'
open(out_path, "w").write(page)
print("built", out_path, len(page), "bytes")
