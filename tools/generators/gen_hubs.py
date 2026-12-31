"""Services hub (/services) and Service Areas hub (/service-areas) on the homepage template."""
import json
S = "/home/claude/work/gen"
src = open(f"{S}/gen_services.py").read()
g = {}
exec(src[:src.index("PAGES = {}")], g)
ICON, TRUST, card, SHIELD, CHECK, DOCI, PIN = g["ICON"], g["TRUST"], g["card"], g["SHIELD"], g["CHECK"], g["DOCI"], g["PIN"]
intro, cards, boxes, table, steps, areas, reviews, resources, faq_cta = (g[k] for k in
    "intro cards boxes table steps areas reviews resources faq_cta".split())
Q, RES, AREAS_STD, PRICE_ROWS = g["Q"], g["RES_DEFAULT"], g["AREAS_STD"], g["gc"]["PRICE_ROWS"]


def hero(crumb, badge, h1, sub, trust3, facts_h2, facts, aria):
    f = "\n".join(f"""                    <div class="hero-panel-item">
                        <div class="hero-panel-icon" aria-hidden="true"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24">{ICON[i]}</svg></div>
                        <div><p class="hero-panel-title">{t}</p><p class="hero-panel-desc">{d}</p></div>
                    </div>""" for i, t, d in facts)
    return f"""        <section class="hero-bg" aria-label="{aria}">
            <div class="hero-inner">
                <div>
                    <div class="crumbs" role="navigation" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <span aria-current="page">{crumb}</span></div>
                    <div class="hero-badge">{PIN} {badge}</div>
                    <h1 class="hero-h1">{h1}</h1>
                    <p class="hero-sub">{sub}</p>
                    <a href="tel:5127107116" class="hero-phone">📞 (512) 710-7116</a>
                    <div><a href="/contact" class="hero-cta">Get Free Estimate →</a></div>
                    <div class="hero-trust" role="list" aria-label="Trust indicators">
                        <span class="hero-trust-item" role="listitem">{SHIELD} $1M Liability Insurance</span>
                        <span class="hero-trust-item" role="listitem">{CHECK} Up to 10-Year Warranty</span>
                        <span class="hero-trust-item" role="listitem">{DOCI} {trust3}</span>
                    </div>
                </div>
                <div class="hero-panel" aria-labelledby="facts-heading">
                    <h2 id="facts-heading">{facts_h2}</h2>
{f}
                </div>
            </div>
        </section>
{TRUST}"""


