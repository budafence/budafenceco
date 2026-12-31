"""Service pages (wood, repair, metal, chain link) on the homepage template. Writes <slug>_svc_main.html + cfg_svc_<slug>.py"""
import json, importlib.util
S = "/home/claude/work/gen"
spec = importlib.util.spec_from_file_location("gc", f"{S}/gen_cities.py")
src = open(f"{S}/gen_cities.py").read()
gc = {}
exec(src[:src.index("CITIES = {}")], gc)          # reuse icons, TRUST, card(), STEPS_STD, PRICE_ROWS
ICON, TRUST, card, SHIELD, CHECK, DOCI, PIN = gc["ICON"], gc["TRUST"], gc["card"], gc["SHIELD"], gc["CHECK"], gc["DOCI"], gc["PIN"]
G_READ, G_WRITE = "https://g.page/r/CchtpxVnPmrGEAE", "https://g.page/r/CchtpxVnPmrGEAE/review"

def hero(c):
    facts = "\n".join(f"""                    <div class="hero-panel-item">
                        <div class="hero-panel-icon" aria-hidden="true"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24">{ICON[i]}</svg></div>
                        <div><p class="hero-panel-title">{t}</p><p class="hero-panel-desc">{d}</p></div>
                    </div>""" for i, t, d in c["facts"])
    return f"""        <section class="hero-bg" aria-label="{c['aria']}">
            <div class="hero-inner">
                <div>
                    <div class="crumbs" role="navigation" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <a href="/services">Services</a> <span aria-hidden="true">›</span> <span aria-current="page">{c['CRUMB']}</span></div>
                    <div class="hero-badge">{PIN} {c['badge']}</div>
                    <h1 class="hero-h1">{c['h1']}</h1>
                    <p class="hero-sub">{c['sub']}</p>
                    <a href="tel:5127107116" class="hero-phone">📞 (512) 710-7116</a>
                    <div><a href="/contact" class="hero-cta">{c['cta_btn']} →</a></div>
                    <div class="hero-trust" role="list" aria-label="Trust indicators">
                        <span class="hero-trust-item" role="listitem">{SHIELD} $1M Liability Insurance</span>
                        <span class="hero-trust-item" role="listitem">{CHECK} Up to 10-Year Warranty</span>
                        <span class="hero-trust-item" role="listitem">{DOCI} {c['trust3']}</span>
                    </div>
                </div>
                <div class="hero-panel" aria-labelledby="facts-heading">
                    <h2 id="facts-heading">{c['facts_h2']}</h2>
{facts}
                </div>
            </div>
        </section>
{TRUST}"""

def intro(h2, paras):
    return f"""
        <section class="city-intro" aria-labelledby="intro-heading">
            <div class="container narrow">
                <h2 id="intro-heading" class="section-heading">{h2}</h2>
{chr(10).join('                <p>' + p + '</p>' for p in paras)}
            </div>
        </section>"""

def cards(id_, h2, sub, items, button=None, bg="services-section"):
    btn = f'\n                <div style="text-align:center;margin-top:2rem;"><a href="{button[0]}" class="btn btn-primary">{button[1]}</a></div>' if button else ""
    return f"""
        <section class="{bg}" aria-labelledby="{id_}">
            <div class="container">
                <div style="text-align:center;margin-bottom:2rem;">
                    <h2 id="{id_}" class="section-heading">{h2}</h2>
                    <p class="section-sub" style="margin:0 auto;">{sub}</p>
                </div>
                <div class="services-grid">
{chr(10).join(card(*x) for x in items)}
                </div>{btn}
            </div>
        </section>"""

def figures(id_, h2, sub, figs):
    """photo grid: (img, alt, place, title, text)"""
    body = "\n".join(f"""                    <figure class="project-card">
                        <img src="/images/{i}" alt="{a}">
                        <figcaption><p class="project-place">{p}</p><h3>{t}</h3><p>{x}</p></figcaption>
                    </figure>""" for i, a, p, t, x in figs)
    return f"""
        <section class="projects-section" aria-labelledby="{id_}">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="{id_}" class="section-heading">{h2}</h2>
                    <p class="section-sub" style="margin:0 auto;">{sub}</p>
                </div>
                <div class="projects-grid">
{body}
                </div>
            </div>
        </section>"""

def boxes(id_, h2, sub, items, note="", bg="city-rules", anchor=""):
    body = "\n".join(f'                    <div class="ranch-item"><h3>{h}</h3><p>{t}</p></div>' for h, t in items)
    a = f' id="{anchor}"' if anchor else ""
    return f"""
        <section class="{bg}"{a} aria-labelledby="{id_}">
            <div class="container narrow">
                <h2 id="{id_}" class="section-heading">{h2}</h2>
                <p class="section-sub">{sub}</p>
                <div class="ranch-list">
{body}
                </div>
                {f'<p class="note">{note}</p>' if note else ''}
            </div>
        </section>"""

