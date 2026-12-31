import sys
P = sys.argv[1]; s = open(P).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)

# ---------------- CHAIN LINK ----------------
rep('DESC="Galvanized and black vinyl chain link in Austin, Buda and Kyle for homes, dogs, commercial lots and trash enclosures. Installed 150–200 ft per day."',
    'DESC="Galvanized and black vinyl chain link fences in Austin, Buda and Kyle. Galvanized from about $21 per foot, 6-ft black $32–$35. Call (512) 710-7116."')
rep('''    facts=[("cal", "150–200 feet per day", "Most chain link jobs go up fast, depending on layout, terrain and gates."),''',
    '''    facts=[("money", "Galvanized from about $21 per foot", '4–5 ft galvanized runs about $21–$24 per linear foot; 6 ft black vinyl about $32–$35. <a href="#chain-link-prices">See prices</a>.'),
           ("cal", "About 100 feet a day", "Most backyard chain link is finished in one or two days; a 400-foot rural line takes about four."),''')
rep('''           ("home", "Galvanized or black vinyl", "Galvanized for value on long runs; black vinyl-coated for homes and HOAs."),
           ("doc", "4 to 10 feet tall", "Residential usually 4–6 feet; commercial and security 8–10 feet, with barbed wire where allowed.")],''',
    '''           ("home", "Galvanized or black vinyl", "Galvanized for value on long runs; black vinyl-coated for homes and HOAs. 4 to 10 feet tall.")],''')
rep("Chain link is the most affordable way to secure a yard, keep dogs in or fence a long property line, and most jobs install at 150–200 feet per day.",
    "Chain link is the most affordable way to secure a yard, keep dogs in or fence a long property line. Galvanized chain link starts around $21 per foot, and most backyards are finished in a day or two.")
CL_TABLE = '''    table("prices-heading", "chain-link-prices", "Chain Link Fence Prices (2026)", "Real prices from our 2026 chain link estimates in Buda and the Austin area.", [
        ("Galvanized chain link, 4–5 ft tall", "About $21–$24 per linear foot"),
        ("Black vinyl-coated chain link, 6 ft tall", "About $32–$35 per linear foot"),
        ("Walk gate", "$150 per gate"),
        ("Drive gate (10–12 ft)", "Priced by width and post size"),
        ("Example: 150 ft of 6 ft black chain link with two 4 ft walk gates", "About $5,165"),
        ("Example: about 390 ft of 5 ft galvanized with a walk gate and a 12 ft drive gate", "About $9,500, plus the drive gate itself"),
    ], 'Per-foot prices include materials, sales tax, concrete, installation and cleanup. Old fence removal, rock drilling and drive gates are quoted with your job. Short runs cost more per foot because the end, corner and gate posts are spread over fewer feet. Call <a href="tel:5127107116">(512) 710-7116</a> for a free written quote.'),
'''
rep('''    figures("gallery-heading", "Chain Link Installations",''', CL_TABLE + '''    figures("gallery-heading", "Chain Link Installations",''')
rep('''    ("How fast can you install chain link?", 'Many chain link projects install at about 150–200 feet per day, depending on terrain, layout and the number of gates.'),''',
    '''    ("How fast can you install chain link?", 'Our crew installs about 100 feet of fence a day. Most backyard chain link jobs are finished in one or two days, and a 400-foot rural property line takes about four days. Rock, slopes and extra gates can add time.'),''')
rep('''    ("How much does chain link cost?", 'Chain link is the most affordable fence we build per foot. Price depends on height, coating, gauge, gates and terrain, so we quote each job on site for free. Call <a href="tel:5127107116">(512) 710-7116</a>.'),''',
    '''    ("How much does chain link cost?", 'Galvanized chain link 4–5 feet tall runs about <strong>$21–$24 per linear foot</strong>, and 6-foot black vinyl-coated chain link about <strong>$32–$35 per foot</strong>. Walk gates are $150 each. For example, 150 feet of 6-foot black chain link with two walk gates comes to about $5,165. <a href="#chain-link-prices">See all chain link prices</a> or call <a href="tel:5127107116">(512) 710-7116</a> for a free written quote.'),''')

# ---------------- METAL ----------------
rep('''    TITLE="Wrought Iron &amp; Metal Fence Installation in Austin &amp; Buda, TX",''',
    '''    TITLE="Metal Fence Company in Buda &amp; Austin, TX | Iron &amp; Aluminum",''')
rep('''    DESC="Wrought iron and aluminum fences in Austin, Buda and Kyle: pool fences, slopes, retaining walls and puppy panels. up to a 10-year warranty.",''',
    '''    DESC="Buda metal fence company installing wrought iron and aluminum fences across Austin, Kyle and Bee Cave: pool fences, gates, slopes and retaining walls.",''')
