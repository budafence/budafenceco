import re, json, glob
R = "/home/claude/budafenceco"
LOG = []
def sub(f, old, new, count_min=1, regex=False, note=""):
    p = f"{R}/{f}"; s = open(p).read()
    n = len(re.findall(old, s)) if regex else s.count(old)
    assert n >= count_min, (f, old[:80], n)
    s = re.sub(old, new, s) if regex else s.replace(old, new)
    open(p, "w").write(s); LOG.append((f, note, n))
# 1 homepage same-day badge
sub("index.html", "Same-Day<br>Completion Available", "Most Yards<br>Done in 1–2 Days", note="Badge 'Same-Day Completion Available' → 'Most Yards Done in 1–2 Days'")
# 2 wood post lifespan consistency
sub("index.html", "destroys wood posts in 3–5 years", "can rot wood posts at the ground line in 8–12 years", note="Wood post life 3–5 yrs → 8–12 yrs (matches other pages)")
sub("about.html", "destroys wood posts in 3–5 years", "can rot wood posts at the ground line in 8–12 years", note="Wood post life 3–5 yrs → 8–12 yrs")
sub("about.html", "last 20–25 years instead of 5–7", "last 20–25 years instead of 8–12", note="'instead of 5–7' → 'instead of 8–12'")
# 3 'every/all wood fence on steel posts' claims (Good tier and $30 builds use wood posts)
sub("blog/cedar-vs-pine-fence-austin.html", 'At Buda Fence Company, we use <strong>Western Red Cedar boards with galvanized steel PostMaster posts</strong> on every <a href="https://budafenceco.com/services/wood-fence-installation" class="text-blue-600 hover:underline">wood fence installation</a>.',
    'At Buda Fence Company, we build with <strong>Western Red Cedar boards</strong> and recommend <strong>galvanized steel posts</strong> on every <a href="https://budafenceco.com/services/wood-fence-installation" class="text-blue-600 hover:underline">wood fence installation</a> (about $3 per foot more than wood posts).', note="'steel posts on every wood fence' → 'recommend steel posts' (wood posts are an option)")
sub("blog/fence-installation-cost-austin.html", "Every cedar fence we build uses galvanized steel PostMaster posts, which eliminate", "We recommend galvanized steel posts on every cedar fence (about $3 per foot more); they eliminate", note="'Every cedar fence uses PostMaster posts' → 'we recommend steel posts'")
sub("blog/fence-maintenance-central-texas.html", 'This is why we install all <a href="https://budafenceco.com/services/wood-fence-installation" class="text-blue-600 hover:underline">wood fences</a> with galvanized steel PostMaster posts', 'This is why we recommend galvanized steel posts on <a href="https://budafenceco.com/services/wood-fence-installation" class="text-blue-600 hover:underline">wood fences</a>', note="'install all wood fences with PostMaster' → 'recommend steel posts'")
sub("blog/best-fence-for-dogs-texas.html", 'We install all <a href="https://budafenceco.com/services/wood-fence-installation" class="text-blue-600 hover:underline">wood fences</a> with galvanized steel posts for maximum longevity.', 'We recommend galvanized steel posts on <a href="https://budafenceco.com/services/wood-fence-installation" class="text-blue-600 hover:underline">wood fences</a> for maximum longevity.', note="'install all wood fences with steel posts' → 'recommend'")
sub("blog/wood-vs-metal-fence-austin.html", 'we install all wood fences with <strong><a href="/services/wood-fence-installation#steel-posts" class="text-blue-600 hover:underline">galvanized steel PostMaster posts</a></strong> — not wood posts.', 'we recommend <strong><a href="/services/wood-fence-installation#steel-posts" class="text-blue-600 hover:underline">galvanized steel posts</a></strong> on every wood fence instead of wood posts.', note="'install all wood fences with PostMaster — not wood' → 'recommend steel posts'")
sub("blog/privacy-fence-styles-austin.html", "We install all horizontal fences with galvanized steel PostMaster posts", "We build horizontal fences on galvanized steel posts", note="Horizontal: 'PostMaster' → 'galvanized steel posts' (horizontal builds also use Master Halco posts)")
sub("blog/privacy-fence-styles-austin.html", "Buda Fence Company installs every privacy fence style with Western Red Cedar and galvanized steel posts.", "Buda Fence Company builds cedar privacy fences in these styles with Western Red Cedar, and we recommend galvanized steel posts on all of them.", note="'installs every style with cedar + steel posts' → cedar styles, steel posts recommended")
sub("blog/privacy-fence-styles-austin.html", "We install every style above — with Western Red Cedar, steel posts, and up to a 10-year warranty.", "We build cedar privacy fences in these styles, with steel posts and up to a 10-year warranty. Ask us about the others.", note="CTA no longer claims every style (vinyl, gabion, corrugated) is installed")
# 4 licensing advice (Texas has no fence contractor license)
sub("blog/storm-damage-fence-repair-texas.html", "<li><strong>Verify licensing and insurance</strong> — any contractor working on your property should carry general liability and workers' comp insurance.</li>",
    "<li><strong>Verify insurance</strong> — Texas doesn't license fence contractors, so ask for proof of general liability insurance before work starts.</li>", note="'Verify licensing' → 'Verify insurance' (Texas has no fence contractor license)")
