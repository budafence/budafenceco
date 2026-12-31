"""Build San Marcos, New Braunfels and Wimberley city pages with the same system as gen_cities.py."""
import json
S = "/home/claude/work/gen"
src = open(f"{S}/gen_cities.py").read()
exec(src[:src.index("CITIES = {}")])   # helpers: build_main, STEPS_STD, CEDAR_OFFERS, COST_FAQ, SOON_FAQ ...
CITIES = {}
CARD_CEDAR = ("horizontal-cedar-fence.webp", "Horizontal Western Red Cedar privacy fence with steel posts", "Cedar & Wood Fences", "Cedar privacy, board-on-board and horizontal styles, built to city and HOA rules and stained with Ready Seal if you want it.", ["Western Red Cedar pickets", "Steel posts recommended", "HOA-friendly designs", "Ready Seal staining"], "/services/wood-fence-installation", "Cedar fence installation")
CARD_METAL = ("black-metal-fence-6ft-tall.webp", "Six-foot black metal fence installed for a Central Texas home", "Iron, Aluminum & Pool Fences", "Wrought iron and aluminum for front yards, pools and open views.", ["Wrought iron & aluminum", "Pool fences & gates", "Open front-yard designs", "Powder-coated finish"], "/services/metal-fence-installation", "Metal fence installation")
CARD_CHAIN = ("black-vinyl-chainlink-backyard.webp", "Black vinyl-coated chain link fence in a backyard", "Chain Link Fences", "Galvanized or black chain link for dogs, kids and property lines, the most affordable fence we build.", ["Galvanized or black", "Walk and drive gates", "Residential & commercial", "Privacy slats available"], "/services/chain-link-fence-installation", "Chain link fence installation")
CARD_RANCH = ("texas-hill-country.webp", "Texas Hill Country landscape with acreage", "Ranch & Acreage Fencing", "Pipe, game and deer, field wire and cattle or bull panel fences, priced per project after we walk the land.", ["Pipe fence", "Game & deer fence", "Field fence & wire", "Cattle & bull panel"], "/service-areas/dripping-springs#ranch-fencing", "Ranch fencing options")
def card_repair(city): return ("fence-repair-completed.webp", "Completed fence repair with new wood sections installed", f"Fence Repair in {city}", "Leaning fences, rotted posts, storm damage, broken pickets and sagging gates, fixed honestly.", ["Post replacement, $175 per post", "Discounts on multiple posts", "Storm & tree damage", "Gate repair & rehang"], "/services/fence-repair", f"{city} fence repair")
def card_gate(city, use): return ("black-metal-gate-card.webp", "Black metal double drive gate", "Gates &amp; Gate Openers", f"Walk gates, double drive gates and gate repairs, plus solar automatic openers for {city} {use}.", ["Walk gates from $150", "Drive gates from $450–$600", "Solar openers (Ghost Controls)", "Sagging gate repair"], "/services/gate-installation", f"{city} gate installation")
def card_stain(city): return ("stained-cedar-fence.webp", "Cedar fence freshly stained with Ready Seal", "Fence Staining", f"Bring a gray {city} fence back to color and protect it from the Texas sun, in the stain color your HOA allows.", ["From $5 per foot per side", "$550 minimum", "Ready Seal oil-based stain", "Yard protected with drop cloths"], "/services/fence-staining", f"{city} fence staining")
def gate_faq(city, use): return (f"Do you install gates and automatic gate openers in {city}?", f'Yes. We build walk gates from $150 and 10-foot double drive gates from $450–$600, repair sagging gates, and install solar-powered automatic gate openers (we prefer Ghost Controls) for {city} {use}. See <a href="/services/gate-installation">gate installation</a>.')
def stain_faq(city): return (f"Do you stain fences in {city}?", 'Yes. Fence staining starts at $5 per linear foot per side, with a $550 minimum. We use Ready Seal oil-based stain, protect your yard with drop cloths and match the stain color your HOA allows. See <a href="/services/fence-staining">fence staining</a>.')
RES_ACRE = ("/blog/pipe-vs-vinyl-vs-cattle-panel-fence", "🐄", "Pipe, Vinyl or Cattle Panel?", "Choosing a fence for acreage and livestock.")
RES_CALC = ("/fence-cost-calculator", "🧮", "Fence Cost Calculator", "Pick your fence, footage and gates for an instant ballpark.")
RES_COST = ("/blog/fence-installation-cost-austin", "💰", "Fence Cost Guide (2026)", "Real per-foot prices for cedar styles, gates, staining and posts.")
RES_HOA = ("/blog/hoa-fence-approval-tips", "🏘️", "HOA Fence Approval Tips", "What to submit so your HOA says yes the first time.")
RES_REPAIR = ("/blog/fence-repair-vs-replace", "🔧", "Repair or Replace?", "How to tell when a fence is worth fixing.")
RES_ROCK = ("/blog/fence-on-rocky-ground-hill-country", "🪨", "Fences on Rocky Ground", "How we set posts in Hill Country limestone.")
RES_STORM = ("/blog/storm-damage-fence-repair-texas", "🌩️", "Storm-Damaged Fence?", "What to do after a Texas storm takes out your fence.")
RES_DOGS = ("/blog/best-fence-for-dogs-texas", "🐕", "Best Fence for Dogs", "Heights, materials and gates that keep dogs in.")
RES_WVM = ("/blog/wood-vs-metal-fence-austin", "⚖️", "Wood vs. Metal Fence", "Which keeps the view, which keeps privacy, and what each costs.")
FACT_PRICE = lambda slug: ("money", "Cedar privacy from $30 per foot", f'$33 per linear foot with steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100–$5,250. <a href="#{slug}-prices">See all prices</a>.')
NEARBY = lambda links, tail: '<strong>Nearby:</strong> we also build fences in ' + links + '. <a href="/contact">' + tail + '</a>'

