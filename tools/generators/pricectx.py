import re,html,glob,sys
R="/home/claude/budafenceco"
def text(f):
    s=open(f).read()
    s=s[s.find("<main"):s.find("</main>")] if "<main" in s else s
    s=re.sub(r"<script.*?</script>|<style.*?</style>"," ",s,flags=re.S)
    return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s)))
files=sys.argv[1:] or sorted(glob.glob(f"{R}/**/*.html",recursive=True))
for f in files:
    if "google08" in f: continue
    t=text(f); seen=set(); out=[]
    for m in re.finditer(r"\$\s?\d[\d,]*(?:\.\d+)?",t):
        c=t[max(0,m.start()-70):m.end()+45].strip()
        key=t[max(0,m.start()-25):m.end()+15]
        if key in seen: continue
        seen.add(key); out.append(c)
    print(f"\n######## {f[len(R)+1:]}  ({len(out)})")
    for c in out: print("  •",c)
