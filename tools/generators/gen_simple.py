import json, re, html as H
S = "/home/claude/work/gen"
G = {}
src = open(f"{S}/gen_services.py").read()
exec(src[:src.index("PAGES = {}")], G)
ICON, TRUST, PIN, SHIELD, CHECK, DOCI = G["ICON"], G["TRUST"], G["PIN"], G["SHIELD"], G["CHECK"], G["DOCI"]

CSS = """
        <style>
        .post-grid { display: grid; gap: 1.5rem; margin-top: 2rem; }
        @media (min-width: 640px) { .post-grid { grid-template-columns: repeat(2, 1fr); } }
        @media (min-width: 1024px) { .post-grid { grid-template-columns: repeat(3, 1fr); } }
        .post-card { display: flex; flex-direction: column; background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; overflow: hidden; text-decoration: none; color: inherit; transition: border-color .2s, box-shadow .2s; }
        .post-card:hover { border-color: #dc2626; box-shadow: 0 6px 18px rgba(0,0,0,.08); }
        .post-card img { width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; }
        .post-card .post-body { padding: 1.1rem 1.25rem 1.35rem; display: flex; flex-direction: column; flex: 1; }
        .post-card .post-cat { color: #dc2626; font-weight: 700; font-size: .75rem; text-transform: uppercase; letter-spacing: .04em; }
        .post-card h3 { font-size: 1.1rem; font-weight: 700; color: #1e293b; margin: .3rem 0 .45rem; line-height: 1.35; }
        .post-card p { color: #4b5563; font-size: .9375rem; line-height: 1.55; flex: 1; }
        .post-card .post-more { color: #dc2626; font-weight: 600; font-size: .9375rem; margin-top: .85rem; }
        .post-featured { display: grid; gap: 0; background: #fff; border: 2px solid #e5e7eb; border-radius: .75rem; overflow: hidden; text-decoration: none; color: inherit; }
        @media (min-width: 900px) { .post-featured { grid-template-columns: 1.1fr 1fr; } }
        .post-featured img { width: 100%; height: 100%; object-fit: cover; aspect-ratio: 16 / 10; }
        .post-featured .post-body { padding: 1.75rem; display: flex; flex-direction: column; justify-content: center; }
        .post-featured h2 { font-size: 1.6rem; font-weight: 700; color: #111827; margin: .4rem 0 .6rem; line-height: 1.25; }
        .post-featured p { color: #374151; font-size: 1.0625rem; line-height: 1.6; }
        .post-featured .post-cat { color: #dc2626; font-weight: 700; font-size: .8rem; text-transform: uppercase; letter-spacing: .04em; }
        .post-featured .post-more { color: #dc2626; font-weight: 700; margin-top: 1rem; }
        .blog-section { padding: 4rem 0; }
        .blog-section.alt { background: #f9fafb; }
        .nf-links { display: grid; gap: .75rem; margin-top: 1.5rem; }
        @media (min-width: 640px) { .nf-links { grid-template-columns: repeat(2, 1fr); } }
        @media (min-width: 1024px) { .nf-links { grid-template-columns: repeat(3, 1fr); } }
        </style>"""

def hero(crumb, badge, h1, sub, cta, panel_h2, facts, aria):
    fx = "\n".join(f"""                    <div class="hero-panel-item">
                        <div class="hero-panel-icon" aria-hidden="true"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24">{ICON[i]}</svg></div>
                        <div><p class="hero-panel-title">{t}</p><p class="hero-panel-desc">{d}</p></div>
                    </div>""" for i, t, d in facts)
    cr = f'<div class="crumbs" role="navigation" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <span aria-current="page">{crumb}</span></div>' if crumb else ""
    return f"""        <section class="hero-bg" aria-label="{aria}">
            <div class="hero-inner">
                <div>
                    {cr}
                    <div class="hero-badge">{PIN} {badge}</div>
                    <h1 class="hero-h1">{h1}</h1>
                    <p class="hero-sub">{sub}</p>
                    <a href="tel:5127107116" class="hero-phone">📞 (512) 710-7116</a>
                    <div><a href="/contact" class="hero-cta">{cta} →</a></div>
                </div>
                <div class="hero-panel" aria-labelledby="facts-heading">
                    <h2 id="facts-heading">{panel_h2}</h2>
{fx}
                </div>
            </div>
        </section>"""

