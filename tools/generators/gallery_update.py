import re
f='gallery.html'; s=open(f).read()
def rep(a,b,count=1):
    global s
    n=s.count(a); assert n==count,(a[:70],n); s=s.replace(a,b)

rep('<p>Browse real projects built across Buda, Austin, Kyle &amp; Dripping Springs — wood fences, metal fences, chain link, and repairs.</p>',
    '<p>Photos of fences, gates, staining and decks built by Buda Fence Company across Buda, Austin, Kyle and Dripping Springs. Every project is built by our own crew, with a free written estimate up front.</p>')
rep('<button class="filter-btn" data-filter="repair" type="button" role="tab" aria-selected="false">Repairs</button>',
    '<button class="filter-btn" data-filter="repair" type="button" role="tab" aria-selected="false">Repairs</button>\n      <button class="filter-btn" data-filter="gates" type="button" role="tab" aria-selected="false">Gates</button>\n      <button class="filter-btn" data-filter="staining" type="button" role="tab" aria-selected="false">Staining</button>\n      <button class="filter-btn" data-filter="decks" type="button" role="tab" aria-selected="false">Decks</button>')

intros={
'<h2>Wood Fence Projects</h2>':'Western Red Cedar is our recommended picket. Privacy fences start at $30 per foot, or $33 with steel posts; board-on-board is $42 and horizontal is $39. See <a href="/services/wood-fence-installation#wood-prices">wood fence prices</a>.',
'<h2>Metal Fence Projects</h2>':'Black metal and ornamental iron fences for front yards, pools and pets, in 4, 5 and 6 foot heights. Panels rack to follow slopes.',
'<h2>Chain Link Fence Projects</h2>':'Galvanized chain link runs about $21–$24 per foot and 6-foot black vinyl-coated about $32–$35. See <a href="/services/chain-link-fence-installation#chain-link-prices">chain link prices</a>.',
'<h2>Fence Repair Projects</h2>':'Leaning posts, broken pickets, storm damage and sagging gates. Post replacement is $175 per post. See <a href="/services/fence-repair#repair-prices">repair prices</a>.',
}
for h,t in intros.items():
    rep(h, h+'\n      <p class="section-intro">'+t+'</p>')

caps={
"6' Cedar Privacy Fence - Austin, TX":"6' Cedar Privacy Fence — Austin, TX<span class=\"cap-sub\">Our most popular backyard fence</span>",
"Cedar Fence with Cap &amp; Trim":"Cedar Fence with Cap &amp; Trim<span class=\"cap-sub\">A top cap and trim board for a finished edge</span>",
"Shadow Box Style Fence":"Shadow Box Cedar Fence<span class=\"cap-sub\">Pickets alternate sides — looks good from both yards</span>",
"Stained Cedar Privacy Fence":"Stained Cedar Privacy Fence<span class=\"cap-sub\">Ready Seal stain keeps cedar from graying</span>",
'4"x4" Standard Post Installation':'4x4 Wood Post Installation<span class="cap-sub">Posts set in concrete; steel posts are a $3/ft upgrade</span>',
"Black Ornamental Iron Fence":"Black Ornamental Iron Fence<span class=\"cap-sub\">Security without blocking the view</span>",
"6' Tall Black Metal Fence":"6' Tall Black Metal Fence<span class=\"cap-sub\">Taller fence for security and large dogs</span>",
"5' Tall Flat Top Metal Fence":"5' Flat Top Metal Fence<span class=\"cap-sub\">Clean, modern flat-top rails</span>",
"4' Tall Metal Fence - Front Yard":"4' Front Yard Metal Fence<span class=\"cap-sub\">Defines the yard and keeps the curb view open</span>",
"Pool-Code Compliant Metal Fence":"Pool-Code Metal Fence<span class=\"cap-sub\">4 feet tall with self-closing, self-latching gates</span>",
"Custom Metal Gate":"Custom Metal Gate<span class=\"cap-sub\">Welded frame that stays square</span>",
"Metal Fence with Puppy Panel":"Metal Fence with Puppy Panel<span class=\"cap-sub\">Tighter pickets at the bottom keep small dogs in</span>",
"Metal Fence on Retaining Wall":"Metal Fence on a Retaining Wall<span class=\"cap-sub\">Mounted on stone for sloped lots</span>",
"Black Vinyl Chain Link - Backyard":"Black Vinyl Chain Link — Backyard<span class=\"cap-sub\">Blends into the yard better than galvanized</span>",
"Black Vinyl Chain Link with Gate":"Black Vinyl Chain Link with Gate<span class=\"cap-sub\">Matching walk gate, $150</span>",
"Double Gate Installation":"Chain Link Double Drive Gate<span class=\"cap-sub\">Wide enough for vehicles and trailers</span>",
"Chain Link with Privacy Slats":"Chain Link with Privacy Slats<span class=\"cap-sub\">Screens trash cans and equipment</span>",
"Pet-Friendly Chain Link":"Pet-Friendly Chain Link<span class=\"cap-sub\">Strong and hard for dogs to climb or chew</span>",
"Commercial Galvanized Chain Link":"Commercial Galvanized Chain Link<span class=\"cap-sub\">Long, straight runs for commercial property</span>",
"Commercial Pathway Fence":"Commercial Pathway Fence<span class=\"cap-sub\">Guides foot traffic along a walkway</span>",
"Commercial Security Fence":"Commercial Security Fence<span class=\"cap-sub\">Taller fencing for lots and storage yards</span>",
"Completed Fence Repair":"Completed Fence Repair<span class=\"cap-sub\">New pickets matched to the existing fence</span>",
"Metal Fence Repair":"Metal Fence Repair<span class=\"cap-sub\">Bent panels, broken welds and loose posts</span>",
"Gate Repair &amp; Adjustment":"Gate Repair &amp; Adjustment<span class=\"cap-sub\">Sagging gates re-squared or rebuilt</span>",
}
for a,b in caps.items():
    rep('<div class="caption">'+a+'</div>','<div class="caption">'+b+'</div>')