# ---------------------------------------------------------------- SAN MARCOS
CITIES["san-marcos"] = dict(
    SLUG="san-marcos", CITY="San Marcos",
    TITLE="San Marcos, TX Fence Company &amp; Fence Repair | Buda Fence Co.",
    DESC="San Marcos, TX fence company: cedar privacy fences on steel posts, iron, chain link and fence repair in Blanco Vista, Trace and Kissing Tree. Permits pulled.",
    OG_TITLE="San Marcos Fence Company &amp; Fence Repair | Buda Fence Company",
    OG_DESC="Fence installation and repair across San Marcos, TX. We pull the city fence permit, give written quotes and back our work with up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/og-image.webp",
    SERVICE_NAME="Fence installation and repair in San Marcos, TX",
    AREAS=[{"@type": "City", "name": "San Marcos", "sameAs": "https://en.wikipedia.org/wiki/San_Marcos,_Texas"}] + [{"@type": "Place", "name": n + ", San Marcos, TX"} for n in ["Blanco Vista", "Trace", "Kissing Tree", "La Cima", "Willow Creek", "Castle Forest", "Sunset Acres"]],
    OFFERS=CEDAR_OFFERS,
    badge="About 20 minutes down I-35 from our Buda base",
    h1="Fence Company in San Marcos, TX",
    sub="Fence installation and repair across San Marcos: Blanco Vista, Trace, Kissing Tree and established neighborhoods near Texas State. Cedar privacy on steel posts, iron, chain link and repairs, with the city fence permit pulled for you.",
    trust3="San Marcos Permits Pulled",
    facts=[FACT_PRICE("san-marcos"),
           ("doc", "Every fence needs a permit here", "San Marcos requires a city fence permit before any fence goes up, even a standard backyard fence. We pull it as part of the job."),
           ("tool", "Fence repair from $175 a post", "Rotted or leaning posts are replaced for $175 each, with discounts when several are replaced at once."),
           ("cal", "About 100 feet of fence a day", "Most backyards are done in 1–2 days. We're typically booked about a month out; smaller jobs can often fit in within 1–2 weeks.")],
    intro_h2="San Marcos Fence Installation and Repair",
    intro=["<strong>Buda Fence Company is a fence contractor that installs and repairs wood, metal and chain link fences for San Marcos homeowners, landlords and builders.</strong> We're based in Buda, about 20 minutes up I-35, and we've built more than 5,000 fences across Central Texas since 2016.",
           "San Marcos is one of the few cities around us that requires a <strong>permit for every fence</strong>, including ordinary 6-foot backyard fences. We handle the permit, build to the city's height and front-yard rules, and work with HOAs in communities like Blanco Vista, Trace and Kissing Tree. New fences go up in <strong>Western Red Cedar on galvanized steel posts</strong> with up to a 10-year warranty."],
    services_h2="Fence Installation & Repair Services in San Marcos",
    services_sub="New fences, replacements, gates and repairs, anywhere in San Marcos.",
    cards=[CARD_CEDAR, CARD_METAL, CARD_CHAIN, card_repair("San Marcos"), card_gate("San Marcos", "driveways and homes"), card_stain("San Marcos")],
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. The city fence permit, old fence removal and haul-away are quoted with your job. Iron and chain link are quoted on site. Try the <a href=\"/fence-cost-calculator\">fence cost calculator</a> for your yard.",
    hoods_h2="San Marcos Neighborhoods We Serve",
    hoods_sub="Master-planned communities, established neighborhoods and rental homes across San Marcos.",
    hoods=[("Master-planned communities", "Blanco Vista, Trace, Kissing Tree, La Cima", "HOA communities with design rules for fence style, height and stain. We supply the details your approval form asks for, then pull the city permit and build to the approved plan."),
           ("Established neighborhoods", "Willow Creek, Castle Forest, Sunset Acres, Dove Crossing", "Older fences here are often leaning or rotted at the posts. We repair what's worth saving and rebuild the rest on steel posts."),
           ("Rental homes & property owners", "Homes and duplexes near Texas State", "Landlords and property managers call us for fast repairs between tenants and for sturdy replacement fences that hold up to heavy use.")],
    nearby=NEARBY('<a href="/service-areas/kyle">Kyle</a>, <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/wimberley">Wimberley</a> and <a href="/service-areas/new-braunfels">New Braunfels</a>', 'Not sure we cover your street? Ask us →'),
    rules_h2="San Marcos Fence Rules: Permits, Height and Front Yards",
    rules_sub="The short version of the City of San Marcos fence rules. We check them, and your HOA's, before every job.",
    rules=[("Is a permit required?", "<strong>Yes, for every fence.</strong> San Marcos requires a city fence permit before a fence or wall is built, including standard backyard fences. We prepare the application and pull it."),
           ("How tall can a fence be?", "Fences are generally limited to <strong>6 feet</strong>. Up to 8 feet may be allowed with a joint application signed by both neighbors and city approval."),
           ("Front yards", "Along the street-facing front of the lot, fences must be <strong>48 inches or less and at least 50% open</strong>, so iron, aluminum or open pickets rather than solid privacy fencing."),
           ("Chain link and HOAs", "Chain link is generally limited to back yards. Most master-planned neighborhoods also have HOA design rules, which usually come first.")],
    rules_note='Sources: <a href="https://sanmarcostx.gov/DocumentCenter/View/5048/Fence-Application-PDF" rel="noopener" target="_blank">City of San Marcos Fence Permit Application</a> and the San Marcos Development Code, Section 7.2.6. Always confirm current rules with San Marcos Planning &amp; Development Services. See our <a href="/blog/hoa-fence-approval-tips">HOA approval tips</a>.',
    steps=STEPS_STD,
    resources=[RES_CALC, RES_COST, RES_REPAIR, RES_HOA, RES_DOGS, RES_STORM],
    cta="We'll measure your fence line, check your HOA and the city's rules, pull the permit and hand you a written quote, usually the same day we visit.",
    FAQ=[COST_FAQ("San Marcos"),
         ("Do I need a permit for a fence in San Marcos?", 'Yes. The City of San Marcos requires a fence permit before any fence or wall is built, including ordinary backyard fences. We prepare the application and pull the permit as part of your job.'),
         ("How tall can a fence be in San Marcos?", 'Fences are generally limited to 6 feet, with up to 8 feet possible on a joint application signed by both neighbors and approved by the city. Along the street-facing front of the lot, fences must be 48 inches or less and at least 50% open. Your HOA may have stricter rules.'),
         ("Who does fence repair in San Marcos, TX?", 'Buda Fence Company repairs fences across San Marcos: rotted and leaning posts, storm and tree damage, broken pickets and sagging gates. Post replacement is <strong>$175 per post</strong>, with discounts when several posts are replaced at once. See <a href="/services/fence-repair">fence repair</a>.'),
         ("Do you work with San Marcos HOAs?", 'Yes. Communities like Blanco Vista, Trace and Kissing Tree have design rules for fence style, height and stain. We supply the details your approval form needs, then build to the approved plan.'),
         ("Do you fix fences for rental properties?", 'Yes. We work with landlords and property managers on repairs between tenants and on full replacements, and we can coordinate access with your tenants.'),
         gate_faq("San Marcos", "driveways and homes"),
         stain_faq("San Marcos"),
         SOON_FAQ("San Marcos")],
)