CTA = """
        <section class="cta-section" aria-labelledby="cta-heading">
            <div class="container">
                <h2 id="cta-heading">Ready to Talk to a Local Fence Pro?</h2>
                <p>We'll walk your property, answer your questions and give you a written quote — usually the same day we visit.</p>
                <div class="cta-buttons">
                    <a href="tel:5127107116" class="cta-btn-call"><span aria-hidden="true">📞</span> Call (512) 710-7116</a>
                    <a href="/contact" class="cta-btn-quote">Schedule Free Estimate →</a>
                </div>
            </div>
        </section>"""

def card(slug, img, cat, title, text):
    return f"""                    <a class="post-card" href="/blog/{slug}">
                        <img src="/images/{img}" alt="{H.escape(title, quote=True)}">
                        <div class="post-body"><span class="post-cat">{cat}</span><h3>{title}</h3><p>{text}</p><span class="post-more">Read the guide →</span></div>
                    </a>"""

def section(id_, h2, sub, cards_, alt=False):
    return f"""
        <section class="blog-section{' alt' if alt else ''}" aria-labelledby="{id_}">
            <div class="container">
                <h2 id="{id_}" class="section-heading">{h2}</h2>
                <p class="section-sub">{sub}</p>
                <div class="post-grid">
{chr(10).join(card(*c) for c in cards_)}
                </div>
            </div>
        </section>"""

POSTS = {
 "cost": ("fence-installation-cost-austin", "cedar-fence-800w.webp", "Costs", "How Much Does Fence Installation Cost in Austin? (2026)", "Real prices from our own jobs: cedar styles, steel posts, gates, staining and repairs."),
 "woodmetal": ("wood-vs-metal-fence-austin", "blog-wood-vs-metal-800w.webp", "Buying guide", "Wood vs. Metal Fence for Austin Homes", "Cost, privacy, upkeep and lifespan compared — and why many yards use both."),
 "cedarpine": ("cedar-vs-pine-fence-austin", "blog-cedar-vs-pine-800w.webp", "Buying guide", "Cedar vs. Pine Fence", "Why Western Red Cedar holds up better than pressure-treated pine in Central Texas."),
 "chain": ("chain-link-fence-guide-texas", "blog-chain-link-guide-800w.webp", "Buying guide", "Chain Link Fence Guide for Texas", "Gauges, galvanized vs. black vinyl, heights, privacy slats and real 2026 prices."),
 "styles": ("privacy-fence-styles-austin", "blog-privacy-fence-styles-800w.webp", "Styles", "10 Privacy Fence Styles for Austin Homes", "Board-on-board, horizontal, dog ear, shadow box and more — with what each costs."),
 "metal": ("metal-fence-styles-guide", "blog-metal-fence-styles-800w.webp", "Styles", "Metal Fence Styles: Iron, Aluminum and Steel", "Which metal fence fits pools, front yards and Hill Country slopes."),
 "dogs": ("best-fence-for-dogs-texas", "blog-dog-fence-800w.webp", "Styles", "The Best Fence for Dogs in Texas", "Heights, materials and digging barriers that keep dogs in and coyotes out."),
 "maint": ("fence-maintenance-central-texas", "fence-maintenance-infographic-800w.webp", "Maintenance", "Fence Maintenance for Central Texas", "A season-by-season checklist for Texas sun, humidity and storms."),
 "stain": ("how-to-stain-wood-fence", "blog-fence-staining-800w.webp", "Maintenance", "How to Stain a Wood Fence in Texas", "Products, prep and timing — and why oil-based stain lasts longer here."),
 "repair": ("fence-repair-vs-replace", "blog-fence-repair-vs-replace-800w.webp", "Repair", "Repair or Replace Your Fence?", "The 20% rule, real repair prices and when a new fence costs less."),
 "storm": ("storm-damage-fence-repair-texas", "blog-storm-damage-800w.webp", "Repair", "Storm-Damaged Fence? What to Do Next", "Safety, photos, insurance claims and how to avoid storm chasers."),
 "permit": ("austin-fence-permit-guide", "blog-austin-fence-permit-800w.webp", "Permits", "Austin Fence Permit Guide", "When Austin requires a fence permit, the Safe Fencing rules and how to apply."),
 "hoa": ("hoa-fence-approval-tips", "blog-hoa-approval-800w.webp", "HOAs", "How to Get Your Fence HOA-Approved", "What to submit so your HOA says yes the first time."),
}
P = lambda *k: [POSTS[x] for x in k]
f = POSTS["cost"]
featured = f"""
        <section class="blog-section" aria-labelledby="featured-heading">
            <div class="container">
                <h2 id="featured-heading" class="section-heading">Start Here</h2>
                <p class="section-sub">The question we hear most: what will my fence cost?</p>
                <a class="post-featured" href="/blog/{f[0]}" style="margin-top:2rem;">
                    <img src="/images/{f[1]}" alt="Cedar privacy fence built by Buda Fence Company">
                    <div class="post-body"><span class="post-cat">2026 pricing guide</span><h2>{f[3]}</h2><p>Cedar privacy fences start at $30 per linear foot ($33 with steel posts). This guide breaks down every style, gate, stain and repair price from our own 2026 jobs — no national averages.</p><span class="post-more">Read the price guide →</span></div>
                </a>
            </div>
        </section>"""

