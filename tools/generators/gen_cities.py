"""Write <city>_main.html + cfg_<city>.py for Buda, Kyle and Dripping Springs (same section system as Austin)."""
import json
S = "/home/claude/work/gen"

ICON = {
    "money": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>',
    "cal": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/>',
    "doc": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>',
    "home": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/>',
    "tool": '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.42 15.17L17.25 21A2.652 2.652 0 0021 17.25l-5.877-5.877M11.42 15.17l2.496-3.03c.317-.384.74-.626 1.208-.766M11.42 15.17l-4.655 5.653a2.548 2.548 0 11-3.586-3.586l6.837-5.63m5.108-.233c.55-.164 1.163-.188 1.743-.14a4.5 4.5 0 004.486-6.336l-3.276 3.277a3.004 3.004 0 01-2.25-2.25l3.276-3.276a4.5 4.5 0 00-6.336 4.486c.091 1.076-.071 2.264-.904 2.95l-.102.085m-1.745 1.437L5.909 7.5H4.5L2.25 3.75l1.5-1.5L7.5 4.5v1.409l4.26 4.26"/>',
}
SHIELD = '<svg fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/></svg>'
CHECK = '<svg fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>'
DOCI = '<svg fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">' + ICON["doc"] + '</svg>'
PIN = '<svg width="14" height="14" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"/></svg>'

PRICE_ROWS = [("Cedar privacy fence, wood posts", "$30 per linear foot"), ("Cedar privacy fence, steel posts", "$33 per linear foot"),
              ("Board-on-board cedar, steel posts", "$42 per linear foot"), ("Horizontal cedar, steel posts", "$39 per linear foot"),
              ("Walk gate, wood frame (4–5 ft)", "$150"), ("Walk gate, welded metal frame (4 ft)", "About $200"),
              ("Double drive gate (10 ft, manual)", "$450–$600"), ("Fence post replacement", "$175 per post"),
              ("Fence staining (labor + material)", "From $5 per linear foot per side, $550 minimum")]

TRUST = """        <section class="trust-badges" aria-label="Trust badges and credentials">
            <div class="trust-badges-grid">
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">🤝</div><div class="trust-badge-text">Buda Chamber<br>Member</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">✅</div><div class="trust-badge-text">$1M Insured</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">🛡️</div><div class="trust-badge-text">Up to 10-Year<br>Warranty</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">📋</div><div class="trust-badge-text">Permits Pulled<br>for You</div></div>
                <div class="trust-badge-item"><div class="trust-badge-icon" aria-hidden="true">⚡</div><div class="trust-badge-text">Same-Day<br>Completion Available</div></div>
            </div>
        </section>"""

def card(img, alt, h3, p, items, href, link):
    lis = "".join(f'<li><span aria-hidden="true">✓</span> {i}</li>' for i in items)
    return f"""                    <article class="service-card">
                        <img src="/images/{img}" alt="{alt}">
                        <div class="service-card-body">
                            <h3>{h3}</h3>
                            <p>{p}</p>
                            <ul>{lis}</ul>
                            <a href="{href}" class="card-link">{link} <span aria-hidden="true">→</span></a>
                        </div>
                    </article>"""

