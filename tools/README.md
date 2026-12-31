# Site tools (not part of the website)

This folder is blocked from visitors by a 404 rule in `_redirects`.

## Before every publish

```
python3 tools/prelaunch_check.py             # must end with "0 errors"
python3 tools/prelaunch_check.py --external  # also checks links to other sites (needs internet)
```

Then the menu tests (desktop dropdowns, phone and tablet hamburger menu) from `tools/generators`:

```
cd tools/generators && npm install playwright && npx playwright install chromium
python3 -m http.server 8766 --directory ../..  &
TWCSS=<path to tw.css> node menutest2.js http://localhost:8766 /index.html /about.html ...
```

## Files

- `site_facts.json`: confirmed business facts (phone, founding year, hours, service area, tracking IDs, banned claims). Every page is checked against it. Change a fact here first.
- `check_exceptions.json`: deliberate exceptions to a rule, each with its reason.
- `generators/`: the scripts used to build the service pages, city pages, blog posts, menus and the audits (Dec 2026).

## Rules the checker enforces

Title 30–60 characters, no stale year; description 70–160 characters; no duplicate titles or descriptions; one H1 and no skipped heading levels; og:title, og:description, og:image, og:url and a self canonical on every page; every indexable page in the sitemap and no dead sitemap entries; images exist, have alt text and width/height, no empty src, nothing over 250 KB (warn over 100 KB); no broken internal links, no link without a name; JSON-LD parses; Google Analytics and Clarity on every page; phone number and founding year match `site_facts.json`; banned claims never appear; robots.txt, llms.txt and 404.html exist.
