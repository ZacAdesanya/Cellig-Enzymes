import json, os, re, html, shutil, csv, glob, datetime, sys
import gemmi
from PIL import Image
W='/home/claude/work'
T1={d['id']:d for d in json.load(open(f'{W}/cands.json'))}
T2={d['id']:d for d in json.load(open(f'{W}/cands2.json'))}
DB={os.path.basename(p)[:-5]:json.load(open(p)) for p in glob.glob(f'{W}/db/*.json')}
tmpl=open(f'{W}/b2/template.html').read()
OUT=os.environ.get('OUT',f'{W}/site2'); shutil.rmtree(OUT,ignore_errors=True)
os.makedirs(f'{OUT}/assets'); shutil.copy('/tmp/npm3d/node_modules/3dmol/build/3Dmol-min.js',f'{OUT}/assets/3Dmol-min.js')
open(f'{OUT}/.nojekyll','w').write('')
today='2026-12-14'; rows=[]; problems=[]
def esc(s): return html.escape(str(s))
for tier,cands in (('Tier 1',T1),('Tier 2',T2)):
    tdir='tier1' if tier=='Tier 1' else 'tier2'
    for pid,c in cands.items():
        r=DB.get(pid)
        if not r or r.get('noStructure'): problems.append(('missing',pid)); continue
        if r['seq']!=c['seq']: problems.append(('seqmismatch',pid)); continue
        d=f'{OUT}/{tdir}/{pid}'; os.makedirs(d)
        open(f'{d}/{pid}.pdb','w').write(r['pdb'])
        st=gemmi.read_structure(f'{d}/{pid}.pdb'); st.setup_entities(); st.name=pid
        st.make_mmcif_document().write_file(f'{d}/{pid}.cif')
        for kind in ('plddt','rainbow'):
            src=f'{W}/img/{pid}_{kind}.png'
            if os.path.exists(src): shutil.copy(src,f'{d}/{pid}_{kind}.png')
            else: problems.append(('noimg_'+kind,pid))
        status='Not in Atlas (folded on demand)' if r['folded_on_demand'] else 'Found in Atlas'
        feats=r['features']
        data={'id':pid,'tier':tier,'treatment':c['treatment'],'hash':r['hash'],'seq':r['seq'],'L':r['L'],'ptm':r['ptm'],'mean_plddt':r['mean_plddt'],'plddt':[round(x,4) for x in r['plddt']],'folded_on_demand':r['folded_on_demand'],'features':feats}
        json.dump(data,open(f'{d}/data.json','w'),separators=(',',':'))
        com=r['comment'].strip()
        paras=''.join(f'<p>{esc(p)}</p>' for p in re.split(r'\n\s*\n',com) if p.strip())
        md=f"""# {pid} - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried {today}
Tier: {tier} | Treatment: {c['treatment']} | Length: {r['L']} aa | Atlas hash: {r['hash']}

**Atlas status:** {status}

| Metric | Value |
|---|---|
| pTM | {r['ptm']:.3f} |
| Mean pLDDT | {r['mean_plddt']:.3f} (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
{com}

## Top ESMC SAE features
""" + ''.join(f"- {f['label']}: {f['value']:.2f}" + (f" (regions: {', '.join(str(g['start'])+'-'+str(g['end'])+' peak '+str(g['peak_residue']) for g in f['regions'])})" if f.get('regions') else '') + '\n' for f in feats)
        open(f'{d}/comments.md','w').write(md)
        kv=[('Contig',f"{c['contig']} ({float(c['start']):.0f}-{float(c['end']):.0f}, {c['strand']})"),('Function',c['function'])]
        for k in ('operon_neighbors','dram_kegg','dram_cazy','dram_pfam','dbcan_cazy'):
            if c.get(k) and str(c[k]).strip() and str(c[k])!='None': kv.append((k,c[k]))
        kvh=''.join(f'<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>' for k,v in kv)
        page=(tmpl.replace('__ID__',pid).replace('__TIER__',tier).replace('__TREAT__',esc(c['treatment'])).replace('__STATUS__',status)
            .replace('__PTM__',f"{r['ptm']:.2f}").replace('__PLDDT__',f"{r['mean_plddt']:.2f}").replace('__L__',str(r['L']))
            .replace('__COMMENT__',paras).replace('__KV__',kvh).replace('__DATE__',today).replace('__HASH__',r['hash'])
            .replace('__DOCK__',(open(f'{W}/dock/final/{pid}.json').read() if os.path.exists(f'{W}/dock/final/{pid}.json') else 'null')).replace('__DATA__',json.dumps(data,separators=(',',':'))).replace('__PDB__',json.dumps(r['pdb'])))
        open(f'{d}/index.html','w').write(page)
        # thumbnail
        th=f'{d}/{pid}_thumb.jpg'
        if os.path.exists(f'{d}/{pid}_plddt.png'):
            im=Image.open(f'{d}/{pid}_plddt.png').convert('RGB'); im.thumbnail((360,270)); im.save(th,quality=85)
        top=feats[0]['label'] if feats else ''
        rows.append(dict(tier=tier,dir=tdir,id=pid,treatment=c['treatment'],L=r['L'],ptm=r['ptm'],pl=r['mean_plddt'],top=top,status=status,comment=com,feats=feats,c=c))