def build_main(c):
    facts = "\n".join(f"""                    <div class="hero-panel-item">
                        <div class="hero-panel-icon" aria-hidden="true"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24">{ICON[i]}</svg></div>
                        <div><p class="hero-panel-title">{t}</p><p class="hero-panel-desc">{d}</p></div>
                    </div>""" for i, t, d in c["facts"])
    hoods = "\n".join(f"""                    <div class="hood-card"><h3>{h}</h3><p class="hood-places">{pl}</p><p>{t}</p></div>""" for h, pl, t in c["hoods"])
    rules = "\n".join(f"""                    <div class="rule-card"><h3>{h}</h3><p>{t}</p></div>""" for h, t in c["rules"])
    prices = "\n".join(f"                            <tr><td>{a}</td><td>{b}</td></tr>" for a, b in PRICE_ROWS)
    steps = "\n".join(f"""                    <div class="material-card"><span class="material-tag tag-standard">Step {n}</span><div class="material-icon" aria-hidden="true">{e}</div><h3>{h}</h3><p>{t}</p></div>""" for n, (e, h, t) in enumerate(c["steps"], 1))
    res = "\n".join(f"""                    <a href="{u}" class="resource-card"><span class="resource-icon" aria-hidden="true">{e}</span><div><h3>{h}</h3><p>{t}</p></div></a>""" for u, e, h, t in c["resources"])
    extra = c.get("extra_section", "")
    city = c["CITY"]
    return f"""    <main id="main-content">
        <!-- ===== HERO ===== -->
        <section class="hero-bg" aria-label="Buda Fence Company — fence installation and repair in {city}, TX">
            <div class="hero-inner">
                <div>
                    <div class="crumbs" role="navigation" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <a href="/service-areas">Service Areas</a> <span aria-hidden="true">›</span> <span aria-current="page">{city}</span></div>
                    <div class="hero-badge">{PIN} {c["badge"]}</div>
                    <h1 class="hero-h1">{c["h1"]}</h1>
                    <p class="hero-sub">{c["sub"]}</p>
                    <a href="tel:5127107116" class="hero-phone">📞 (512) 710-7116</a>
                    <div><a href="/contact" class="hero-cta">Get Free {city} Estimate →</a></div>
                    <div class="hero-trust" role="list" aria-label="Trust indicators">
                        <span class="hero-trust-item" role="listitem">{SHIELD} $1M Liability Insurance</span>
                        <span class="hero-trust-item" role="listitem">{CHECK} Up to 10-Year Warranty</span>
                        <span class="hero-trust-item" role="listitem">{DOCI} {c["trust3"]}</span>
                    </div>
                </div>
                <div class="hero-panel" aria-labelledby="facts-heading">
                    <h2 id="facts-heading">{city} Fence Quick Facts</h2>
{facts}
                </div>
            </div>
        </section>
{TRUST}

        <section class="city-intro" aria-labelledby="intro-heading">
            <div class="container narrow">
                <h2 id="intro-heading" class="section-heading">{c["intro_h2"]}</h2>
{chr(10).join("                <p>" + p + "</p>" for p in c["intro"])}
            </div>
        </section>

        <section class="services-section" aria-labelledby="services-heading">
            <div class="container">
                <div style="text-align:center;margin-bottom:2rem;">
                    <h2 id="services-heading" class="section-heading">{c["services_h2"]}</h2>
                    <p class="section-sub" style="margin:0 auto;">{c["services_sub"]}</p>
                </div>
                <div class="services-grid">
{chr(10).join(card(*x) for x in c["cards"])}
                </div>
                <div style="text-align:center;margin-top:2rem;"><a href="/services" class="btn btn-primary">All Services, Including Deck Construction →</a></div>
            </div>
        </section>
{extra}
        <section class="city-prices" id="{c['SLUG']}-prices" aria-labelledby="prices-heading">
            <div class="container narrow">
                <h2 id="prices-heading" class="section-heading">How Much Does a Fence Cost in {city}?</h2>
                <p class="section-sub">Our real 2026 prices — the same rates we charge across our whole service area. Your written quote is based on your exact fence line.</p>
                <div class="table-wrap">
                    <table class="price-table">
                        <caption class="sr-only">Buda Fence Company 2026 fence prices for {city}, TX</caption>
                        <thead><tr><th scope="col">Fence or job</th><th scope="col">Price</th></tr></thead>
                        <tbody>
{prices}
                        </tbody>
                    </table>
                </div>
                <p class="note">{c["price_note"]} <a href="/blog/fence-installation-cost-austin">Read the full fence cost guide →</a></p>
            </div>
        </section>

        <section class="areas-section" aria-labelledby="areas-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="areas-heading" class="section-heading">{c["hoods_h2"]}</h2>
                    <p class="section-sub" style="margin:0 auto;">{c["hoods_sub"]}</p>
                </div>
                <div class="hood-grid">
{hoods}
                </div>
                <div class="area-note"><p>{c["nearby"]}</p></div>
            </div>
        </section>

        <section class="city-rules" aria-labelledby="rules-heading">
            <div class="container narrow">
                <h2 id="rules-heading" class="section-heading">{c["rules_h2"]}</h2>
                <p class="section-sub">{c["rules_sub"]}</p>
                <div class="rules-grid">
{rules}
                </div>
                <p class="note">{c["rules_note"]}</p>
            </div>
        </section>

        <section class="materials-section" aria-labelledby="process-heading">
            <div class="container">
                <h2 id="process-heading" class="section-heading">How a {city} Fence Project Works</h2>
                <p class="section-sub">From first call to final walkthrough, the same owner-run crew handles your fence.</p>
                <div class="materials-grid">
{steps}
                </div>
            </div>
        </section>

        <section class="resources-section" aria-labelledby="resources-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="resources-heading" class="section-heading">Planning a Fence in {city}?</h2>
                    <p class="section-sub" style="margin:0 auto;">Guides written by your local contractor — prices, permits, HOAs and materials.</p>
                </div>
                <div class="resources-grid">
{res}
                </div>
            </div>
        </section>

        <section class="faq-section" aria-labelledby="faq-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="faq-heading" class="section-heading">{city} Fence FAQ</h2>
                    <p class="section-sub" style="margin:0 auto;">Straight answers to what {city} homeowners ask us most.</p>
                </div>
                <div class="faq-list">
                    @@FAQ@@
                </div>
            </div>
        </section>

        <section class="cta-section" aria-labelledby="cta-heading">
            <div class="container">
                <h2 id="cta-heading">Get Your Free {city} Fence Estimate</h2>
                <p>{c["cta"]}</p>
                <div class="cta-urgency" role="note"><span aria-hidden="true">⏰</span> Typically booked 3–4 weeks out — smaller jobs can often fit in sooner</div>
                <div class="cta-buttons">
                    <a href="tel:5127107116" class="cta-btn-call"><span aria-hidden="true">📞</span> Call (512) 710-7116</a>
                    <a href="/contact" class="cta-btn-quote">Schedule Free Estimate →</a>
                </div>
            </div>
        </section>
    </main>
"""

STEPS_STD = [("📏", "Free on-site estimate", "We walk and measure your fence line, talk through style, posts and gates, and give you a written quote — usually the same day."),
             ("📋", "Approvals and scheduling", "We check city and HOA rules, pull the permit if your fence needs one, and supply the specs for your HOA form. Then we set your install date."),
             ("🔨", "Install day", "A crew builds about 100 feet a day, so most yards take 1–2 days. Posts are set in concrete, and if we hit rock we drill or jackhammer through it rather than shorten the hole."),
             ("🛡️", "Walkthrough and warranty", "We clean up, walk the finished fence with you and back it with up to a 10-year warranty. If something's wrong because of our work, we fix it free.")]