# 5 services hub 'most fences in one day'
sub("services.html", '<p class="hero-panel-title">Most fences in one day</p>', '<p class="hero-panel-title">Most yards in 1–2 days</p>', note="'Most fences in one day' → 'Most yards in 1–2 days'")
# 6 metal lifespan harmonize
sub("services/metal-fence-installation.html", "30–50 years", "25–50 years", note="Metal lifespan 30–50 → 25–50 (matches blog posts)")
# 7 '25 miles' (New Braunfels, Bee Cave are farther)
M = [
 ("about.html", "serve all communities within approximately 25 miles — including", "serve communities across Central Texas — including"),
 ("about.html", "We serve all communities within approximately 25 miles of Buda, TX.", "We serve communities across Central Texas, from Austin to New Braunfels."),
 ("contact.html", "cover about 25 miles in every direction across Hays and Travis County", "work across Hays, Travis and Comal counties"),
 ("index.html", "Most of our work is within 25 miles of Buda:", "Most of our work is in and around Buda:"),
 ("index.html", "About 25 miles around Buda &mdash; Hays County and most of Austin", "Buda, Austin, Kyle, San Marcos, Dripping Springs, Wimberley and New Braunfels"),
 ("index.html", "work within about 25 miles &mdash;", "work across Central Texas &mdash;"),
 ("index.html", "work within about 25 miles —", "work across Central Texas —"),
 ("services.html", "work within about 25 miles:", "work across Central Texas:"),
 ("services.html", "about 25 miles around Buda.", "across Central Texas from our Buda base."),
 ("services/gate-installation.html", "Dripping Springs and nearby areas within about 25 miles of Buda", "Dripping Springs, San Marcos, Wimberley, New Braunfels and nearby areas"),
 ("services/deck-construction.html", "Dripping Springs and nearby areas within about 25 miles of Buda", "Dripping Springs, San Marcos, Wimberley, New Braunfels and nearby areas"),
 ("services/deck-construction.html", "about 25 miles around Buda.", "across Central Texas from our Buda base."),
 ("services/fence-staining.html", "Dripping Springs and nearby areas within about 25 miles of Buda", "Dripping Springs, San Marcos, Wimberley, New Braunfels and nearby areas"),
 ("service-areas/index.html", "serves about 25 miles around Buda:", "serves Central Texas from Buda:"),
 ("service-areas/index.html", "about 25 miles around Buda, TX —", "across Central Texas from Buda, TX —"),
 ("service-areas/index.html", "About 25 miles around Buda, TX</div>", "Central Texas, based in Buda, TX</div>"),
 ("service-areas/index.html", "we serve about 25 miles in every direction.", "we serve Central Texas from Austin to New Braunfels."),
]
for f, a, b in M:
    p = f"{R}/{f}"; s = open(p).read()
    if a in s: s = s.replace(a, b); open(p, "w").write(s); LOG.append((f, "'25 miles' wording → city list / Central Texas (New Braunfels is ~35–40 mi)", 1))
left = [f for f in glob.glob(f"{R}/**/*.html", recursive=True) if "25 miles" in open(f).read()]
print("25 miles left:", left)
json.dump(LOG, open("/home/claude/work/audit/fixlog.json", "w"), indent=1)
for l in LOG: print(l)
