"""Add Bee Cave + Steel Post pages to hubs, homepage, wood page and sitemap. Usage: python3 link_beecave_steel.py <repo>"""
import re, json, sys
from PIL import Image
R = sys.argv[1]
def edit(f, fn):
    p = f"{R}/{f}"; s = open(p).read(); s2 = fn(s); assert s2 != s, f; open(p, "w").write(s2)
# service areas hub
def hub(s):
    a = '{"@type": "ListItem", "position": 7, "name": "Wimberley, TX", "url": "https://budafenceco.com/service-areas/wimberley"}'
    assert a in s
    s = s.replace(a, a + ', {"@type": "ListItem", "position": 8, "name": "Bee Cave, TX", "url": "https://budafenceco.com/service-areas/bee-cave"}')
    s = s.replace("Lakeway, Driftwood and Woodcreek.", "Lakeway, Driftwood and Woodcreek.") 
    s = s.replace('and <a href="/service-areas/new-braunfels">New Braunfels</a>, plus Sunset Valley, West Lake Hills, Rollingwood, Bee Cave, Lakeway,',
                  ', <a href="/service-areas/new-braunfels">New Braunfels</a> and <a href="/service-areas/bee-cave">Bee Cave</a>, plus Sunset Valley, West Lake Hills, Rollingwood, Lakeway,')
    s = s.replace("San Marcos, Wimberley and New Braunfels, plus Sunset Valley, West Lake Hills, Rollingwood, Bee Cave, Lakeway,", "San Marcos, Wimberley, New Braunfels and Bee Cave, plus Sunset Valley, West Lake Hills, Rollingwood, Lakeway,")
    card_anchor = re.search(r'\n\s*<div class="hood-card"><h3><a href="/service-areas/new-braunfels".*?</div>', s).group(0)
    s = s.replace(card_anchor, card_anchor + '\n                    <div class="hood-card"><h3><a href="/service-areas/bee-cave" style="color:inherit;">Bee Cave, TX</a></h3><p class="hood-places">Falconhead, Spanish Oaks, Lake Pointe, Belvedere, Homestead</p><p>Hill Country homes west of Austin. Cedar on steel posts, iron and aluminum, with post holes drilled through limestone.</p><p style="margin-top:.75rem;"><a href="/service-areas/bee-cave" class="card-link" style="color:#dc2626;font-weight:600;">Fences in Bee Cave →</a></p></div>')
    row_anchor = re.search(r'\n\s*<tr><th scope="row"><a href="/service-areas/wimberley">Wimberley</a></th>.*?</tr>', s).group(0)
    s = s.replace(row_anchor, row_anchor + '\n                            <tr><th scope="row"><a href="/service-areas/bee-cave">Bee Cave</a></th><td>Fence permits through the city\'s Planning &amp; Development office; most neighborhoods also have HOA rules. <a href="/service-areas/bee-cave">Bee Cave rules</a></td></tr>')
    return s
edit("service-areas/index.html", hub)
# homepage area card + also-serving line
def home(s):
    a = '''                        <span>Explore New Braunfels →</span>
                    </a>'''
    assert a in s
    s = s.replace(a, a + '''
                    <a href="/service-areas/bee-cave" class="area-card">
                        <h3>Bee Cave, TX</h3>
                        <p>Falconhead, Spanish Oaks, Lake Pointe & Hill Country homes</p>
                        <span>Explore Bee Cave →</span>
                    </a>''')
    s = s.replace("Driftwood, Woodcreek, Westlake Hills, Bee Cave, Lakeway & nearby", "Driftwood, Woodcreek, Westlake Hills, Lakeway & nearby")
    return s
edit("index.html", home)
# services hub card + schema
def services(s):
    anchor = re.search(r'\n\s*<article class="service-card">\s*<img src="/images/[^"]*"[^>]*>\s*<div class="service-card-body">\s*<h3>Commercial Fencing</h3>', s)
    w, h = Image.open(f"{R}/images/horizontal-cedar-fence-640w.webp").size
    card = f'''
                    <article class="service-card">
                        <img src="/images/horizontal-cedar-fence-640w.webp" srcset="/images/horizontal-cedar-fence-480w.webp 480w, /images/horizontal-cedar-fence-640w.webp 640w" sizes="(min-width: 1024px) 400px, 50vw" width="{w}" height="{h}" alt="Horizontal cedar fence on galvanized steel posts" loading="lazy" decoding="async">
                        <div class="service-card-body">
                            <h3>Steel Post Fences</h3>
                            <p>Cedar fences on 2-3/8" galvanized steel posts set in concrete. They won't rot at the ground line, so the fence stays straight.</p>
                            <ul><li><span aria-hidden="true">✓</span> From $33 per foot</li><li><span aria-hidden="true">✓</span> About $3/ft more than wood posts</li><li><span aria-hidden="true">✓</span> PostMaster &amp; Master Halco posts</li></ul>
                            <a href="/services/steel-post-fence-installation" class="card-link">Steel post fences <span aria-hidden="true">→</span></a>
                        </div>
                    </article>'''
    s = s[:anchor.start()] + card + s[anchor.start():]
    lines = s.split("\n")
    i = [k for k, l in enumerate(lines) if '"ItemList", "name": "Buda Fence Company services"' in l][0]
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', lines[i])
    data = json.loads(m.group(1) if m else lines[i].strip())
    data["itemListElement"].append({"@type": "ListItem", "position": len(data["itemListElement"]) + 1, "item": {"@type": "Service", "name": "Steel post fence installation", "description": "Cedar fences on galvanized steel posts, from $33 per linear foot", "url": "https://budafenceco.com/services/steel-post-fence-installation", "provider": {"@id": "https://budafenceco.com/#organization"}}})
    new = json.dumps(data, ensure_ascii=False)
    lines[i] = lines[i].replace(m.group(1), new) if m else lines[i][:len(lines[i]) - len(lines[i].lstrip())] + new
    return "\n".join(lines)
edit("services.html", services)
# wood page: link from steel post section
def wood(s):
    a = "and they're the single best upgrade you can make to a wood fence."
    assert a in s
    return s.replace(a, a + ' <a href="/services/steel-post-fence-installation">More on steel post fences →</a>', 1)
edit("services/wood-fence-installation.html", wood)
# sitemap
def sm(s):
    add = ""
    for loc in ["services/steel-post-fence-installation", "service-areas/bee-cave"]:
        if loc in s: continue
        add += f'''
  <url>
    <loc>https://budafenceco.com/{loc}</loc>
    <lastmod>2026-12-24</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>'''
    a = '    <loc>https://budafenceco.com/service-areas/wimberley</loc>'
    k = s.index(a); e = s.index("</url>", k) + 6
    return s[:e] + add + s[e:]
edit("sitemap.xml", sm)
print("linked")