def card(cat, stem, w, h, alt, cap, sub, sizes=(480,640,800)):
    big=sizes[-1]
    srcset=', '.join(f'/images/{stem}-{x}w.webp {x}w' for x in sizes)
    return (f'        <div class="card gallery-item" data-category="{cat}"><div class="img-wrap"><img src="/images/{stem}-{big}w.webp" srcset="{srcset}" '
            f'sizes="(min-width: 1024px) 398px, 50vw" width="{w}" height="{h}" alt="{alt}" class="gallery-img" loading="lazy" decoding="async"></div>'
            f'<div class="caption">{cap}<span class="cap-sub">{sub}</span></div></div>\n')
def section(cat, label, h2, intro, cards, btn_href, btn_text):
    return (f'    <section class="section gallery-section" data-category="{cat}" aria-label="{label}">\n      <h2>{h2}</h2>\n      <p class="section-intro">{intro}</p>\n      <div class="grid">\n'
            + ''.join(cards) + f'      </div>\n      <div class="learn-more"><a class="btn btn-primary" href="{btn_href}">{btn_text} <span aria-hidden="true">→</span></a></div>\n    </section>\n\n')
new = section('gates','Gate projects','Gate Projects',
  'Walk gates from $150 (about $200 with a welded metal frame) and 10-foot double drive gates from $450–$600. We also install solar-powered automatic gate openers.',
  [card('gates','black-metal-gate-card',800,600,'Black metal walk gate in an iron fence','Black Metal Walk Gate','Matches the fence line, with self-closing hardware'),
   card('gates','privacy-fence',800,600,'Cedar privacy fence with a walk gate beside a driveway','Cedar Walk Gate','Built into a new cedar privacy fence'),
   card('gates','gate-repair-card',800,600,'Dark-stained wood gate being repaired on a privacy fence','Wood Gate Repair','Rehung so it swings freely and latches'),
   card('gates','sagging-gate-repair-card',800,600,'Old wood gate with a sagging frame and diagonal brace','Sagging Gate — Before','A racked wood frame, the most common gate call')],
  '/services/gate-installation','Learn About Gates') + section('staining','Fence staining projects','Fence Staining Projects',
  'Fence staining starts at $5 per linear foot per side, with a $550 minimum. We use Ready Seal and protect your yard with drop cloths.',
  [card('staining','cedar-fence-before',800,600,'Weathered gray wood fence that was never stained','Before: Unprotected Cedar','Sun turns bare cedar gray and dry'),
   card('staining','blog-fence-staining',800,476,'Crew member applying stain to a shadowbox fence over a drop cloth','During: Staining a Shadow Box Fence','Drop cloths protect grass, plants and patios'),
   card('staining','stained-cedar-fence',800,600,'Freshly stained cedar privacy fence on steel posts','After: Freshly Stained Cedar','Recoat every 2–3 years to keep the color')],
  '/services/fence-staining','Learn About Fence Staining') + section('decks','Deck projects','Deck Projects',
  'Treated pine decks start at about $25 per square foot. Railings, stairs and pergolas are priced with your project.',
  [card('decks','deck-builder-austin-01',640,480,'Ground-level cedar deck along the side of a house','Cedar Side-Yard Deck','A low deck along the house, edged with gravel',(480,640)),
   card('decks','deck-builder-austin-04',640,480,'Raised entry deck with stairs and black metal railings','Raised Entry Deck','Stairs and black metal balusters',(480,640)),
   card('decks','deck-builder-austin-06',640,480,'Stained wood deck with a pergola and metal railings','Deck with a Pergola','Shade over the seating area',(480,640)),
   card('decks','deck-builder-austin-08',640,480,'Two-level wood deck built around a tree','Two-Level Deck Around a Tree','Cut-out leaves room for the tree to grow',(480,640)),
   card('decks','deck-builder-austin-03',640,480,'Stained front porch deck with box steps','Porch Deck with Box Steps','Wide steps up to the front door',(480,640)),
   card('decks','deck-builder-austin-07',640,480,'Large ground-level wood deck behind a house','Backyard Platform Deck','Turns the backyard into living space',(480,640))],
  '/services/deck-construction','Learn About Decks')
rep('    <section class="cta" aria-label="Call to action">', new+'    <section class="cta" aria-label="Call to action">')
rep('.caption{padding:.75rem 1rem;color:#4b5563;font-size:.95rem}',
    '.caption{padding:.75rem 1rem;color:#1e293b;font-size:.95rem;font-weight:600}.cap-sub{display:block;margin-top:.2rem;color:#6b7280;font-weight:400;font-size:.875rem}\n    .section-intro{max-width:48rem;margin:-.25rem auto 1.25rem;text-align:center;color:#4b5563;line-height:1.6}.section-intro a{color:#2563eb;text-decoration:underline}')
rep('"description":"Gallery of completed fence projects including wood, metal, and chain link fences, plus fence repairs in Central Texas."',
    '"description":"Photos of wood, metal and chain link fences, gates, fence staining, decks and fence repairs built by Buda Fence Company in Buda, Austin, Kyle and Dripping Springs, TX."')
open(f,'w').write(s); print('ok')
