#!/usr/bin/env python3
"""Pre-publish check for budafenceco.com.

Run from the repository root before every push:
    python3 tools/prelaunch_check.py            # all checks except outside links
    python3 tools/prelaunch_check.py --external # also test links to other sites (needs internet)

Exit code 1 means at least one ERROR: fix it before publishing.
WARN lines are worth a look but do not block.

Rules come from the site audits of Dec 2026 (Bing Site Scan, the page-by-page fact
audit and the free SEO audit of 12/30). Business facts live in tools/site_facts.json;
deliberate exceptions, each with a reason, live in tools/check_exceptions.json.
"""
import glob, html, json, os, re, sys, datetime
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS = json.load(open(os.path.join(ROOT, 'tools/site_facts.json')))
EXC = json.load(open(os.path.join(ROOT, 'tools/check_exceptions.json')))
SITE = FACTS['site_url'].rstrip('/')
YEAR = datetime.date.today().year
errors, warns = [], []

def err(page, msg):
    if msg.split(':')[0] in EXC.get(page, {}): return
    errors.append(f'ERROR {page}: {msg}')

def warn(page, msg):
    if msg.split(':')[0] in EXC.get(page, {}): return
    warns.append(f'WARN  {page}: {msg}')

def files():
    out = []
    for f in glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True):
        rel = os.path.relpath(f, ROOT)
        if rel.startswith(('node_modules', 'tools', 'plugins')): continue
        if re.fullmatch(r'google[0-9a-f]+\.html', rel): continue  # Search Console verification file
        out.append(rel)
    return sorted(out)

def url_for(rel):
    p = '/' + rel[:-5]
    if p.endswith('/index'): p = p[:-5]
    return SITE + (p if p != '/index' else '/')

REDIRECTS = {}
for line in open(os.path.join(ROOT, '_redirects')):
    parts = line.split()
    if len(parts) >= 2 and not line.startswith('#'): REDIRECTS[parts[0]] = parts[1]

def local_exists(u):
    u = u.split('#')[0].split('?')[0]
    if u in ('', '/') or u in REDIRECTS: return True
    p = ROOT + u
    return any(os.path.isfile(c) for c in (p, p.rstrip('/') + '.html', p.rstrip('/') + '/index.html'))

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings, self.imgs, self.links, self.ld = [], [], [], []
        self._a = None; self._ld = None; self._title = None; self.title = None
        self.meta = {}; self.canonical = []
    def handle_starttag(self, t, a):
        a = dict(a)
        if t == 'title': self._title = ''
        elif re.fullmatch(r'h[1-6]', t): self.headings.append(int(t[1]))
        elif t == 'img': self.imgs.append(a)
        elif t == 'a': self._a = [a, '', False]
        elif t == 'meta':
            k = a.get('name') or a.get('property')
            if k: self.meta[k] = a.get('content', '')
        elif t == 'link' and a.get('rel') == 'canonical': self.canonical.append(a.get('href', ''))
        elif t == 'script' and a.get('type') == 'application/ld+json': self._ld = ''
        if t == 'img' and self._a and (a.get('alt') or '').strip(): self._a[2] = True
    def handle_data(self, d):
        if self._title is not None: self._title += d
        if self._a: self._a[1] += d
        if self._ld is not None: self._ld += d
    def handle_endtag(self, t):
        if t == 'title' and self._title is not None: self.title = self._title.strip(); self._title = None
        elif t == 'a' and self._a: self.links.append(tuple(self._a)); self._a = None
        elif t == 'script' and self._ld is not None: self.ld.append(self._ld); self._ld = None

pages = files()
sitemap = set(re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(ROOT, 'sitemap.xml')).read()))
external = set()
titles, descs = {}, {}