CEDAR_OFFERS = [
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cedar privacy fence installation"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "30.00", "priceCurrency": "USD", "unitText": "linear foot"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cedar privacy fence with steel posts"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "33.00", "priceCurrency": "USD", "unitText": "linear foot"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Fence post replacement"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "175.00", "priceCurrency": "USD", "unitText": "post"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Fence staining"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "5.00", "priceCurrency": "USD", "unitText": "linear foot per side"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Metal fence installation"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Chain link fence installation"}},
]
COST_FAQ = lambda city: (f"How much does a fence cost in {city}, TX?",
    f'A Western Red Cedar privacy fence from Buda Fence Company costs <strong>$30 per linear foot with wood posts or $33 with steel posts</strong> in {city}. Board-on-board is $42 per foot and horizontal cedar is $39 per foot, both with steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100–$5,250. See the <a href="/blog/fence-installation-cost-austin">full fence cost guide</a>.')
SOON_FAQ = lambda city: (f"How soon can you install a fence in {city}?",
    'We are typically booked about a month out. Smaller projects — 250 linear feet or less — can often be scheduled within 1–2 weeks. A crew builds about 100 feet a day, so most backyard fences take 1–2 days. Call <a href="tel:5127107116">(512) 710-7116</a> to get on the schedule.')

CITIES = {}

