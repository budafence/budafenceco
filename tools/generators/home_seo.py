import re, json, sys
P = sys.argv[1]
h = open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global h
    n = h.count(old)
    assert n == count, (old[:80], n)
    h = h.replace(old, new)

TITLE = "Fence Company in Buda, TX | Buda Fence Company"
DESC = ("Family-owned fence company in Buda, TX since 2016. Cedar wood, iron, aluminum and chain link "
        "fences, gates and repair. Free estimates: (512) 710-7116.")
assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))

h = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', h, count=1)
h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', h, count=1)
for prop in ('og:title', 'twitter:title'):
    h = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")' % prop, r'\g<1>' + TITLE + r'\g<2>', h)
for prop in ('og:description', 'twitter:description'):
    h = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")' % prop, r'\g<1>' + DESC + r'\g<2>', h)

# H1
rep('<h1 class="hero-h1">Fence Company Serving Buda, Austin & Central Texas</h1>',
    '<h1 class="hero-h1">Fence Company in Buda, TX<span class="hero-h1-sub">Serving Austin, Kyle, Dripping Springs &amp; Central Texas</span></h1>')

CSS = """
        .hero-h1-sub { display: block; font-size: 1.25rem; font-weight: 600; color: #cbd5e1; margin-top: .5rem; line-height: 1.35; }
        @media(min-width:768px){ .hero-h1-sub { font-size: 1.5rem; } }
        /* ===== AT A GLANCE ===== */
        .glance-section { background: #f9fafb; padding: 4.5rem 0; }
        .glance-grid { display: grid; gap: 2rem; align-items: start; }
        @media(min-width:1024px){ .glance-grid { grid-template-columns: 1.25fr 1fr; gap: 3rem; } }
        .glance-text p { color: #374151; font-size: 1.0625rem; line-height: 1.7; margin-top: 1rem; }
        .glance-text a { color: #dc2626; font-weight: 600; }
        .glance-chips { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1.5rem; }
        .glance-chips a { display: inline-block; background: #fff; border: 1px solid #e5e7eb; color: #1e293b; font-weight: 600; font-size: .9375rem; padding: .5rem .9rem; border-radius: 999px; text-decoration: none; }
        .glance-chips a:hover { border-color: #dc2626; color: #dc2626; }
        .glance-facts { background: #fff; border: 1px solid #e5e7eb; border-top: 4px solid #dc2626; border-radius: .75rem; padding: 1.5rem; box-shadow: 0 2px 8px rgba(0,0,0,.05); }
        .glance-facts h3 { font-size: 1.125rem; font-weight: 700; color: #111827; margin-bottom: .75rem; }
        .glance-facts dl { display: grid; grid-template-columns: auto 1fr; gap: .55rem 1rem; font-size: .9375rem; }
        .glance-facts dt { font-weight: 700; color: #1e293b; }
        .glance-facts dd { color: #475569; margin: 0; }
        .glance-facts dd a { color: #dc2626; font-weight: 600; }
        @media(max-width:400px){ .glance-facts dl { grid-template-columns: 1fr; gap: .15rem; } .glance-facts dd { margin-bottom: .5rem; } }
"""
rep('        .h-12 { height: 3rem; }', CSS.rstrip('\n') + '\n        .h-12 { height: 3rem; }')

GLANCE = """        <!-- ===== AT A GLANCE (GEO / ENTITY SUMMARY) ===== -->
        <section class="glance-section" aria-labelledby="glance-heading">
            <div class="container">
                <div class="glance-grid">
                    <div class="glance-text">
                        <h2 id="glance-heading" class="section-heading">Buda's Local Fence Company</h2>
                        <p><strong>Buda Fence Company is a family-owned fence contractor based in Buda, Texas.</strong> Owner William Espich started the company in 2016, and his family has lived in Buda for about a decade. We've built more than 5,000 fences since then &mdash; cedar privacy fences on steel posts, wrought iron and aluminum, chain link, custom gates and decks &mdash; and we repair every type of fence we install.</p>
                        <p>Most of our work is within 25 miles of Buda: <a href="/service-areas/buda">fence installation in Buda</a> neighborhoods like Sunfield, Garlic Creek and Whispering Hollow, plus <a href="/service-areas/austin">South and West Austin</a>, <a href="/service-areas/kyle">Kyle</a> and <a href="/service-areas/dripping-springs">Dripping Springs</a>. We pull the permit when your city requires one, and William is on every job.</p>
                        <div class="glance-chips" aria-label="Popular fence services in Buda">
                            <a href="/services/wood-fence-installation">Cedar privacy fences</a>
                            <a href="/services/wood-fence-installation#steel-posts">Steel post fences</a>
                            <a href="/services/metal-fence-installation">Iron &amp; metal fences</a>
                            <a href="/services/chain-link-fence-installation">Chain link fences</a>
                            <a href="/service-areas/buda">Gates &amp; fence staining in Buda</a>
                            <a href="/services/fence-repair">Fence repair</a>
                            <a href="/services/deck-construction">Decks</a>
                        </div>
                    </div>
                    <div class="glance-facts">
                        <h3>Buda Fence Company at a glance</h3>
                        <dl>
                            <dt>Founded</dt><dd>2016 in Buda, TX</dd>
                            <dt>Owner</dt><dd>William Espich</dd>
                            <dt>Based in</dt><dd>Buda, TX 78610 (we come to you)</dd>
                            <dt>Phone</dt><dd><a href="tel:5127107116">(512) 710-7116</a></dd>
                            <dt>Fences built</dt><dd>5,000+</dd>
                            <dt>Service area</dt><dd>About 25 miles around Buda &mdash; Hays and southern Travis County</dd>
                            <dt>Warranty</dt><dd>Up to 10 years on your installation</dd>
                            <dt>Insurance</dt><dd>$1M liability</dd>
                            <dt>Member</dt><dd>Buda Area Chamber of Commerce; American Fence Association</dd>
                            <dt>Estimates</dt><dd>Free, written, usually the same day</dd>
                        </dl>
                    </div>
                </div>
            </div>
        </section>
"""
rep('        <!-- ===== MATERIALS ===== -->', GLANCE + '        <!-- ===== MATERIALS ===== -->')