blog_main = CSS + hero("Blog", "Guides from a Buda fence contractor", "Fence Guides for Central Texas Homeowners",
    "Straight answers on fence costs, materials, permits, HOAs and repairs — written by the crew that has built 5,000+ fences in Buda, Austin, Kyle and Dripping Springs.",
    "Get Free Estimate", "Quick Answers",
    [("money", "Cedar fences from $30 per foot", '$33 with steel posts. <a href="/blog/fence-installation-cost-austin">See the 2026 price guide</a>.'),
     ("doc", "Do I need a permit?", 'Depends on your city and fence. <a href="/blog/austin-fence-permit-guide">Austin rules</a> · <a href="/service-areas/buda">Buda rules</a>.'),
     ("home", "Getting HOA approval", '<a href="/blog/hoa-fence-approval-tips">What to submit</a> so your HOA says yes.'),
     ("tool", "Repair or replace?", 'Usually repair under about 20% damage. <a href="/blog/fence-repair-vs-replace">How to decide</a>.')],
    "Fence guides for Central Texas homeowners") + G["TRUST"] + featured \
  + section("buying-heading", "Costs &amp; Buying Guides", "Pick the right fence for your yard and budget.", P("woodmetal", "cedarpine", "chain"), alt=True) \
  + section("styles-heading", "Fence Types &amp; Styles", "Privacy styles, metal fences and fences for dogs.", P("styles", "metal", "dogs")) \
  + section("care-heading", "Maintenance &amp; Repair", "Keep your fence standing through Texas weather.", P("maint", "stain", "repair", "storm"), alt=True) \
  + section("rules-heading", "Permits &amp; HOAs", "Know the rules before you build.", P("permit", "hoa")) \
  + G["cards"]("svc-heading", "Our Fence Services", "When you're ready, the same crew that writes these guides builds the fence.", [
        ("cedar-fence.webp", "Western Red Cedar privacy fence on steel posts", "Wood Fences", "Western Red Cedar privacy fences on galvanized steel posts.", ["From $30 per foot", "Steel posts +$3 per foot"], "/services/wood-fence-installation", "Wood fence installation"),
        ("leaning-fence-section.webp", "Leaning wood fence section needing repair", "Fence Repair", "Rotted posts, leaning lines, storm damage and sagging gates.", ["$175 per post", "Any installer"], "/services/fence-repair", "Fence repair"),
        ("stained-cedar-fence.webp", "Stained cedar privacy fence", "Fence Staining", "Ready Seal oil-based stain for new and existing cedar fences.", ["From $5 per foot, per side", "$550 minimum"], "/services/fence-staining", "Fence staining"),
    ], button=("/services", "See all services")) + CTA

nf_links = [("/services/wood-fence-installation", "🌲", "Wood Fences", "Cedar privacy fences on steel posts."),
            ("/services/fence-repair", "🔧", "Fence Repair", "Posts, gates and storm damage."),
            ("/services/gate-installation", "🚪", "Gates", "Walk gates, drive gates and openers."),
            ("/services/metal-fence-installation", "🏛️", "Metal Fences", "Iron and aluminum fences."),
            ("/service-areas", "📍", "Service Areas", "Buda, Austin, Kyle and Dripping Springs."),
            ("/blog", "📚", "Fence Guides", "Costs, permits and HOA tips.")]