def table(id_, anchor, h2, sub, rows, note, head="Fence or job"):
    r = "\n".join(f"                            <tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return f"""
        <section class="city-prices" id="{anchor}" aria-labelledby="{id_}">
            <div class="container narrow">
                <h2 id="{id_}" class="section-heading">{h2}</h2>
                <p class="section-sub">{sub}</p>
                <div class="table-wrap">
                    <table class="price-table">
                        <thead><tr><th scope="col">{head}</th><th scope="col">Price</th></tr></thead>
                        <tbody>
{r}
                        </tbody>
                    </table>
                </div>
                <p class="note">{note}</p>
            </div>
        </section>"""

def steps(h2, items):
    body = "\n".join(f"""                    <div class="material-card"><span class="material-tag tag-standard">Step {n}</span><div class="material-icon" aria-hidden="true">{e}</div><h3>{h}</h3><p>{t}</p></div>""" for n, (e, h, t) in enumerate(items, 1))
    return f"""
        <section class="materials-section" aria-labelledby="process-heading">
            <div class="container">
                <h2 id="process-heading" class="section-heading">{h2}</h2>
                <p class="section-sub">Same owner-run crew from first call to final walkthrough.</p>
                <div class="materials-grid">
{body}
                </div>
            </div>
        </section>"""

def areas(h2, sub, items):
    body = "\n".join(f'                    <div class="hood-card"><h3><a href="{u}" style="color:inherit;">{h}</a></h3><p class="hood-places">{pl}</p><p>{t}</p></div>' for u, h, pl, t in items)
    return f"""
        <section class="areas-section" aria-labelledby="areas-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="areas-heading" class="section-heading">{h2}</h2>
                    <p class="section-sub" style="margin:0 auto;">{sub}</p>
                </div>
                <div class="hood-grid">
{body}
                </div>
            </div>
        </section>"""

def reviews(h2, quotes):
    qs = "\n".join(f"""                    <figure class="review-quote"><blockquote>“{q}”</blockquote><figcaption>— {n}, <span>Customer review</span></figcaption></figure>""" for q, n in quotes)
    return f"""
        <section class="city-rules" aria-labelledby="reviews-heading">
            <div class="container narrow">
                <h2 id="reviews-heading" class="section-heading">{h2}</h2>
                <p class="section-sub">Straight from our Google Business Profile.</p>
                <div class="ranch-list">
{qs}
                </div>
                <p class="note"><a href="{G_READ}" target="_blank" rel="noopener">Read all our Google reviews →</a> &nbsp;·&nbsp; <a href="{G_WRITE}" target="_blank" rel="noopener">Leave a review</a></p>
            </div>
        </section>"""

def resources(h2, items):
    res = "\n".join(f"""                    <a href="{u}" class="resource-card"><span class="resource-icon" aria-hidden="true">{e}</span><div><h3>{h}</h3><p>{t}</p></div></a>""" for u, e, h, t in items)
    return f"""
        <section class="resources-section" aria-labelledby="resources-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="resources-heading" class="section-heading">{h2}</h2>
                    <p class="section-sub" style="margin:0 auto;">Guides written by your local contractor.</p>
                </div>
                <div class="resources-grid">
{res}
                </div>
            </div>
        </section>"""

def faq_cta(h2, cta_h2, cta_p):
    return f"""
        <section class="faq-section" aria-labelledby="faq-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="faq-heading" class="section-heading">{h2}</h2>
                    <p class="section-sub" style="margin:0 auto;">Straight answers to what homeowners ask us most.</p>
                </div>
                <div class="faq-list">
                    @@FAQ@@
                </div>
            </div>
        </section>

        <section class="cta-section" aria-labelledby="cta-heading">
            <div class="container">
                <h2 id="cta-heading">{cta_h2}</h2>
                <p>{cta_p}</p>
                <div class="cta-urgency" role="note"><span aria-hidden="true">⏰</span> Typically booked 3–4 weeks out — smaller jobs can often fit in sooner</div>
                <div class="cta-buttons">
                    <a href="tel:5127107116" class="cta-btn-call"><span aria-hidden="true">📞</span> Call (512) 710-7116</a>
                    <a href="/contact" class="cta-btn-quote">Schedule Free Estimate →</a>
                </div>
            </div>
        </section>"""

AREAS_STD = lambda what: [
    ("/service-areas/austin", "Austin", "South, Southwest, Central & East Austin, Westlake, Bee Cave", f"{what} across Austin — including rocky West Austin lots where we drill or jackhammer post holes."),
    ("/service-areas/buda", "Buda", "Sunfield, Shadow Creek, Elm Grove, Garlic Creek, Leisurewoods", f"Our home base. {what} in every Buda neighborhood, with Buda permits pulled when needed."),
    ("/service-areas/kyle", "Kyle", "Plum Creek, Waterleaf, 6 Creeks, Anthem", f"{what} for Kyle homes, built to Kyle height rules and HOA guidelines."),
    ("/service-areas/dripping-springs", "Dripping Springs", "Caliterra, Headwaters, Belterra, Driftwood", f"{what} for Hill Country homes and acreage around Dripping Springs and Driftwood."),
]
RES_DEFAULT = {
    "cost": ("/blog/fence-installation-cost-austin", "💰", "Fence Cost Guide (2026)", "Real per-foot prices for cedar styles, gates, staining and posts."),
    "cedarpine": ("/blog/cedar-vs-pine-fence-austin", "🌲", "Cedar vs. Pine Fence", "Why cedar holds up better in Central Texas."),
    "styles": ("/blog/privacy-fence-styles-austin", "🏠", "Privacy Fence Styles", "Board-on-board, horizontal, shadowbox and more."),
    "stain": ("/blog/how-to-stain-wood-fence", "🖌️", "How to Stain a Wood Fence", "Products, prep and timing for Texas heat."),
    "hoa": ("/blog/hoa-fence-approval-tips", "🏘️", "HOA Fence Approval Tips", "What to submit so your HOA says yes."),
    "permit": ("/blog/austin-fence-permit-guide", "📋", "Austin Fence Permit Guide", "When the city requires a permit."),
    "repairreplace": ("/blog/fence-repair-vs-replace", "🔧", "Repair or Replace?", "How to tell when a fence is worth fixing."),
    "storm": ("/blog/storm-damage-fence-repair-texas", "🌩️", "Storm-Damaged Fence?", "What to do after a Texas storm."),
    "maint": ("/blog/fence-maintenance-central-texas", "🛠️", "Fence Maintenance", "Keep your fence standing through Texas weather."),
    "woodmetal": ("/blog/wood-vs-metal-fence-austin", "⚖️", "Wood vs. Metal Fence", "Cost, privacy, upkeep and lifespan compared."),
    "metalstyles": ("/blog/metal-fence-styles-guide", "🏛️", "Metal Fence Styles", "Iron and aluminum styles for Texas homes."),
    "dogs": ("/blog/best-fence-for-dogs-texas", "🐕", "Best Fence for Dogs", "Heights, materials and gates that keep dogs in."),
    "chainguide": ("/blog/chain-link-fence-guide-texas", "🔗", "Chain Link Fence Guide", "Gauges, coatings and heights explained."),
}
Q = {
    "jeremiah": ("William was very responsive, and did a great job on my entire fence replacement. If I ever need anything fence related I'll be reaching back out to William.", "Jeremiah B."),
    "nathan": ("Stop searching for your next fencing company. William and his team are incredible. They are responsive, professional, and great people.", "Nathan B."),
    "thomas": ("Great job and looks fantastic. Really appreciate the fact the owner was there hands on doing the work making sure done right and answer any concerns!", "Thomas R."),
    "barry": ("Great service! Made a back fence gate adjustment free of charge a year after I bought the gate.", "Barry S."),
    "christie": ("They came and repaired my fence yesterday! They did a great job!", "Christie L."),
}

PAGES = {}
# =============================================================== WOOD
w = dict(SLUG="wood-fence-installation", CITY="Wood Fence", CRUMB="Wood Fence Installation",
    NAV_DESKTOP="Wood Fence Installation", NAV_MOBILE="Wood Fence",
    TITLE="Wood Fence Installation in Austin &amp; Buda, TX | Cedar Fences",
    DESC="Cedar privacy, board-on-board and horizontal wood fences in Austin, Buda and Kyle on steel posts. From $30/ft, up to 10-year warranty. Call (512) 710-7116.",
    OG_TITLE="Wood &amp; Cedar Fence Installation in Austin &amp; Buda, TX | Buda Fence Company",
    OG_DESC="Western Red Cedar privacy, board-on-board and horizontal fences on steel posts. Free written estimates, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/stained-cedar-fence.webp", OG_ALT="Stained cedar privacy fence by Buda Fence Company",
    PLACE="Austin", SERVICE_NAME="Wood and cedar fence installation", SERVICE_TYPE="Wood fence installation", CATALOG="Wood fence services",
    aria="Wood fence installation in Austin and Buda, TX", badge="Western Red Cedar &nbsp;·&nbsp; steel posts recommended",
    h1="Wood Fence Installation in Austin &amp; Buda, TX",
    sub="Cedar privacy, board-on-board and horizontal wood fences built on steel posts — across Austin, Buda, Kyle and Dripping Springs. Short runs installed in one day.",
    cta_btn="Get Free Wood Fence Estimate", trust3="Permits Handled", facts_h2="Wood Fence Quick Facts",
    facts=[("money", "Cedar privacy from $30 per foot", '$33 per linear foot with steel posts; board-on-board $42 and horizontal $39 with steel posts. <a href="#wood-prices">See all prices</a>.'),
           ("cal", "One-day installs", "Most wood fence projects under 100 linear feet are finished in a single day."),
           ("tool", "Steel post fence installation", "PostMaster and 2-3/8&quot; galvanized steel posts set in concrete — about $3 more per foot and they won't rot."),
           ("doc", "Cedar standard, pine on request", "Western Red Cedar on every fence unless you ask for pressure-treated pine. Sugi cedar is our budget option.")],
)
PAGES["wood-fence-installation"] = (w, "".join([
    hero(w),
    intro("Cedar Wood Fences Built for Central Texas", [
        "<strong>Buda Fence Company installs wood fences in Austin, Buda, Kyle and Dripping Springs — mostly Western Red Cedar privacy fences on galvanized steel posts.</strong> A cedar privacy fence starts at $30 per linear foot, or $33 with steel posts, and most backyards are installed in 1–2 days with up to a 10-year warranty.",
        "We've built more than 5,000 fences since 2016. What makes ours last is what's underneath: Central Texas clay soil holds moisture against wood posts and rots them at the ground line, so we recommend <strong>steel post fence installation</strong> on every wood fence, set in concrete. Western Red Cedar is our recommended picket because it resists rot and insects naturally; we build pressure-treated pine only when you ask for it."]),
    figures("styles-heading", "Popular Wood Fence Styles", "Every style below is built in Western Red Cedar, usually on steel posts.", [
        ("privacy-fence.webp", "Cedar privacy fence with custom gate", "Most popular", "Cedar Privacy Fence", "Pickets side by side for a solid 6-foot screen — the standard backyard fence in Austin and Buda neighborhoods."),
        ("board-on-board.webp", "Board-on-board cedar fence", "Premium privacy", "Board-on-Board", "Overlapping pickets leave no gaps as the wood shrinks, and the fence looks finished from both sides. $42 per foot with steel posts."),
        ("horizontal-cedar-fence.webp", "Horizontal cedar fence on steel posts", "Modern", "Horizontal Cedar", "Boards run side to side for a clean, modern look. Needs solid steel posts to stay straight. $39 per foot."),
        ("shadow-box.webp", "Shadow box wood fence", "Airflow", "Shadow Box", "Pickets alternate on each side of the rails — semi-private, with airflow and a good look from both sides."),
        ("cedar-cap-and-trim.webp", "Cedar fence with cap and trim", "Finished look", "Cap &amp; Trim", "A top cap and trim board give a standard privacy fence a finished, furniture-grade edge."),
        ("stained-cedar-fence.webp", "Six-foot stained cedar privacy fence on metal posts", "Protected", "Stained Cedar", "Ready Seal oil-based stain keeps cedar from graying in Texas sun. From $5 per foot per side; recoat every 2–3 years."),
    ]),
    boxes("posts-heading", "Steel Post Fence Installation", "The posts decide how long a wood fence lasts. Here's what we use and why.", [
        ("Why steel posts", "Wood posts rot where they meet the ground, especially in Austin and Buda clay that stays wet after rain. When posts fail, the fence leans. Galvanized steel posts set in concrete don't rot, so the fence stays straight for decades."),
        ("PostMaster posts", "Galvanized steel posts shaped to bolt directly to wood rails, so the fence looks like a normal wood fence from the yard. We used PostMaster posts on the South Austin horizontal fence on our Austin page."),
        ("Round galvanized posts", "2-3/8&quot; round galvanized steel posts with rail brackets — strong and economical on long runs, like the 250-foot downtown Austin parking lot fence we built."),
        ("What it costs", "Steel posts add about $3 per linear foot — roughly $450 on a typical 150-foot backyard — and they're the single best upgrade you can make to a wood fence."),
    ], note='See real examples on our <a href="/service-areas/austin">Austin fence projects</a>.', anchor="steel-posts"),
    table("prices-heading", "wood-prices", "Wood Fence Prices (2026)", "Our real per-foot prices across Austin, Buda, Kyle and Dripping Springs. Your written quote is based on your exact fence line.",
          gc["PRICE_ROWS"], '<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Old fence removal and haul-away, rock and slopes are quoted with your job. Pressure-treated pine is quoted on request. <a href="/blog/fence-installation-cost-austin">Full cost guide →</a>'),
    figures("ba-heading", "Fence Replacement: Before and After", "An old, leaning fence replaced with new cedar.", [
        ("cedar-fence-before.webp", "Old deteriorated wood fence before replacement", "Before", "Old, Leaning Fence", "Rotted wood posts and weathered pickets — the most common reason homeowners call us."),
        ("cedar-fence-after.webp", "New cedar fence after replacement", "After", "New Cedar Fence", "New Western Red Cedar pickets on posts set in concrete, built to last."),
    ]),
    steps("How Wood Fence Installation Works", [
        ("📏", "Free on-site estimate", "We measure your fence line, talk through style, posts and gates, and give you a detailed written quote — usually the same day."),
        ("📋", "Permits, HOA and 811", "We handle permits your city requires, supply your HOA the specs, and call 811 to mark underground utility lines."),
        ("🔨", "Install day", "Steel posts set in concrete, framework built, every picket attached with screws. Most yards under 100 feet are done in one day."),
        ("🛡️", "Cleanup and warranty", "Old fence removed (quoted with your project), site cleaned, final walkthrough, and up to a 10-year warranty."),
    ]),
    areas("Wood Fence Installation Near You", "We build cedar fences across these areas — click for local prices, rules and projects.", AREAS_STD("Cedar privacy, board-on-board and horizontal fences")),
    reviews("What Wood Fence Customers Say", [Q["jeremiah"], Q["nathan"]]),
    resources("Planning a Wood Fence?", [RES_DEFAULT[k] for k in ["cost", "cedarpine", "styles", "stain", "hoa", "woodmetal"]]),
    faq_cta("Wood Fence FAQ", "Get Your Free Wood Fence Estimate", "We'll measure your fence line, recommend the right style and posts, and hand you a written quote — usually the same day we visit."),
]))
w["FAQ"] = [
    ("How much does a wood fence cost in Austin?", 'A Western Red Cedar privacy fence costs <strong>$30 per linear foot with wood posts or $33 with steel posts</strong>. Board-on-board is $42 and horizontal cedar is $39 per foot with steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100–$5,250. Prices are the same in Austin, Buda, Kyle and Dripping Springs.'),
    ("How long does a cedar fence last in Texas?", 'A well-built cedar fence typically lasts 20–25 years in Central Texas. The biggest factors are the posts and stain: steel posts eliminate ground-line rot, and a Ready Seal stain every 2–3 years protects the pickets from sun and moisture.'),
    ("Are steel posts worth it on a wood fence?", 'Yes. Steel posts add about $3 per linear foot (about $450 on a 150-foot fence) and eliminate the most common cause of fence failure here: wood posts rotting at the ground. We install PostMaster and 2-3/8&quot; round galvanized steel posts set in concrete.'),
    ("Cedar or pressure-treated pine?", 'Western Red Cedar is our recommended picket because it naturally resists rot and insects, stays straighter and takes stain better. Pressure-treated pine costs less up front but is more likely to warp and crack as it dries; we build it on request. Sugi (import) cedar is our lower-cost cedar option, about $1 per foot less. More in <a href="/blog/cedar-vs-pine-fence-austin">cedar vs. pine</a>.'),
    ("How long does wood fence installation take?", 'Most wood fence projects under 100 linear feet are completed in one day. Larger projects can take 2–3 days depending on terrain, rock and gates. We give you the timeline with your quote.'),
    ("Do I need to stain my wood fence?", 'It isn\'t required, but staining protects cedar from UV and moisture and keeps it from graying. We use Ready Seal, starting at $5 per linear foot per side of the fence ($550 minimum) and recommend recoating every 2–3 years. See <a href="/services/fence-staining">fence staining</a>.'),
    ("Do you remove the old fence?", 'Yes. We tear out and haul away your old fence; removal is quoted with your project based on its length and material.'),
    ("Do you handle permits and HOA approval?", 'Yes. We pull permits when your city requires one and supply your HOA with the style, height and material details for approval.'),
]

# =============================================================== REPAIR
r = dict(SLUG="fence-repair", CITY="Fence Repair", CRUMB="Fence Repair", NAV_DESKTOP="Fence Repair", NAV_MOBILE="Fence Repair",
    TITLE="Fence Repair in Austin, Buda &amp; Kyle, TX | Buda Fence Company",
    DESC="Fence repair in Austin, Buda and Kyle: rotted posts ($175 each), leaning fences, storm damage and sagging gates. Most repairs within 48 hours.",
    OG_TITLE="Fence Repair in Austin, Buda &amp; Kyle, TX | Buda Fence Company",
    OG_DESC="Post replacement, storm damage, leaning fences and gate repair on wood, metal and chain link fences. Honest repair-or-replace advice.",
    OG_IMAGE="https://budafenceco.com/images/fence-repair-completed.webp", OG_ALT="Completed fence repair by Buda Fence Company",
    PLACE="Austin", SERVICE_NAME="Fence repair", SERVICE_TYPE="Fence repair", CATALOG="Fence repair services",
    aria="Fence repair in Austin, Buda and Kyle, TX", badge="Posts, gates &amp; storm damage &nbsp;·&nbsp; any installer",
    h1="Fence Repair in Austin, Buda &amp; Kyle, TX",
    sub="Rotted and broken posts, leaning sections, storm and tree damage, sagging gates — fixed on wood, metal and chain link fences, whoever built them. Most repairs done within 48 hours.",
    cta_btn="Get Free Repair Estimate", trust3="Honest Repair-or-Replace Advice", facts_h2="Fence Repair Quick Facts",
    facts=[("money", "Post replacement $175 per post", "Discounts when several posts are replaced at once. Posts are reset properly in concrete."),
           ("cal", "Most repairs within 48 hours", "Same-day emergency repairs are available with notice after storms and break-ins."),
           ("tool", "Every fence type", "Wood, metal, chain link and welded fences and gates — including fences another company installed."),
           ("doc", "Repair or replace — honestly", "If less than about a quarter of the fence is damaged, repair usually wins. We'll tell you either way.")],
)
PAGES["fence-repair"] = (r, "".join([
    hero(r),
    intro("Fast, Honest Fence Repair", [
        "<strong>Buda Fence Company repairs wood, metal and chain link fences across Austin, Buda, Kyle and Dripping Springs.</strong> Our most common repair is post replacement at <strong>$175 per post</strong>, and most small and medium repairs are finished within 48 hours of your call.",
        "We fix fences no matter who built them, match your existing materials, and give you a straight answer on whether to repair or replace. Many homeowners call us after another company quoted a full replacement — often a few new posts and pickets is all the fence needs."]),
    figures("problems-heading", "Common Fence Problems We Repair", "From one broken post to a storm-flattened section.", [
        ("post-replacement.webp", "Rotted wood fence post at ground level", "#1 repair", "Broken or Rotted Posts", "Wood posts rot at the ground line or snap in wind. We replace them with posts set properly in concrete — or upgrade to steel."),
        ("leaning-fence-section.webp", "Leaning wood fence section", "Leaning", "Leaning Fence Sections", "Usually rotted posts or posts that were never set deep enough. We reset or replace posts to straighten the line."),
        ("storm-damage.webp", "Wood fence blown down by high winds", "Storms", "Storm Damage", "High winds and falling limbs are a leading cause of fence damage in Central Texas. We respond quickly after storms."),
        ("gate-repair.webp", "Gate repair fixing sagging and alignment", "Gates", "Sagging or Dragging Gates", "Loose hinges, a settling post or an out-of-square frame. We reinforce, rehang or rebuild — welded metal frames stop the sag for good."),
        ("tree-damage.webp", "Tree branch damaging a fence section", "Pickets &amp; panels", "Broken Pickets &amp; Panels", "Damaged pickets or whole sections replaced with matching materials so the repair blends in."),
        ("metal-fence-repair.webp", "Metal and iron fence repair and welding", "Metal", "Metal &amp; Iron Fence Repair", "Bent panels, broken welds and loose posts on iron, steel and aluminum fences."),
    ]),
    table("prices-heading", "repair-prices", "Fence Repair Prices", "What common repairs cost. Every other repair gets a free written quote after we see it.", [
        ("Fence post replacement", "$175 per post"), ("Several posts in one visit", "Discounted per post"),
        ("New walk gate, wood frame (4–5 ft)", "$150"), ("New walk gate, welded metal frame (4 ft)", "About $200"),
        ("Double drive gate (10 ft, manual)", "$450–$600"), ("Staining after repair (labor + material)", "From $5 per linear foot per side, $550 minimum")],
        'Picket, panel, gate hardware and metal repairs are quoted on site. If repairs approach the cost of a new fence, we\'ll show you both numbers. <a href="/blog/fence-repair-vs-replace">Repair or replace?</a>'),
    boxes("rvr-heading", "Repair or Replace?", "Our honest rule of thumb — we'll confirm it on site.", [
        ("Repair usually makes sense when…", "Less than about 25% of the fence is damaged, the posts and framework are mostly solid, the damage is in one area, or the fence is under 10–15 years old."),
        ("Replacement may be better when…", "More than 25% is damaged, many posts are rotted, the fence leans in several places, or it's 15–20+ years old with widespread rot."),
        ("Upgrade while you repair", "Replacing several posts? Steel posts cost a little more and stop the same posts from rotting again."),
        ("Storm and insurance claims", 'We provide itemized repair estimates you can submit. See <a href="/blog/storm-damage-fence-repair-texas">what to do after storm damage</a>.'),
    ]),
    steps("How Fence Repair Works", [
        ("📞", "Quick response", "We try to answer every call and return messages the same business day — even when storms bring a rush of calls — and usually assess within 1–2 days."),
        ("🔍", "Honest assessment", "We find the root cause, not just the symptom, and give you a clear written quote."),
        ("🔨", "Lasting repair", "New posts set in concrete, matching pickets and panels, rebuilt gates. Most repairs are done within 48 hours."),
        ("🧹", "Cleanup and walkthrough", "We haul off the debris and walk the repair with you before we leave."),
    ]),
    areas("Fence Repair Near You", "Fence repair across Austin, Buda, Kyle, Dripping Springs and Driftwood.", AREAS_STD("Post, gate, storm and picket repairs")),
    reviews("What Repair Customers Say", [Q["christie"], Q["barry"], Q["thomas"]]),
    resources("Fence Repair Guides", [RES_DEFAULT[k] for k in ["repairreplace", "storm", "maint", "cost", "stain", "dogs"]]),
    faq_cta("Fence Repair FAQ", "Get Your Fence Fixed", "Tell us what's wrong — we'll look at it, give you an honest repair-or-replace answer and a written quote."),
]))
r["FAQ"] = [
    ("How much does fence repair cost?", 'Fence post replacement is <strong>$175 per post</strong>, with discounts when several posts are replaced at once. Picket, panel, hardware and metal repairs are quoted on site for free. A new wood-frame walk gate is $150 and a welded metal frame gate is about $200 — see <a href="/services/gate-installation">gate installation and repair</a>.'),
    ("How quickly can you repair my fence?", 'Most small and medium repairs are completed within 48 hours of your call. Same-day emergency repairs are available with notice. Larger repairs are scheduled based on the scope of work.'),
    ("Who does fence repair in Austin?", 'Buda Fence Company repairs fences across Austin — South, Southwest, Central and East Austin, Sunset Valley and Westlake — as well as Buda, Kyle and Dripping Springs.'),
    ("Can you repair a fence another company installed?", 'Yes. We repair wood, metal, chain link and welded fences regardless of who built them, and match the existing materials as closely as possible.'),
    ("What is the most common fence repair?", 'Post replacement. Wood posts rot at ground level or break in high wind. We replace them with new posts set properly in concrete — and recommend steel posts so it doesn\'t happen again.'),
    ("My gate is sagging. Can it be fixed?", 'Usually, yes. Sagging comes from loose hinges, a settling post or a frame out of square. We reinforce the gate, replace hardware or reset the post — or build a welded metal frame gate that won\'t sag.'),
    ("Should I repair or replace my fence?", 'If less than about 25% is damaged and the posts are mostly solid, repair is usually the better value. If posts are failing all along the line or the fence is 15–20+ years old, replacement costs less over time. We\'ll give you an honest answer at the estimate.'),
    ("Do you offer emergency fence repair?", 'Yes. After storms or when a broken fence leaves pets or your home unsecured, call <a href="tel:5127107116">(512) 710-7116</a>. Same-day emergency repairs are available with notice.'),
]

# =============================================================== METAL
m = dict(SLUG="metal-fence-installation", CITY="Metal Fence", CRUMB="Metal Fence Installation", NAV_DESKTOP="Metal Fence Installation", NAV_MOBILE="Metal Fence",
    TITLE="Metal Fence Company in Buda &amp; Austin, TX | Iron &amp; Aluminum",
    DESC="Buda metal fence company installing wrought iron and aluminum fences across Austin, Kyle and Bee Cave: pool fences, gates, slopes and retaining walls.",
    OG_TITLE="Metal Fence Company in Buda &amp; Austin, TX | Iron &amp; Aluminum Fences",
    OG_DESC="Iron and aluminum fences, pool fences and gates for Central Texas homes. Free written estimates.",
    OG_IMAGE="https://budafenceco.com/images/black-metal-fence-6ft-tall.webp", OG_ALT="Six-foot black metal fence by Buda Fence Company",
    PLACE="Austin", SERVICE_NAME="Metal, wrought iron and aluminum fence installation", SERVICE_TYPE="Metal fence installation", CATALOG="Metal fence services",
    aria="Metal and wrought iron fence installation in Austin and Buda, TX", badge="Wrought iron &amp; aluminum &nbsp;·&nbsp; pool fences",
    h1="Iron &amp; Aluminum Metal Fence Installation in Austin &amp; Buda, TX",
    sub="Buda's local metal fence company. Wrought iron and ornamental aluminum fences for front yards, pools, slopes and retaining walls across Austin, Bee Cave, Kyle and Dripping Springs.",
    cta_btn="Get Free Metal Fence Estimate", trust3="Pool Code Compliant", facts_h2="Metal Fence Quick Facts",
    facts=[("home", "Iron or aluminum", "Wrought iron for maximum strength; aluminum for rust-free, low-maintenance fencing that looks like iron."),
           ("doc", "Pool fences to code", "At least 4 feet tall with self-closing hinges and child-safety latches, built to Austin and Texas pool rules."),
           ("tool", "Slopes and retaining walls", "Rackable panels follow grade changes, and we mount fences on stone and block retaining walls."),
           ("cal", "Lasts decades", "Powder-coated metal fences commonly last 30–50 years with almost no upkeep.")],
)
PAGES["metal-fence-installation"] = (m, "".join([
    hero(m),
    intro("Metal Fences That Outlast Everything Else", [
        "<strong>Buda Fence Company is a metal fence company based in Buda, TX, installing wrought iron and ornamental aluminum fences for homes across Austin, Buda, Kyle, Bee Cave and Dripping Springs.</strong> We build pool fences to code, rack panels to follow Hill Country slopes, mount fences on retaining walls, add puppy panels for small dogs, and hang matching metal walk and drive gates.",
        "Metal is the fence for front yards, pools and views you don't want to block. A powder-coated iron or aluminum fence commonly lasts 30–50 years, never needs staining, and every installation comes with up to a 10-year warranty. In Austin we build to the city's Safe Fencing rules — flat tops or compliant picket spacing above the rail.",
        'Looking for a wood privacy fence on galvanized steel posts instead? That\'s our <a href="/services/wood-fence-installation#steel-posts">steel post fence installation</a> — cedar pickets on posts that won\'t rot.']),
    boxes("compare-heading", "Wrought Iron vs. Aluminum", "Both come in black and custom powder-coated colors. Here's how to choose.", [
        ("Wrought iron", "Heavier and stronger — the most secure option and a classic look. Steel can rust where the coating is scratched, so plan on touch-ups every 5–10 years."),
        ("Aluminum", "Lighter, rust-proof and essentially maintenance-free. Modern aluminum looks nearly identical to iron at a lower cost and weight, and many manufacturers back it with long material warranties."),
        ("Pool fences", "At least 4 feet tall with self-closing, self-latching gates and latches out of a child's reach. We build to Austin's pool code and Texas pool-yard rules."),
        ("Puppy panels", "Tighter picket spacing along the bottom of the panel keeps small dogs from slipping through."),
    ], bg="city-rules"),
    figures("gallery-heading", "Metal Fence Installations", "Recent iron and aluminum fences around Central Texas.", [
        ("black-metal-fence-6ft-tall.webp", "Six-foot black metal fence", "6 ft", "Tall Black Metal Fence", "A 6-foot fence for security and pets while keeping the yard open."),
        ("black-metal-pool-fence-320.webp", "Four-foot aluminum pool fence with safety latch", "Pool", "Code-Compliant Pool Fence", "4-foot aluminum with self-closing hinges and child-safety latches."),
        ("black-metal-fence-4ft-tall-on-retaining-wall-768w.webp", "Four-foot black metal fence on a stone retaining wall", "Retaining wall", "Fence on a Retaining Wall", "Mounted on stone — common on sloped Central Texas lots."),
        ("black-metal-fence.webp", "Black aluminum fence following a grade change", "Slopes", "Rackable Panels on a Slope", "Panels rack to follow the ground instead of stair-stepping."),
        ("black-metal-gate.webp", "Six-foot black metal gate", "Gates", "Custom Metal Gate", "Matching walk and drive gates with self-closing hardware."),
        ("metal-puppy-panel-fence.webp", "Metal fence with puppy panel picket spacing", "Pets", "Puppy Panel Fence", "Tighter spacing at the bottom keeps small dogs in."),
    ]),
    steps("How Metal Fence Installation Works", [
        ("📏", "Free on-site estimate", "We measure, check slopes and walls, and help you choose iron or aluminum, height, style and color."),
        ("📋", "Permits and approvals", "We pull permits your city requires and check pool code, HOA and Austin Safe Fencing rules."),
        ("🔨", "Install day", "Posts set in concrete, panels racked to the grade, gates hung square. Shorter runs are usually done in one day; larger yards take 1–2 days."),
        ("🛡️", "Walkthrough and warranty", "We test every gate and latch with you and back the work with up to a 10-year warranty."),
    ]),
    areas("Metal Fence Installation Near You", "Iron and aluminum fences across these areas.", AREAS_STD("Iron, aluminum and pool fences")),
    resources("Planning a Metal Fence?", [RES_DEFAULT[k] for k in ["metalstyles", "woodmetal", "permit", "hoa", "dogs", "cost"]]),
    faq_cta("Metal Fence FAQ", "Get Your Free Metal Fence Estimate", "We'll measure your yard, check pool and city rules, and give you a written quote — usually the same day we visit."),
]))
m["FAQ"] = [
    ("How long does a metal fence last in Texas?", 'A professionally installed metal fence commonly lasts 30–50 years in Central Texas. Aluminum and powder-coated steel won\'t rot or warp, and we back every installation with up to a 10-year warranty.'),
    ("What's the difference between wrought iron and aluminum?", 'Wrought iron is heavier, stronger and more expensive, and needs occasional touch-ups to prevent rust. Aluminum is lighter, rust-proof and maintenance-free, and modern aluminum looks nearly identical to iron.'),
    ("Are your metal pool fences up to code?", 'Yes. We build pool fences at least 4 feet tall with self-closing hinges and self-latching gates positioned out of children\'s reach, following Austin\'s pool code and Texas pool-yard rules.'),
    ("Can you install a metal fence on a slope or retaining wall?", 'Yes. Rackable panels follow grade changes, and we mount fences on stone and block retaining walls — common on sloped lots around Austin and Dripping Springs.'),
    ("Do metal fences meet Austin's Safe Fencing rule?", 'They can. For residential fences built since July 31, 2023, Austin prohibits spikes above the top rail and pickets above the rail spaced between 2 and 9 inches apart. We build flat-top or compliant designs in Austin.'),
    ("What colors are available?", 'Black is the most popular, and custom powder-coated colors such as bronze and white are available.'),
    ("How much does a metal fence cost?", 'Metal fence prices depend on iron vs. aluminum, height, style, gates and terrain, so we quote every metal fence on site for free. Call <a href="tel:5127107116">(512) 710-7116</a> to schedule.'),
    ("Do you install aluminum fences in Austin and Bee Cave?", 'Yes. We install ornamental aluminum fences across Austin, including Westlake, Bee Cave and Lakeway. Aluminum looks like wrought iron, won\'t rust and racks to follow sloped lots. See our <a href="/service-areas/austin">Austin fence page</a> for the areas we cover.'),
    ("How long does metal fence installation take?", 'Shorter metal fence runs are installed in one day; most yards take 1–2 days. Large properties or difficult terrain may take an extra day.'),
]

# =============================================================== CHAIN LINK
c = dict(SLUG="chain-link-fence-installation", CITY="Chain Link", CRUMB="Chain Link Fence Installation", NAV_DESKTOP="Chain Link Fence Installation", NAV_MOBILE="Chain Link",
    TITLE="Chain Link Fence Installation in Austin &amp; Buda, TX",
    DESC="Galvanized and black vinyl chain link fences in Austin, Buda and Kyle. Galvanized from about $21 per foot, 6-ft black $32–$35. Call (512) 710-7116.",
    OG_TITLE="Chain Link Fence Installation in Austin &amp; Buda, TX | Buda Fence Company",
    OG_DESC="Galvanized and black vinyl-coated chain link for homes, pets and commercial properties. Heavy posts, tight mesh, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/chainlink-og.webp", OG_ALT="Chain link fence installation by Buda Fence Company",
    PLACE="Austin", SERVICE_NAME="Chain link fence installation", SERVICE_TYPE="Chain link fence installation", CATALOG="Chain link fence services",
    aria="Chain link fence installation in Austin and Buda, TX", badge="Galvanized &amp; black vinyl &nbsp;·&nbsp; residential &amp; commercial",
    h1="Chain Link Fence Installation in Austin &amp; Buda, TX",
    sub="Galvanized and black vinyl-coated chain link for backyards, dogs, commercial lots and trash enclosures — built tight and straight on heavy posts across Austin, Buda, Kyle and Dripping Springs.",
    cta_btn="Get Free Chain Link Estimate", trust3="Residential &amp; Commercial", facts_h2="Chain Link Quick Facts",
    facts=[("money", "Galvanized from about $21 per foot", '4–5 ft galvanized runs about $21–$24 per linear foot; 6 ft black vinyl about $32–$35. <a href="#chain-link-prices">See prices</a>.'),
           ("cal", "About 100 feet a day", "Most backyard chain link is finished in one or two days; a 400-foot rural line takes about four."),
           ("tool", "Heavy posts, extra concrete", "Typical residential builds use 2-3/8&quot; end and gate posts and 1-7/8&quot; line posts, set deep in concrete."),
           ("home", "Galvanized or black vinyl", "Galvanized for value on long runs; black vinyl-coated for homes and HOAs. 4 to 10 feet tall.")],
)
PAGES["chain-link-fence-installation"] = (c, "".join([
    hero(c),
    intro("Chain Link Done Right: Tight, Straight and Built to Last", [
        "<strong>Buda Fence Company installs galvanized and black vinyl-coated chain link fences for homes and businesses in Austin, Buda, Kyle and Dripping Springs.</strong> Chain link is the most affordable way to secure a yard, keep dogs in or fence a long property line. Galvanized chain link starts around $21 per foot, and most backyards are finished in a day or two.",
        "The difference is in the build: heavy end and gate posts set deep in extra concrete so corners stay square and gates don't drift, and mesh stretched tight so it won't sag or rattle. Recently we built about 220 feet of black chain link plus a 28-foot trash can enclosure for a downtown Austin property — <a href=\"/service-areas/austin\">see it on our Austin page</a>."]),
    boxes("options-heading", "Chain Link Options", "Pick the coating, height and add-ons that fit the job.", [
        ("Galvanized chain link", "Classic silver finish with zinc coating against rust. Lowest cost per foot, great for long property lines and commercial lots, typically lasting 20–30 years."),
        ("Black vinyl-coated chain link", "A vinyl coating over galvanized steel for extra corrosion protection and a cleaner look that blends into landscaping — popular for homes and HOAs."),
        ("Privacy slats &amp; windscreen", "Slats or windscreen fabric add screening for trash enclosures, pool equipment and backyards while keeping airflow."),
        ("Commercial &amp; security", "8–10 foot fences for lots, yards and equipment storage, with barbed wire where it's allowed. Note: Kyle and Austin restrict barbed wire on residential fences."),
    ]),
    table("prices-heading", "chain-link-prices", "Chain Link Fence Prices (2026)", "Real prices from our 2026 chain link estimates in Buda and the Austin area.", [
        ("Galvanized chain link, 4–5 ft tall", "About $21–$24 per linear foot"),
        ("Black vinyl-coated chain link, 6 ft tall", "About $32–$35 per linear foot"),
        ("Walk gate", "$150 per gate"),
        ("Drive gate (10–12 ft)", "Priced by width and post size"),
        ("Example: 150 ft of 6 ft black chain link with two 4 ft walk gates", "About $5,165"),
        ("Example: about 390 ft of 5 ft galvanized with a walk gate and a 12 ft drive gate", "About $9,500, plus the drive gate itself"),
    ], 'Per-foot prices include materials, sales tax, concrete, installation and cleanup. Old fence removal, rock drilling and drive gates are quoted with your job. Short runs cost more per foot because the end, corner and gate posts are spread over fewer feet. Call <a href="tel:5127107116">(512) 710-7116</a> for a free written quote.'),
    figures("gallery-heading", "Chain Link Installations", "Recent residential and commercial chain link around Central Texas.", [
        ("black-vinyl-chainlink-backyard.webp", "Black vinyl-coated chain link backyard fence", "Residential", "Black Vinyl Backyard Fence", "Blends into the yard and keeps kids and pets in."),
        ("black-chainlink-double-gate.webp", "Black chain link double drive gate", "Gates", "Double Drive Gate", "Drive gates sized for vehicles and equipment."),
        ("chainlink-with-dogs.webp", "Chain link fence keeping dogs in a yard", "Pets", "Dog-Friendly Fence", "Strong, see-through and hard for dogs to climb or chew."),
        ("chain-link-privacy-slats.webp", "Chain link enclosure with privacy slats", "Screening", "Privacy Slat Enclosure", "Slats screen trash cans and equipment."),
        ("galvanized-commercial-chainlink.webp", "Galvanized commercial chain link fence", "Commercial", "Galvanized Commercial Fence", "Long, straight runs for commercial property."),
        ("commercial-security-chainlink.webp", "Commercial security chain link fence", "Security", "Security Fence", "Taller fencing for lots and storage yards."),
    ]),
    steps("How Chain Link Installation Works", [
        ("📏", "Layout and quote", "We confirm property lines, gates, height, gauge and coating, and give you a written quote."),
        ("🔩", "Heavy posts, extra concrete", "End, corner and gate posts set deep and solid so the fence stays rigid and gates stay true."),
        ("🔗", "Rail, hardware and tight mesh", "Top rail and hardware installed correctly, then the mesh stretched taut so it won't sag or bow."),
        ("🛡️", "Walkthrough and warranty", "We check alignment, gate swing and latches, clean up, and back it with up to a 10-year warranty."),
    ]),
    areas("Chain Link Fence Installation Near You", "Residential and commercial chain link across these areas.", AREAS_STD("Galvanized and black vinyl chain link")),
    resources("Planning a Chain Link Fence?", [RES_DEFAULT[k] for k in ["chainguide", "dogs", "cost", "hoa", "woodmetal", "maint"]]),
    faq_cta("Chain Link Fence FAQ", "Get Your Free Chain Link Estimate", "We'll walk the line, confirm gates and height, and give you a written quote — usually the same day we visit."),
]))
c["FAQ"] = [
    ("How long does a chain link fence last?", 'Galvanized chain link commonly lasts 20–30 years in Central Texas. Black vinyl-coated chain link can last longer thanks to the extra protective layer.'),
    ("Galvanized or black vinyl chain link?", 'Galvanized costs less per foot and is ideal for long runs and commercial lots. Black vinyl-coated looks cleaner, blends into landscaping and adds corrosion protection, which is why it\'s popular for homes and HOAs.'),
    ("What heights do you install?", 'We install chain link from 4 to 10 feet. Residential fences are usually 4–6 feet; commercial and security fences are often 8–10 feet. Local rules apply — for example, Kyle limits front-yard fences to 3 feet.'),
    ("What posts do you use?", 'Typical residential chain link uses 2-3/8&quot; end, corner and gate posts and 1-7/8&quot; line posts, set in concrete. Commercial jobs often use heavier posts — we size them to the fence height and gates.'),
    ("How fast can you install chain link?", 'Our crew installs about 100 feet of fence a day. Most backyard chain link jobs are finished in one or two days, and a 400-foot rural property line takes about four days. Rock, slopes and extra gates can add time.'),
    ("Is chain link good for dogs?", 'Yes. It\'s strong, durable and hard for dogs to chew or climb. For small dogs or diggers we can add a bottom tension wire or other options. See <a href="/blog/best-fence-for-dogs-texas">best fence for dogs</a>.'),
    ("Can you add privacy slats?", 'Yes — privacy slats or windscreen fabric are great for backyards, pools and trash enclosures where you want screening.'),
    ("How much does chain link cost?", 'Galvanized chain link 4–5 feet tall runs about <strong>$21–$24 per linear foot</strong>, and 6-foot black vinyl-coated chain link about <strong>$32–$35 per foot</strong>. Walk gates are $150 each. For example, 150 feet of 6-foot black chain link with two walk gates comes to about $5,165. <a href="#chain-link-prices">See all chain link prices</a> or call <a href="tel:5127107116">(512) 710-7116</a> for a free written quote.'),
]

# =============================================================== DECK
d = dict(SLUG="deck-construction", CITY="Deck", CRUMB="Deck Construction", NAV_DESKTOP="Deck Construction", NAV_MOBILE="Deck Construction",
    TITLE="Deck Builder in Austin &amp; Buda, TX | Buda Fence Company",
    DESC="Wood deck builder in Austin, Buda and Kyle. Basic pressure-treated pine decks from $25 per sq ft; cedar decks, railings and stairs quoted per project.",
    OG_TITLE="Deck Builder in Austin &amp; Buda, TX | Buda Fence Company",
    OG_DESC="Wood decks with railings, stairs and pergolas, built by Buda's owner-run fence crew. Basic decks from $25 per square foot. Free written estimates.",
    OG_IMAGE="https://budafenceco.com/images/deck-builder-austin-hero-1280.webp", OG_ALT="Stained wood deck with black metal railings built by Buda Fence Company",
    PLACE="Austin", SERVICE_NAME="Deck construction", SERVICE_TYPE="Deck construction", CATALOG="Deck services",
    aria="Deck builder in Austin and Buda, TX", badge="Wood decks &nbsp;·&nbsp; railings, stairs &amp; pergolas",
    h1="Deck Builder in Austin &amp; Buda, TX",
    sub="Wood decks built by the same owner-run crew that builds our fences — across Austin, Buda, Kyle and Dripping Springs. Basic pressure-treated pine decks start at $25 per square foot.",
    cta_btn="Get Free Deck Estimate", trust3="Permits Handled", facts_h2="Deck Quick Facts",
    facts=[("money", "Decks from $25 per sq ft", 'A basic pressure-treated pine deck starts at about $25 per square foot. <a href="#deck-prices">See deck prices</a>.'),
           ("doc", "Every deck quoted on site", "Size, height, stairs, railings and boards change deck prices a lot, so you get a free written quote."),
           ("home", "Cedar &amp; pine decks", "Ground-level and raised decks, steps, black metal railings, pergolas and decks built around trees."),
           ("tool", "We pull the permit", "When your city requires a deck permit, it's part of the job.")],
)
PAGES["deck-construction"] = (d, "".join([
    hero(d),
    intro("Decks Built by Your Local Fence Company", [
        "<strong>Buda Fence Company builds wood decks for homes in Austin, Buda, Kyle and Dripping Springs.</strong> A basic pressure-treated pine deck starts at about <strong>$25 per square foot</strong>, so a 12 &times; 16-foot deck (192 square feet) starts around $4,800.",
        "We build ground-level and raised decks in pine and cedar, with steps, black metal railings, pergolas and cut-outs around trees. Deck prices vary a lot from project to project, so we measure your yard and give you a free written quote with materials and price spelled out. The same owner-run crew that builds our fences builds your deck, and every deck comes with up to a 10-year warranty."]),
    table("prices-heading", "deck-prices", "Deck Prices (2026)", "Every deck is quoted on site — these are starting points.", [
        ("Basic pressure-treated pine deck", "From $25 per square foot"),
        ("Example: 12 &times; 16 ft pine deck (192 sq ft)", "From about $4,800"),
        ("Cedar decking", "Quoted per project"),
        ("Stairs, railings, pergolas and raised decks", "Quoted per project"),
    ], 'Height, size, stairs, railings, board choice and access all change the price. Call <a href="tel:5127107116">(512) 710-7116</a> or <a href="/contact">request a free estimate</a>.', head="Deck or option"),
    figures("gallery-heading", "Deck Projects", "Recent decks built by our crew in Central Texas.", [
        ("deck-builder-austin-01-640.webp", "Ground-level cedar deck along the side of a house", "Ground level", "Cedar Side-Yard Deck", "A low cedar deck running along the house, edged with gravel."),
        ("deck-builder-austin-04-640.webp", "Raised entry deck with stairs and black metal railings", "Raised deck", "Entry Deck With Stairs", "A raised deck and staircase with black metal balusters."),
        ("deck-builder-austin-06-640.webp", "Stained wood deck with a pergola and metal railings", "Pergola", "Deck With a Pergola", "A stained deck with railings and a pergola over the seating area."),
        ("deck-builder-austin-08-640.webp", "Two-level wood deck built around a tree", "Around a tree", "Two-Level Deck Around a Tree", "Two levels with a cut-out that leaves room for the tree to grow."),
        ("deck-builder-austin-03-640.webp", "Stained front porch deck with box steps", "Steps", "Porch Deck With Box Steps", "Wide box steps lead up to the front door."),
        ("deck-builder-austin-07-640.webp", "Large ground-level wood deck behind a house", "Backyard", "Backyard Platform Deck", "A large ground-level deck that turns the backyard into living space."),
    ]),
    steps("How Deck Construction Works", [
        ("📏", "Free on-site estimate", "We measure, talk through size, height, stairs, railings and boards, and give you a written quote."),
        ("📋", "Permits", "We check your city's rules and pull the permit when your deck needs one."),
        ("🔨", "Build", "Footings, framing, decking, stairs and railings built by our own crew."),
        ("🛡️", "Walkthrough and warranty", "We walk the finished deck with you and back it with up to a 10-year warranty."),
    ]),
    areas("Deck Builder Near You", "Decks across these areas — about 25 miles around Buda.", [
        ("/service-areas/austin", "Austin", "South, Southwest, Central &amp; East Austin, Westlake, Bee Cave", "Decks for Austin backyards, with City of Austin permits pulled when your deck needs one."),
        ("/service-areas/buda", "Buda", "Sunfield, Elm Grove, Garlic Creek, Whispering Hollow, Leisurewoods", "Our home base — decks and matching fences for Buda homes."),
        ("/service-areas/kyle", "Kyle", "Plum Creek, Waterleaf, 6 Creeks, Anthem", "Decks for Kyle homes, built to your HOA's guidelines."),
        ("/service-areas/dripping-springs", "Dripping Springs", "Caliterra, Headwaters, Belterra, Driftwood", "Raised decks for Hill Country lots and slopes."),
    ]),
    boxes("pair-heading", "Pair Your Deck With a New Fence", "Most of our deck customers also need a fence, gate or repair — one crew, one schedule.", [
        ('<a href="/services/wood-fence-installation" style="color:#dc2626;">Cedar privacy fence</a>', "Western Red Cedar on galvanized steel posts, from $30 per linear foot."),
        ('<a href="/services/metal-fence-installation" style="color:#dc2626;">Iron &amp; aluminum fence</a>', "Pool fences and front-yard fences that match black metal deck railings."),
        ('<a href="/services/fence-repair" style="color:#dc2626;">Fence repair</a>', "Leaning lines and rotted posts fixed, from $175 per post."),
    ]),
    resources("Planning a Deck?", [
        ("/blog/how-to-stain-wood-fence", "🖌️", "How to Stain Wood in Texas", "Products, prep and timing for Texas heat — the same steps protect a wood deck."),
        ("/blog/hoa-fence-approval-tips", "🏘️", "HOA Approval Tips", "What to submit so your HOA approves your deck or fence."),
        ("/blog/fence-installation-cost-austin", "💲", "2026 Fence Price Guide", "Pairing your deck with a new fence? Real cedar fence prices."),
    ]),
    reviews("What Customers Say", [Q["nathan"], Q["thomas"], Q["jeremiah"]]),
    faq_cta("Deck FAQ", "Get Your Free Deck Estimate", "We'll measure your yard, talk through the design and give you a written quote."),
]))
d["FAQ"] = [
    ("How much does a deck cost?", 'A basic pressure-treated pine deck starts at about <strong>$25 per square foot</strong>, so a 12 &times; 16-foot deck (192 square feet) starts around $4,800. Height, stairs, railings, size and boards change the price a lot, so every deck gets a free written quote. Call <a href="tel:5127107116">(512) 710-7116</a>.'),
    ("What kind of decks do you build?", 'Wood decks in pressure-treated pine and cedar: ground-level and raised decks, steps and stairs, black metal railings, pergolas and decks built around trees. Want a different material? Ask during your estimate.'),
    ("Do I need a permit for a deck in Austin?", 'Usually. In Austin, a deck is exempt from a building permit only if it is no more than 200 square feet, no more than 30 inches above grade at any point, not attached to the house, does not provide an exit from the house and is not in a flood hazard area. Otherwise it needs a permit, and we pull it. Other cities have their own rules; we check them for your address.'),
    ("Do you warranty your decks?", 'Yes. Every deck comes with up to a 10-year warranty. If something isn\'t right because of our work, we come back and fix it at no charge.'),
    ("Can you build a fence and a deck together?", 'Yes. We\'re a fence company first, so we can build your deck and a new cedar or metal fence on one schedule. See our <a href="/services">fence services</a>.'),
    ("What areas do you build decks in?", 'Austin (South, Southwest, Central, East and West Austin), Buda, Kyle, Dripping Springs and nearby areas within about 25 miles of Buda.'),
]

# =============================================================== GATES
g = dict(SLUG="gate-installation", CITY="Gates", CRUMB="Gate Installation", NAV_DESKTOP="Gate Installation", NAV_MOBILE="Gates",
    TITLE="Fence Gate Installation &amp; Repair in Buda &amp; Austin, TX",
    DESC="Fence gates in Buda, Austin and Kyle: walk gates from $150, welded metal frames about $200, 10-ft double drive gates $450–$600. Gate repair too.",
    OG_TITLE="Fence Gate Installation &amp; Repair in Buda &amp; Austin, TX | Buda Fence Company",
    OG_DESC="New walk and drive gates, sagging gate repair and gate replacement on wood, metal and chain link fences. Free written estimates.",
    OG_IMAGE="https://budafenceco.com/images/black-metal-gate.webp", OG_ALT="Black metal walk gate installed by Buda Fence Company",
    PLACE="Buda", SERVICE_NAME="Fence gate installation and repair", SERVICE_TYPE="Fence gate installation", CATALOG="Gate services",
    aria="Fence gate installation and repair in Buda and Austin, TX", badge="Walk gates &amp; drive gates &nbsp;·&nbsp; gate repair",
    h1="Fence Gate Installation &amp; Repair in Buda &amp; Austin, TX",
    sub="New walk and drive gates, solar-powered automatic openers, replacements for sagging wood gates, and gate repair on wood, metal and chain link fences across Buda, Austin, Kyle and Dripping Springs.",
    cta_btn="Get Free Gate Estimate", trust3="Welded Frames That Don't Sag", facts_h2="Gate Quick Facts",
    facts=[("money", "Walk gates from $150", 'Wood-frame walk gates (4–5 ft) are $150; welded metal frames are about $200. <a href="#gate-prices">See gate prices</a>.'),
           ("home", "Drive gates &amp; automatic openers", "Manual 10-foot double drive gates are $450–$600. We install solar-powered automatic openers, quoted per gate."),
           ("tool", "Welded frames that hold their shape", "A welded metal frame keeps a gate square long after a wood frame starts to sag."),
           ("doc", "Repairs on any gate", "We rehang, re-brace or rebuild sagging and dragging gates — whoever built the fence.")],
)
PAGES["gate-installation"] = (g, "".join([
    hero(g),
    intro("Gates Built to Open and Close for Years", [
        "<strong>Buda Fence Company builds and repairs fence gates across Buda, Austin, Kyle and Dripping Springs.</strong> A wood-frame walk gate is <strong>$150</strong>, a welded metal frame walk gate is about <strong>$200</strong>, and a manual 10-foot double drive gate runs <strong>$450–$600</strong>.",
        'The gate is the hardest-working part of any fence and usually the first thing to fail. Wood frames swell and shrink through Central Texas heat and rain until the gate sags and drags, so we recommend welded metal frames on every gate. We hang new gates on cedar, <a href="/services/metal-fence-installation">iron and aluminum</a> and <a href="/services/chain-link-fence-installation">chain link</a> fences, and <a href="/services/fence-repair">repair</a> gates that are sagging, dragging or broken.']),
    figures("gallery-heading", "Gates We've Installed and Repaired", "Walk gates, drive gates and gate repairs from recent jobs.", [
        ("black-metal-gate-card-640w.webp", "Black metal walk gate in an iron fence", "Metal", "Black Metal Walk Gate", "A matching walk gate in a black metal fence line."),
        ("black-chainlink-double-gate-640w.webp", "Black chain link double drive gate", "Drive gate", "Chain Link Double Gate", "A black chain link double gate wide enough for a vehicle."),
        ("gate-repair-card-640w.webp", "Dark-stained wood gate being repaired on a privacy fence", "Repair", "Wood Gate Repair", "Fixing a stained wood gate on a cedar privacy fence."),
        ("privacy-fence-640w.webp", "Cedar privacy fence with a walk gate beside a driveway", "Cedar", "Cedar Walk Gate", "A cedar walk gate built into a new privacy fence."),
        ("sagging-gate-repair-card-640w.webp", "Old wood gate with a sagging frame and diagonal brace", "Repair", "Sagging Wood Gate", "A worn wood frame that has racked out of square — a common call."),
        ("broken-gate-post-640w.webp", "Wood gate leaning on a broken gate post", "Repair", "Broken Gate Post", "When the gate post fails, the gate goes with it. We replace the post and rehang the gate."),
    ]),
    table("prices-heading", "gate-prices", "Fence Gate Prices (2026)", "What our gates cost. Every gate gets a free written quote.", [
        ("Walk gate, wood frame (4–5 ft)", "$150"),
        ("Walk gate, welded metal frame (4 ft)", "About $200"),
        ("Double drive gate (10 ft, manual)", "$450–$600"),
        ("Chain link walk gate", "$150 per gate"),
        ("Wider drive gates and chain link drive gates", "Priced by width and post size"),
        ("Iron and aluminum gates", "Quoted with your metal fence"),
        ("Gate post replacement", "$175 per post"),
        ("Automatic gate opener (solar-powered, Ghost Controls preferred)", "Quoted per gate"),
    ], 'Sloped driveways, extra-wide openings and custom styles change the price. Call <a href="tel:5127107116">(512) 710-7116</a> or <a href="/contact">request a free estimate</a>.', head="Gate or job"),
    boxes("frames-heading", "Wood Frame or Welded Metal Frame?", "Both look like cedar from the outside — the difference is what holds the gate square.", [
        ("Wood frame — $150", "The traditional cedar gate. It works, but wood expands and contracts with Texas heat and humidity, so over time it can sag and rack out of square."),
        ("Welded metal frame — about $200", "Cedar pickets on a welded steel frame. It holds its alignment far longer, which is why we recommend it on every wood fence gate."),
        ("Why gates sag", "A gate post that leans or rots, loose hinges, or a frame that has racked. We fix the cause — not just the latch — so the gate swings freely and latches again."),
        ("Drive gates &amp; openers", "Manual 10-foot double drive gates run $450–$600. We install solar-powered automatic openers — Ghost Controls is our preferred brand — so there's no trenching for power. Openers, sloped driveways and wider openings are quoted per project."),
    ]),
    steps("How a Gate Job Works", [
        ("📏", "Free on-site estimate", "We measure the opening, check the posts and recommend the right frame, hinges and latch."),
        ("📋", "Written quote", "One clear price for the gate, posts, hardware and any repairs it needs."),
        ("🔨", "Build and hang", "Posts set in concrete, the gate hung level with a clear swing and a latch that catches every time."),
        ("🛡️", "Walkthrough and warranty", "We test the gate with you and back the work with up to a 10-year warranty."),
    ]),
    areas("Gate Installation Near You", "Gates across Buda, Austin, Kyle and Dripping Springs.", AREAS_STD("Walk and drive gates")),
    reviews("What Customers Say", [Q["thomas"], Q["nathan"], Q["christie"]]),
    resources("Planning a Gate?", [RES_DEFAULT[k] for k in ["cost", "repairreplace", "dogs"]]),
    faq_cta("Gate FAQ", "Get Your Free Gate Estimate", "Tell us about the opening and the gate you want — we'll measure it and give you a written quote."),
]))
g["FAQ"] = [
    ("How much does a fence gate cost?", 'A wood-frame walk gate (4–5 ft) is <strong>$150</strong>, a welded metal frame walk gate is about <strong>$200</strong>, and a manual 10-foot double drive gate runs <strong>$450–$600</strong>. Chain link walk gates are $150 each. Wider drive gates, iron and aluminum gates and solar automatic openers are quoted per project.'),
    ("Is a welded metal frame gate worth it?", 'For most wood fences, yes. It costs about $50 more than a wood frame, but the welded steel frame holds its shape through Texas heat and humidity, so the gate keeps closing and latching instead of sagging and dragging.'),
    ("Can you fix my sagging gate?", 'Yes. Most sagging gates come from a leaning or rotted gate post, loose hinges or a wood frame that has racked out of square. We replace gate posts ($175 per post), rehang and re-brace gates, or replace the gate with a welded metal frame when the old one is worn out. See <a href="/services/fence-repair">fence repair</a>.'),
    ("Do you install drive gates?", 'Yes. Manual 10-foot double drive gates run $450–$600. Wider openings, sloped driveways and chain link drive gates are priced by width and post size.'),
    ("Do you install automatic gate openers?", 'Yes. We install automatic openers on drive gates and prefer solar-powered models like Ghost Controls, which run off a small solar panel instead of a power line run to the gate. Openers are quoted per gate based on the gate\'s size and weight.'),
    ("Do you build gates for chain link and metal fences?", 'Yes. We hang black or galvanized <a href="/services/chain-link-fence-installation">chain link</a> walk and drive gates and matching iron and aluminum gates on <a href="/services/metal-fence-installation">metal fences</a>.'),
    ("What areas do you install gates in?", 'Buda, Austin (South, Southwest, Central, East and West Austin), Kyle, Dripping Springs and nearby areas within about 25 miles of Buda.'),
]

# =============================================================== STAINING
st = dict(SLUG="fence-staining", CITY="Fence Staining", CRUMB="Fence Staining", NAV_DESKTOP="Fence Staining", NAV_MOBILE="Fence Staining",
    TITLE="Fence Staining in Buda &amp; Austin, TX | Buda Fence Company",
    DESC="Fence staining in Buda, Austin and Kyle with Ready Seal oil-based stain, from $5 per linear foot per side ($550 minimum). Protects cedar from Texas sun.",
    OG_TITLE="Fence Staining in Buda &amp; Austin, TX | Buda Fence Company",
    OG_DESC="We stain new and existing cedar fences with Ready Seal Natural Cedar — from $5 per linear foot per side, labor and material included.",
    OG_IMAGE="https://budafenceco.com/images/stained-cedar-fence.webp", OG_ALT="Freshly stained cedar fence on steel posts by Buda Fence Company",
    PLACE="Buda", SERVICE_NAME="Fence staining", SERVICE_TYPE="Fence staining", CATALOG="Fence staining services",
    aria="Fence staining in Buda and Austin, TX", badge="Ready Seal stain &nbsp;·&nbsp; new &amp; existing fences",
    h1="Fence Staining in Buda &amp; Austin, TX",
    sub="We stain new and existing cedar fences with Ready Seal Natural Cedar, an oil-based stain made for Texas sun — from $5 per linear foot per side of the fence, labor and material included.",
    cta_btn="Get Free Staining Estimate", trust3="Ready Seal Oil-Based Stain", facts_h2="Fence Staining Quick Facts",
    facts=[("money", "From $5 per foot, per side", 'Labor and material included; both sides from $10 per foot. $550 minimum. <a href="#staining-prices">See staining prices</a>.'),
           ("home", "Ready Seal Natural Cedar", "An oil-based stain that soaks into cedar and protects it from UV and moisture."),
           ("cal", "Recoat every 2–3 years", "Spring and fall are the best times to stain in Central Texas."),
           ("doc", "New and existing fences", "We stain the fences we build and fences that are already standing.")],
)
PAGES["fence-staining"] = (st, "".join([
    hero(st),
    intro("Why Cedar Fences Need Stain in Central Texas", [
        "<strong>Buda Fence Company stains new and existing cedar fences in Buda, Austin, Kyle and Dripping Springs.</strong> Staining starts at <strong>$5 per linear foot per side of the fence</strong>, including labor and Ready Seal stain, with a <strong>$550 minimum</strong>.",
        'Without UV protection, cedar fades, turns gray and begins to crack within 2–3 years of installation. A coat of Ready Seal Natural Cedar every 2–3 years keeps the wood sealed and the color warm. We recommend it on every <a href="/services/wood-fence-installation">cedar fence we build</a>, and if your fence needs <a href="/services/fence-repair">repairs</a> first, we fix the posts and boards before we stain.']),
    figures("gallery-heading", "Fence Staining Jobs", "What Texas sun does to bare cedar, and what stain does about it.", [
        ("cedar-fence-before-640w.webp", "Weathered gray wood fence that was never stained", "Before", "Unprotected Cedar", "Years of sun turn bare cedar gray and dry. Stain keeps a fence from getting here."),
        ("blog-fence-staining-640w.webp", "Crew member applying stain to a shadowbox fence over a drop cloth", "In progress", "Staining a Shadowbox Fence", "Drop cloths go down first to protect grass, plants and patios."),
        ("stained-cedar-fence-640w.webp", "Freshly stained cedar privacy fence on steel posts", "After", "Freshly Stained Cedar", "A new cedar fence on steel posts with a fresh coat of stain."),
    ]),
    table("prices-heading", "staining-prices", "Fence Staining Prices (2026)", "Real prices from our 2026 staining jobs.", [
        ("One side of the fence (labor and material)", "From $5 per linear foot"),
        ("Both sides of the fence", "From $10 per linear foot"),
        ("Example: 150-foot fence, one side", "From $750"),
        ("Example: 150-foot fence, both sides", "From $1,500"),
        ("Minimum charge", "$550"),
        ("Stain used", "Ready Seal Natural Cedar (oil-based)"),
        ("Repairs before staining", "Post replacement $175 per post; other repairs quoted"),
    ], 'Small jobs cost more per foot because prep and setup are the same whether the fence is 30 feet or 100 feet — that\'s what the minimum covers. Call <a href="tel:5127107116">(512) 710-7116</a> or <a href="/contact">request a free estimate</a>.', head="Staining job"),
    boxes("timing-heading", "When to Stain Your Fence", "Timing matters as much as the stain.", [
        ("New cedar fence", "Let new cedar dry first — it typically needs 2–4 weeks of dry weather before stain will soak in properly."),
        ("Best time of year", "Spring or fall. Stain dries too fast in peak summer heat, so aim for mild days with no rain in the forecast."),
        ("How often", "Every 2–3 years. Texas UV and humidity break stain down faster than in most of the country."),
        ("Fix it first", 'Staining won\'t save a fence with rotted posts. We replace failing posts and boards first — see <a href="/services/fence-repair">fence repair</a>.'),
    ]),
    steps("How Fence Staining Works", [
        ("📏", "Free estimate", "We measure the fence, check its condition and give you a written price."),
        ("🧹", "Prep", "We clean the fence, fix what needs fixing and cover grass, plants and patios with drop cloths."),
        ("🖌️", "Stain", "Ready Seal Natural Cedar applied evenly across every board, post and rail."),
        ("✅", "Walkthrough", "We clean up and walk the fence with you before we leave."),
    ]),
    areas("Fence Staining Near You", "Fence staining across Buda, Austin, Kyle and Dripping Springs.", [
        ("/service-areas/buda", "Buda", "Sunfield, Elm Grove, Garlic Creek, Whispering Hollow, Leisurewoods", "Our home base — staining for new and older cedar fences in every Buda neighborhood."),
        ("/service-areas/austin", "Austin", "South, Southwest, Central &amp; East Austin, Westlake, Bee Cave", "Fence staining for Austin backyards, from new installs to fences that need their first coat."),
        ("/service-areas/kyle", "Kyle", "Plum Creek, Waterleaf, 6 Creeks, Anthem", "Staining that keeps Kyle fences looking the way your HOA expects."),
        ("/service-areas/dripping-springs", "Dripping Springs", "Caliterra, Headwaters, Belterra, Driftwood", "Staining for Hill Country fences that take full afternoon sun."),
    ]),
    reviews("What Customers Say", [Q["nathan"], Q["jeremiah"], Q["thomas"]]),
    resources("Fence Staining Guides", [RES_DEFAULT[k] for k in ["stain", "maint", "cedarpine"]]),
    faq_cta("Fence Staining FAQ", "Get Your Free Staining Estimate", "We'll measure your fence, check its condition and give you a written quote."),
]))
st["FAQ"] = [
    ("How much does fence staining cost?", 'Fence staining starts at <strong>$5 per linear foot per side</strong> of the fence, including labor and material, with a <strong>$550 minimum</strong>. Staining both sides starts at $10 per foot, so both sides of a 150-foot fence start around $1,500. The minimum covers prep and setup, which are the same on a short fence as on a long one.'),
    ("What stain do you use?", 'Ready Seal Natural Cedar, an oil-based stain. It soaks into cedar instead of sitting on top, protects the wood from UV and moisture, and goes on without lap marks. Our <a href="/blog/how-to-stain-wood-fence">staining guide</a> explains why oil-based stain holds up better in Texas.'),
    ("How often should a fence be stained in Texas?", 'Every 2–3 years. Central Texas sun and humidity break stain down faster than most climates, and cedar left unprotected fades, grays and starts to crack within 2–3 years.'),
    ("How soon can a new fence be stained?", 'New cedar typically needs 2–4 weeks of dry weather before stain will soak in properly. We can schedule your staining when the fence is ready.'),
    ("Do you stain fences you didn't build?", 'Yes. We stain new and existing cedar fences. If posts or boards are failing, we\'ll recommend fixing them first so the stain isn\'t wasted on wood that needs replacing.'),
    ("What areas do you stain fences in?", 'Buda, Austin (South, Southwest, Central, East and West Austin), Kyle, Dripping Springs and nearby areas within about 25 miles of Buda.'),
]

CSS_EXTRA = ""
for slug, (cfg, main) in PAGES.items():
    html = "    <main id=\"main-content\">\n" + main + "\n    </main>\n"
    open(f"{S}/{slug}_svc_main.html", "w").write(html)
    out = {k: cfg[k] for k in ["SLUG", "CITY", "CRUMB", "NAV_DESKTOP", "NAV_MOBILE", "TITLE", "DESC", "OG_TITLE", "OG_DESC", "OG_IMAGE", "OG_ALT", "PLACE", "SERVICE_NAME", "SERVICE_TYPE", "CATALOG", "FAQ"]}
    lines = [f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in out.items()]
    offers = [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": cfg["SERVICE_NAME"]}}]
    if slug == "wood-fence-installation": offers = gc["CEDAR_OFFERS"][:2] + [gc["CEDAR_OFFERS"][3]]
    if slug == "gate-installation": offers = [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Walk gate, wood frame (4–5 ft)"}, "price": "150.00", "priceCurrency": "USD"},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Walk gate, welded metal frame (4 ft)"}, "price": "200.00", "priceCurrency": "USD"},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Double drive gate (10 ft, manual)"}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": "450.00", "maxPrice": "600.00", "priceCurrency": "USD"}}]
    if slug == "fence-staining": offers = [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Fence staining with Ready Seal (labor and material)"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "5.00", "priceCurrency": "USD", "unitText": "linear foot per side"}}]
    if slug == "chain-link-fence-installation": offers = [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Galvanized chain link fence installation (4–5 ft)"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "21.00", "maxPrice": "24.00", "priceCurrency": "USD", "unitText": "linear foot"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Black vinyl-coated chain link fence installation (6 ft)"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "32.00", "maxPrice": "35.00", "priceCurrency": "USD", "unitText": "linear foot"}}]
    if slug == "deck-construction": offers = [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Pressure-treated pine deck construction"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "25.00", "priceCurrency": "USD", "unitText": "square foot"}}]
    if slug == "fence-repair": offers = [gc["CEDAR_OFFERS"][2], {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Gate repair and replacement"}}]
    lines += ['SECTION = "services"', f"OFFERS = {json.dumps(offers, ensure_ascii=False)}",
              'AREAS = [{"@type": "City", "name": n} for n in ["Austin", "Buda", "Kyle", "Dripping Springs", "Sunset Valley", "West Lake Hills", "Bee Cave", "Driftwood"]]',
              f'MAIN_FILE = "{S}/{slug}_svc_main.html"', "IMAGES = []"]
    open(f"{S}/cfg_svc_{slug}.py", "w").write("\n".join(lines) + "\n")
    print("wrote", slug)
