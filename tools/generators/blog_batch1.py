import re, sys, os
BLOG = sys.argv[1]
posts = sorted(f for f in os.listdir(BLOG) if f.endswith('.html') and f not in ('index.html', 'wood-vs-metal-fence-comparison.html', 'wood-vs-metal-fence-austin.html'))
report = []

def fix_links(h):
    n0 = h
    # Relative links into the site root
    h = h.replace('href="../index.html"', 'href="/"')
    h = h.replace('href="../blog/"', 'href="/blog"')
    h = h.replace('href="../service-areas/"', 'href="/service-areas"')
    h = re.sub(r'href="\.\./([a-z0-9/_-]+)\.html"', r'href="/\1"', h)
    # Absolute budafenceco.com addresses ending in .html (canonical, share tags, schema, links)
    h = re.sub(r'(https://budafenceco\.com/[a-z0-9/_-]+)\.html(?=["\s<])', r'\1', h)
    return h

def fix_years(h):
    return re.sub(r'\bsince 201[45]\b', 'since 2016', h)

def strip_rating(h):
    # Remove an aggregateRating property and the comma before it
    return re.sub(r',\s*"aggregateRating"\s*:\s*\{[^{}]*\}', '', h)

for f in posts:
    p = os.path.join(BLOG, f)
    old = open(p, encoding='utf-8').read()
    new = fix_years(fix_links(old))
    open(p, 'w', encoding='utf-8').write(new)
    report.append(f)

# Wood vs metal: the stronger "comparison" article moves to the -austin address
src = open(os.path.join(BLOG, 'wood-vs-metal-fence-comparison.html'), encoding='utf-8').read()
moved = src.replace('wood-vs-metal-fence-comparison', 'wood-vs-metal-fence-austin')
moved = strip_rating(fix_years(fix_links(moved)))
open(os.path.join(BLOG, 'wood-vs-metal-fence-austin.html'), 'w', encoding='utf-8').write(moved)
report.append('wood-vs-metal-fence-austin.html (now holds the comparison article)')
print('\n'.join(report))