nf_main = CSS + f"""        <section class="hero-bg" aria-label="Page not found">
            <div class="hero-inner" style="grid-template-columns:1fr;">
                <div>
                    <div class="hero-badge">{PIN} Error 404</div>
                    <h1 class="hero-h1">We Couldn't Find That Page</h1>
                    <p class="hero-sub">The page may have moved when we rebuilt our website. Try one of the links below, or call us — we're happy to help.</p>
                    <a href="tel:5127107116" class="hero-phone">📞 (512) 710-7116</a>
                    <div><a href="/" class="hero-cta">Go to the Homepage →</a></div>
                </div>
            </div>
        </section>
        <section class="blog-section" aria-labelledby="nf-heading">
            <div class="container">
                <h2 id="nf-heading" class="section-heading">Popular Pages</h2>
                <div class="nf-links">
{chr(10).join(f'                    <a href="{u}" class="resource-card"><span class="resource-icon" aria-hidden="true">{e}</span><div><h3>{h}</h3><p>{t}</p></div></a>' for u, e, h, t in nf_links)}
                </div>
            </div>
        </section>""" + CTA

open(f"{S}/blog_main.html", "w").write('    <main id="main-content">\n' + blog_main + "\n    </main>\n")
open(f"{S}/nf_main.html", "w").write('    <main id="main-content">\n' + nf_main + "\n    </main>\n")

base = dict(SECTION="blog", SIMPLE=True, FAQ=[], OFFERS=[], AREAS=[], SERVICE_NAME="x", PLACE="Buda")
blog_items = [POSTS[k] for k in ["cost","woodmetal","cedarpine","chain","styles","metal","dogs","maint","stain","repair","storm","permit","hoa"]]
blog_schema = [
 {"@context": "https://schema.org", "@type": "Blog", "@id": "https://budafenceco.com/blog#blog", "url": "https://budafenceco.com/blog",
  "name": "Buda Fence Company Fence Guides", "description": "Fence cost, material, permit, HOA and repair guides for Central Texas homeowners.",
  "publisher": {"@id": "https://budafenceco.com/#organization"}, "inLanguage": "en-US",
  "blogPost": [{"@type": "BlogPosting", "headline": t, "url": f"https://budafenceco.com/blog/{s}", "image": f"https://budafenceco.com/images/{i}"} for s, i, c, t, x in blog_items]},
 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
  {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://budafenceco.com/"},
  {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://budafenceco.com/blog"}]}]
cfgs = {
 "blog": dict(base, SLUG="index", CITY="Blog", URL="https://budafenceco.com/blog", NAV_TOP=("/blog", "Blog"),
   TITLE="Fence Guides for Central Texas | Buda Fence Company Blog",
   DESC="Fence costs, cedar vs. pine, chain link, permits, HOA approval, staining and repair guides from a Buda, TX fence company with 5,000+ fences built.",
   OG_TITLE="Fence Guides for Central Texas | Buda Fence Company Blog",
   OG_DESC="Straight answers on fence costs, materials, permits, HOAs and repairs from a Buda fence contractor.",
   OG_IMAGE="https://budafenceco.com/images/blog-wood-vs-metal-800w.webp", OG_ALT="Fence guides from Buda Fence Company",
   EXTRA_SCHEMA=blog_schema, MAIN_FILE=f"{S}/blog_main.html"),
 "404": dict(base, SLUG="404", CITY="Page not found", URL="https://budafenceco.com/404", ROBOTS="noindex, follow",
   TITLE="Page Not Found | Buda Fence Company",
   DESC="The page you were looking for isn't here. Find fence installation, repair, gates and service areas from Buda Fence Company, or call (512) 710-7116.",
   OG_TITLE="Page Not Found | Buda Fence Company", OG_DESC="Find fence installation, repair and gates from Buda Fence Company.",
   OG_IMAGE="https://budafenceco.com/images/og-image.webp", EXTRA_SCHEMA=[], MAIN_FILE=f"{S}/nf_main.html"),
}
for k, c in cfgs.items():
    open(f"{S}/cfg_simple_{k}.py", "w").write("\n".join(f"{a} = {repr(b)}" for a, b in c.items()) + "\n")
print("ok")