rep('''    OG_TITLE="Wrought Iron &amp; Metal Fence Installation in Austin &amp; Buda, TX | Buda Fence Company",''',
    '''    OG_TITLE="Metal Fence Company in Buda &amp; Austin, TX | Iron &amp; Aluminum Fences",''')
rep('''    h1="Wrought Iron &amp; Metal Fence Installation in Austin &amp; Buda, TX",''',
    '''    h1="Iron &amp; Aluminum Metal Fence Installation in Austin &amp; Buda, TX",''')
rep('''    sub="Wrought iron and aluminum fences for front yards, pools, slopes and retaining walls across Austin, Buda, Kyle and Dripping Springs. Short runs installed in one day.",''',
    '''    sub="Buda's local metal fence company. Wrought iron and ornamental aluminum fences for front yards, pools, slopes and retaining walls across Austin, Bee Cave, Kyle and Dripping Springs.",''')
rep('''        "<strong>Buda Fence Company installs wrought iron and aluminum fences for homes in Austin, Buda, Kyle and Dripping Springs.</strong> We build pool fences to code, step and rack panels to follow Hill Country slopes, mount fences on retaining walls, and add puppy panels for small dogs.",''',
    '''        "<strong>Buda Fence Company is a metal fence company based in Buda, TX, installing wrought iron and ornamental aluminum fences for homes across Austin, Buda, Kyle, Bee Cave and Dripping Springs.</strong> We build pool fences to code, rack panels to follow Hill Country slopes, mount fences on retaining walls, add puppy panels for small dogs, and hang matching metal walk and drive gates.",''')
rep('''every installation comes with up to a 10-year warranty. In Austin we build to the city's Safe Fencing rules — flat tops or compliant picket spacing above the rail."]),''',
    '''every installation comes with up to a 10-year warranty. In Austin we build to the city's Safe Fencing rules — flat tops or compliant picket spacing above the rail.",
        'Looking for a wood privacy fence on galvanized steel posts instead? That\\'s our <a href="/services/wood-fence-installation#steel-posts">steel post fence installation</a> — cedar pickets on posts that won\\'t rot.']),''')
rep('''    ("How much does a metal fence cost?", 'Metal fence prices depend on iron vs. aluminum, height, style, gates and terrain, so we quote every metal fence on site for free. Call <a href="tel:5127107116">(512) 710-7116</a> to schedule.'),''',
    '''    ("How much does a metal fence cost?", 'Metal fence prices depend on iron vs. aluminum, height, style, gates and terrain, so we quote every metal fence on site for free. A welded metal-frame walk gate is about $200. Call <a href="tel:5127107116">(512) 710-7116</a> to schedule.'),
    ("Do you install aluminum fences in Austin and Bee Cave?", 'Yes. Ornamental aluminum is one of our most-requested metal fences in Austin, Westlake, Bee Cave and Lakeway because it looks like wrought iron, never rusts and racks to follow sloped lots. See our <a href="/service-areas/austin">Austin fence page</a> for the areas we cover.'),''')

# ---------------- DECK (new page) ----------------
DECK = r'''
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
    ], 'Height, size, stairs, railings, board choice and access all change the price. Call <a href="tel:5127107116">(512) 710-7116</a> or <a href="/contact">request a free estimate</a>.'),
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
        ('<a href="/services/wood-fence-installation">Cedar privacy fence</a>', "Western Red Cedar on galvanized steel posts, from $30 per linear foot."),
        ('<a href="/services/metal-fence-installation">Iron &amp; aluminum fence</a>', "Pool fences and front-yard fences that match black metal deck railings."),
        ('<a href="/services/fence-repair">Fence repair</a>', "Leaning lines and rotted posts fixed, from $175 per post."),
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
'''
rep('\nCSS_EXTRA = ""', DECK + '\nCSS_EXTRA = ""')
# chain link offers with price specs; deck offers
rep('''    if slug == "fence-repair": offers''', '''    if slug == "chain-link-fence-installation": offers = [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Galvanized chain link fence installation (4–5 ft)"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "21.00", "maxPrice": "24.00", "priceCurrency": "USD", "unitText": "linear foot"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Black vinyl-coated chain link fence installation (6 ft)"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "32.00", "maxPrice": "35.00", "priceCurrency": "USD", "unitText": "linear foot"}}]
    if slug == "deck-construction": offers = [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Pressure-treated pine deck construction"}, "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": "25.00", "priceCurrency": "USD", "unitText": "square foot"}}]
    if slug == "fence-repair": offers''')
open(P, "w").write(s); print("patched")