# ---------------------------------------------------------------- NEW BRAUNFELS
CITIES["new-braunfels"] = dict(
    SLUG="new-braunfels", CITY="New Braunfels",
    TITLE="New Braunfels, TX Fence Company &amp; Repair | Buda Fence Co.",
    DESC="New Braunfels fence company: cedar privacy fences on steel posts, iron, chain link, ranch fencing and repair in Veramendi, Mayfair, Gruene and Vintage Oaks.",
    OG_TITLE="New Braunfels Fence Company &amp; Fence Repair | Buda Fence Company",
    OG_DESC="Fence installation, ranch fencing and repair across New Braunfels, TX. Written quotes, permits handled when required, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/og-image.webp",
    SERVICE_NAME="Fence installation and repair in New Braunfels, TX",
    AREAS=[{"@type": "City", "name": "New Braunfels", "sameAs": "https://en.wikipedia.org/wiki/New_Braunfels,_Texas"}] + [{"@type": "Place", "name": n + ", New Braunfels, TX"} for n in ["Veramendi", "Mayfair", "Meyer Ranch", "River Chase", "Gruene", "Oak Run", "Vintage Oaks"]],
    OFFERS=CEDAR_OFFERS + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ["Pipe fence installation", "Game and deer fence installation"]],
    badge="Homes, Hill Country lots &amp; acreage",
    h1="Fence Company in New Braunfels, TX",
    sub="Fence installation and repair across New Braunfels: Veramendi, Mayfair, Gruene and acreage out toward Vintage Oaks. Cedar privacy on steel posts, iron, chain link, ranch fencing and repairs.",
    trust3="Permits Handled When Required",
    facts=[FACT_PRICE("new-braunfels"),
           ("doc", "New Braunfels height rules", "Fences can be up to 8 feet. Solid front-yard fences are limited to 36 inches, or 4½ feet if at least half open."),
           ("tool", "Built for Hill Country rock", "West of I-35 the ground turns to limestone. We drill or jackhammer post holes to full depth instead of setting posts short."),
           ("home", "Ranch & acreage fencing", 'Pipe, game and deer, field wire and panel fences, priced per project. <a href="/service-areas/dripping-springs#ranch-fencing">See ranch options</a>.')],
    intro_h2="New Braunfels Fence Installation and Repair",
    intro=["<strong>Buda Fence Company is a fence contractor that installs and repairs wood, metal, chain link and ranch fences for New Braunfels homeowners.</strong> We're based in Buda, about 40 minutes up I-35, and we've built more than 5,000 fences across Central Texas since 2016.",
           "New Braunfels has a bit of everything: <strong>master-planned neighborhoods</strong> like Veramendi and Mayfair with HOA rules, <strong>older homes</strong> near Gruene and Landa Park, and <strong>Hill Country acreage</strong> with rock and slopes. We build cedar privacy fences on <strong>galvanized steel posts</strong>, iron and pool fences, chain link and ranch fencing, all with a written quote and up to a 10-year warranty."],
    services_h2="Fence Services in New Braunfels",
    services_sub="Residential fences, ranch fencing, gates and repairs across New Braunfels.",
    cards=[CARD_CEDAR, CARD_METAL, CARD_RANCH, card_repair("New Braunfels"), card_gate("New Braunfels", "driveways and acreage"), card_stain("New Braunfels")],
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Rock, slopes and old fence removal are quoted with your job. Ranch fencing, iron and chain link are priced per project. Try the <a href=\"/fence-cost-calculator\">fence cost calculator</a> for your yard.",
    hoods_h2="New Braunfels Neighborhoods We Serve",
    hoods_sub="Master-planned communities, established neighborhoods and Hill Country acreage.",
    hoods=[("Master-planned communities", "Veramendi, Mayfair, Meyer Ranch, River Chase", "HOA communities with design guidelines for fence style, height and stain. We supply the details your approval form asks for and build to the approved plan."),
           ("Established neighborhoods", "Gruene, Oak Run, Landa Park area, downtown", "Older fences here are often ready for repair or replacement. Near the rivers we check floodplain and easement rules before we build."),
           ("Hill Country & acreage", "Vintage Oaks, FM 306, River Road", 'Rocky lots, slopes and long property lines. We build pipe, game, field wire and panel fences, priced per project. <a href="/service-areas/dripping-springs#ranch-fencing">See ranch fencing</a>.')],
    nearby=NEARBY('<a href="/service-areas/san-marcos">San Marcos</a>, <a href="/service-areas/wimberley">Wimberley</a>, <a href="/service-areas/kyle">Kyle</a> and <a href="/service-areas/buda">Buda</a>', 'Not sure we cover your property? Ask us →'),
    rules_h2="New Braunfels Fence Rules: Height, Permits and Corners",
    rules_sub="The short version of the City of New Braunfels fence rules. We check them, and your HOA's, before every job.",
    rules=[("How tall can a fence be?", "Fences can be up to <strong>8 feet</strong> in side and back yards. In the required front yard, a solid fence is limited to <strong>36 inches</strong>, or up to 4½ feet if it's at least 50% open."),
           ("When is a permit required?", "Most standard backyard fences don't need a city building permit. One is typically needed for <strong>pool barrier fences, fences over 7 feet</strong> and fences in a flood hazard area. Fences can't go in drainage easements. When yours needs one, we pull it."),
           ("Corner lots", "Near street intersections, a sight triangle must stay clear so drivers can see. Tall solid fences can't go in that area."),
           ("HOAs, rivers and county land", "Most master-planned neighborhoods require HOA approval first. Lots near the Guadalupe and Comal rivers can fall in flood areas, and acreage outside city limits mostly follows deed restrictions.")],
    rules_note='Source: City of New Braunfels Code of Ordinances, Chapter 144 (Zoning), Section 5.3. The city is updating its development code, so we confirm current rules for your address with <a href="https://www.newbraunfels.gov" rel="noopener" target="_blank">the City of New Braunfels</a> before we build. See our <a href="/blog/hoa-fence-approval-tips">HOA approval tips</a>.',
    steps=STEPS_STD,
    resources=[RES_CALC, RES_COST, RES_ROCK, RES_ACRE, RES_HOA, RES_WVM],
    cta="We'll walk your fence line, check your HOA and city rules, and give you a written quote, for a backyard or a whole property.",
    FAQ=[COST_FAQ("New Braunfels"),
         ("Do I need a permit for a fence in New Braunfels?", 'Usually not for a standard backyard fence. Inside city limits, a building permit is typically needed for pool barrier fences, fences over 7 feet and fences in a flood hazard area, and fences can't go in drainage easements. Your HOA may also require approval. We check your address and pull a permit when one is required.'),
         ("How tall can a fence be in New Braunfels?", 'Up to 8 feet in side and back yards. In the required front yard, solid fences are limited to 36 inches, or up to 4½ feet if at least half open. Corner lots must keep a clear sight triangle near the intersection.'),
         ("Can you build a fence on rocky ground in New Braunfels?", 'Yes. West of I-35, much of New Braunfels sits on limestone. When we hit rock, we <strong>drill or jackhammer</strong> post holes to full depth and set posts in concrete rather than shortening the hole. See <a href="/blog/fence-on-rocky-ground-hill-country">fences on rocky ground</a>.'),
         ("Do you build ranch fencing near New Braunfels?", 'Yes. We build pipe fence, game and deer fence, field fence and wire, and cattle or bull panel fences on acreage around New Braunfels. Every property is different in layout, clearing and grade, so ranch fencing is priced per project after we walk the line.'),
         ("Who does fence repair in New Braunfels?", 'Buda Fence Company repairs fences across New Braunfels: rotted and leaning posts, storm and tree damage, broken pickets and sagging gates. Post replacement is <strong>$175 per post</strong>, with discounts when several are replaced at once. See <a href="/services/fence-repair">fence repair</a>.'),
         gate_faq("New Braunfels", "driveways and acreage"),
         stain_faq("New Braunfels"),
         SOON_FAQ("New Braunfels")],
)