# Buda area card
rep('<p>Our home base — Sunfield, Stoneridge, Whispering Hollow & all of Buda</p>',
    '<p>Our home base — Sunfield, Garlic Creek, Whispering Hollow, Elm Grove, Leisurewoods & all of Buda</p>')

# ---- FAQ: rewrite visible list, then rebuild FAQPage JSON from it ----
FAQ = [
    ("How much does a fence cost in Buda and Austin, TX?",
     'A Western Red Cedar privacy fence costs <strong>$30 per linear foot with wood posts or $33 with galvanized steel posts</strong>. Board-on-board cedar is $42 and horizontal cedar is $39 per foot on steel posts. A typical 150-foot backyard with steel posts and one walk gate runs about $5,100&ndash;$5,250. Metal, chain link, rock and old-fence removal are quoted with your job. See the <a href="/blog/fence-installation-cost-austin">2026 fence cost guide</a> or call <a href="tel:5127107116">(512) 710-7116</a> for a free written estimate.'),
    ("How long does fence installation take?",
     'Most residential projects under about 100 linear feet are finished in <strong>one day</strong>. We show up on time, install the fence, haul away your old fence (removal is quoted with your project), clean up and walk the finished fence with you. Larger or more complex jobs may take two or three days &mdash; we&rsquo;ll tell you up front.'),
    ("Do you offer free estimates?",
     'Yes &mdash; free, no-obligation written estimates on every project, usually the same day you call. We walk your property, measure the line and give you exact materials and cost. Call <a href="tel:5127107116">(512) 710-7116</a> or <a href="/contact">request an estimate online</a>.'),
    ("Do you pull the fence permit?",
     'Yes. When your city requires a permit for the fence, we pull it as part of the job. In Buda city limits, a new or relocated fence needs a city permit, while replacing an existing fence under 7 feet in the same spot is exempt &mdash; <a href="/service-areas/buda">see Buda fence rules</a>. For Austin, see our <a href="/blog/austin-fence-permit-guide">Austin fence permit guide</a>.'),
    ("Do you install steel post fences?",
     'Yes &mdash; it&rsquo;s what we recommend on every wood fence. We set PostMaster and 2-3/8&quot; round galvanized steel posts in concrete for about $3 more per linear foot. Steel posts don&rsquo;t rot in Buda&rsquo;s clay soil the way wood posts do. <a href="/services/wood-fence-installation#steel-posts">More on steel posts</a>.'),
    ("Are you licensed and insured?",
     'Texas does not require a state license for fence contractors. We carry <strong>$1,000,000 in liability insurance</strong>, we&rsquo;re members of the Buda Area Chamber of Commerce and the American Fence Association, and every installation comes with <strong>up to a 10-year warranty</strong>. If something isn&rsquo;t right because of our work, we come back and fix it at no charge.'),
    ("Do you repair existing fences?",
     'Yes. <a href="/services/fence-repair">Fence repair</a> is one of our core services. Post replacement is $175 per post, with discounts when several posts are replaced at once. We fix storm damage, rotted posts, broken boards, sagging gates and leaning fence lines &mdash; and we&rsquo;ll tell you honestly whether repair or replacement makes more sense.'),
    ("What areas do you serve?",
     'We&rsquo;re based in <strong>Buda, TX</strong> and work within about 25 miles &mdash; <a href="/service-areas/buda">Buda</a>, <a href="/service-areas/austin">South, Southwest, Central and West Austin</a>, <a href="/service-areas/kyle">Kyle</a>, <a href="/service-areas/dripping-springs">Dripping Springs</a>, San Marcos, Wimberley, Driftwood and surrounding Hays County. Call to confirm your address.'),
]
start = h.index('<div class="faq-list">')
end = h.index('</div>', h.index('</details>', h.rindex('</details>', start, h.index('<!-- ===== CTA ===== -->')) ))
items = '\n'.join(f'                    <details>\n                        <summary>{q}</summary>\n                        <p>{a}</p>\n                    </details>' for q, a in FAQ)
h = h[:start] + '<div class="faq-list">\n' + items + '\n                ' + h[end:]

def plain(s):
    s = re.sub(r'<[^>]+>', '', s)
    import html as _h
    return _h.unescape(s)
faq_json = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ]}
h = re.sub(r'(<script type="application/ld\+json">\s*)\{"@context":"https://schema.org","@type":"FAQPage".*?(\s*</script>)',
           lambda m: m.group(1) + json.dumps(faq_json, ensure_ascii=False, separators=(',', ':')) + m.group(2), h, count=1, flags=re.S)

# sanity
assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', h)
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
    json.loads(m.group(1))
open(P, 'w', encoding='utf-8').write(h)
print('ok', len(TITLE), len(DESC))
