import re, glob, sys
NEW = [("new-braunfels", "New Braunfels"), ("san-marcos", "San Marcos"), ("wimberley", "Wimberley")]
MS = 'display:block;padding:0.25rem 0 0.25rem 1rem;font-size:0.875rem;color:#4b5563;'
counts = {}
for f in sorted(glob.glob("**/*.html", recursive=True)):
    s = open(f).read()
    if "service-areas/new-braunfels\" role=\"menuitem\"" in s: continue
    o = s
    # desktop dropdown
    s = re.sub(r'(\n(\s*)<a href="/service-areas/dripping-springs" role="menuitem"[^>]*>Dripping Springs</a>)',
               lambda m: m.group(1) + "".join(f'\n{m.group(2)}<a href="/service-areas/{a}" role="menuitem">{b}</a>' for a, b in NEW), s, count=1)
    # phone menu
    s = re.sub(r'(\n(\s*)<a style="[^"]*" href="/service-areas/dripping-springs" role="menuitem"[^>]*>Dripping Springs</a>)',
               lambda m: m.group(1) + "".join(f'\n{m.group(2)}<a style="{MS}" href="/service-areas/{a}" role="menuitem">{b}</a>' for a, b in NEW), s, count=1)
    # footer list
    s = re.sub(r'(\n(\s*)<li><a href="/service-areas/dripping-springs">Dripping Springs, TX</a></li>)',
               lambda m: m.group(1) + "".join(f'\n{m.group(2)}<li><a href="/service-areas/{a}">{b}, TX</a></li>' for a, b in NEW), s, count=1)
    if s != o:
        open(f, "w").write(s)
        counts[f] = s.count('/service-areas/wimberley"')
print(len(counts), "pages updated"); print({k: v for k, v in counts.items() if v != 3})
