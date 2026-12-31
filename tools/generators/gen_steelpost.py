"""Steel Post Fences service page. Usage: python3 gen_steelpost.py <repo>"""
import re, json, sys, subprocess
REPO = sys.argv[1]; S = "/home/claude/work/gen"
src = open(f"{S}/chain-link-fence-installation_svc_main.html").read()
icons = re.findall(r'<div class="hero-panel-icon" aria-hidden="true">(<svg.*?</svg>)</div>', src, re.S)
shield = re.search(r'(<svg[^>]*><path[^>]*d="M9 12l2 2 4-4m5.618.*?</svg>)', src, re.S).group(1)
check = re.search(r'(<svg[^>]*><path[^>]*d="M9 12l2 2 4-4m6 2.*?</svg>)', src, re.S).group(1)
doc = re.search(r'(<svg[^>]*><path[^>]*d="M9 12h6m-6 4h6.*?</svg>)', src, re.S).group(1)
pin = re.search(r'<div class="hero-badge">(<svg.*?</svg>)', src, re.S).group(1)
money, cal, tool, home = icons[0], icons[1], icons[2], icons[3]
def fact(icon, t, d): return f'''                    <div class="hero-panel-item">
                        <div class="hero-panel-icon" aria-hidden="true">{icon}</div>
                        <div><p class="hero-panel-title">{t}</p><p class="hero-panel-desc">{d}</p></div>
                    </div>'''
def item(h, p): return f'                    <div class="ranch-item"><h3>{h}</h3><p>{p}</p></div>'
def card(tag, emoji, h, p): return f'                    <div class="material-card"><span class="material-tag tag-standard">{tag}</span><div class="material-icon" aria-hidden="true">{emoji}</div><h3>{h}</h3><p>{p}</p></div>'
def proj(img, alt, place, h, p): return f'''                    <figure class="project-card">
                        {img.format(alt=alt)}
                        <figcaption><p class="project-place">{place}</p><h3>{h}</h3><p>{p}</p></figcaption>
                    </figure>'''
