"""Site-wide claims cleanup (William's answers 2026-12-01: pine on request, haul-away quoted per job,
~10 years in Buda, AFA current, homepage/About reviews unconfirmed -> Google reviews link)."""
import re, json, os
os.chdir("/home/claude/budafenceco")
G_READ, G_WRITE = "https://g.page/r/CchtpxVnPmrGEAE", "https://g.page/r/CchtpxVnPmrGEAE/review"

def edit(f, pairs, regex=False):
    h = open(f).read()
    for a, b in pairs:
        if regex:
            h2, n = re.subn(a, b, h, flags=re.S)
            assert n, f"{f}: regex not found: {a[:70]}"
            h = h2
        else:
            assert a in h, f"{f}: not found: {a[:70]}"
            h = h.replace(a, b)
    open(f, "w").write(h)

GOOGLE_BLOCK = f"""<div style="max-width:42rem;margin:2rem auto 0;text-align:center;background:#fff;border:2px solid #e5e7eb;border-radius:.75rem;padding:2rem 1.5rem;">
                    <p style="font-size:1.125rem;color:#1e293b;font-weight:600;">Our reviews live on Google, where every one comes from a real customer.</p>
                    <p style="color:#475569;margin-top:.5rem;">Read what Buda, Austin and Kyle homeowners say about their fences — and if we've built yours, we'd be grateful for a review.</p>
                    <div style="display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;margin-top:1.25rem;">
                        <a href="{G_READ}" target="_blank" rel="noopener" style="background:#dc2626;color:#fff;padding:.75rem 1.5rem;border-radius:.5rem;font-weight:600;text-decoration:none;">Read our Google reviews →</a>
                        <a href="{G_WRITE}" target="_blank" rel="noopener" style="border:2px solid #1e293b;color:#1e293b;padding:.65rem 1.4rem;border-radius:.5rem;font-weight:600;text-decoration:none;">Leave a review</a>
                    </div>
                </div>"""

# ---------------- homepage
edit("index.html", [
    ('<p class="hero-panel-title">Western Red Cedar Only</p>', '<p class="hero-panel-title">Western Red Cedar</p>'),
    ("<h3>Western Red Cedar Only</h3>\n                        <p>We never substitute pressure-treated pine. Western Red Cedar is naturally rot-resistant, insect-resistant, and holds stain dramatically better under Central Texas UV.</p>",
     "<h3>Western Red Cedar</h3>\n                        <p>Western Red Cedar is our recommended picket and comes on our Better and Best builds (pressure-treated pine only on request). Cedar is naturally rot-resistant, insect-resistant, and holds stain dramatically better under Central Texas UV.</p>"),
    ('content="Buda & Austin\'s most trusted fence contractor.', 'content="Buda & Austin fence contractor.'),
    ("We show up on time, install the fence, haul away your old fence, clean up the site, and do a final walkthrough with you before we leave.",
     "We show up on time, install the fence, haul away your old fence (removal is quoted with your project), clean up the site, and do a final walkthrough with you before we leave."),
])
h = open("index.html").read()
i = h.index('<section class="reviews-section"'); j = h.index("</section>", i) + len("</section>")
new = f"""<section class="reviews-section" aria-labelledby="reviews-heading">
            <div class="container">
                <div style="text-align:center;">
                    <h2 id="reviews-heading" class="section-heading">See What Your Neighbors Say</h2>
                    <p class="section-sub" style="margin:0 auto;">Real reviews from Buda, Austin and Kyle homeowners on our Google Business Profile.</p>
                </div>
                {GOOGLE_BLOCK}
            </div>
        </section>"""
h = h[:i] + new + h[j:]
open("index.html", "w").write(h)

# ---------------- About
edit("about.html", [
    ("4.9 Stars · 122+ Reviews</span>", "American Fence Association Member</span>"),
    ("Since 2015, 5,000+ fence installations", "Since 2016, 5,000+ fence installations"),
    ("was founded in 2015 by William Espich, a Buda native who got tired of watching homeowners overpay",
     "was founded in 2016 by William Espich, who has called Buda home with his family for about a decade and got tired of watching homeowners overpay"),
    ("<h3>Western Red Cedar Only</h3><p>We never use pressure-treated pine. Western Red Cedar is naturally rot-resistant",
     "<h3>Western Red Cedar</h3><p>Western Red Cedar is our recommended picket and comes on our Better and Best builds (pressure-treated pine only on request). It's naturally rot-resistant"),
    ("<strong>Western Red Cedar only</strong> — No cheap pressure-treated pine substitutes", "<strong>Western Red Cedar recommended</strong> — pine only if you ask for it"),
    ("We use <strong>Western Red Cedar only</strong> (no pressure-treated pine) in both", "<strong>Western Red Cedar</strong> is our standard (pressure-treated pine on request) in both"),
    ("We only use <strong>Western Red Cedar</strong> pickets — not pressure-treated pine.", "<strong>Western Red Cedar</strong> pickets are our standard — pressure-treated pine only on request."),
    ("including hauling away your old fence.", "including hauling away your old fence (removal is quoted with your project)."),
])
h = open("about.html").read()
h = h.replace("10+ Years in Central Texas", "Since 2016 in Central Texas")
h = re.sub(r"([Ss])ince 2015", r"\g<1>ince 2016", h)
i = h.index('<section class="section reviews-section"'); j = h.index("</section>", i) + len("</section>")
h = h[:i] + f"""<section class="section reviews-section" aria-labelledby="reviews-heading">
                <h2 id="reviews-heading">See What Your Neighbors Say</h2>
                <p class="subtitle">Real reviews from Buda, Austin and Kyle homeowners on our Google Business Profile.</p>
                {GOOGLE_BLOCK}
            </section>""" + h[j:]
