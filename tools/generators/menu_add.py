"""menu_add.py <repo> <after_href> <new_href> <desktop text> <phone text> <footer text>
Insert a link right after <after_href> in the desktop dropdown, phone menu and footer list of every page."""
import re, glob, sys
repo, after, new, dt, mt, ft = sys.argv[1:7]
n = 0; missing = []
for f in glob.glob(f"{repo}/**/*.html", recursive=True):
    if "google08" in f or f.endswith("404.html") and False: pass
    s = open(f).read()
    if f'href="{new}" role="menuitem"' in s: continue
    o = s; a = re.escape(after)
    s = re.sub(rf'(\n(\s*)<a href="{a}" role="menuitem"[^>]*>[^<]*</a>)', lambda m: m.group(1) + f'\n{m.group(2)}<a href="{new}" role="menuitem">{dt}</a>', s, count=1)
    s = re.sub(rf'(\n(\s*)<a style="([^"]*)" href="{a}" role="menuitem"[^>]*>[^<]*</a>)', lambda m: m.group(1) + f'\n{m.group(2)}<a style="display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#4b5563;" href="{new}" role="menuitem">{mt}</a>', s, count=1)
    s = re.sub(rf'(\n(\s*)<li><a([^>]*) href="{a}">[^<]*</a></li>)', lambda m: m.group(1) + f'\n{m.group(2)}<li><a{m.group(3)} href="{new}">{ft}</a></li>', s, count=1)
    if s != o:
        open(f, "w").write(s); n += 1
        if s.count(f'href="{new}"') < 3: missing.append((f, s.count(f'href="{new}"')))
    elif 'role="menuitem"' in s: missing.append((f, 0))
print(n, "pages updated; incomplete:", missing)
