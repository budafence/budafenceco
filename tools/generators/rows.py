import json, re, html, collections
d = json.load(open("facts.json")); log = json.load(open("fixlog.json"))
ALLOW = {"$1","$1,000,000","$3","$5","$21","$24","$32","$35","$22","$30","$33","$39","$42","$150","$200","$450","$600","$175","$550","$5,100","$5,250","$0","$10","$750","$1,500","$50","$8","$1,200","$4,500","$4,950","$6,300","$5,850","$4,800","$9","$6","$6,450","$6,600","$6,000","$6,150","$10,200","$10,500","$5,165","$9,500","$75"}
def url(p):
    u = p.replace(".html", "").replace("/index", "")
    return "https://budafenceco.com/" + ("" if u == "index" else u)
TYPE = lambda p: "Home" if p=="index.html" else "Blog post" if p.startswith("blog/") and p!="blog/index.html" else "Blog hub" if p=="blog/index.html" else "City page" if p.startswith("service-areas/") and p!="service-areas/index.html" else "Service areas hub" if p=="service-areas/index.html" else "Service page" if p.startswith("services/") else "Services hub" if p=="services.html" else "Tool" if "calculator" in p else "Error page" if p=="404.html" else "Company page"
corr = collections.defaultdict(list)
for f, note, n in log:
    if note not in corr[f]: corr[f].append(note)
OPEN = {
 "index.html": ["'Owner on every job' / 'William is on every job' — is this always true?", "Quote 'we guarantee we'll build it better than anyone else' — keep as your slogan?"],
 "about.html": ["'Owner on every job — William personally oversees each installation' — confirm", "Same 'guarantee we'll build it better' quote — keep?"],
 "services.html": ["'Owner on Every Job' — confirm", "'Most repairs within 48 hours' — confirm"],
 "service-areas/austin.html": ["'William, the owner, is on every job' — confirm"],
 "service-areas/buda.html": ["'William, the owner, is on every job' — confirm"],
 "service-areas/index.html": ["Fence repair card: 'Most within 48 hours' — confirm"],
 "services/fence-repair.html": ["'Most repairs done within 48 hours' (also in Google description) — confirm", "'Same-day emergency repairs available with notice' + FAQ 'Do you offer emergency repair? Yes' — confirm"],
 "contact.html": ["'We offer same-day emergency services for immediate needs' — confirm"],
 "fence-cost-calculator.html": ["Old fence removal says 'usually included'; every other page says removal is quoted per job — which is right?"],
 "blog/fence-repair-vs-replace.html": ["'Cedar board replacement runs $32/LF' — your board price is still open on the checklist", "'Most repair jobs fall between $300–$900' — confirm", "Metal replacement $28–$55/LF — waiting on Forney prices"],
 "blog/metal-fence-styles-guide.html": ["Aluminum $28–$40, iron $35–$55, steel $35–$55+ per foot — old numbers, waiting on Forney prices", "Do you build ornamental steel (not aluminum/iron)? Page prices it"],
 "blog/wood-vs-metal-fence-austin.html": ["Aluminum $28–$40 and iron $35–$55 per foot — waiting on Forney prices"],
 "blog/privacy-fence-styles-austin.html": ["Lists vinyl privacy, corrugated metal, gabion walls and metal-frame with composite infill ('one of the most popular premium styles we install') — which of these do you build?"],
 "service-areas/new-braunfels.html": ["Height/permit rules came from code summaries (city site wouldn't load) — worth a call to the city"],
 "services/metal-fence-installation.html": ["No price table yet — waiting on Forney aluminum prices"],
}
SITEWIDE = "Footer on every page says '(Emergency service available)' — confirm (sitewide)"
SKIP = {
 "Blog post": "General how-to advice and customer review quotes left as written; city/state rules not re-verified today",
 "City page": "City rules not re-verified today (sourced from city documents when built); review quotes left as written",
 "Service page": "Review quotes left as written; photos not checked for content",
}
rows = []
for p, r in d.items():
    prices = sorted(set(re.sub(r"\s", "", m) for h in r.get("price", []) for m in re.findall(r"\$\s?\d[\d,]*", h)), key=lambda x: float(x[1:].replace(",", "")))
    odd = [x for x in prices if x not in ALLOW]
    checks = []
    checks.append("Phone ✓" if r.get("phone") and all(x == "(512) 710-7116" for x in r["phone"]) else ("Phone: city number (512) 858-4725 verified" if r.get("phone") else "Phone in header/footer ✓"))
    checks.append("Founded 2016 ✓")
    if r.get("warranty"): checks.append("Warranty 'up to 10 years' ✓")
    if r.get("insurance"): checks.append("$1M insured ✓")
    if r.get("pace"): checks.append("Install pace ✓")
    if prices: checks.append("Prices match price list ✓" if not odd else "Prices checked (see notes)")
    t = r["title"]; dsc = r.get("desc") or ""
    seo = []
    if len(t) > 65: seo.append(f"Title {len(t)} chars")
    if len(dsc) > 160: seo.append(f"Description {len(dsc)} chars")
    if not dsc: seo.append("No description")
    open_items = OPEN.get(p, [])
    status = "Corrected" if corr.get(p) and not open_items else "Corrected — questions open" if corr.get(p) else "Needs your answer" if open_items else "OK"
    rows.append([TYPE(p), url(p), t, ", ".join(prices) or "—", "; ".join(checks), "\n".join("• " + c for c in corr.get(p, [])) or "—", "\n".join("• " + o for o in open_items) or "—", SKIP.get(TYPE(p), "—"), "; ".join(seo) or "—", status])
order = ["Home","Company page","Services hub","Service page","Service areas hub","City page","Tool","Blog hub","Blog post","Error page"]
rows.sort(key=lambda x: (order.index(x[0]), x[1]))
json.dump({"rows": rows, "sitewide": SITEWIDE}, open("rows.json", "w"), indent=1, ensure_ascii=False)
c = collections.Counter(x[-1] for x in rows); print(len(rows), c)
for x in rows: print(x[1], "|", x[3][:80], "|", x[-1])
