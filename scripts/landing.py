import json, os, shutil, csv
W='/home/claude/work'; S=os.environ.get('OUT',f'{W}/site2')
rows=json.load(open(f'{W}/rows.json'))
def browse_theme(ix):
    import re
    head="<script>(function(){var t='dark';try{t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');}catch(e){try{if(matchMedia('(prefers-color-scheme: light)').matches)t='light';}catch(_){}}document.documentElement.setAttribute('data-theme',t);})();</script>"
    css=":root{--bg:#0f1115;--tx:#e8eaf0;--ln:#2a2f3a;--mu:#9aa3b2;--ac:#6ea8fe;--in:#1d222c;color-scheme:dark}[data-theme=light]{--bg:#f5f6fa;--tx:#161a25;--ln:#dde2ec;--mu:#5b657a;--ac:#2563eb;--in:#fff;color-scheme:light}"
    ix=ix.replace('<style>','<style>'+css,1).replace('background:#0f1115;color:#e8eaf0','background:var(--bg);color:var(--tx)').replace('#2a2f3a','var(--ln)').replace('#9aa3b2','var(--mu)').replace('#6ea8fe','var(--ac)').replace('background:#1d222c;color:#e8eaf0','background:var(--in);color:var(--tx)')
    ix=ix.replace('</head>',head+'</head>',1)
    ix=ix.replace('<p><a href="index.html">&larr; Home</a></p>','<p><a href="index.html">&larr; Home</a> <button id="theme" style="float:right">Theme</button></p>',1)
    ix=ix.replace('</body>',"<script>document.getElementById('theme').onclick=function(){var t=document.documentElement.getAttribute('data-theme')==='light'?'dark':'light';document.documentElement.setAttribute('data-theme',t);try{localStorage.setItem('theme',t);}catch(e){}};</script></body>",1)
    return ix
# keep the old table page as browse.html (once)
ix=open(f'{S}/index.html').read()
if '<table id="t"' in ix:
    ix=ix.replace("document.getElementById('q').oninput=g;","document.getElementById('q').oninput=g;if(location.hash==='#t1')f('Tier 1');if(location.hash==='#t2')f('Tier 2');").replace('<h1>Predicted structures','<p><a href="index.html">&larr; Home</a></p><h1>Predicted structures',1)
    ix=browse_theme(ix)
    open(f'{S}/browse.html','w').write(ix)
hero_ids=[r['id'] for r in sorted(rows,key=lambda x:-x['ptm']) if r['ptm']>=0.85][:10]
H=[]
for r in sorted(rows,key=lambda x:-x['ptm']):
    if r['id'] not in hero_ids: continue
    d=json.load(open(f"{S}/{r['dir']}/{r['id']}/data.json"))
    pdb=open(f"{S}/{r['dir']}/{r['id']}/{r['id']}.pdb").read()
    # keep CA+backbone only to shrink hero payload (cartoon needs backbone)
    keep=[l for l in pdb.splitlines() if not l.startswith('ATOM') or l[12:16].strip() in ('N','CA','C','O')]
    H.append(dict(id=r['id'],dir=r['dir'],tier=r['tier'],treat=r['treatment'],L=r['L'],ptm=round(r['ptm'],2),pl=round(r['pl'],2),pdb='\n'.join(keep),plddt=d['plddt'],
        feats=[dict(label=f['label'],desc=f['desc'],act=[round(a,3) for a in f['act']]) for f in d['features'][:3]]))
open(f'{S}/assets/hero.js','w').write('window.HERO='+json.dumps(H,separators=(',',':'))+';')
n=len(rows); hi=sum(r['ptm']>=0.8 for r in rows); t1=sum(r['tier']=='Tier 1' for r in rows); t2=n-t1
sub=len({r['treatment'] for r in rows})
def mos(tier):
    rs=sorted([r for r in rows if r['tier']==tier],key=lambda x:-x['ptm'])[:6]
    return ''.join(f"<img src='{r['dir']}/{r['id']}/{r['id']}_thumb.jpg' alt='{r['id']}' loading='lazy'>" for r in rs)
page=open(f'{W}/b2/landing_tmpl.html').read()
for k,v in {'__N__':n,'__HI__':hi,'__T1__':t1,'__T2__':t2,'__SUB__':sub,'__M1__':mos('Tier 1'),'__M2__':mos('Tier 2')}.items(): page=page.replace(k,str(v))
open(f'{S}/index.html','w').write(page)
print('hero',hero_ids, os.path.getsize(f'{S}/assets/hero.js')//1024,'KB')
