"""Make every content image load like the Austin project photos:
compressed WebP at 480w/800w (heroes: 640/960/1280/1600), responsive srcset + sizes,
width/height for a stable layout, lazy-loading below the fold, async decoding.
Usage: python3 optimize_images.py <repo> <measure.json>     (re-runnable)
"""
import re, os, sys, json, glob
from PIL import Image, ImageOps

repo, mfile = sys.argv[1], sys.argv[2]
os.chdir(repo)
measure = json.load(open(mfile))
VAR = re.compile(r"-(\d{3,4})w?\.webp$")

def stem(src):
    b = os.path.basename(src)
    b = re.sub(r"-(\d{3,4})(w)?(?=\.)", "", b)        # drop size suffix
    b = re.sub(r"\.(webp|jpe?g|png|JPG|JPEG|PNG)$", "", b)
    return b

def best_source(src):
    """Largest-resolution file in images/ with the same stem (prefer non-webp originals)."""
    s = stem(src)
    cands = [f for f in glob.glob("images/*") if stem(f) == s and not re.search(r"-\d{3,4}w\.webp$", f)]
    best, area = None, -1
    for f in cands:
        try:
            w, h = Image.open(f).size
        except Exception:
            continue
        score = w * h + (1 if not f.endswith(".webp") else 0)
        if score > area: best, area = f, score
    return best or src.lstrip("/")

made = {}
def variants(src, widths):
    """Create images/<stem>-<w>w.webp for each width not larger than the source; return [(w,h,path)]"""
    key = (src, tuple(widths))
    if key in made: return made[key]
    srcfile = best_source(src)
    im = ImageOps.exif_transpose(Image.open(srcfile)).convert("RGB")
    out = []
    for w in widths:
        if w > im.width:
            continue
        h = round(im.height * w / im.width)
        path = f"images/{stem(src)}-{w}w.webp"
        if not os.path.exists(path):
            im.resize((w, h), Image.LANCZOS).save(path, "WEBP", quality=72 if w <= 480 else 70, method=6)
        out.append((w, h, path))
    if not out or out[-1][0] < min(widths[-1], im.width):      # small source: one copy at its own width
        w, h = im.width, im.height
        path = f"images/{stem(src)}-{w}w.webp"
        if not os.path.exists(path):
            im.save(path, "WEBP", quality=72, method=6)
        out.append((w, h, path))
    made[key] = out
    return out

# group measurements per page, in document order
by_page = {}
for m in measure:
    by_page.setdefault(m["path"], []).append(m)

report = []
for path, items in by_page.items():
    f = path.lstrip("/")
    html = open(f).read()
    tags = list(re.finditer(r"<img\b[^>]*>", html, re.S))
    if len(tags) != len(items):
        report.append(f"SKIP {f}: tag count {len(tags)} != measured {len(items)}"); continue
    pieces, last = [], 0
    for m, t in zip(items, tags):
        tag = t.group(0)
        src = m["src"] or ""
        if not src.startswith("/images/") or "logo" in src or "srcset=" in tag:
            continue
        dw = (m.get("desk") or {}).get("w") or 0
        top_d = (m.get("desk") or {}).get("top") or 0
        top_m = (m.get("mob") or {}).get("top") or 0
        hero = dw >= 1000
        widths = [640, 960, 1280, 1600] if hero else [480, 640, 800]
        vs = variants(src, widths)
        largest = vs[-1]
        srcset = ", ".join(f"/{p} {w}w" for w, h, p in vs)
        sizes = "100vw" if hero else f"(min-width: 1024px) {dw}px, 50vw"  # phones: 50vw x 3 DPR picks the 640w file
        above_fold = top_d < 800 and top_m < 844
        new = tag
        new = re.sub(r'\s(srcset|sizes|width|height|loading|decoding|fetchpriority)="[^"]*"', "", new)
        new = re.sub(r'\ssrc="[^"]*"', f' src="/{largest[2]}" srcset="{srcset}" sizes="{sizes}" width="{largest[0]}" height="{largest[1]}"', new, count=1)
        new = new.replace("<img", "<img", 1)
        extra = (' loading="eager" fetchpriority="high"' if above_fold else ' loading="lazy"') + ' decoding="async"'
        new = re.sub(r"\s*/?>$", lambda mm: extra + (" />" if mm.group(0).strip() == "/>" else ">"), new)
        pieces.append(html[last:t.start()]); pieces.append(new); last = t.end()
        report.append(f"{f}: {src} -> {largest[2]} ({', '.join(str(w) for w,_,_ in vs)}w){' [above fold]' if above_fold else ''}")
    pieces.append(html[last:])
    open(f, "w").write("".join(pieces))
print("\n".join(report))
tot = sum(os.path.getsize(p) for k in made.values() for _, _, p in k)
print(f"\nvariants: {len({p for k in made.values() for _,_,p in k})} files, {tot//1024} KB total")