# ------------------------------------------------------------------ BUDA
CITIES["buda"] = dict(
    SLUG="buda", CITY="Buda",
    TITLE="Buda Fence Installation, Gates &amp; Staining | Buda Fence Co.",
    DESC="Fence installation in Buda, TX: cedar privacy fences on steel posts, gate replacement, fence staining and repair in Sunfield, Garlic Creek and all of Buda.",
    OG_TITLE="Fence Installation in Buda, TX | Buda Fence Company",
    OG_DESC="Cedar privacy fences on steel posts, gates, staining and repair from Buda's hometown fence crew. Free written estimates.",
    OG_IMAGE="https://budafenceco.com/images/buda-og-image.webp",
    SERVICE_NAME="Fence installation, gates, staining and repair in Buda, TX",
    AREAS=[{"@type": "City", "name": "Buda", "sameAs": "https://en.wikipedia.org/wiki/Buda,_Texas"}] + [{"@type": "Place", "name": n + ", Buda, TX"} for n in ["Sunfield", "Shadow Creek", "Whispering Hollow", "Elm Grove", "Leisurewoods", "Garlic Creek", "Cimarron Park", "Bradfield Village", "Ruby Ranch", "Persimmon"]],
    OFFERS=CEDAR_OFFERS + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Gate installation and replacement"}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": "150.00", "maxPrice": "600.00", "priceCurrency": "USD"}}],
    badge="Buda is our home base &nbsp;·&nbsp; Buda Chamber member",
    h1="Fence Installation in Buda, TX",
    sub="Cedar privacy fences on steel posts, iron and chain link, gate replacement, fence staining and repair — from the crew that lives here. Most Buda yards are installed in 1–2 days.",
    trust3="We Pull Buda Permits",
    facts=[("money", "Cedar privacy from $30 per foot", '$33 per linear foot with steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100–$5,250. <a href="#buda-prices">See all prices</a>.'),
           ("doc", "Buda permits handled", "New or moved fences inside Buda city limits need a city permit. Replacing an existing fence under 7 feet generally doesn't. When yours needs one, we pull it."),
           ("tool", "Gates and staining too", "Walk gates from $150 (welded metal frames about $200), drive gates $450–$600, and Ready Seal staining from $5 per foot per side."),
           ("home", "Your neighbors, not a franchise", "We're based in Buda and members of the Buda Chamber. William, the owner, is on every job.")],
    intro_h2="Buda Fence Installation From Your Hometown Crew",
    intro=["<strong>Buda Fence Company builds, replaces and repairs fences for Buda homeowners — wood, metal and chain link.</strong> Buda is our home base: we've been building fences across Central Texas since 2016, more than 5,000 of them, and we serve every part of town, from Sunfield, Shadow Creek and Whispering Hollow to Elm Grove, Leisurewoods, Garlic Creek and the FM 967 and FM 1626 corridors.",
           "Every wood fence we build uses <strong>Western Red Cedar</strong>, and for most Buda yards we recommend <strong>steel post fence installation</strong> — galvanized steel posts set in concrete. Buda's clay soil holds moisture against wood posts and rots them at the ground line; steel posts keep the fence straight for decades. You get a written quote, usually the same day, and <strong>up to a 10-year warranty</strong>."],
    services_h2="Fence Services in Buda",
    services_sub="New fences, replacements, gates, staining and repairs — one local crew for all of it.",
    cards=[("horizontal-cedar-fence.webp", "Horizontal Western Red Cedar privacy fence with steel posts", "Cedar Privacy Fences", "Privacy, board-on-board and horizontal cedar fences — the most common fence we build in Buda neighborhoods.", ["Western Red Cedar pickets", "Steel posts recommended", "HOA-friendly designs", "Old fence removal quoted"], "/services/wood-fence-installation", "Wood fence installation"),
           ("black-chainlink-double-gate.webp", "Black double drive gate on a chain link fence", "Gate Installation & Replacement", "New walk and drive gates, or replacements for sagging wood gates — welded metal frames hold their shape for the life of the fence.", ["Walk gates from $150", "Welded metal frames ~$200", "Double drive gates $450–$600", "Gate repair & rehang"], "/services/gate-installation", "Gate installation"),
           ("stained-cedar-fence.webp", "Cedar fence stained with Ready Seal", "Fence Staining", "Ready Seal oil-based stain protects cedar from Texas sun and keeps it from graying. We stain new fences and existing ones.", ["From $5 per foot, per side", "$550 minimum", "Ready Seal Natural Cedar", "Recoat every 2–3 years"], "/services/fence-staining", "Fence staining"),
           ("fence-repair-completed.webp", "Completed fence repair with new wood sections", "Fence Repair", "Leaning sections, rotted posts, storm damage and broken pickets — fixed honestly, with repair-or-replace advice that fits the fence.", ["Post replacement, $175 per post", "Discounts on multiple posts", "Storm & tree damage", "Repair vs. replace advice"], "/services/fence-repair", "Buda fence repair")],
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Old fence removal and haul-away, rocky ground and slopes are quoted with your job. Iron and chain link are quoted on site.",
    hoods_h2="Buda Neighborhoods We Serve",
    hoods_sub="From new master-planned communities to older neighborhoods and acreage outside town.",
    hoods=[("Master-planned communities", "Sunfield, Shadow Creek, Persimmon, Carrington Oaks, Whispering Hollow", "HOA neighborhoods with architectural review. We provide the style, height and material details your approval form asks for, and match the community's standard fence where required."),
           ("Established neighborhoods", "Elm Grove, Leisurewoods, Bradfield Village, Garlic Creek, Carpenter Hill, Cimarron Park, Coves of Cimarron", "Many original fences here are reaching the end of their life — leaning lines and rotted posts. We repair what's worth saving and replace the rest on steel posts."),
           ("Rural Buda & acreage", "Ruby Ranch, FM 967, FM 1626, Old Black Colony Rd, Onion Creek area", "Bigger lots and longer runs. Besides cedar and iron, we build pipe, field wire and panel fences for acreage — see our <a href=\"/service-areas/dripping-springs#ranch-fencing\">ranch fencing options</a>.")],
    nearby='<strong>Nearby:</strong> we also build fences in <a href="/service-areas/kyle">Kyle</a>, <a href="/service-areas/austin">Austin</a> and <a href="/service-areas/dripping-springs">Dripping Springs</a>. <a href="/contact">Not sure we cover your street? Ask us →</a>',
    rules_h2="Buda Fence Permits and Rules",
    rules_sub="The City of Buda tightened its fence permit rules in November 2025. Here's the short version — we confirm the details with the city on every job.",
    rules=[("New or moved fence", "Inside Buda city limits, installing a new fence or moving an existing one requires a city permit. The residential permit is $75 plus permit and inspection fees."),
           ("Replacing an existing fence", "Replacing an existing fence under 7 feet is exempt from a permit, according to the city engineer. If we change its location or height, it's treated as a new fence."),
           ("Height limit", "Residential fences over 7 feet can't be built in Buda. Most backyard privacy fences are 6 feet, and many HOAs cap fences at 6 feet."),
           ("HOAs and outside city limits", "HOA approval is separate from the city permit, and often required first. Properties outside city limits aren't covered by the city permit; county rules and deed restrictions apply instead.")],
    rules_note='Source: <a href="https://www.haysfreepress.com/article/25761,buda-city-council-narrows-exemptions-on-construction-permits" rel="noopener" target="_blank">Hays Free Press — Buda City Council narrows exemptions on construction permits</a>. Rules can change, so we confirm with the City of Buda before every permitted job, and <strong>we pull the permit for you</strong>. See our <a href="/blog/hoa-fence-approval-tips">HOA approval tips</a>.',
    steps=STEPS_STD,
    resources=[("/blog/fence-installation-cost-austin", "💰", "Fence Cost Guide (2026)", "Real per-foot prices for cedar styles, gates, staining and posts."),
               ("/blog/how-to-stain-wood-fence", "🖌️", "How to Stain a Wood Fence", "Products, prep and timing for staining in Texas heat."),
               ("/blog/hoa-fence-approval-tips", "🏘️", "HOA Fence Approval Tips", "What to submit so your HOA says yes the first time."),
               ("/blog/fence-repair-vs-replace", "🔧", "Repair or Replace?", "How to tell when a fence is worth fixing."),
               ("/blog/privacy-fence-styles-austin", "🏠", "Privacy Fence Styles", "Board-on-board, horizontal, shadowbox and more."),
               ("/blog/cedar-vs-pine-fence-austin", "🌲", "Cedar vs. Pine Fence", "Why cedar holds up better in Central Texas.")],
    cta="We'll measure your fence line, check your HOA and city permit rules, and hand you a written quote — usually the same day we visit.",
    FAQ=[COST_FAQ("Buda"),
         ("Do I need a permit to build a fence in Buda?", 'Inside Buda city limits, a new fence or a fence being moved needs a city permit ($75 plus permit and inspection fees for residential). Replacing an existing fence under 7 feet is generally exempt, and residential fences over 7 feet aren\'t allowed. <strong>We pull the permit for you</strong> when one is needed.'),
         ("Who replaces fence gates in Buda?", 'Buda Fence Company installs and replaces walk and drive gates in Buda. A wood-frame walk gate is $150, a welded metal frame walk gate is about $200, and a manual 10-foot double drive gate runs $450–$600. Welded metal frames are our recommendation because they don\'t sag.'),
         ("Do you stain fences in Buda?", 'Yes. We stain new and existing cedar fences with Ready Seal Natural Cedar, an oil-based stain made for Texas sun. Staining starts at $5 per linear foot per side of the fence, including labor and material, with a $550 minimum. Plan to recoat every 2–3 years.'),
         ("Do you install steel post fences in Buda?", 'Yes — it\'s what we recommend for most Buda yards. Galvanized steel posts set in concrete add about $3 per linear foot and won\'t rot in Buda\'s clay soil the way wood posts do. We use PostMaster and round galvanized steel posts.'),
         ("Who does fence repair in Buda?", 'We do. We replace rotted and leaning posts ($175 per post, with discounts for several), fix storm and tree damage, replace broken pickets and rehang sagging gates. If replacing the fence makes more sense, we\'ll tell you honestly. See <a href="/services/fence-repair">fence repair</a>.'),
         ("Do you build iron and chain link fences in Buda?", 'Yes. We install wrought iron and aluminum fences, including pool fences, and galvanized or black chain link. Metal and chain link are quoted on site after we measure. See <a href="/services/metal-fence-installation">metal fences</a> and <a href="/services/chain-link-fence-installation">chain link</a>.'),
         SOON_FAQ("Buda")],
)

