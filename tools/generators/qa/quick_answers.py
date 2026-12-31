"""Add a 'Quick answers' box after the intro of four blog posts, add matching FAQPage entries,
plus a cedar-vs-pine identification section and a corrected wood-vs-metal price row."""
import re, json, html
R = "/home/claude/budafenceco/blog/"
BOX_STYLE = 'style="background:#f9fafb;border-left:4px solid #dc2626;border-radius:.5rem;padding:1.25rem 1.5rem;margin:0 0 2rem;font-family:sans-serif;"'
def box(qas):
    items = "".join(f'''
                    <div style="margin-top:1rem;">
                        <h3 style="font-size:1.05rem;font-weight:700;color:#1e3a5f;margin:0 0 .25rem;">{q}</h3>
                        <p style="margin:0;font-size:1rem;line-height:1.6;color:#374151;">{a}</p>
                    </div>''' for q, a in qas)
    return f'''
                <div class="quick-answers" {BOX_STYLE}>
                    <h2 style="font-size:1.25rem;font-weight:700;color:#1e3a5f;margin:0;">Quick Answers</h2>{items}
                </div>
'''
def strip(a): return html.unescape(re.sub(r"<[^>]+>", "", a))
def apply(slug, qas, extra=None, schema_skip=()):
    f = R + slug + ".html"; s = open(f).read()
    if 'class="quick-answers"' in s: print("already", slug); return
    h1 = s.index("<h1"); p_end = s.index("</p>", s.index('<p class="mb-6">', h1)) + 4
    s = s[:p_end] + "\n" + box(qas) + s[p_end:]
    # FAQPage schema: prepend new questions
    m = re.search(r'<script type="application/ld\+json">\s*(\{[^<]*?"@type": ?"FAQPage".*?)</script>', s, re.S)
    data = json.loads(m.group(1))
    data["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qas if q not in schema_skip] + data["mainEntity"]
    indent = "    "
    s = s[:m.start(1)] + json.dumps(data, indent=2, ensure_ascii=False).replace("\n", "\n" + indent) + "\n" + indent[:-2] + s[m.end(1):]
    if extra: s = extra(s)
    open(f, "w").write(s); print("ok", slug)

L = lambda href, t: f'<a href="{href}" style="color:#2563eb;text-decoration:underline;">{t}</a>'

# 1. Cedar vs pine
H2 = '<h2 class="text-2xl font-bold text-buda-primary mt-8 mb-4" style="font-family:sans-serif;">'
def cedar_extra(s):
    sec = f'''                {H2}How to Tell if a Fence Is Cedar or Pine</h2>
                <p class="mb-4">Once boards weather to gray, cedar and pine can look alike. Check a fresh cut or the end of a board:</p>
                <ul class="list-disc list-outside pl-6 mb-6 space-y-2">
                    <li><strong>Color:</strong> cedar is reddish-pink to tan inside. Pine is pale yellow to cream, and new pressure-treated pine often has a green or brown tint from the treatment.</li>
                    <li><strong>Smell:</strong> fresh-cut cedar has a strong, sweet "cedar chest" smell. Pine smells sappy or like resin.</li>
                    <li><strong>Weight:</strong> cedar is noticeably lighter than pine of the same size, especially treated pine, which is often still wet.</li>
                    <li><strong>Grain and knots:</strong> cedar has fine, straight, tight grain. Pine has wider growth rings, more knots and sometimes sticky sap.</li>
                    <li><strong>Marks:</strong> pressure-treated lumber often has a stamp or end tag, and many treated boards have rows of small slits from the treatment process.</li>
                </ul>
'''
    anchor = f'{H2}Which is Right for Your Austin Home?</h2>'
    assert anchor in s
    return s.replace(anchor, sec + "\n" + anchor, 1)
apply("cedar-vs-pine-fence-austin", [
 ("Is treated pine good for fencing?", f"Yes, for a budget fence. Pressure-treated pine resists rot and insects and costs less (with us, from about $22 per foot versus $30 for cedar). The trade-off: it's more likely to warp, shrink and crack as it dries in Texas heat, and it needs stain every 2–3 years."),
 ("Is cedar or pine better for a fence?", "For most Central Texas yards, cedar. It holds its shape, resists rot and insects without chemicals, and lasts 20–25 years with steel posts and stain. Pine typically lasts 10–20 years and needs more upkeep."),
 ("How much more does a cedar fence cost than pine?", f"About $8 per foot. A 6-foot pine privacy fence starts at about $22 per foot installed; cedar starts at $30 ($33 with steel posts). On a 150-foot backyard, that's roughly $1,200 more for cedar. See the {L('/blog/fence-installation-cost-austin','2026 cost guide')}."),
 ("Can you build a cedar fence with pressure-treated posts?", f"Yes, cedar on treated wood posts is the standard build at $30 per foot. Treated posts still rot at the ground line over time, so we recommend {L('/services/wood-fence-installation#steel-posts','galvanized steel posts')} for about $3 per foot more."),
], cedar_extra)

# 2. Austin permit guide
apply("austin-fence-permit-guide", [
 ("How tall can a fence be in Austin?", "Up to 7 feet without a permit in most yards. A fence taller than 7 feet anywhere, or taller than 6 feet along a public street or sidewalk (not an alley), needs a City of Austin permit. Most backyard privacy fences are 6 feet, and your HOA may set a lower limit."),
 ("Do I need a permit to build a fence in Austin?", "Usually not, for a standard 6-foot backyard fence. You need one if the fence is over 7 feet, over 6 feet along a public street or sidewalk, or anywhere in a floodplain. Even without a permit, the fence must still meet city rules on materials, setbacks and corner visibility."),
])

# 3. Wood vs metal
def metal_extra(s):
    old_row = '''<td>Cedar + Steel PostMaster Posts</td>
                                <td>$22 – $30</td>
                                <td>$3,300 – $4,500</td>'''
    assert old_row in s
    s = s.replace(old_row, '''<td>Cedar + Steel PostMaster Posts</td>
                                <td>$33 – $42</td>
                                <td>$4,950 – $6,300</td>''')
    old_cost = '''<td class="text-green-700 font-semibold">Lower ($30–$42/LF)</td>
                                <td>Higher ($25–$55+/LF)</td>'''
    assert old_cost in s
    s = s.replace(old_cost, '''<td>Cedar from $30/LF</td>
                                <td>Chain link from $21/LF; aluminum &amp; iron $28–$55+/LF</td>''')
    old_a = "Wood fences are generally less expensive upfront, starting at $30–$42 per linear foot installed in Central Texas. Metal fences typically run $25–$55+ per linear foot but require significantly less maintenance over time."
    new_a = "It depends on the metal. Chain link is the least expensive, starting around $21 per foot. A cedar privacy fence starts at $30 per foot, and ornamental aluminum and wrought iron usually cost about the same or more, at roughly $28–$55+ per foot, but need far less maintenance over time."
    assert s.count(old_a) >= 1, "old answer"
    s = s.replace(old_a, new_a)
    return s
apply("wood-vs-metal-fence-austin", [
 ("Are metal fences cheaper than wood?", f"Chain link is: galvanized chain link starts around $21 per foot, versus $30 for a cedar privacy fence. Ornamental aluminum and wrought iron usually cost about the same as cedar or more per foot, but they last longer with almost no upkeep. See {L('/services/chain-link-fence-installation','chain link prices')}."),
 ("Is a metal fence better than a wood fence?", "It depends on the job. Metal is better for front yards, pools and low upkeep, and lasts 25–50+ years. Wood is better for privacy, dogs and backyards. Many Central Texas homes use both: metal in front, cedar privacy along the sides and back."),
], metal_extra, schema_skip=("Are metal fences cheaper than wood?",))

# 4. Dogs
def dog_extra(s):
    sec = f'''                {H2}Which Fence Materials and Products Hold Up Best for Dogs?</h2>
                <p class="mb-4">Dog owners often ask which brands to trust. For a dog fence, the material grade and how it's installed matter more than the name on the box. What we look for:</p>
                <ul class="list-disc list-outside pl-6 mb-6 space-y-2">
                    <li><strong>Galvanized steel posts</strong> (we use PostMaster steel posts) set in concrete, so a dog leaning or jumping on the fence can't loosen it, and the posts won't rot at the ground.</li>
                    <li><strong>Thick cedar pickets</strong>, 5/8" or 3/4" Western Red Cedar, on three rails, so boards don't bow or pop loose when a large dog pushes on them.</li>
                    <li><strong>Black vinyl-coated chain link</strong> instead of bare galvanized when budget matters. It's tough, hard to chew and blends into the yard.</li>
                    <li><strong>Powder-coated aluminum or iron with wire mesh backing</strong> for small dogs, so they can't slip between the pickets.</li>
                    <li><strong>A dig barrier</strong> for diggers: a concrete footer or buried wire along the bottom of the fence.</li>
                    <li><strong>Solid gates and latches</strong> with no gaps under the gate, since gates are where most dogs get out.</li>
                </ul>
'''
    anchor = f'{H2}Special Considerations for Texas</h2>'
    assert anchor in s
    return s.replace(anchor, sec + "\n" + anchor, 1)
apply("best-fence-for-dogs-texas", [
 ("Which fence materials hold up best for dogs?", "Galvanized steel posts set in concrete, thick 5/8\" or 3/4\" cedar pickets on three rails, and black vinyl-coated chain link. These stand up to leaning, jumping and chewing far better than thin pickets on wood posts or bare chain link."),
 ("What is the best low-maintenance fence for dogs?", f"Black vinyl-coated chain link or powder-coated aluminum with wire mesh backing. Neither needs stain. If you want privacy, a cedar fence on {L('/services/wood-fence-installation#steel-posts','steel posts')} needs only a stain every 2–3 years."),
], dog_extra)
