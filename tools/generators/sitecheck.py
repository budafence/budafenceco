import re,os,glob,html
root='/home/claude/budafenceco'
pages=[p for p in glob.glob(root+'/**/*.html',recursive=True) if '/node_modules/' not in p]
redir={}
for line in open(root+'/_redirects'):
    parts=line.split()
    if len(parts)>=2 and not line.startswith('#'): redir[parts[0]]=parts[1]
def exists(u):
    u=u.split('#')[0].split('?')[0]
    if u in redir: return True
    if u=='' or u=='/': return True
    p=root+u
    if os.path.isfile(p): return True
    if os.path.isfile(p.rstrip('/')+'.html'): return True
    if os.path.isfile(p.rstrip('/')+'/index.html'): return True
    return False
bad={}; imgs={}; anchors={}
for f in pages:
    t=open(f).read()
    rel='/'+os.path.relpath(f,root)
    for m in re.finditer(r'(?:href|src)="([^"]+)"',t):
        u=html.unescape(m.group(1))
        if u.startswith('https://budafenceco.com'): u=u[len('https://budafenceco.com'):] or '/'
        if u.startswith(('http','mailto:','tel:','#','data:','javascript:','sms:')): continue
        if not u.startswith('/'): u=os.path.normpath(os.path.join(os.path.dirname(rel),u))
        if not exists(u): bad.setdefault(u,set()).add(rel)
    for m in re.finditer(r'srcset="([^"]+)"',t):
        for part in m.group(1).split(','):
            u=part.strip().split(' ')[0]
            if u.startswith('/') and not exists(u): bad.setdefault(u,set()).add(rel)
    # in-page anchors to other pages
    for m in re.finditer(r'href="(/[^"#]*)#([^"]+)"',t):
        anchors.setdefault((m.group(1),m.group(2)),set()).add(rel)
for k,v in sorted(bad.items()): print('BROKEN',k,'<-',sorted(v)[:4])
for (pg,a),v in sorted(anchors.items()):
    cand=[root+pg+'.html', root+pg.rstrip('/')+'/index.html', root+pg]
    fp=next((c for c in cand if os.path.isfile(c)),None)
    if fp and not re.search(r'id="'+re.escape(a)+'"',open(fp).read()): print('BADANCHOR',pg+'#'+a,'<-',sorted(v)[:4])
print(len(pages),'pages checked')
