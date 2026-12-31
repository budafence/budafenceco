import re, glob, html, json, sys
R = "/home/claude/budafenceco"
def text_of(s):
    s = re.sub(r"<script\b(?![^>]*ld\+json).*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<(br|/p|/li|/h\d|/div|/tr|/td|/th)[^>]*>", " | ", s)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))
PATS = {
 "price": r"\$\s?\d[\d,]*(?:\.\d+)?(?:\s?[–-]\s?\$?\d[\d,]*)?\+?(?:\s?(?:per|/)\s?(?:linear )?(?:foot|ft|LF|sq\.? ?ft|square foot|post|side|gate|hour))?",
 "year": r"\b(?:since|founded|established|est\.?|in business)\s+(?:in\s+)?(?:19|20)\d\d|\b20(?:0\d|1\d)\b",
 "experience": r"\b\d+\+?\s*(?:years? of experience|years in business|years experience|years serving)",
 "count": r"\b[\d,]+\+?\s*(?:fences|jobs|projects|installations|customers|homeowners|reviews|happy)",
 "warranty": r"[^.|]{0,60}(?:warranty|guarantee|lifetime)[^.|]{0,60}",
 "license": r"[^.|]{0,50}\blicens\w*[^.|]{0,50}",
 "insurance": r"[^.|]{0,40}\binsur\w*[^.|]{0,40}",
 "sameday": r"[^.|]{0,60}(?:same[- ]day|emergency|24/7|24 hours|next[- ]day)[^.|]{0,60}",
 "removal": r"[^.|]{0,60}(?:removal|haul[- ]away|tear[- ]out|old fence)[^.|]{0,60}",
 "pace": r"[^.|]{0,60}(?:per day|a day|one day|1 day|1–2 days|1-2 days|weeks? out|booked)[^.|]{0,60}",
 "miles": r"[^.|]{0,50}\b\d+\s*miles?\b[^.|]{0,40}",
 "phone": r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b",
 "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
 "address": r"[^.|]{0,30}\b(?:Wincliff|\d{3,5}\s+[A-Z][a-z]+\s+(?:Dr|St|Rd|Ln|Ave|Blvd|Pkwy))\b[^.|]{0,30}",
 "hours": r"[^|]{0,30}(?:Mon|Monday)[^|]{0,60}(?:AM|PM|am|pm)[^|]{0,60}",
 "rating": r"[^.|]{0,40}(?:\d\.\d\s*(?:stars?|★|rating)|\d+\s*(?:five-star|5-star)\s*reviews|★★★★★\s*\d)[^.|]{0,40}",
 "posts": r"[^.|]{0,50}(?:3x3|3\"|2-3/8|2 3/8|4x4|PostMaster|Master Halco)[^.|]{0,50}",
 "lifespan": r"[^.|]{0,40}\b\d+\s*[–-]\s*\d+\+?\s*years\b[^.|]{0,40}",
 "member": r"[^.|]{0,40}(?:Chamber|AFA|American Fence Association|BBB|Better Business|Angi|HomeAdvisor|Contractor Verified)[^.|]{0,40}",
 "family": r"[^.|]{0,40}(?:family[- ]owned|locally owned|veteran|woman-owned|owner)[^.|]{0,40}",
}
out = {}
for f in sorted(glob.glob(f"{R}/**/*.html", recursive=True)):
    rel = f[len(R)+1:]
    if "google08" in rel: continue
    s = open(f).read()
    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip())
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    main = s[s.find("<main"):s.find("</main>")] if "<main" in s else s
    body = text_of(main)
    foot = text_of(s[s.find("</main>"):]) if "</main>" in s else ""
    ld = []
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: ld.append(json.loads(b))
        except Exception as e: ld.append({"ERROR": str(e)})
    ldtext = json.dumps(ld, ensure_ascii=False)
    rec = {"title": title, "desc": html.unescape(desc.group(1)) if desc else None, "h1": html.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else None,
           "words": len(body.split())}
    for k, p in PATS.items():
        hits = sorted(set(m.group(0).strip(" |") for m in re.finditer(p, body)))
        if hits: rec[k] = hits
        lh = sorted(set(m.group(0).strip(" |") for m in re.finditer(p, ldtext)))
        if lh and k in ("price","year","count","rating","warranty","license","sameday","hours","phone","email","address","experience","removal"): rec["LD_"+k] = lh
    for k in ("aggregateRating", "reviewCount", "ratingValue", "foundingDate", "priceRange", "openingHours", "telephone", "streetAddress", "areaServed"):
        if k in ldtext: rec.setdefault("LD_keys", []).append(k)
    m = re.findall(r'"(foundingDate|ratingValue|reviewCount|priceRange|telephone|streetAddress|postalCode)":\s*"?([^",}]*)', ldtext)
    if m: rec["LD_vals"] = sorted(set(f"{a}={b}" for a, b in m))
    rec["footer_years"] = sorted(set(re.findall(r"(?:since|Since|founded|Founded|Est\.?)\s+\d{4}", foot)))
    out[rel] = rec
json.dump(out, open("/home/claude/work/audit/facts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "pages")
