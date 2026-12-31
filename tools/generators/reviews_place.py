import re, pathlib
R = pathlib.Path('/home/claude/budafenceco')
Q = {
 'nathan':  ("Stop searching for your next fencing company. William and his team are incredible. They are responsive, professional, and great people.", "Nathan B.", "Austin", "Fence replacement"),
 'thomas':  ("Great job and looks fantastic. Really appreciate the fact the owner was there hands on doing the work making sure done right and answer any concerns!", "Thomas R.", "Buda", "Fence section &amp; gate"),
 'jeremiah':("William was very responsive, and did a great job on my entire fence replacement. If I ever need anything fence related I'll be reaching back out to William.", "Jeremiah B.", "Kyle", "Full fence replacement"),
 'barry':   ("Great service! Made a back fence gate adjustment free of charge a year after I bought the gate.", "Barry S.", "Buda", "Gate adjustment"),
 'christie':("They came and repaired my fence yesterday! They did a great job!", "Christie L.", "Kyle", "Fence repair"),
 'ali':     ("Wonderful service. Great experience! Highly recommend.", "Ali T.", "Buda", "Full fence replacement"),
 'petrita': ("We had a great experience with Buda Fence Company. I ended up coordinating the repair with three of my neighbors…", "Petrita S.", "Buda", "Fence repair shared with neighbors"),
 'annelia': ("William did a great job re-building my gate. He arrived early, got the work done quickly and cleaned after. I will use Buda Fence Company again.", "Annelia W.", "Austin", "Gate rebuild"),
 'rick':    ("Buda Fence did great work on replacing our fence posts. Quick and efficient.", "Rick R.", None, "Fence post replacement"),
}
def fig(k):
    q,n,c,p = Q[k]
    meta = f"{c} · {p}" if c else p
    return f'<figure class="review-quote"><blockquote>“{q}”</blockquote><figcaption>— {n}, {meta} · <span>Google review</span></figcaption></figure>'
IND = ' '*20
def figs(keys): return '\n'.join(IND+fig(k) for k in keys)

# 1) service pages: replace reviews list
SVC = {
 'services/gate-installation.html': ['annelia','barry','thomas'],
 'services/fence-repair.html': ['christie','petrita','rick','barry'],
 'services/wood-fence-installation.html': ['jeremiah','nathan','ali','thomas'],
}
pat = re.compile(r'(aria-labelledby="reviews-heading">.*?<div class="ranch-list">\n)(.*?)(\n\s*</div>)', re.S)
for f,keys in SVC.items():
    p=R/f; s=p.read_text()
    s2,n = pat.subn(lambda m: m.group(1)+figs(keys)+m.group(3), s, count=1)
    assert n==1, f; p.write_text(s2); print('replaced', f)

# 2) remaining pages: relabel existing quotes with city + project
byname = {v[1]:k for k,v in Q.items()}
cap = re.compile(r'<figcaption>— ([A-Z][a-z]+ [A-Z]\.), <span>Customer review</span></figcaption>')
for f in ['services.html','services/fence-staining.html','services/deck-construction.html','service-areas/index.html']:
    p=R/f; s=p.read_text()
    def rep(m):
        k=byname[m.group(1)]; _,n,c,pr=Q[k]
        return f'<figcaption>— {n}, {c} · {pr} · <span>Google review</span></figcaption>'
    s2,n=cap.subn(rep,s); p.write_text(s2); print('relabeled',n,f)

# 3) city pages: add reviews section before resources
CSS = """        .review-quote { margin: 0; background: #fff; border: 2px solid #e5e7eb; border-radius: .625rem; padding: 1.25rem 1.35rem; }
        .review-quote blockquote { margin: 0; color: #1e293b; font-size: 1rem; line-height: 1.65; }
        .review-quote figcaption { margin-top: .6rem; color: #475569; font-size: .9rem; font-weight: 600; }
        .review-quote figcaption span { color: #dc2626; font-weight: 600; }
"""
CITY = {'buda':('Buda',['thomas','ali','barry','petrita']), 'kyle':('Kyle',['jeremiah','christie']), 'austin':('Austin',['nathan','annelia'])}
for slug,(city,keys) in CITY.items():
    p=R/f'service-areas/{slug}.html'; s=p.read_text()
    assert 'review-quote' not in s
    anchor='        @media (min-width: 768px) { .ranch-list { grid-template-columns: repeat(2, 1fr); } }\n'
    assert s.count(anchor)==1; s=s.replace(anchor, anchor+CSS)
    sec=f'''        <section class="city-rules" aria-labelledby="reviews-heading">
            <div class="container narrow">
                <h2 id="reviews-heading" class="section-heading">What {city} Customers Say</h2>
                <p class="section-sub">Google reviews from {city} homeowners, with the work we did for each.</p>
                <div class="ranch-list">
{figs(keys)}
                </div>
                <p class="note"><a href="https://g.page/r/CchtpxVnPmrGEAE" target="_blank" rel="noopener">Read all our Google reviews →</a> &nbsp;·&nbsp; <a href="https://g.page/r/CchtpxVnPmrGEAE/review" target="_blank" rel="noopener">Leave a review</a></p>
            </div>
        </section>
'''
    a2='        <section class="resources-section" aria-labelledby="resources-heading">'
    assert s.count(a2)==1; s=s.replace(a2, sec+a2); p.write_text(s); print('city',slug)

# 4) homepage: 3 review cards
p=R/'index.html'; s=p.read_text()
old_start='                <div style="max-width:42rem;margin:2rem auto 0;text-align:center;background:#fff;border:2px solid #e5e7eb;border-radius:.75rem;padding:2rem 1.5rem;">'
i=s.index(old_start); j=s.index('                </div>\n            </div>\n        </section>\n        <!-- ===== BLOG RESOURCES', i)
def card(k):
    q,n,c,pr=Q[k]
    return f'''                    <div class="review-card"><span class="review-badge">Google review</span><div class="review-stars" aria-label="5 out of 5 stars">★★★★★</div><p class="review-text">“{q}”</p><p class="review-author">{n}</p><p class="review-location">{c} · {pr}</p></div>'''
new=f'''                <div class="reviews-grid">
{chr(10).join(card(k) for k in ['nathan','jeremiah','thomas'])}
                </div>
                <div style="display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;margin-top:2rem;">
                    <a href="https://g.page/r/CchtpxVnPmrGEAE" target="_blank" rel="noopener" style="background:#dc2626;color:#fff;padding:.75rem 1.5rem;border-radius:.5rem;font-weight:600;text-decoration:none;">Read all our Google reviews →</a>
                    <a href="https://g.page/r/CchtpxVnPmrGEAE/review" target="_blank" rel="noopener" style="border:2px solid #1e293b;color:#1e293b;padding:.65rem 1.4rem;border-radius:.5rem;font-weight:600;text-decoration:none;">Leave a review</a>
'''
s=s[:i]+new+s[j:]
p.write_text(s); print('home')