# ---------------------------------------------------------------- WIMBERLEY
CITIES["wimberley"] = dict(
    SLUG="wimberley", CITY="Wimberley",
    TITLE="Wimberley, TX Fence Company | Hill Country &amp; Ranch Fencing",
    DESC="Wimberley fence company for cedar, iron, deer and ranch fencing in Wimberley, Woodcreek and along RR 12 and FM 2325. Hill Country rock drilling handled.",
    OG_TITLE="Wimberley Fence Company &amp; Ranch Fencing | Buda Fence Company",
    OG_DESC="Residential, deer and ranch fencing across the Wimberley Valley. Free written estimates, permits handled when required, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/og-image.webp",
    SERVICE_NAME="Fence installation and ranch fencing in Wimberley, TX",
    AREAS=[{"@type": "City", "name": "Wimberley", "sameAs": "https://en.wikipedia.org/wiki/Wimberley,_Texas"}, {"@type": "City", "name": "Woodcreek"}] + [{"@type": "Place", "name": n} for n in ["Woodcreek North, Wimberley, TX", "Flite Acres, Wimberley, TX", "Jacob's Well area, Wimberley, TX"]],
    OFFERS=CEDAR_OFFERS + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ["Pipe fence installation", "Game and deer fence installation", "Field fence and wire fencing"]],
    badge="Hill Country homes, deer fencing &amp; acreage",
    h1="Fence Company in Wimberley, TX",
    sub="Cedar privacy, iron and deer fences for Wimberley Valley homes, plus pipe, field wire and panel fencing for acreage along RR 12, FM 2325 and FM 3237.",
    trust3="Rock Drilling Handled",
    facts=[FACT_PRICE("wimberley"),
           ("tool", "Built for Hill Country rock", "When post holes hit limestone we drill or jackhammer to full depth instead of setting posts short."),
           ("home", "Deer & ranch fencing", 'Game and deer, pipe, field wire and panel fences, priced per project. <a href="/service-areas/dripping-springs#ranch-fencing">See ranch options</a>.'),
           ("doc", "City, Woodcreek or county?", "Inside Wimberley city limits, fences over 4 feet need a permit. Woodcreek and county land have their own rules. We check yours.")],
    intro_h2="Wimberley Fencing for Homes and Acreage",
    intro=["<strong>Buda Fence Company is a fence contractor that builds residential, deer and ranch fences across the Wimberley Valley.</strong> We're based in Buda, about 30 minutes away, and we've built more than 5,000 fences across Central Texas since 2016.",
           "Wimberley fencing means <strong>limestone just under the surface, slopes and deer</strong>. We set posts in concrete at full depth, drilling or jackhammering through rock when we hit it, step fences to follow the grade, and recommend <strong>galvanized steel posts</strong> for cedar fences. Every fence comes with a written quote and up to a 10-year warranty."],
    services_h2="Fence Services in Wimberley",
    services_sub="Residential fences, deer and ranch fencing, gates and repairs across the Wimberley Valley.",
    cards=[CARD_CEDAR, CARD_METAL, CARD_RANCH, card_repair("Wimberley"), card_gate("Wimberley", "driveways and acreage"), card_stain("Wimberley")],
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Rock, slopes and old fence removal are quoted with your job. Deer, ranch, iron and chain link fences are priced per project. Try the <a href=\"/fence-cost-calculator\">fence cost calculator</a> for your yard.",
    hoods_h2="Wimberley Areas We Serve",
    hoods_sub="In-town homes, Woodcreek and Hill Country acreage across the Wimberley Valley.",
    hoods=[("In and around town", "Wimberley Square area, Cypress Creek, Blanco River", "Cedar privacy, iron and picket fences for homes in and near town, built to the city's height and permit rules."),
           ("Woodcreek", "Woodcreek and Woodcreek North", "Woodcreek is its own city with its own rules, and many streets have deed restrictions. We check both before we build."),
           ("Hill Country acreage", "RR 12, FM 2325, FM 3237, Flite Acres, Jacob's Well area", 'Deer fencing for gardens and yards, plus pipe, field wire and panel fences for livestock and property lines, priced per project. <a href="/service-areas/dripping-springs#ranch-fencing">See ranch fencing</a>.')],
    nearby=NEARBY('<a href="/service-areas/dripping-springs">Dripping Springs</a>, <a href="/service-areas/san-marcos">San Marcos</a>, <a href="/service-areas/kyle">Kyle</a> and <a href="/service-areas/buda">Buda</a>', 'Not sure we cover your property? Ask us →'),
    rules_h2="Wimberley Fence Rules and Permits",
    rules_sub="Which rules apply depends on where your property sits. We sort that out before we build.",
    rules=[("Inside Wimberley city limits", "The City of Wimberley requires a building permit for fences <strong>taller than 4 feet</strong>. Fences 4 feet or lower don't need one. Permits are issued at Wimberley City Hall."),
           ("Front setbacks", "In the city's residential zones, fences in the front setback are generally limited to <strong>4 feet</strong>, and masonry walls to 3 feet."),
           ("Woodcreek", "Woodcreek is a separate city with its own ordinances, and many neighborhoods have deed restrictions. We confirm both for your address."),
           ("County acreage", "Rural land in unincorporated Hays County mostly answers to deed restrictions rather than city fence rules. We check yours before we quote.")],
    rules_note='Sources: <a href="https://www.cityofwimberley.com/FAQ.aspx" rel="noopener" target="_blank">City of Wimberley permit FAQ</a> and <a href="https://www.cityofwimberley.com/DocumentCenter/View/1406/Zoning-District-Regulations-PDF" rel="noopener" target="_blank">Wimberley zoning district regulations</a>. Always confirm current rules with Wimberley City Hall. When a permit is required, <strong>we pull it</strong>.',
    steps=STEPS_STD,
    resources=[RES_CALC, RES_ROCK, RES_ACRE, RES_COST, RES_WVM, RES_HOA],
    cta="We'll walk your fence line, check which rules apply to your property, and give you a written quote, for a backyard or a whole ranch.",
    FAQ=[COST_FAQ("Wimberley"),
         ("Do I need a permit for a fence in Wimberley?", 'Inside Wimberley city limits, fences taller than 4 feet need a building permit from City Hall; fences 4 feet or lower don\'t. Woodcreek has its own rules, and county acreage mostly follows deed restrictions. We check which rules apply to your address and pull a permit when one is required.'),
         ("Can you build a fence on rocky ground in Wimberley?", 'Yes. Much of the Wimberley Valley has limestone just below the surface. When we hit rock, we <strong>drill or jackhammer</strong> post holes to full depth and set posts in concrete rather than shortening the hole. See <a href="/blog/fence-on-rocky-ground-hill-country">fences on rocky ground</a>.'),
         ("What's the best fence to keep deer out?", 'A tall high-tensile game fence is the dependable way to keep deer out of a garden, orchard or yard. Deer clear standard 4–6 foot fences easily. We\'ll recommend the height and layout for your property at the estimate.'),
         ("Do you build ranch fencing in Wimberley?", 'Yes. We build pipe fence, game and deer fence, field fence and wire, and cattle or bull panel fences on Wimberley Valley acreage. Every property is different in layout, clearing needs and grade, so ranch fencing is priced per project after we walk the line.'),
         ("Do you serve Woodcreek?", 'Yes. We build and repair fences in Woodcreek and Woodcreek North, along with Wimberley, Dripping Springs, San Marcos and Kyle.'),
         gate_faq("Wimberley", "driveways and acreage"),
         stain_faq("Wimberley"),
         SOON_FAQ("Wimberley")],
)