def two(stem): return f'<img src="/images/{stem}-800.webp" srcset="/images/{stem}-480.webp 480w, /images/{stem}-800.webp 800w" sizes="(min-width: 1024px) 400px, 50vw" width="800" height="600" alt="{{alt}}" loading="lazy" decoding="async">'
def one(name): return f'<img src="/images/{name}.webp" alt="{{alt}}">'
def res(u, e, h, p): return f'                    <a href="{u}" class="resource-card"><span class="resource-icon" aria-hidden="true">{e}</span><div><h3>{h}</h3><p>{p}</p></div></a>'
TD = 'style="padding:.6rem .75rem;"'
def row(a, b, c, alt=False): return f'<tr style="border-top:1px solid #e5e7eb;{"background:#f9fafb;" if alt else ""}"><th scope="row" {TD[:-1]}font-weight:600;text-align:left;">{a}</th><td {TD}>{b}</td><td {TD}>{c}</td></tr>'
html = f'''    <main id="main-content">
        <section class="hero-bg" aria-label="Steel post fence installation in Buda and Austin">
            <div class="hero-inner">
                <div>
                    <div class="crumbs" role="navigation" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <a href="/services">Services</a> <span aria-hidden="true">›</span> <span aria-current="page">Steel Post Fences</span></div>
                    <div class="hero-badge">{pin} Austin, Buda, Kyle &amp; the Hill Country</div>
                    <h1 class="hero-h1">Steel Post Fence Installation in Buda &amp; Austin, TX</h1>
                    <p class="hero-sub">Cedar privacy fences built on 2-3/8" galvanized steel posts set in concrete, the posts that don't rot at the ground line. About $3 a foot more than wood posts, and the best upgrade you can make to a wood fence.</p>
                    <a href="tel:5127107116" class="hero-phone">📞 (512) 710-7116</a>
                    <div><a href="/contact" class="hero-cta">Get a Free Estimate →</a></div>
                    <div class="hero-trust" role="list" aria-label="Trust indicators">
                        <span class="hero-trust-item" role="listitem">{shield} Up to 10-Year Warranty</span>
                        <span class="hero-trust-item" role="listitem">{check} 5,000+ Fences Built</span>
                        <span class="hero-trust-item" role="listitem">{doc} Written Quotes</span>
                    </div>
                </div>
                <div class="hero-panel" aria-labelledby="facts-heading">
                    <h2 id="facts-heading">Steel Post Quick Facts</h2>
{fact(money, "Cedar on steel posts from $33/ft", 'A 6-foot cedar privacy fence on steel posts is $33 per linear foot. Board-on-board is $42 and horizontal $39. <a href="#steel-prices">See prices</a>.')}
{fact(tool, '2-3/8" galvanized steel posts', "Every post is set in concrete. We use PostMaster steel posts, and Master Halco posts on horizontal builds.")}
{fact(home, "Built to last 20–25 years", "A stained cedar fence on steel posts typically lasts 20–25 years, without the leaning that rotted wood posts cause.")}
{fact(cal, "About 100 feet of fence a day", "Most backyards are done in 1–2 days. On rocky ground we drill or jackhammer post holes to full depth.")}
                </div>
            </div>
        </section>
        <section class="trust-badges" aria-label="Trust badges and credentials">
            <div class="trust-badges-grid">
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">🤝</div><div class="trust-badge-text">Buda Chamber<br>Member</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">✅</div><div class="trust-badge-text">$1M Insured</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">🔩</div><div class="trust-badge-text">Galvanized<br>Steel Posts</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">🪨</div><div class="trust-badge-text">Rock Drilling<br>Handled</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">🏗️</div><div class="trust-badge-text">5,000+ Fences<br>Since 2016</div></div>
            </div>
        </section>
        <section class="city-intro" aria-labelledby="intro-heading">
            <div class="container narrow">
                <h2 id="intro-heading" class="section-heading">Why Steel Posts?</h2>
                <p><strong>Buda Fence Company builds cedar fences on galvanized steel posts across Austin, Buda, Kyle and the Hill Country.</strong> The posts decide how long a wood fence lasts. Wood posts rot where they meet the ground, especially in the clay soil around Austin and Buda that stays wet after rain. Once the posts go, the fence leans, sags and eventually falls over, even if the pickets are fine.</p>
                <p>Galvanized steel posts set in concrete don't rot. The fence stays straight through wet springs, dry summers and storms, and the cedar pickets and rails get to live out their full lifespan. From the yard, it still looks like a wood fence.</p>
            </div>
        </section>
        <section class="city-rules" aria-labelledby="compare-heading">
            <div class="container narrow">
                <h2 id="compare-heading" class="section-heading">Steel Posts vs. Wood Posts</h2>
                <p class="section-sub">Same cedar fence, two kinds of posts.</p>
                <div style="overflow-x:auto;">
                    <table style="width:100%;border-collapse:collapse;border:1px solid #e5e7eb;font-size:1rem;text-align:left;">
                        <thead style="background:#1e3a5f;color:#fff;"><tr><th {TD}>&nbsp;</th><th {TD}>Galvanized steel posts</th><th {TD}>Treated wood posts</th></tr></thead>
                        <tbody>
                            {row("6-ft cedar privacy", "$33 per foot", "$30 per foot")}
                            {row("At the ground line", "Won't rot", "Rots over time", True)}
                            {row("Fence stays straight", "For decades", "Leans as posts fail")}
                            {row("Look from the yard", "Like a wood fence", "Wood fence", True)}
                            {row("Best for", "A fence you'll keep 20+ years", "Tighter budgets")}
                        </tbody>
                    </table>
                </div>
                <p class="note" style="margin-top:1rem;">On a typical 150-foot backyard, steel posts add about $450.</p>
            </div>
        </section>
        <section class="materials-section" aria-labelledby="types-heading">
            <div class="container">
                <h2 id="types-heading" class="section-heading">The Steel Posts We Use</h2>
                <p class="section-sub">The right post for the style of fence.</p>
                <div class="materials-grid">
{card("Most backyards", "🔩", "PostMaster steel posts", "Galvanized steel posts shaped to fasten directly to the wood rails, so the fence looks like a normal wood fence from the yard.")}
{card("Long runs", "⭕", '2-3/8" round galvanized posts', "Round galvanized steel posts with rail brackets. Strong and economical on long fence lines and commercial lots.")}
{card("Horizontal fences", "➖", "Master Halco line posts", "Horizontal boards span between posts and need them perfectly straight. Steel posts keep horizontal fences from sagging.")}
{card("Every post", "🧱", "Set in concrete", "Each post is set in concrete at full depth. When we hit limestone, we drill or jackhammer instead of shortening the hole.")}
                </div>
            </div>
        </section>
        <section class="projects-section" aria-labelledby="gallery-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="gallery-heading" class="section-heading">Fences on Steel Posts</h2>
                    <p class="section-sub" style="margin:0 auto;">Cedar fences we've built. Every style can go on steel posts.</p>
                </div>
                <div class="projects-grid">
{proj(two("south-austin-horizontal-cedar-fence"), "Horizontal cedar fence on PostMaster steel posts in South Austin", "South Austin", "Horizontal Cedar, PostMaster Posts", "About 145 feet of horizontal cedar on PostMaster steel posts.")}
{proj(two("austin-downtown-cedar-privacy-fence"), "Vertical cedar privacy fence on round galvanized steel posts in downtown Austin", "Downtown Austin", "250-Foot Cedar Privacy Fence", "Vertical cedar on 2-3/8&quot; round galvanized posts along a parking lot.")}
{proj(one("stained-cedar-fence"), "Six-foot stained cedar privacy fence on metal posts", "Central Texas", "Stained Cedar Privacy", "Six-foot cedar on steel posts, finished with Ready Seal stain.")}
{proj(one("board-on-board"), "Board-on-board cedar fence", "Central Texas", "Board-on-Board", "Overlapping pickets for no gaps as the cedar dries. $42 per foot on steel posts.")}
{proj(one("horizontal-cedar-fence"), "Horizontal Western Red Cedar privacy fence with steel posts", "Central Texas", "Horizontal Cedar", "Modern horizontal boards on steel posts. $39 per foot.")}
{proj(one("privacy-fence"), "Cedar privacy fence with custom gate", "Central Texas", "Privacy Fence &amp; Gate", "Cedar privacy with a custom walk gate.")}
                </div>
            </div>
        </section>
        <section class="city-rules" id="steel-prices" aria-labelledby="price-heading">
            <div class="container narrow">
                <h2 id="price-heading" class="section-heading">Steel Post Fence Prices (2026)</h2>
                <p class="section-sub">Our real per-foot prices across Austin, Buda, Kyle and the Hill Country.</p>
                <div style="overflow-x:auto;">
                    <table style="width:100%;border-collapse:collapse;border:1px solid #e5e7eb;font-size:1rem;text-align:left;">
                        <thead style="background:#1e3a5f;color:#fff;"><tr><th {TD}>Fence</th><th {TD}>Price</th></tr></thead>
                        <tbody>
                            <tr style="border-top:1px solid #e5e7eb;"><th scope="row" {TD[:-1]}font-weight:600;">6-ft cedar privacy, steel posts</th><td {TD}>$33 per linear foot</td></tr>
                            <tr style="border-top:1px solid #e5e7eb;background:#f9fafb;"><th scope="row" {TD[:-1]}font-weight:600;">Board-on-board cedar, steel posts</th><td {TD}>$42 per linear foot</td></tr>
                            <tr style="border-top:1px solid #e5e7eb;"><th scope="row" {TD[:-1]}font-weight:600;">Horizontal cedar, steel posts</th><td {TD}>$39 per linear foot</td></tr>
                            <tr style="border-top:1px solid #e5e7eb;background:#f9fafb;"><th scope="row" {TD[:-1]}font-weight:600;">Walk gate (4–5 ft)</th><td {TD}>$150 wood frame, about $200 welded metal frame</td></tr>
                            <tr style="border-top:1px solid #e5e7eb;"><th scope="row" {TD[:-1]}font-weight:600;">Double drive gate (10 ft, manual)</th><td {TD}>$450–$600</td></tr>
                        </tbody>
                    </table>
                </div>
                <p class="note" style="margin-top:1rem;"><strong>Example:</strong> a 150-foot cedar privacy fence on steel posts with one walk gate is about <strong>$5,100–$5,250</strong>. Old fence removal, rock and slopes are quoted with your job. Try the <a href="/fence-cost-calculator">fence cost calculator</a> or see the <a href="/services/wood-fence-installation">wood fence page</a> for every style.</p>
            </div>
        </section>
        <section class="areas-section" aria-labelledby="areas-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="areas-heading" class="section-heading">Steel Post Fences Across Central Texas</h2>
                    <p class="section-sub" style="margin:0 auto;">Same posts, same prices, wherever you are.</p>
                </div>
                <div class="hood-grid">
                    <div class="hood-card"><h3><a href="/service-areas/buda" style="color:inherit;">Buda &amp; Kyle</a></h3><p class="hood-places">Our home base on I-35</p><p>Clay soil that stays wet after rain is hard on wood posts. Steel posts in <a href="/service-areas/buda">Buda</a> and <a href="/service-areas/kyle">Kyle</a> keep fences straight.</p></div>
                    <div class="hood-card"><h3><a href="/service-areas/austin" style="color:inherit;">Austin</a></h3><p class="hood-places">South, Southwest &amp; Central Austin</p><p>Backyards, HOA neighborhoods and commercial lots across <a href="/service-areas/austin">Austin</a>.</p></div>
                    <div class="hood-card"><h3><a href="/service-areas/bee-cave" style="color:inherit;">Bee Cave &amp; Dripping Springs</a></h3><p class="hood-places">Hill Country west of Austin</p><p>Rocky lots in <a href="/service-areas/bee-cave">Bee Cave</a> and <a href="/service-areas/dripping-springs">Dripping Springs</a>, with post holes drilled through limestone.</p></div>
                    <div class="hood-card"><h3><a href="/service-areas/san-marcos" style="color:inherit;">San Marcos &amp; South</a></h3><p class="hood-places">San Marcos, New Braunfels, Wimberley</p><p>Steel post fences in <a href="/service-areas/san-marcos">San Marcos</a>, <a href="/service-areas/new-braunfels">New Braunfels</a> and <a href="/service-areas/wimberley">Wimberley</a>.</p></div>
                </div>
            </div>
        </section>
        <section class="resources-section" aria-labelledby="resources-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="resources-heading" class="section-heading">Related Guides</h2>
                    <p class="section-sub" style="margin:0 auto;">More on building a wood fence that lasts.</p>
                </div>
                <div class="resources-grid">
{res("/services/wood-fence-installation", "🌲", "Wood Fence Installation", "Every cedar style and price, plus Good, Better, Best builds.")}
{res("/blog/cedar-fence-good-better-best", "🏅", "Good, Better, Best", "Three cedar builds compared, posts to pickets.")}
{res("/blog/cedar-vs-pine-fence-austin", "🪵", "Cedar vs. Pine", "Which wood holds up in Texas, and what each costs.")}
{res("/blog/fence-on-rocky-ground-hill-country", "🪨", "Building on Rocky Ground", "How we set posts in Hill Country limestone.")}
{res("/services/fence-repair", "🔧", "Fence Repair", "Leaning fence? Post replacement from $175 a post.")}
{res("/fence-cost-calculator", "🧮", "Fence Cost Calculator", "Pick your fence, footage and gates for a ballpark.")}
                </div>
            </div>
        </section>
        <section class="faq-section" aria-labelledby="faq-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="faq-heading" class="section-heading">Steel Post Fence FAQ</h2>
                    <p class="section-sub" style="margin:0 auto;">What homeowners ask us most.</p>
                </div>
                <div class="faq-list">
                    @@FAQ@@
                </div>
            </div>
        </section>

        <section class="cta-section" aria-labelledby="cta-heading">
            <div class="container">
                <h2 id="cta-heading">Get a Fence That Stays Straight</h2>
                <p>We'll measure your fence line, show you the steel post options and give you a written quote, usually the same day we visit.</p>
                <div class="cta-buttons">
                    <a href="tel:5127107116" class="cta-btn-call"><span aria-hidden="true">📞</span> Call (512) 710-7116</a>
                    <a href="/contact" class="cta-btn-quote">Get a Free Estimate →</a>
                </div>
            </div>
        </section>
    </main>
'''
open(f"{S}/steel-post-fence-installation_svc_main.html", "w").write(html)
FAQ = [
 ["Are steel fence posts worth it?", "For most wood fences, yes. Steel posts add about $3 per foot (about $450 on a 150-foot backyard) and remove the most common reason wood fences fail: posts rotting at the ground line. The fence stays straight and the cedar lasts its full 20–25 years."],
 ["How much does a steel post fence cost?", "A 6-foot cedar privacy fence on steel posts is $33 per linear foot. Board-on-board is $42 and horizontal cedar is $39 per foot. A 150-foot backyard with one walk gate is about $5,100–$5,250."],
 ["Do galvanized steel fence posts rust?", "Galvanized posts are coated with zinc to resist rust, and setting them in concrete keeps the base protected. In normal Central Texas conditions they hold up for decades."],
 ["What size steel posts do you use?", '2-3/8" galvanized steel posts, set in concrete. We use PostMaster posts on most backyard fences and Master Halco line posts on horizontal builds.'],
 ["Can you see the steel posts?", "PostMaster posts fasten directly to the wood rails, so from the yard the fence looks like a normal wood fence."],
 ["Can you install steel posts on rocky ground?", 'Yes. When we hit limestone, we drill or jackhammer post holes to full depth and set the posts in concrete. See <a href="/blog/fence-on-rocky-ground-hill-country">fences on rocky ground</a>.'],
 ["Where do you install steel post fences?", 'Across Austin, Buda, Kyle, Bee Cave, Dripping Springs, San Marcos, New Braunfels and Wimberley, at the same prices. See our <a href="/service-areas">service areas</a>.'],
]
cfg = dict(SLUG="steel-post-fence-installation", CITY="Steel Post Fences", CRUMB="Steel Post Fences", NAV_DESKTOP="Steel Post Fences", NAV_MOBILE="Steel Post Fence",
  TITLE="Steel Post Fence Installation in Buda &amp; Austin, TX | Buda Fence Co.",
  DESC="Cedar fences on 2-3/8&quot; galvanized steel posts in Buda, Austin, Kyle and Bee Cave. From $33 per foot, about $3 more than wood posts. Up to a 10-year warranty.",
  OG_TITLE="Steel Post Fence Installation in Buda &amp; Austin, TX | Buda Fence Company",
  OG_DESC="Cedar privacy fences on galvanized steel posts that won't rot at the ground. From $33 per foot.",
  OG_IMAGE="https://budafenceco.com/images/south-austin-horizontal-cedar-fence-800.webp", OG_ALT="Horizontal cedar fence on steel posts by Buda Fence Company",
  PLACE="Austin", SERVICE_NAME="Steel post fence installation", SERVICE_TYPE="Fence installation", CATALOG="Steel post fence services",
  FAQ=FAQ, SECTION="services",
  OFFERS=[{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}, "price": p, "priceCurrency": "USD", "unitText": "linear foot"} for n, p in [("6-ft cedar privacy fence on steel posts", "33"), ("Board-on-board cedar fence on steel posts", "42"), ("Horizontal cedar fence on steel posts", "39")]],
  AREAS=[{"@type": "City", "name": n} for n in ["Austin", "Buda", "Kyle", "Bee Cave", "Dripping Springs", "San Marcos", "New Braunfels", "Wimberley"]])
lines = [f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in cfg.items()] + [f'MAIN_FILE = "{S}/steel-post-fence-installation_svc_main.html"', "IMAGES = []"]
open(f"{S}/cfg_svc_steel-post-fence-installation.py", "w").write("\n".join(lines) + "\n")
subprocess.run(["python3", f"{S}/build_page.py", REPO, f"{S}/cfg_svc_steel-post-fence-installation.py", f"{REPO}/services/steel-post-fence-installation.html"], check=True)