def compare(h2, sub, head, rows, note):
    th = "".join(f'<th scope="col">{x}</th>' for x in head)
    tr = "\n".join("                            <tr>" + "".join((f'<th scope="row">{c}</th>' if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f"""
        <section class="city-rules" aria-labelledby="compare-heading">
            <div class="container narrow">
                <h2 id="compare-heading" class="section-heading">{h2}</h2>
                <p class="section-sub">{sub}</p>
                <div class="table-wrap">
                    <table class="price-table compare-table">
                        <thead><tr>{th}</tr></thead>
                        <tbody>
{tr}
                        </tbody>
                    </table>
                </div>
                <p class="note">{note}</p>
            </div>
        </section>"""


def write(name, cfg, main):
    open(f"{S}/{name}_hub_main.html", "w").write('    <main id="main-content">\n' + main + "\n    </main>\n")
    cfg["MAIN_FILE"] = f"{S}/{name}_hub_main.html"
    open(f"{S}/cfg_hub_{name}.py", "w").write("\n".join(f"{k} = {v!r}" if isinstance(v, bool) else f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in cfg.items()) + "\n")
    print("wrote", name)


AREA_CITIES = [{"@type": "City", "name": n} for n in ["Buda", "Austin", "Kyle", "Dripping Springs", "Sunset Valley", "West Lake Hills",
                                                     "Rollingwood", "Bee Cave", "Lakeway", "Driftwood", "San Marcos", "Wimberley"]]

# ================================================================ SERVICES HUB
SVC = [
    ("/services/wood-fence-installation", "Wood fence installation", "Cedar privacy, board-on-board and horizontal fences"),
    ("/services/metal-fence-installation", "Metal fence installation", "Wrought iron, steel and aluminum fences and gates"),
    ("/services/chain-link-fence-installation", "Chain link fence installation", "Galvanized and black vinyl-coated chain link"),
    ("/services/fence-repair", "Fence repair", "Post replacement, gates, storm damage and leaning fences"),
    ("/services/gate-installation", "Gate installation and repair", "Walk gates, double drive gates and sagging gate repair"),
    ("/services/fence-staining", "Fence staining", "Ready Seal oil-based stain for new and existing cedar fences"),
    ("/services/deck-construction", "Deck construction", "Custom decks for Central Texas backyards"),
]
itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "Buda Fence Company services",
            "itemListElement": [{"@type": "ListItem", "position": i, "item": {"@type": "Service", "name": n, "description": d,
                                 "url": "https://budafenceco.com" + u, "provider": {"@id": "https://budafenceco.com/#organization"}}}
                                for i, (u, n, d) in enumerate(SVC, 1)]}

main = "".join([
    hero("Services", "Fence installation, repair &amp; decks since 2016",
         "Fencing Services in Buda, Austin &amp; Central Texas",
         "Cedar wood, wrought iron, aluminum and chain link fences, custom gates, staining, ranch fencing, fence repair and decks — built by one owner-run crew from our Buda base.",
         "Owner on Every Job", "What It Costs",
         [("money", "Cedar privacy from $30 per foot", '$33 per foot on galvanized steel posts. <a href="#service-prices">All prices</a>.'),
          ("tool", "Fence repair from $175 per post", "Most small and medium repairs finished within 48 hours."),
          ("cal", "Most fences in one day", "Backyards under about 100 linear feet are usually done start to finish in a day."),
          ("doc", "We pull the permit", "When your city requires one, permits are part of the job.")],
         "Fence installation and repair services from Buda Fence Company"),
    intro("What Buda Fence Company Does", [
        "<strong>Buda Fence Company installs and repairs residential and commercial fences across Buda, Austin, Kyle and Dripping Springs.</strong> Our core services are wood (Western Red Cedar) fence installation, wrought iron and aluminum fence installation, chain link fencing, custom gates, fence staining, ranch fencing, fence repair and deck construction.",
        "Every fence is built by the same owner-run crew — William Espich is on every job — and every installation comes with up to a 10-year warranty and $1M liability insurance. Cedar is our standard wood (pressure-treated pine on request), and we recommend galvanized steel posts on every wood fence because wood posts rot in Central Texas clay.",
    ]),
    cards("services-heading", "Fence &amp; Deck Services", "Pick a service to see styles, prices, photos and answers to common questions.", [
        ("cedar-fence.webp", "Western Red Cedar privacy fence on steel posts", "Wood Fence Installation", "Western Red Cedar privacy, board-on-board and horizontal fences — our most popular build.", ["From $30 per linear foot", "Steel posts +$3 per foot", "One-day installs"], "/services/wood-fence-installation", "Wood fence options"),
        ("metal-fence.webp", "Black wrought iron style metal fence", "Metal &amp; Iron Fences", "Wrought iron, steel and aluminum fences for pools, front yards and slopes, plus welded metal gates.", ["Iron, steel &amp; aluminum", "Rackable panels for slopes", "Pool fences"], "/services/metal-fence-installation", "Metal fence options"),
        ("chain-link-fence.webp", "Galvanized chain link fence", "Chain Link Fences", "Galvanized or black vinyl-coated chain link for backyards, dogs, commercial lots and enclosures.", ["Galvanized from about $21 per foot", "6 ft black about $32–$35 per foot", "Residential &amp; commercial"], "/services/chain-link-fence-installation", "Chain link options"),
        ("leaning-fence-section.webp", "Leaning wood fence section needing post replacement", "Fence Repair", "Rotted or broken posts, leaning lines, storm damage and sagging gates on any fence — including ones we didn't build.", ["$175 per post", "Most repairs within 48 hours", "Honest repair-or-replace advice"], "/services/fence-repair", "Fence repair"),
        ("black-metal-gate.webp", "Black welded metal gate on a privacy fence", "Gates", "Walk gates and double drive gates in wood, metal and chain link. Welded metal frames don't sag the way wood frames do.", ["Wood-frame walk gate $150", "Welded metal frame about $200", "Double drive gate $450–$600"], "/services/gate-installation", "Gate installation"),
        ("stained-cedar-fence.webp", "Stained cedar privacy fence", "Fence Staining", "Ready Seal oil-based stain protects cedar from Texas sun and keeps it from graying. New fences and existing ones.", ["From $5 per foot, per side", "$550 minimum", "Recoat every 2–3 years"], "/services/fence-staining", "Fence staining"),
        ("ranch-style-fence.webp", "Field wire ranch fence on wood posts", "Ranch &amp; Acreage Fencing", "Pipe fence, game and deer fence, field fence and wire, and cattle or bull panel for Hill Country acreage.", ["Pipe fence", "Game &amp; deer fence", "Field wire &amp; panels"], "/service-areas/dripping-springs#ranch-fencing", "Ranch fencing"),
        ("deck-builder-austin-07.webp", "Custom wood deck built in Austin", "Deck Construction", "Cedar and pine decks with stairs, railings and pergolas for Austin, Buda and Kyle backyards.", ["Basic pine decks from $25 per sq ft", "Railings, stairs &amp; pergolas", "up to a 10-year warranty"], "/services/deck-construction", "Deck construction"),
    ]),
    table("prices-heading", "service-prices", "2026 Prices at a Glance", "Same prices in Buda, Austin, Kyle and Dripping Springs.", PRICE_ROWS + [("Galvanized chain link, 4–5 ft", "About $21–$24 per linear foot"), ("Black vinyl chain link, 6 ft", "About $32–$35 per linear foot"), ("Basic pressure-treated pine deck", "From $25 per square foot")],
          '<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Metal and ranch fencing, rock, slopes and old-fence removal are quoted with your job. See the <a href="/blog/fence-installation-cost-austin">full 2026 cost guide</a>.'),
    compare("Which Fence Is Right for You?", "A quick comparison of the fences we build most.",
            ["Fence", "Best for", "Privacy", "Upkeep"],
            [['<a href="/services/wood-fence-installation">Cedar wood</a>', "Backyard privacy, HOAs, a warm natural look", "Full", "Stain every 2–3 years"],
             ['<a href="/services/metal-fence-installation">Iron &amp; aluminum</a>', "Pools, front yards, views, slopes", "Open", "Very low"],
             ['<a href="/services/chain-link-fence-installation">Chain link</a>', "Dogs, long runs, commercial, budget", "Open (slats add screening)", "Very low"],
             ['<a href="/service-areas/dripping-springs#ranch-fencing">Ranch fencing</a>', "Livestock, deer, acreage lines", "Open", "Low"]],
            'Still deciding? Read <a href="/blog/wood-vs-metal-fence-austin">wood vs. metal fences</a> or <a href="/blog/best-fence-for-dogs-texas">the best fence for dogs</a>, or ask William during your free estimate.'),
    steps("How Every Project Works", [
        ("📏", "Free estimate", "We walk your property, measure the line and give you a written quote — usually the same day."),
        ("📋", "Permits &amp; utilities", "We pull the permit when your city requires one and have underground utilities marked before we dig."),
        ("🔩", "Build day", "Posts set in concrete — drilled or jackhammered through rock when needed — then the fence, gates and hardware."),
        ("🛡️", "Walkthrough &amp; warranty", "We clean up, walk the finished job with you and back it with up to a 10-year warranty."),
    ]),
    areas("Where We Work", "Every service is available across these areas — about 25 miles around Buda.", AREAS_STD("Fence installation and repair")),
    reviews("What Customers Say", [Q["nathan"], Q["thomas"], Q["jeremiah"], Q["barry"]]),
    resources("Fence Planning Guides", [RES[k] for k in ["cost", "woodmetal", "cedarpine", "styles", "hoa", "repairreplace"]]),
    faq_cta("Fencing Services FAQ", "Get Your Free Estimate", "Tell us what you're planning — fence, gate, repair, staining or a deck — and we'll give you a written quote, usually the same day we visit."),
])
FAQ = [
    ("What fencing services does Buda Fence Company offer?", 'Wood (cedar) fence installation, wrought iron and aluminum fence installation, chain link fencing, custom gates, fence staining, ranch fencing (pipe, game and deer, field wire, cattle and bull panel), fence repair and deck construction.'),
    ("What areas do you serve?", 'We\'re based in Buda and work within about 25 miles: <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/austin">Austin</a> (South, Southwest, Central, East and West Austin, Sunset Valley, Westlake, Rollingwood, Bee Cave and Lakeway), <a href="/service-areas/kyle">Kyle</a>, <a href="/service-areas/dripping-springs">Dripping Springs</a>, Driftwood, San Marcos and Wimberley.'),
    ("How much does a new fence cost?", 'A Western Red Cedar privacy fence is <strong>$30 per linear foot with wood posts or $33 with steel posts</strong>; board-on-board is $42 and horizontal cedar $39 per foot on steel posts. Chain link runs about $21–$24 per foot galvanized and $32–$35 for 6-foot black vinyl, and basic pine decks start at $25 per square foot. Metal and ranch fences are quoted on site for free. See the <a href="#service-prices">price table</a>.'),
    ("Do you build pine fences?", 'Western Red Cedar is our recommended picket because it resists rot and insects and stays straighter. We build pressure-treated pine on request, and Sugi cedar is our lower-cost cedar option.'),
    ("Do you remove the old fence?", 'Yes. We tear out and haul away your old fence; removal is quoted per job based on length and material.'),
    ("Do you handle permits?", 'Yes. When your city requires a permit for the fence, we pull it. See the rules for <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/kyle">Kyle</a> and <a href="/service-areas/austin">Austin</a>.'),
    ("Do you rent temporary fencing?", 'No. We build permanent fences, gates and decks, and we repair existing fences. We don\'t rent temporary or construction fencing.'),
    ("What warranty do you offer?", 'Every installation comes with up to a 10-year warranty. If something isn\'t right because of our work, we come back and fix it at no charge.'),
]
write("services", dict(SLUG="services", CITY="Fence Services", SECTION="services", HUB=True, CRUMB="Services",
    TITLE="Fencing Services in Buda &amp; Austin, TX | Buda Fence Company",
    DESC="Cedar, iron, aluminum and chain link fence installation, gates, staining, ranch fencing, repair and decks in Buda, Austin, Kyle and Dripping Springs.",
    OG_TITLE="Fencing Services in Buda & Austin, TX | Buda Fence Company",
    OG_DESC="Fence installation, gates, staining, repair and decks from a family-owned Buda fence company. Free written estimates.",
    OG_IMAGE="https://budafenceco.com/images/hero-section-1440.webp", OG_ALT="Cedar privacy fence built by Buda Fence Company",
    PLACE="Buda", SERVICE_NAME="Fencing services", CATALOG="Fencing services", OFFERS=[], AREAS=AREA_CITIES, IMAGES=[],
    EXTRA_SCHEMA=[itemlist], FAQ=FAQ), main)

# ================================================================ SERVICE AREAS HUB
CITY_CARDS = [
    ("/service-areas/buda", "Buda, TX", "Our home base — Sunfield, Shadow Creek, Whispering Hollow, Elm Grove, Leisurewoods, Garlic Creek",
     "Fence installation, gates and staining in every Buda neighborhood. New or moved fences inside city limits need a Buda permit — we pull it."),
    ("/service-areas/austin", "Austin, TX", "South, Southwest, Central &amp; East Austin, Sunset Valley, Westlake, Bee Cave, Lakeway",
     "From Circle C and Shady Hollow to Travis Heights and Mueller. We build to Austin's Safe Fencing rules and drill or jackhammer through West Austin limestone."),
    ("/service-areas/kyle", "Kyle, TX", "Plum Creek, Waterleaf, Steeplechase, Anthem, 6 Creeks, Crosswinds",
     "Fence repair and replacement for aging builder fences, plus new fences to Kyle height rules and HOA guidelines."),
    ("/service-areas/dripping-springs", "Dripping Springs, TX", "Caliterra, Headwaters, Belterra, Rim Rock, Driftwood",
     "Hill Country homes and acreage — cedar and iron for homes, plus pipe, game, field wire and panel ranch fencing."),
]
area_list = {"@context": "https://schema.org", "@type": "ItemList", "name": "Buda Fence Company service areas",
             "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "url": "https://budafenceco.com" + u}
                                 for i, (u, n, _, _) in enumerate(CITY_CARDS, 1)]}

def city_grid():
    body = "\n".join(f'                    <div class="hood-card"><h3><a href="{u}" style="color:inherit;">{h}</a></h3><p class="hood-places">{pl}</p><p>{t}</p><p style="margin-top:.75rem;"><a href="{u}" class="card-link" style="color:#dc2626;font-weight:600;">Fences in {h.split(",")[0]} →</a></p></div>' for u, h, pl, t in CITY_CARDS)
    return f"""
        <section class="areas-section" aria-labelledby="areas-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="areas-heading" class="section-heading">Our Main Service Areas</h2>
                    <p class="section-sub" style="margin:0 auto;">Each city page has local prices, permit rules, neighborhoods and recent projects.</p>
                </div>
                <div class="hood-grid hood-grid-4">
{body}
                </div>
            </div>
        </section>"""

RULES = [
    ("Buda", "Inside city limits, a new or moved fence needs a city permit; replacing an existing fence under 7 feet in place is exempt. Fences over 7 feet aren't allowed. <a href=\"/service-areas/buda\">Buda rules</a>"),
    ("Austin", "6 feet along property lines (7 feet where grade changes). Permits for fences over 7 feet, in a floodplain, or over 6 feet along a street. Safe Fencing rules apply. <a href=\"/service-areas/austin\">Austin rules</a>"),
    ("Kyle", "Front-yard fences limited to 3 feet; side and rear up to 8 feet, though most HOAs cap at 6. Permits for fences over 7 feet and pool enclosures. <a href=\"/service-areas/kyle\">Kyle rules</a>"),
    ("Dripping Springs", "City, ETJ, HOA or county — the rules depend on where your property sits. HOA approval usually comes first. <a href=\"/service-areas/dripping-springs\">Dripping Springs rules</a>"),
]

main2 = "".join([
    hero("Service Areas", "About 25 miles around Buda, TX",
         "Fence Company Serving Buda, Austin, Kyle &amp; Dripping Springs",
         "One owner-run crew based in Buda, building and repairing fences across Hays County and Austin. Same prices and the same warranty of up to 10 years everywhere we work.",
         "Permits Pulled for You", "Where We Build",
         [("home", "Based in Buda", "Buda, TX 78610 — we serve about 25 miles in every direction."),
          ("tool", "Austin, minus the north", "South, Southwest, Central, East and West Austin. We don't work in North Austin."),
          ("money", "Same prices everywhere", 'Cedar privacy from $30 per foot in every city we serve. <a href="/services#service-prices">Prices</a>.'),
          ("doc", "Local rules handled", "We check city and HOA rules and pull the permit when one is required.")],
         "Areas served by Buda Fence Company"),
    intro("Where Buda Fence Company Works", [
        "<strong>Buda Fence Company serves homes and businesses within about 25 miles of Buda, Texas</strong> — Buda, Austin, Kyle and Dripping Springs, plus Sunset Valley, West Lake Hills, Rollingwood, Bee Cave, Lakeway, Driftwood, San Marcos and Wimberley.",
        "Every job gets the same crew, the same pricing and the same warranty of up to 10 years, whether it's a Sunfield backyard or a ranch line off FM 150. What changes from town to town is the ground and the rules: Austin's Safe Fencing code, Buda's permit rules, Kyle's front-yard height limit, and HOA design guidelines across master-planned communities. We check all of it before we build.",
    ]),
    city_grid(),
    boxes("more-heading", "Also Serving", "Nearby communities we work in regularly. Not sure we cover your address? <a href=\"/contact\" style=\"color:#dc2626;font-weight:600;\">Ask us</a>.", [
        ("Austin-area cities", "Sunset Valley, West Lake Hills, Rollingwood, Bee Cave and Lakeway — each sets its own fence rules, and we check them before we quote."),
        ("South &amp; Southwest Austin", "Circle C, Shady Hollow, Southpark Meadows, Manchaca, Onion Creek, Oak Hill and Travis Country."),
        ("Hays County", "Driftwood, Mountain City, Niederwald, Wimberley, Woodcreek and San Marcos."),
        ("Acreage &amp; rural roads", "FM 967, FM 1626, FM 150, Hamilton Pool Rd and Fitzhugh Rd — ranch fencing, long runs and gates."),
    ], bg="city-prices"),
    compare("Fence Rules by City", "The short version. Each city page links to the official source.", ["City", "Key rules"],
            [[f'<a href="/service-areas/{c.lower().replace(" ", "-")}">{c}</a>', t] for c, t in RULES],
            "Rules change, so we confirm with the city before every permitted job. HOA approval is separate and often required first — see our <a href=\"/blog/hoa-fence-approval-tips\">HOA approval tips</a>."),
    cards("services-heading", "Services Available in Every Area", "The same services and prices in every city we serve.", [
        ("cedar-fence.webp", "Western Red Cedar privacy fence on steel posts", "Wood Fences", "Cedar privacy, board-on-board and horizontal fences on steel posts.", ["From $30 per foot", "Steel posts +$3/ft"], "/services/wood-fence-installation", "Wood fences"),
        ("metal-fence.webp", "Black wrought iron style metal fence", "Metal &amp; Iron Fences", "Iron, steel and aluminum fences and welded gates.", ["Pool fences", "Slopes &amp; retaining walls"], "/services/metal-fence-installation", "Metal fences"),
        ("chain-link-fence.webp", "Galvanized chain link fence", "Chain Link", "Galvanized and black vinyl-coated chain link, 4 to 10 feet.", ["Residential &amp; commercial", "Privacy slats"], "/services/chain-link-fence-installation", "Chain link"),
        ("leaning-fence-section.webp", "Leaning wood fence section needing repair", "Fence Repair", "Posts, gates, storm damage and leaning lines.", ["$175 per post", "Most within 48 hours"], "/services/fence-repair", "Fence repair"),
    ], button=("/services", "See all services →")),
    reviews("What Customers Say", [Q["thomas"], Q["nathan"]]),
    faq_cta("Service Area FAQ", "Is Your Property in Our Area?", "Call or send your address and we'll confirm — and schedule a free written estimate."),
])
FAQ2 = [
    ("What areas does Buda Fence Company serve?", 'We serve about 25 miles around Buda, TX: <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/austin">Austin</a>, <a href="/service-areas/kyle">Kyle</a> and <a href="/service-areas/dripping-springs">Dripping Springs</a>, plus Sunset Valley, West Lake Hills, Rollingwood, Bee Cave, Lakeway, Driftwood, San Marcos and Wimberley.'),
    ("Do you work in North Austin?", 'No. In Austin we work in South, Southwest, Central, East and West Austin, including Sunset Valley, Westlake, Rollingwood, Bee Cave and Lakeway.'),
    ("Are prices different in Austin than in Buda?", 'No. Our prices are the same in every city we serve — for example, cedar privacy fencing is $30 per linear foot with wood posts or $33 with steel posts. Rock, slopes and old-fence removal are quoted per job.'),
    ("Do you pull fence permits in every city?", 'Yes. When the city requires a permit for your fence, we pull it. Rules differ: Buda requires permits for new or moved fences inside city limits, Austin for fences over 7 feet or in a floodplain, and Kyle for fences over 7 feet and pool enclosures.'),
    ("Can you build on rocky Hill Country ground?", 'Yes. In West Austin, Dripping Springs and other rocky areas we drill or jackhammer post holes so posts are set properly in concrete.'),
    ("Where is Buda Fence Company located?", 'We are based in Buda, TX 78610 and come to you. Call <a href="tel:5127107116">(512) 710-7116</a> to schedule a free estimate at your property.'),
]
write("service-areas", dict(SLUG="index", CITY="Service Areas", SECTION="service-areas", HUB=True, CRUMB="Service Areas",
    TITLE="Fence Company Near Buda, Austin &amp; Kyle, TX | Service Areas",
    DESC="Buda Fence Company serves about 25 miles around Buda: Austin, Kyle, Dripping Springs, Sunset Valley, Westlake, Bee Cave and more. Same prices everywhere.",
    OG_TITLE="Fence Company Near Buda, Austin & Kyle, TX | Service Areas",
    OG_DESC="Fence installation and repair about 25 miles around Buda, TX — Austin, Kyle, Dripping Springs and nearby cities.",
    OG_IMAGE="https://budafenceco.com/images/hero-section-1440.webp", OG_ALT="Fence built by Buda Fence Company in Central Texas",
    PLACE="Buda", SERVICE_NAME="Fence installation", OFFERS=[], AREAS=AREA_CITIES, IMAGES=[],
    EXTRA_SCHEMA=[area_list], FAQ=FAQ2), main2)
