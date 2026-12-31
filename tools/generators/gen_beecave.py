"""Bee Cave city page, same system as gen_newcities.py. Usage: python3 gen_beecave.py <repo>"""
import json, sys, subprocess
REPO = sys.argv[1]
S = "/home/claude/work/gen"
src = open(f"{S}/gen_newcities.py").read()
exec(src[:src.index('CITIES["san-marcos"] = dict(')])
c = dict(
    SLUG="bee-cave", CITY="Bee Cave",
    TITLE="Bee Cave, TX Fence Company &amp; Steel Post Fences | Buda Fence Co.",
    DESC="Bee Cave fence company for cedar privacy fences on steel posts, iron and aluminum, gates and repairs in Falconhead, Spanish Oaks, Lake Pointe and across Bee Cave. Rock drilling handled.",
    OG_TITLE="Bee Cave Fence Company | Buda Fence Company",
    OG_DESC="Cedar fences on galvanized steel posts, iron and aluminum, gates and repairs across Bee Cave, TX. Written quotes, permits handled, up to a 10-year warranty.",
    OG_IMAGE="https://budafenceco.com/images/og-image.webp",
    SERVICE_NAME="Fence installation and repair in Bee Cave, TX",
    AREAS=[{"@type": "City", "name": "Bee Cave", "sameAs": "https://en.wikipedia.org/wiki/Bee_Cave,_Texas"}] + [{"@type": "Place", "name": n + ", Bee Cave, TX"} for n in ["Falconhead", "Spanish Oaks", "Lake Pointe", "Belvedere", "Homestead", "The Uplands"]],
    OFFERS=CEDAR_OFFERS,
    badge="Hill Country homes west of Austin",
    h1="Fence Company in Bee Cave, TX",
    sub="Cedar privacy fences on galvanized steel posts, iron and aluminum, gates and repairs across Bee Cave: Falconhead, Spanish Oaks, Lake Pointe and along Hwy 71 and RR 620.",
    trust3="Rock Drilling Handled",
    facts=[FACT_PRICE("bee-cave"),
           ("tool", "Steel posts, set in rock", 'Bee Cave sits on limestone. We drill or jackhammer post holes to full depth and set <a href="/services/steel-post-fence-installation">galvanized steel posts</a> in concrete.'),
           ("doc", "Permits and HOAs handled", "Bee Cave issues fence permits through its Planning &amp; Development office, and most neighborhoods have HOA rules. We check both and pull the permit when one is needed."),
           ("cal", "About 100 feet of fence a day", "Most backyards are done in 1–2 days. We're typically booked about a month out; smaller jobs can often fit in within 1–2 weeks.")],
    intro_h2="Bee Cave Fence Installation and Repair",
    intro=["<strong>Buda Fence Company is a fence contractor that installs and repairs cedar, metal and chain link fences for Bee Cave homeowners.</strong> We're based in Buda, about 35 minutes away, and we've built more than 5,000 fences across Central Texas since 2016.",
           "Bee Cave yards mean <strong>limestone, slopes and HOA design rules</strong>. We set every post in concrete at full depth, drilling through rock when we hit it, step fences to follow the grade, and build cedar fences on <strong>galvanized steel posts</strong> that won't rot at the ground line. Every fence comes with a written quote and up to a 10-year warranty."],
    services_h2="Fence Services in Bee Cave",
    services_sub="New fences, replacements, gates and repairs across Bee Cave.",
    cards=[CARD_CEDAR, CARD_METAL, CARD_CHAIN, card_repair("Bee Cave"), card_gate("Bee Cave", "driveways and homes"), card_stain("Bee Cave")],
    price_note="<strong>Example:</strong> a 150-foot cedar privacy fence with steel posts and one walk gate is about <strong>$5,100–$5,250</strong>. Rock, slopes, permits and old fence removal are quoted with your job. Iron, aluminum and chain link are quoted on site. Try the <a href=\"/fence-cost-calculator\">fence cost calculator</a> for your yard.",
    hoods_h2="Bee Cave Neighborhoods We Serve",
    hoods_sub="HOA communities, Hill Country lots and homes along Hwy 71 and RR 620.",
    hoods=[("Master-planned communities", "Falconhead, Spanish Oaks, Lake Pointe, Belvedere", "HOA communities with design rules for fence style, height and stain. We supply the details your approval form asks for and build to the approved plan."),
           ("Established neighborhoods", "Homestead, The Uplands, Bee Cave village area", "Older fences here are often leaning or rotted at the posts. We repair what's worth saving and rebuild the rest on steel posts."),
           ("Nearby", "Lakeway, West Lake Hills, Dripping Springs", 'We also build in Lakeway and West Lake Hills, and across the Hill Country in <a href="/service-areas/dripping-springs">Dripping Springs</a>.')],
    nearby=NEARBY('<a href="/service-areas/austin">Austin</a>, <a href="/service-areas/dripping-springs">Dripping Springs</a>, <a href="/service-areas/buda">Buda</a> and <a href="/service-areas/wimberley">Wimberley</a>', 'Not sure we cover your street? Ask us →'),
    rules_h2="Bee Cave Fence Permits and HOA Rules",
    rules_sub="Which rules apply depends on your lot and neighborhood. We check before we build.",
    rules=[("City permit", "The City of Bee Cave handles fence permits through its Planning &amp; Development office. We check whether your fence needs one and, if it does, <strong>we pull it</strong>."),
           ("HOA approval", "Most Bee Cave neighborhoods have HOA or deed rules for fence style, height and stain, and the city notes they can apply even when a city permit isn't required. We supply what your HOA form asks for."),
           ("Corner lots", "Near street intersections, fences must keep a clear sight triangle so drivers can see. Tall solid fences can't go in that area."),
           ("Rock and slopes", "Limestone and grade changes are common. We drill or jackhammer post holes to full depth and step the fence to follow the slope.")],
    rules_note='Sources: <a href="https://beecavetexas.gov/government/departments/planning_development/building/index.php" rel="noopener" target="_blank">City of Bee Cave Building Permits &amp; Inspections</a>. Always confirm current rules with Bee Cave Planning &amp; Development, (512) 767-6675. See our <a href="/blog/hoa-fence-approval-tips">HOA approval tips</a>.',
    steps=STEPS_STD,
    resources=[RES_CALC, RES_COST, RES_ROCK, RES_HOA, RES_WVM, RES_DOGS],
    cta="We'll measure your fence line, check your HOA and the city's rules, and hand you a written quote, usually the same day we visit.",
    FAQ=[COST_FAQ("Bee Cave"),
         ("Do I need a permit for a fence in Bee Cave?", 'Bee Cave handles fence permits through its Planning &amp; Development office, and your HOA may also require approval. We check your address and pull a permit when one is required.'),
         ("Do you install steel post fences in Bee Cave?", 'Yes. We build cedar fences on 2-3/8" galvanized steel posts set in concrete. Steel posts add about $3 per foot and won\'t rot at the ground line. See <a href="/services/steel-post-fence-installation">steel post fences</a>.'),
         ("Can you build a fence on rocky ground in Bee Cave?", 'Yes. When we hit limestone, we <strong>drill or jackhammer</strong> post holes to full depth and set posts in concrete rather than shortening the hole. See <a href="/blog/fence-on-rocky-ground-hill-country">fences on rocky ground</a>.'),
         ("Do you work with Bee Cave HOAs?", 'Yes. Communities like Falconhead, Spanish Oaks and Lake Pointe have design rules for fence style, height and stain. We supply the details your approval form needs, then build to the approved plan.'),
         ("Who does fence repair in Bee Cave?", 'Buda Fence Company repairs fences across Bee Cave: rotted and leaning posts, storm and tree damage, broken pickets and sagging gates. Post replacement is <strong>$175 per post</strong>, with discounts when several are replaced at once. See <a href="/services/fence-repair">fence repair</a>.'),
         gate_faq("Bee Cave", "driveways and homes"),
         SOON_FAQ("Bee Cave")],
)
open(f"{S}/bee-cave_main.html", "w").write(build_main(c))
cfg = {k: c[k] for k in ["SLUG", "CITY", "TITLE", "DESC", "OG_TITLE", "OG_DESC", "OG_IMAGE", "SERVICE_NAME", "AREAS", "OFFERS", "FAQ"]}
lines = [f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in cfg.items()] + [f'MAIN_FILE = "{S}/bee-cave_main.html"', "IMAGES = []"]
open(f"{S}/cfg_bee-cave.py", "w").write("\n".join(lines) + "\n")
out = f"{REPO}/service-areas/bee-cave.html"
subprocess.run(["python3", f"{S}/build_city.py", REPO, f"{S}/cfg_bee-cave.py", out], check=True)
h = open(out).read()
for a, b in [("@media(min-width:1024px){ .services-grid { grid-template-columns: repeat(4,1fr); } }", "@media(min-width:1024px){ .services-grid { grid-template-columns: repeat(3,1fr); } }"),
             ("All Services, Including Deck Construction →", "All Services, Including Decks →"),
             ("Same-Day<br>Completion Available", "Most Yards<br>Done in 1–2 Days")]:
    assert a in h, a; h = h.replace(a, b)
open(out, "w").write(h); print("built", out)
