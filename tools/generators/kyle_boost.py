import re,json,sys
f=sys.argv[1]; s=open(f).read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:60],c); s=s.replace(a,b)
rep('A crew builds about 100 feet a day, so most backyard fences take 1–2 days.','A crew builds about 100 feet a day, so most backyard fences take 1–2 days.',2)
rep('Installed in one day on most yards','About 100 feet of fence a day')
rep("We're typically booked about a month out; smaller jobs (250 feet or less) can often fit in within 1–2 weeks.","Short runs are done in a day and most backyards in 1–2 days. We're typically booked about a month out; smaller jobs (250 feet or less) can often fit in within 1–2 weeks.")
rep('<div class="trust-badge-text">Same-Day<br>Completion Available</div>','<div class="trust-badge-text">Most Yards<br>Done in 1–2 Days</div>')
rep('A crew builds about 100 feet a day, so most yards take 1–2 days.','A crew builds about 100 feet a day, so most yards take 1–2 days.')
# 3-column services grid
rep('@media(min-width:1024px){ .services-grid { grid-template-columns: repeat(4,1fr); } }','@media(min-width:1024px){ .services-grid { grid-template-columns: repeat(3,1fr); } }')
def card(img,w,h,alt,title,blurb,items,href,link):
    lis=''.join(f'<li><span aria-hidden="true">✓</span> {i}</li>' for i in items)
    return f'''                    <article class="service-card">
                        <img src="/images/{img}-800w.webp" srcset="/images/{img}-480w.webp 480w, /images/{img}-640w.webp 640w, /images/{img}-800w.webp 800w" sizes="(min-width: 1024px) 400px, (min-width: 640px) 50vw, 100vw" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">
                        <div class="service-card-body">
                            <h3>{title}</h3>
                            <p>{blurb}</p>
                            <ul>{lis}</ul>
                            <a href="{href}" class="card-link">{link} <span aria-hidden="true">→</span></a>
                        </div>
                    </article>
'''
new=card('black-metal-gate-card',800,600,'Black metal walk gate on an iron fence','Gates &amp; Gate Openers','Walk gates, double drive gates and gate repairs, plus solar automatic openers for Kyle driveways and acreage.',['Walk gates from $150','Drive gates from $450–$600','Solar openers (Ghost Controls)','Sagging gate repair'],'/services/gate-installation','Kyle gate installation') + card('stained-cedar-fence',800,600,'Freshly stained cedar privacy fence','Fence Staining','Bring a gray Kyle fence back to color and protect it from the sun, in the stain color your HOA allows.',['From $5 per foot per side','$550 minimum','Ready Seal oil-based stain','Yard protected with drop cloths'],'/services/fence-staining','Kyle fence staining')
anchor='''                            <a href="/services/fence-repair" class="card-link">Kyle fence repair <span aria-hidden="true">→</span></a>
                        </div>
                    </article>
'''
rep(anchor, anchor+new)
rep('All Services, Including Deck Construction →','All Services, Including Decks →')
# new FAQs (visible + schema)
faqs=[("Do you install gates and automatic gate openers in Kyle?","Yes. We build walk gates from $150 and 10-foot double drive gates from $450–$600, repair sagging gates, and install solar-powered automatic gate openers — we prefer Ghost Controls — for Kyle driveways and acreage. See <a href=\"/services/gate-installation\">gate installation</a>."),
      ("Do you stain fences in Kyle?","Yes. Fence staining starts at $5 per linear foot per side, with a $550 minimum. We use Ready Seal oil-based stain, protect your yard with drop cloths and match the stain color your HOA allows. See <a href=\"/services/fence-staining\">fence staining</a>.")]
vis=''.join(f'''                    <details>
                        <summary>{q}</summary>
                        <p>{a}</p>
                    </details>
''' for q,a in faqs)
a2='''                        <summary>How soon can you install a fence in Kyle?</summary>'''
i=s.index(a2); j=s.index('</details>',i)+len('</details>\n')
s=s[:j]+vis+s[j:]
# schema FAQPage
m=None
for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
    if '"FAQPage"' in mm.group(1): m=mm
obj=json.loads(m.group(1))
def add(o):
    if isinstance(o,dict):
        if o.get('@type')=='FAQPage':
            for q,a in faqs: o['mainEntity'].append({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r'<[^>]+>','',a)}})
            return True
        return any(add(v) for v in o.values())
    if isinstance(o,list): return any(add(v) for v in o)
    return False
assert add(obj)
txt=json.dumps(obj,ensure_ascii=False,indent=2) if '\n' in m.group(1).strip() else json.dumps(obj,ensure_ascii=False)
s=s[:m.start(1)]+'\n'+txt+'\n'+s[m.end(1):]
open(f,'w').write(s); print('ok')