# ------------------------------------------------------------------ KYLE
CITIES["kyle"] = dict(
    SLUG="kyle", CITY="Kyle",
    TITLE="Kyle, TX Fence Company &amp; Fence Repair | Buda Fence Co.",
    DESC="Kyle, TX fence company for cedar privacy fences on steel posts, iron, chain link and fence repair in Plum Creek, Waterleaf, 6 Creeks and all of Kyle.",
    OG_TITLE="Kyle Fence Company &amp; Fence Repair | Buda Fence Company",
    OG_DESC="Fence installation and repair across Kyle, TX. Written quotes, permits handled, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/kyle-downtown-water-tower.webp",
    SERVICE_NAME="Fence installation and repair in Kyle, TX",
    AREAS=[{"@type": "City", "name": "Kyle", "sameAs": "https://en.wikipedia.org/wiki/Kyle,_Texas"}] + [{"@type": "Place", "name": n + ", Kyle, TX"} for n in ["Plum Creek", "Waterleaf", "Steeplechase", "Amberwood", "6 Creeks", "Anthem", "Crosswinds", "Bunton Creek"]],
    OFFERS=CEDAR_OFFERS,
    badge="About 15 minutes from our Buda base",
    h1="Fence Company in Kyle, TX",
    sub="Fence installation and repair across Kyle — Plum Creek, Waterleaf, 6 Creeks and the FM 150 corridor. Cedar privacy on steel posts, iron and chain link, and repairs from one post to a full fence line.",
    trust3="Kyle Permits Handled",
    facts=[("money", "Cedar privacy from $30 per foot", '$33 per linear foot with steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100–$5,250. <a href="#kyle-prices">See all prices</a>.'),
           ("tool", "Fence repair from $175 a post", "Rotted or leaning posts are replaced for $175 each, with discounts when several are replaced at once."),
           ("doc", "Kyle height rules", "Front-yard fences are limited to 3 feet and side and rear fences to 8 feet. A permit is typically required over 7 feet — we pull it when needed."),
           ("cal", "Installed in one day on most yards", "We're typically booked about a month out; smaller jobs (250 feet or less) can often fit in within 1–2 weeks.")],
    intro_h2="Kyle Fence Installation and Repair, Done Right",
    intro=["<strong>Buda Fence Company is a fence contractor that installs and repairs wood, metal and chain link fences for Kyle homeowners.</strong> We're based in Buda, about 15 minutes up I-35, and we've built more than 5,000 fences across Central Texas since 2016 — including established Kyle neighborhoods like Plum Creek and Waterleaf and newer communities like 6 Creeks and Anthem.",
           "A lot of our Kyle work is <strong>fence repair and replacement</strong>. Many Kyle homes came with builder-installed fences on wood posts, and once those posts rot at the ground line the whole line starts to lean. We fix what's worth fixing, and when a fence is done, we rebuild it in <strong>Western Red Cedar on galvanized steel posts</strong> with up to a 10-year warranty."],
    services_h2="Fence Installation & Repair Services in Kyle",
    services_sub="New fences, replacements, gates and repairs — anywhere in Kyle.",
    cards=[("horizontal-cedar-fence.webp", "Horizontal Western Red Cedar privacy fence with steel posts", "Cedar & Wood Fences", "Cedar privacy, board-on-board and horizontal styles that meet Kyle HOA guidelines, stained with Ready Seal if you want it.", ["Western Red Cedar pickets", "Steel posts recommended", "HOA-friendly designs", "Ready Seal staining"], "/services/wood-fence-installation", "Cedar fence installation"),
           ("black-metal-fence-6ft-tall.webp", "Six-foot black metal fence installed for a Central Texas home", "Metal & Pool Fences", "Wrought iron and aluminum for front yards, pools and open views.", ["Wrought iron & aluminum", "Pool fences & gates", "Flat-top designs", "Powder-coated finish"], "/services/metal-fence-installation", "Metal fence installation"),
           ("black-vinyl-chainlink-backyard.webp", "Black vinyl-coated chain link fence in a backyard", "Chain Link Fences", "Galvanized or black chain link for dogs, kids and property lines — the most affordable fence we build.", ["Galvanized or black", "Walk and drive gates", "Residential & commercial", "Privacy slats available"], "/services/chain-link-fence-installation", "Chain link fence installation"),
           ("fence-repair-completed.webp", "Completed fence repair with new wood sections installed", "Fence Repair in Kyle", "Leaning fences, rotted posts, storm damage, broken pickets and sagging gates — fixed honestly.", ["Post replacement, $175 per post", "Discounts on multiple posts", "Storm & tree damage", "Gate repair & rehang"], "/services/fence-repair", "Kyle fence repair")],
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Old fence removal and haul-away are quoted with your job. Iron and chain link are quoted on site.",
    hoods_h2="Kyle Neighborhoods We Serve",
    hoods_sub="Established neighborhoods, new master-planned communities and acreage around Kyle.",
    hoods=[("Established neighborhoods", "Plum Creek, Amberwood, Steeplechase, Waterleaf, Post Oak, Bunton Creek", "Many original builder fences here are aging out — leaning sections and rotted wood posts. We repair or replace them, usually on steel posts."),
           ("Master-planned communities", "Anthem, 6 Creeks, Crosswinds, Waterstone", "HOA communities with design rules. We match the required style and height and supply the details your HOA approval form asks for."),
           ("Rural Kyle & acreage", "FM 150, FM 2001, Lehman Road", "Longer runs and larger lots. Along with cedar and iron, we build pipe, field wire and panel fences — see our <a href=\"/service-areas/dripping-springs#ranch-fencing\">ranch fencing options</a>.")],
    nearby='<strong>Nearby:</strong> we also build fences in <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/austin">Austin</a> and <a href="/service-areas/dripping-springs">Dripping Springs</a>. <a href="/contact">Not sure we cover your street? Ask us →</a>',
    rules_h2="Kyle Fence Rules: Height, Permits and Easements",
    rules_sub="The short version of the City of Kyle's residential fence rules. We check them, and your HOA's, before every job.",
    rules=[("How tall can a fence be?", "In front yards of one- and two-family homes, fences are limited to <strong>3 feet</strong>. Along side and rear property lines, fences can be up to <strong>8 feet</strong> — though most Kyle HOAs set a lower limit, usually 6 feet."),
           ("When is a permit required?", "The City of Kyle lists <strong>fences over 7 feet</strong> and <strong>swimming pool enclosures</strong> among projects that typically need a permit. When yours does, we pull it."),
           ("Corners and sight lines", "Within 25 feet of a street intersection, fences and other structures over 3 feet tall must be less than 30% solid so drivers can see."),
           ("Utility easements and materials", "Fences can't go in a city utility easement without the city engineer's approval. Barbed wire is generally not allowed on residential fences.")],
    rules_note='Sources: <a href="https://cityofkyle-us.govstack.com/media/sgnfmljo/when_is_a_permit_required_.pdf" rel="noopener" target="_blank">City of Kyle — When is a permit required?</a> and <a href="https://ecode360.com/KY6871" rel="noopener" target="_blank">Kyle City Code, Chapter 54</a>. Always confirm current rules with the City of Kyle Building Department. See our <a href="/blog/hoa-fence-approval-tips">HOA approval tips</a>.',
    steps=STEPS_STD,
    resources=[("/blog/fence-repair-vs-replace", "🔧", "Repair or Replace?", "How to tell when a fence is worth fixing."),
               ("/blog/storm-damage-fence-repair-texas", "🌩️", "Storm-Damaged Fence?", "What to do after a Texas storm takes out your fence."),
               ("/blog/fence-installation-cost-austin", "💰", "Fence Cost Guide (2026)", "Real per-foot prices for cedar styles, gates, staining and posts."),
               ("/blog/hoa-fence-approval-tips", "🏘️", "HOA Fence Approval Tips", "What to submit so your HOA says yes the first time."),
               ("/blog/best-fence-for-dogs-texas", "🐕", "Best Fence for Dogs", "Heights, materials and gates that keep dogs in."),
               ("/blog/fence-maintenance-central-texas", "🛠️", "Fence Maintenance", "Keep your fence standing through Central Texas weather.")],
    cta="We'll measure your fence line, check your HOA and city rules, and hand you a written quote — usually the same day we visit.",
    FAQ=[("Who does fence repair in Kyle, TX?", 'Buda Fence Company repairs fences across Kyle — rotted and leaning posts, storm and tree damage, broken pickets and sagging gates. Post replacement is <strong>$175 per post</strong>, with discounts when several posts are replaced at once. If replacing the fence makes more sense, we\'ll tell you. See <a href="/services/fence-repair">fence repair</a>.'),
         COST_FAQ("Kyle"),
         ("How tall can a fence be in Kyle?", 'Kyle limits front-yard fences at one- and two-family homes to 3 feet. Fences along side and rear property lines can be up to 8 feet. Many Kyle HOAs set a lower limit — usually 6 feet — so we check your HOA\'s rules too.'),
         ("Do I need a permit for a fence in Kyle?", 'The City of Kyle lists fences over 7 feet and swimming pool enclosures among the projects that typically require a permit. Most 6-foot backyard fences don\'t. When your fence needs one, we pull it.'),
         ("Should I repair or replace my Kyle fence?", 'If only a few posts are rotted and the pickets are sound, repair is usually the better value. If posts are failing all along the line or the pickets are gray and split, replacement on steel posts costs less over time. We give you an honest call at the estimate. More in <a href="/blog/fence-repair-vs-replace">repair or replace</a>.'),
         ("Do you work with Kyle HOAs?", 'Yes. Kyle communities like Plum Creek, 6 Creeks and Anthem have design rules for fence style and height. We supply the materials, height and style details your approval form needs and build to the approved plan.'),
         SOON_FAQ("Kyle")],
)