open("about.html", "w").write(h)

# ---------------- Services hub
edit("services.html", [
    ('<span aria-hidden="true">🏆</span> 5,000+ Fences Installed | 122+ Five-Star Reviews</div>', '<span aria-hidden="true">🏆</span> 5,000+ Fences Installed | Since 2016</div>'),
    ('<div class="text-3xl font-bold text-buda-primary">10+ Years</div><div class="text-gray-600">In Business</div>', '<div class="text-3xl font-bold text-buda-primary">Since 2016</div><div class="text-gray-600">Family-Owned in Buda</div>'),
    ('<div class="text-3xl font-bold text-buda-primary">4.9<span aria-hidden="true">★</span></div><div class="text-gray-600">Average Rating</div>', '<div class="text-3xl font-bold text-buda-primary">5-Year</div><div class="text-gray-600">Workmanship Warranty</div>'),
    ('<h3 class="text-xl font-bold text-buda-primary mb-2">122+ Five-Star Reviews</h3><p class="text-gray-700">Our customers love the work we do, and we\'re committed to earning your trust with every project.</p>',
     f'<h3 class="text-xl font-bold text-buda-primary mb-2">Real Google Reviews</h3><p class="text-gray-700">Every review is from a real customer. <a href="{G_READ}" target="_blank" rel="noopener" class="text-buda-secondary font-semibold">Read them on Google →</a></p>'),
    ("Premium cedar or pressure-treated pine with metal posts for maximum durability.", "Western Red Cedar as standard (pine on request), with steel posts recommended for maximum durability."),
])
# ---------------- Chain link
edit("services/chain-link-fence-installation.html", [
    ('<div class="text-3xl font-bold text-buda-primary">4.9<span aria-hidden="true">★</span></div><div class="text-gray-600">Google Rating</div>', '<div class="text-3xl font-bold text-buda-primary">5-Year</div><div class="text-gray-600">Workmanship Warranty</div>'),
])
# ---------------- Wood fence
edit("services/wood-fence-installation.html", [
    ('"text":"Yes! We demo and haul away your old existing fence at no extra charge."', '"text":"Yes. We demo and haul away your old fence; removal is quoted with your project based on the length and material."'),
    ("We demo and haul away your old existing fence at no extra charge. Our team thoroughly cleans", "We demo and haul away your old fence — removal is quoted with your project. Our team thoroughly cleans"),
    ("<span>Free old fence removal & haul away</span>", "<span>Old fence removal & haul away available</span>"),
    ("<span>Steel posts on every fence</span>", "<span>Steel posts recommended on every fence</span>"),
])
h = open("services/wood-fence-installation.html").read()
h = h.replace("We demo and haul away your old existing fence at no extra charge. This is included in all our installation quotes.", "We demo and haul away your old fence; removal is quoted with your project based on the length and material.")
assert "no extra charge" not in h, "wood: no extra charge remains"
open("services/wood-fence-installation.html", "w").write(h)
# ---------------- Service areas hub
edit("service-areas/index.html", [("10+ years of experience with local soil conditions", "Since 2016, experience with local soil conditions")])
# ---------------- Blog cost guide
edit("blog/fence-installation-cost-austin.html", [("We only install <strong>Western Red Cedar</strong> pickets — no pressure-treated pine.", "<strong>Western Red Cedar</strong> is our standard picket — we build pressure-treated pine only on request.")])

# ---------------- site-wide: founding year + schema identical to homepage, no ratings
home = open("index.html").read()
biz = json.loads(re.findall(r'<script type="application/ld\+json">(.*?)</script>', home, re.S)[0])
biz["sameAs"] = [u for u in biz.get("sameAs", []) if "google.com/maps" not in u] + [G_READ]
home_new = re.sub(r'(<script type="application/ld\+json">\s*)(\{"@context":"https://schema.org","@type":"LocalBusiness".*?\})(\s*</script>)',
                  lambda m: m.group(1) + json.dumps(biz, ensure_ascii=False, separators=(",", ":")) + m.group(3), home, count=1, flags=re.S)
open("index.html", "w").write(home_new)
BIZ_TYPES = {"LocalBusiness", "HomeAndConstructionBusiness", "GeneralContractor", "Organization", "ProfessionalService", "HomeAndConstructionBusiness"}
import subprocess
files = [f for f in subprocess.check_output(["git", "ls-files", "*.html"]).decode().split() if "google08" not in f and "comparison" not in f]
for f in files:
    h = open(f).read(); orig = h
    h = re.sub(r"([Ss])ince 2015", r"\g<1>ince 2016", h)
    h = h.replace("founded in 2015", "founded in 2016").replace("Founded in 2015", "Founded in 2016").replace('"foundingDate":"2015"', '"foundingDate":"2016"').replace('"foundingDate": "2015"', '"foundingDate": "2016"')
    def fix_block(m):
        raw = m.group(2)
        try: d = json.loads(raw)
        except Exception: return m.group(0)
        def scrub(x):
            if isinstance(x, dict):
                if x.get("@type") in BIZ_TYPES and f != "index.html" and ("address" in x or "telephone" in x):
                    return dict(biz)
                return {k: scrub(v) for k, v in x.items() if k not in ("aggregateRating", "review", "reviewCount")}
            if isinstance(x, list): return [scrub(v) for v in x]
            return x
        d2 = scrub(d)
        if d2 == d: return m.group(0)
        return m.group(1) + json.dumps(d2, ensure_ascii=False) + m.group(3)
    h = re.sub(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', fix_block, h, flags=re.S)
    if h != orig:
        open(f, "w").write(h); print("updated", f)
