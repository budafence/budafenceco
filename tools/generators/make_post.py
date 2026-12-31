"""Build a blog post from the template post. Usage: python3 make_post.py <cfg.py>"""
import re, sys, json, html as H, runpy
REPO='/home/claude/budafenceco'
cfg=runpy.run_path(sys.argv[1])
t=open(f'{REPO}/blog/fence-repair-vs-replace.html').read()
slug=cfg['slug']; url=f'https://budafenceco.com/blog/{slug}'
title=cfg['title']; desc=cfg['desc']; h1=cfg['h1']; img=cfg['og_image']
def esc(s): return H.escape(s, quote=True)
# head meta
t=re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', t, 1)
t=re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1)+esc(desc), t, 1)
t=t.replace('https://budafenceco.com/blog/fence-repair-vs-replace', url)
t=re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1)+esc(title), t, 1)
t=re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1)+esc(desc), t, 1)
t=re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1)+img, t, 1)
t=re.sub(r'(<meta property="article:modified_time" content=")[^"]*', lambda m: m.group(1)+cfg['date'], t, 1)
for k,v in [('twitter:title',title),('twitter:description',desc),('twitter:image',img)]:
    t=re.sub(r'(<meta (?:name|property)="'+k+r'" content=")[^"]*', lambda m: m.group(1)+esc(v), t)
# schema: replace the three ld+json blocks
blocks=list(re.finditer(r'<script type="application/ld\+json">.*?</script>', t, re.S))
assert len(blocks)==3, len(blocks)
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r'<[^>]+>','',a)}} for q,a in cfg['faq']]}
post={"@context":"https://schema.org","@type":"BlogPosting","headline":h1,"description":desc,"image":img,
 "mainEntityOfPage":{"@type":"WebPage","@id":url},"url":url,"datePublished":cfg['date'],"dateModified":cfg['date'],
 "author":{"@type":"Organization","@id":"https://budafenceco.com/#organization","name":"Buda Fence Company","url":"https://budafenceco.com/"},
 "publisher":{"@type":"Organization","@id":"https://budafenceco.com/#organization","name":"Buda Fence Company","logo":{"@type":"ImageObject","url":"https://budafenceco.com/images/buda-fence-logo.webp"}},"inLanguage":"en-US"}
crumbs={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"Home","item":"https://budafenceco.com/"},
 {"@type":"ListItem","position":2,"name":"Blog","item":"https://budafenceco.com/blog"},
 {"@type":"ListItem","position":3,"name":h1,"item":url}]}
new=[faq,post,crumbs]
for b,obj in reversed(list(zip(blocks,new))):
    t=t[:b.start()]+'<script type="application/ld+json">\n'+json.dumps(obj,ensure_ascii=False,indent=2)+'\n  </script>'+t[b.end():]
# header
body=cfg['body']
faq_html='\n'.join(f'''                    <div class="py-5">
                        <h3 class="font-bold text-lg text-buda-primary" style="font-family:sans-serif;">{H.escape(q)}</h3>
                        <p class="pt-2">{a}</p>
                    </div>''' for q,a in cfg['faq'])
body=body.replace('{{FAQ}}', f'''                <h2 class="text-2xl font-bold text-buda-primary mt-8 mb-4" style="font-family:sans-serif;">Frequently Asked Questions</h2>
                <div class="divide-y divide-gray-200 mb-8">
{faq_html}
                </div>''')
words=len(re.sub(r'<[^>]+>',' ',body).split()); mins=max(3,round(words/230))
hdr=re.search(r'<header class="bg-buda-primary text-white py-12">.*?</header>', t, re.S)
t=t[:hdr.start()]+f'''<header class="bg-buda-primary text-white py-12">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <p class="text-sm text-red-300 font-semibold uppercase tracking-wide mb-2">{cfg['category']}</p>
            <h1 class="text-3xl md:text-4xl font-bold mb-4">{H.escape(h1)}</h1>
            <p class="text-gray-300 text-sm">By William Espich, Buda Fence Company &nbsp;&middot;&nbsp; {mins} min read</p>
        </div>
    </header>'''+t[hdr.end():]
start='<div class="bg-white rounded-lg shadow-md p-8 md:p-12" style="font-family:Georgia,serif; font-size:1.1rem; line-height:1.8; color:#1f2937;">'
i=t.index(start)+len(start); j=t.index('<div class="mt-8 pt-6 border-t border-gray-200">', i)
t=t[:i]+'\n'+body+'\n\n                '+t[j:]
open(f'{REPO}/blog/{slug}.html','w').write(t)
print(slug, words, 'words', mins, 'min')