for slug, c in CITIES.items():
    open(f"{S}/{slug}_main.html", "w").write(build_main(c))
    cfg = {k: c[k] for k in ["SLUG", "CITY", "TITLE", "DESC", "OG_TITLE", "OG_DESC", "OG_IMAGE", "SERVICE_NAME", "AREAS", "OFFERS", "FAQ"]}
    lines = [f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in cfg.items()]
    lines.append(f'MAIN_FILE = "{S}/{slug}_main.html"')
    lines.append("IMAGES = []")
    open(f"{S}/cfg_{slug}.py", "w").write("\n".join(lines) + "\n")
    print("wrote", slug)
import subprocess
for slug in CITIES:
    out = f"/home/claude/budafenceco/service-areas/{slug}.html"
    subprocess.run(["python3", f"{S}/build_city.py", "/home/claude/budafenceco", f"{S}/cfg_{slug}.py", out], check=True)
    h = open(out).read()
    for a, b in [("@media(min-width:1024px){ .services-grid { grid-template-columns: repeat(4,1fr); } }", "@media(min-width:1024px){ .services-grid { grid-template-columns: repeat(3,1fr); } }"),
                 ("All Services, Including Deck Construction →", "All Services, Including Decks →"),
                 ("Same-Day<br>Completion Available", "Most Yards<br>Done in 1–2 Days")]:
        assert a in h, a
        h = h.replace(a, b)
    open(out, "w").write(h)