rows.sort(key=lambda x:(x['tier'],x['id']))
tr=''.join(f"<tr data-t='{r['tier']}' data-s='{r['id']} {esc(r['treatment'])} {esc(r['top'])}'><td><a href='{r['dir']}/{r['id']}/index.html'><img src='{r['dir']}/{r['id']}/{r['id']}_thumb.jpg' loading='lazy'></a></td><td><a href='{r['dir']}/{r['id']}/index.html'>{r['id']}</a><br><span class='m'>{r['tier']} &middot; {esc(r['treatment'])}</span></td><td>{r['L']}</td><td>{r['ptm']:.2f}</td><td>{r['pl']:.2f}</td><td>{esc(r['top'])}</td><td class='m'>{r['status']}</td><td class='m'><a href='{r['dir']}/{r['id']}/{r['id']}.pdb'>pdb</a> <a href='{r['dir']}/{r['id']}/{r['id']}.cif'>cif</a> <a href='{r['dir']}/{r['id']}/{r['id']}_plddt.png'>png</a></td></tr>" for r in rows)
open(f'{OUT}/index.html','w').write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Predicted structures: Tier 1 and Tier 2</title>
<style>body{{font-family:Inter,system-ui,sans-serif;background:#0f1115;color:#e8eaf0;margin:0;padding:24px}}a{{color:#6ea8fe;text-decoration:none}}table{{border-collapse:collapse;width:100%}}th,td{{border-bottom:1px solid #2a2f3a;padding:8px;text-align:left;vertical-align:middle;font-size:13px}}img{{width:120px;border-radius:6px;background:#fff}}.m{{color:#9aa3b2;font-size:12px}}input,button{{background:#1d222c;color:#e8eaf0;border:1px solid #2a2f3a;border-radius:6px;padding:6px 10px;margin-right:6px}}</style></head><body>
<h1>Predicted structures ({len(rows)})</h1><p class="m">ESMFold2 via Biohub ESM Atlas, {today}. pTM and pLDDT are 0-1. Open a protein to colour the structure by pLDDT or by any top ESMC SAE feature.</p>
<p><input id="q" placeholder="filter by id, treatment or feature"><button onclick="f('')">All</button><button onclick="f('Tier 1')">Tier 1</button><button onclick="f('Tier 2')">Tier 2</button></p>
<table id="t"><tr><th></th><th>ID</th><th>aa</th><th>pTM</th><th>pLDDT</th><th>Top Atlas feature</th><th>Atlas</th><th>Files</th></tr>{tr}</table>
<script>let T='';function f(t){{T=t;g();}}function g(){{const q=document.getElementById('q').value.toLowerCase();document.querySelectorAll('#t tr[data-t]').forEach(r=>{{r.style.display=(!T||r.dataset.t===T)&&r.dataset.s.toLowerCase().includes(q)?'':'none';}});}}document.getElementById('q').oninput=g;</script></body></html>""")
with open(f'{OUT}/manifest.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['tier','id','treatment','length_aa','ptm','mean_plddt','atlas_status','top_feature','page','pdb','mmcif','image_plddt','image_rainbow','comments'])
    for r in rows:
        b=f"{r['dir']}/{r['id']}"; w.writerow([r['tier'],r['id'],r['treatment'],r['L'],round(r['ptm'],3),round(r['pl'],3),r['status'],r['top'],f'{b}/index.html',f"{b}/{r['id']}.pdb",f"{b}/{r['id']}.cif",f"{b}/{r['id']}_plddt.png",f"{b}/{r['id']}_rainbow.png",f'{b}/comments.md'])
json.dump([{k:v for k,v in r.items() if k not in ('feats','c')} for r in rows],open(f'{W}/rows.json','w'))
print('built',len(rows),'problems',problems)