# ------------------------------------------------------------------ DRIPPING SPRINGS
RANCH = """
        <section class="city-rules" id="ranch-fencing" aria-labelledby="ranch-heading">
            <div class="container narrow">
                <h2 id="ranch-heading" class="section-heading">Ranch & Acreage Fencing in Dripping Springs</h2>
                <p class="section-sub">For Hill Country acreage, livestock and wildlife, we build four kinds of ranch fence. Each job is quoted after we walk the line, because terrain, rock and length drive the price.</p>
                <div class="ranch-list">
                    <div class="ranch-item"><h3>Pipe fence</h3><p>Welded pipe posts and rails for entrances, pastures and pens — the strongest, longest-lasting ranch fence, and a clean look along the road.</p></div>
                    <div class="ranch-item"><h3>Game & deer fence</h3><p>Tall high-tensile game fence to keep deer out of gardens and orchards, or to manage wildlife on acreage.</p></div>
                    <div class="ranch-item"><h3>Field fence & wire</h3><p>Field fence, no-climb and goat wire, and barbed wire on T-posts or wood posts — for livestock, property lines and large runs.</p></div>
                    <div class="ranch-item"><h3>Cattle & bull panel</h3><p>Welded panel fences for pens, dog runs and gardens, or framed in wood for a modern Hill Country look.</p></div>
                </div>
                <p class="note">Hill Country ground is rocky. When post holes hit limestone, we <strong>drill or jackhammer</strong> to the proper depth instead of setting posts short. <a href="/contact">Tell us about your property →</a></p>
            </div>
        </section>
"""
CITIES["dripping-springs"] = dict(
    SLUG="dripping-springs", CITY="Dripping Springs",
    TITLE="Fence Company Dripping Springs, TX | Ranch &amp; Home Fencing",
    DESC="Dripping Springs fence company for cedar and iron fences plus pipe, game, field wire and panel ranch fencing in Caliterra, Headwaters, Belterra and Driftwood.",
    OG_TITLE="Dripping Springs Fence Company &amp; Ranch Fencing | Buda Fence Company",
    OG_DESC="Residential and ranch fencing across Dripping Springs and Driftwood. Free written estimates, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/dripping-springs-downtown.jpg",
    SERVICE_NAME="Fence installation and ranch fencing in Dripping Springs, TX",
    AREAS=[{"@type": "City", "name": "Dripping Springs", "sameAs": "https://en.wikipedia.org/wiki/Dripping_Springs,_Texas"}, {"@type": "Place", "name": "Driftwood, TX"}] + [{"@type": "Place", "name": n + ", Dripping Springs, TX"} for n in ["Caliterra", "Headwaters", "Belterra", "Highpointe", "Rim Rock", "Sawyer Ranch"]],
    OFFERS=CEDAR_OFFERS + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ["Pipe fence installation", "Game and deer fence installation", "Field fence and wire fencing", "Cattle and bull panel fencing"]],
    badge="Hill Country homes, ranches &amp; acreage",
    h1="Fence Company in Dripping Springs, TX",
    sub="Cedar privacy, iron and horizontal fences for Hill Country homes — plus pipe, game, field wire and panel fencing for ranches and acreage around Dripping Springs and Driftwood.",
    trust3="Rock Drilling Handled",
    facts=[("money", "Cedar privacy from $30 per foot", '$33 per linear foot with steel posts. Ranch fencing is quoted after we walk the line. <a href="#dripping-springs-prices">See residential prices</a>.'),
           ("tool", "Built for Hill Country rock", "When post holes hit limestone we drill or jackhammer to full depth instead of setting posts short."),
           ("home", "Ranch & acreage fencing", 'Pipe, game and deer, field wire and cattle or bull panel fences. <a href="#ranch-fencing">See ranch options</a>.'),
           ("doc", "HOA and city rules checked", "Caliterra, Headwaters, Belterra and other HOAs have design guidelines — we supply the specs and pull permits when required.")],
    intro_h2="Dripping Springs Fencing for Homes and Acreage",
    intro=["<strong>Buda Fence Company is a fence contractor that builds residential and ranch fences in Dripping Springs and Driftwood.</strong> We've built more than 5,000 fences across Central Texas since 2016, from cedar privacy fences in Caliterra and Headwaters to pipe and wire fencing on acreage along Fitzhugh Road and FM 12.",
           "Hill Country fencing is different: shallow limestone, slopes and long runs. We set posts in concrete at full depth — drilling or jackhammering through rock when we hit it — and recommend <strong>galvanized steel posts</strong> for cedar fences. Every fence comes with a written quote and <strong>up to a 10-year warranty</strong>."],
    services_h2="Fence Services in Dripping Springs",
    services_sub="Residential fences, ranch fencing, gates and repairs across the Dripping Springs area.",
    cards=[("horizontal-cedar-fence.webp", "Horizontal Western Red Cedar privacy fence with steel posts", "Cedar & Horizontal Fences", "Cedar privacy, board-on-board and horizontal styles that suit Hill Country homes and HOA guidelines.", ["Western Red Cedar pickets", "Steel posts recommended", "Stepped for slopes", "Ready Seal staining"], "/services/wood-fence-installation", "Cedar fence installation"),
           ("black-metal-fence-6ft-tall.webp", "Six-foot black metal fence installed for a Central Texas home", "Iron & Pool Fences", "Wrought iron and aluminum keep Hill Country views open while securing pools, yards and pets.", ["Wrought iron & aluminum", "Pool fences & gates", "Keeps views open", "Powder-coated finish"], "/services/metal-fence-installation", "Metal fence installation"),
           ("texas-hill-country.webp", "Texas Hill Country landscape near Dripping Springs", "Ranch & Acreage Fencing", "Pipe, game and deer, field wire and cattle or bull panel fences for livestock, wildlife and property lines.", ["Pipe fence", "Game & deer fence", "Field fence & wire", "Cattle & bull panel"], "#ranch-fencing", "Ranch fencing options"),
           ("fence-repair-completed.webp", "Completed fence repair with new wood sections installed", "Fence Repair", "Storm and tree damage, leaning sections, rotted posts and sagging gates — fixed honestly.", ["Post replacement, $175 per post", "Discounts on multiple posts", "Storm & tree damage", "Gate repair & rehang"], "/services/fence-repair", "Fence repair")],
    extra_section=RANCH,
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Rock, slopes and old fence removal are quoted with your job. Ranch fencing, iron and chain link are quoted on site.",
    hoods_h2="Dripping Springs Communities We Serve",
    hoods_sub="Master-planned neighborhoods, established homes and Hill Country acreage.",
    hoods=[("Master-planned communities", "Caliterra, Headwaters, Belterra, Highpointe", "HOA communities with design guidelines for fence style, height and stain color. We supply the details your approval form asks for and build to the approved plan."),
           ("Established neighborhoods", "Rim Rock, Sawyer Ranch, Arrowhead Ranch, Mercer Street area", "Older fences here are often ready for replacement. On rocky lots we drill or jackhammer post holes so the new fence is set right."),
           ("Ranch & acreage", "Hamilton Pool Rd, Fitzhugh Rd, FM 12, FM 150, FM 165, Driftwood", 'Pipe, game, field wire and panel fencing for livestock, wildlife and long property lines. <a href="#ranch-fencing">See ranch fencing</a>.')],
    nearby='<strong>Nearby:</strong> we also build fences in <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/kyle">Kyle</a> and <a href="/service-areas/austin">Austin</a>, including Bee Cave and Lakeway. <a href="/contact">Not sure we cover your property? Ask us →</a>',
    rules_h2="Dripping Springs Fence Rules and HOAs",
    rules_sub="Which rules apply depends on where your property sits. We sort that out before we build.",
    rules=[("Inside city limits", "Building work inside Dripping Springs city limits is reviewed by the city's Building Department, which may also refer projects for exterior design review."),
           ("ETJ subdivisions", "Some subdivisions outside city limits, in the city's extraterritorial jurisdiction, follow the city's building codes under development agreements."),
           ("HOA design guidelines", "Caliterra, Headwaters, Belterra and other communities set their own fence styles, heights and colors. HOA approval usually comes before anything else."),
           ("Acreage in the county", "Rural properties in unincorporated Hays or Travis County mostly answer to deed restrictions rather than city fence rules. We check yours before we quote.")],
    rules_note='Source: <a href="https://www.drippingspringstx.gov/building-department" rel="noopener" target="_blank">City of Dripping Springs Building Department</a>. Contact the city at (512) 858-4725 to confirm requirements for your address. When a permit is required, <strong>we pull it</strong>. See our <a href="/blog/hoa-fence-approval-tips">HOA approval tips</a>.',
    steps=STEPS_STD,
    resources=[("/blog/fence-installation-cost-austin", "💰", "Fence Cost Guide (2026)", "Real per-foot prices for cedar styles, gates, staining and posts."),
               ("/blog/wood-vs-metal-fence-austin", "⚖️", "Wood vs. Metal Fence", "Which keeps the view, which keeps privacy, and what each costs."),
               ("/blog/metal-fence-styles-guide", "🏛️", "Metal Fence Styles", "Iron and aluminum styles for Hill Country homes."),
               ("/blog/hoa-fence-approval-tips", "🏘️", "HOA Fence Approval Tips", "What to submit so your HOA says yes the first time."),
               ("/blog/storm-damage-fence-repair-texas", "🌩️", "Storm-Damaged Fence?", "What to do after a Texas storm takes out your fence."),
               ("/blog/fence-maintenance-central-texas", "🛠️", "Fence Maintenance", "Keep your fence standing through Hill Country weather.")],
    cta="We'll walk your fence line, check your HOA and local rules, and give you a written quote — for a backyard or a whole ranch.",
    FAQ=[COST_FAQ("Dripping Springs"),
         ("Do you build ranch fencing near Dripping Springs?", 'Yes. We build <strong>pipe fence, game and deer fence, field fence and wire</strong> (including no-climb, goat and barbed wire on T-posts or wood posts), and <strong>cattle and bull panel</strong> fences on acreage around Dripping Springs and Driftwood. Ranch fencing is quoted after we walk the line.'),
         ("What's the best fence to keep deer out?", 'A tall high-tensile game fence is the dependable way to keep deer out of a garden, orchard or yard in the Hill Country. Deer clear standard 4–6 foot fences easily. We\'ll recommend the height and layout for your property at the estimate.'),
         ("Can you build a fence on rocky Hill Country ground?", 'Yes. Much of Dripping Springs has limestone just below the surface. When we hit rock, we <strong>drill or jackhammer</strong> the post holes to the proper depth and set posts in concrete, rather than shortening the hole. Rock and slopes are accounted for in your written quote.'),
         ("Do I need a permit for a fence in Dripping Springs?", 'It depends on where the property is. Inside city limits and in some ETJ subdivisions, the city\'s building rules apply; many HOAs require their own approval; rural county acreage usually follows deed restrictions instead. We check which rules apply to your address and pull a permit when one is required.'),
         ("Do you serve Driftwood?", 'Yes. We build residential and ranch fences in Driftwood and along FM 150 and FM 1826, as well as Dripping Springs, Buda and Kyle.'),
         ("Wood or metal for a Hill Country home?", 'Cedar gives privacy and a warm look; iron or aluminum keeps the view open and needs almost no upkeep. Many Dripping Springs homes use metal facing the view and cedar along the sides. See <a href="/blog/wood-vs-metal-fence-austin">wood vs. metal</a>.'),
         SOON_FAQ("Dripping Springs")],
)

for slug, c in CITIES.items():
    open(f"{S}/{slug}_main.html", "w").write(build_main(c))
    cfg = {k: c[k] for k in ["SLUG", "CITY", "TITLE", "DESC", "OG_TITLE", "OG_DESC", "OG_IMAGE", "SERVICE_NAME", "AREAS", "OFFERS", "FAQ"]}
    lines = [f"{k} = {json.dumps(v, ensure_ascii=False)}" if k != "FAQ" else "FAQ = " + json.dumps(v, ensure_ascii=False) for k, v in cfg.items()]
    lines.append(f'MAIN_FILE = "{S}/{slug}_main.html"')
    lines.append("IMAGES = []")
    open(f"{S}/cfg_{slug}.py", "w").write("\n".join(lines) + "\n")
    print("wrote", slug)
