SLUG = "austin"
CITY = "Austin"
MAIN_FILE = "/home/claude/work/gen/austin_main.html"
TITLE = "Austin, TX Fence Company &amp; Installation | Buda Fence Co."
DESC = "Austin fence company serving South, Central &amp; East Austin, Westlake and Bee Cave. Cedar, metal &amp; chain link fences and repair. Free estimates: (512) 710-7116."
OG_TITLE = "Austin Fence Company &amp; Installation | Buda Fence Company"
OG_DESC = "Cedar, metal and chain link fence installation and repair across Austin. Written quotes, permits pulled, up to a 10-year warranty."
OG_IMAGE = "https://budafenceco.com/images/austin-og-image.webp"
SERVICE_NAME = "Fence installation and repair in Austin, TX"
AREAS = ([{"@type": "City", "name": "Austin", "sameAs": "https://en.wikipedia.org/wiki/Austin,_Texas"}] +
         [{"@type": "Place", "name": n + ", Austin, TX"} for n in ["South Austin", "Southwest Austin", "Central Austin", "East Austin", "Circle C Ranch", "Shady Hollow", "Oak Hill", "Travis Country"]] +
         [{"@type": "City", "name": n + ", TX"} for n in ["Sunset Valley", "West Lake Hills", "Rollingwood", "Bee Cave", "Lakeway"]])
OFFERS = [
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cedar privacy fence installation"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "30.00", "priceCurrency": "USD", "unitText": "linear foot"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cedar privacy fence with steel posts"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "33.00", "priceCurrency": "USD", "unitText": "linear foot"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Metal fence installation"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Chain link fence installation"}},
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Fence post replacement"}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": "175.00", "priceCurrency": "USD", "unitText": "post"}},
]
IMAGES = [f"https://budafenceco.com/images/{n}-800.webp" for n in ["austin-downtown-cedar-privacy-fence", "austin-downtown-black-chain-link-fence", "south-austin-horizontal-cedar-fence"]]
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