for rel in pages:
    src = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    p = Page(); p.feed(src)
    noindex = 'noindex' in p.meta.get('robots', '')
    # titles and descriptions
    t = p.title or ''
    if not t: err(rel, 'title: missing')
    elif len(t) > 60: warn(rel, f'title-long: {len(t)} chars (keep 30-60): {t}')
    elif len(t) < 30: warn(rel, f'title-short: {len(t)} chars: {t}')
    for m in re.finditer(r'(since\s+)?\b(20\d\d)\b', t, re.I):
        if not m.group(1) and YEAR - 3 <= int(m.group(2)) < YEAR: err(rel, f'stale-year: title says {m.group(2)}')
    d = p.meta.get('description', '')
    if not d: err(rel, 'description: missing')
    elif len(d) > 160: err(rel, f'description-long: {len(d)} chars (keep 70-160)')
    elif len(d) < 70: warn(rel, f'description-short: {len(d)} chars')
    if not noindex:
        titles.setdefault(t, []).append(rel); descs.setdefault(d, []).append(rel)
    # social and canonical
    for k in (('og:title', 'og:description', 'og:image') if noindex else ('og:title', 'og:description', 'og:image', 'og:url')):
        if not p.meta.get(k): err(rel, f'og-missing: {k}')
    if not p.meta.get('twitter:card'): warn(rel, 'twitter-missing: twitter:card')
    if not noindex:
        if len(p.canonical) != 1: err(rel, f'canonical: {len(p.canonical)} canonical tags')
        elif p.canonical[0].rstrip('/') != url_for(rel).rstrip('/'): err(rel, f'canonical: points to {p.canonical[0]}')
        if url_for(rel) not in sitemap and url_for(rel).rstrip('/') not in {s.rstrip('/') for s in sitemap}:
            err(rel, 'sitemap: page missing from sitemap.xml')
    # headings
    if p.headings.count(1) != 1: err(rel, f'h1: {p.headings.count(1)} H1 headings')
    for a, b in zip(p.headings, p.headings[1:]):
        if b > a + 1: err(rel, f'heading-skip: H{a} followed by H{b}'); break
    # images
    for im in p.imgs:
        s = im.get('src')
        if s is None or s.strip() in ('', '#'):
            if im.get('id') and s is None: continue  # filled by script (e.g. lightbox)
            err(rel, f'img-src: empty image source'); continue
        if 'alt' not in im: err(rel, f'img-alt: missing alt on {s}')
        if not (im.get('width') and im.get('height')): warn(rel, f'img-size-attrs: no width/height on {s}')
        u = s.replace(SITE, '')
        if u.startswith('/'):
            fp = ROOT + u.split('?')[0]
            if not os.path.isfile(fp): err(rel, f'img-missing: {u}')
            else:
                kb = os.path.getsize(fp) // 1024
                if kb > 250: err(rel, f'img-heavy: {u} is {kb} KB (compress under 150 KB)')
                elif kb > 100: warn(rel, f'img-over-100kb: {u} is {kb} KB')
    # links
    for a, text, has_img in p.links:
        h = html.unescape(a.get('href', ''))
        if not h: err(rel, 'link-empty-href: <a> without href'); continue
        if not text.strip() and not has_img and not a.get('aria-label'):
            err(rel, f'link-no-name: link to {h} has no text, alt or aria-label')
        if h.startswith(SITE): h = h[len(SITE):] or '/'
        if h.startswith(('http://', 'https://')): external.add((h, rel)); continue
        if h.startswith(('mailto:', 'tel:', 'sms:', '#', 'javascript:')): continue
        if not h.startswith('/'): h = os.path.normpath(os.path.join('/' + os.path.dirname(rel), h))
        if not local_exists(h): err(rel, f'link-broken: {h}')
        elif h.split('#')[0].endswith('.html'): warn(rel, f'link-html: {h} (use the clean URL)')
    for m in re.finditer(r'srcset="([^"]+)"', src):
        for part in m.group(1).split(','):
            u = part.strip().split(' ')[0].replace(SITE, '')
            if u.startswith('/') and not local_exists(u): err(rel, f'img-missing: {u} (srcset)')
    # structured data
    for block in p.ld:
        try: json.loads(block)
        except Exception as e: err(rel, f'json-ld: does not parse ({e})')
    # tracking
    for tag in FACTS.get('required_on_every_page', []):
        if tag not in src: err(rel, f'tracking: {tag} missing')
    # business facts
    text = re.sub(r'<script.*?</script>|<style.*?</style>|placeholder="[^"]*"', ' ', src, flags=re.S)
    for ph in set(re.findall(r'\(\d{3}\)\s?\d{3}-\d{4}', text)):
        if ph.replace(' ', '') != FACTS['phone_display'].replace(' ', '') and ph not in FACTS.get('other_phones_allowed', {}): err(rel, f'fact-phone: {ph} (should be {FACTS["phone_display"]})')
    for m in re.finditer(r'(?<!fences )(?<!fencing )(?:since|founded in|established in|est\.)\s+(19|20)(\d\d)', text, re.I):
        if m.group(1) + m.group(2) == str(FACTS.get('in_trade_since')): continue
        if m.group(1) + m.group(2) != str(FACTS['founded_year']): err(rel, f'fact-founded: says {m.group(0)} (founded {FACTS["founded_year"]})')
    for y in re.findall(r'(?:©|&copy;)\s*(20\d\d)', src):
        if int(y) != YEAR: err(rel, f'copyright-year: footer says {y}, should be {YEAR}')
    for bad in FACTS.get('banned_phrases', []):
        if bad.lower() in text.lower(): err(rel, f'fact-banned: "{bad}"')

for t, ps in titles.items():
    if t and len(ps) > 1: err(ps[0], f'title-duplicate: same title on {ps}')
for d, ps in descs.items():
    if d and len(ps) > 1: err(ps[0], f'description-duplicate: same description on {ps}')
for s in sitemap:
    path = s.replace(SITE, '') or '/'
    if not local_exists(path): err('sitemap.xml', f'sitemap-dead: {s}')
for f in ('robots.txt', 'llms.txt', '404.html'):
    if not os.path.isfile(os.path.join(ROOT, f)): err(f, 'missing file')

if '--external' in sys.argv:
    import urllib.request
    seen = {}
    for u, rel in sorted(external):
        if u not in seen:
            try:
                r = urllib.request.urlopen(urllib.request.Request(u, method='GET', headers={'User-Agent': 'Mozilla/5.0'}), timeout=15)
                seen[u] = r.status
            except Exception as e:
                seen[u] = getattr(e, 'code', str(e)[:40])
        if seen[u] not in (200, 301, 302) and seen[u] not in (403, 429):
            warn(rel, f'external-link: {u} -> {seen[u]}')

for line in warns: print(line)
for line in errors: print(line)
print(f'\n{len(pages)} pages checked: {len(errors)} errors, {len(warns)} warnings')
sys.exit(1 if errors else 0)
