"""Add 'Commercial Fencing' after Fence Staining in the desktop and phone Services menus and footer of every page in a repo."""
import re, glob, sys
repo = sys.argv[1]; n = 0
MS = 'display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#4b5563;'
for f in glob.glob(f"{repo}/**/*.html", recursive=True):
    s = open(f).read()
    if 'href="/services/commercial-fencing" role="menuitem"' in s: continue
    o = s
    s = re.sub(r'(\n(\s*)<a href="/services/fence-staining" role="menuitem"[^>]*>Fence Staining</a>)',
               lambda m: m.group(1) + f'\n{m.group(2)}<a href="/services/commercial-fencing" role="menuitem">Commercial Fencing</a>', s, count=1)
    s = re.sub(r'(\n(\s*)<a style="[^"]*" href="/services/fence-staining" role="menuitem"[^>]*>Fence Staining</a>)',
               lambda m: m.group(1) + f'\n{m.group(2)}<a style="{MS}" href="/services/commercial-fencing" role="menuitem">Commercial</a>', s, count=1)
    s = re.sub(r'(\n(\s*)<li><a([^>]*) href="/services/fence-staining">([^<]*)</a></li>)',
               lambda m: m.group(1) + f'\n{m.group(2)}<li><a{m.group(3)} href="/services/commercial-fencing">Commercial Fencing</a></li>', s, count=1)
    if s != o: open(f, "w").write(s); n += 1
print(n, "pages")
