import json,os,glob,csv,statistics as st
import os
W='/home/claude/work'; OUT=os.environ.get('OUT',f'{W}/site2')
rows={r['id']:r for r in json.load(open(f'{W}/rows.json'))}
F={os.path.basename(p)[:-5]:json.load(open(p)) for p in glob.glob(f'{W}/dock/final/*.json')}
LIG=['cellobiose','maltose','GGE_b-O-4','SGE_b-O-4','b-O-4_trimer','pinoresinol','DDC_b-5','biphenyl_5-5','diarylether_4-O-5','benzylether_a-O-4','diarylpropane_b-1','LCC_feruloyl-glucose','vanillin','ferulic_acid','PBAT_BTBA','BHBT','hexadecane']
GRP={'cellobiose':'Cellulose','maltose':'Starch','GGE_b-O-4':'b-O-4 (G)','SGE_b-O-4':'b-O-4 (S)','b-O-4_trimer':'b-O-4 trimer','pinoresinol':'b-b','DDC_b-5':'b-5','biphenyl_5-5':'5-5','diarylether_4-O-5':'4-O-5','benzylether_a-O-4':'a-O-4','diarylpropane_b-1':'b-1','LCC_feruloyl-glucose':'LCC ester','vanillin':'Vanillin','ferulic_acid':'Ferulic acid','PBAT_BTBA':'PBAT','BHBT':'PBAT hydrolysis','hexadecane':'LDPE'}
CAT={l:'lig' for l in LIG[2:12]}; CAT.update({'vanillin':'mon','ferulic_acid':'mon'}); CAT.update({l:'oth' for l in ('cellobiose','maltose','PBAT_BTBA','BHBT','hexadecane')})
GROUPS=[('Polysaccharides',['cellobiose','maltose']),('Lignin linkages (dimers, trimer, lignin-carbohydrate ester)',LIG[2:12]),('Lignin monomers',['vanillin','ferulic_acid']),('Plastics',['PBAT_BTBA','BHBT','hexadecane'])]
def _order(): return [l for _,g in GROUPS for l in g]
LIG=_order()
ids=sorted(F,key=lambda i:(rows[i]['tier'],-rows[i]['ptm']))
with open(f'{OUT}/docking_results.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['tier','id','treatment','ptm','pocket_volume_A3','ligand','substrate_class','vina_kcal_mol','ligand_efficiency','null_site_kcal_mol','n_contacting_residues','overlapping_atlas_feature'])
    for i in ids:
        r=rows[i]
        for l in F[i]['ligands']:
            w.writerow([r['tier'],i,r['treatment'],round(r['ptm'],2),F[i]['pocket']['volume'],l['id'],l['group'],l['affinity'],l['le'],l['null'] if l['null'] is not None else '',len(l['contacts']),l['feat_hits'][0]['label'] if l['feat_hits'] else ''])
def cell(a,mx,i,l):
    if a>=0: return f"<td class='n {CAT[l]}' title='no favourable pose'>-</td>"
    t=min(1,abs(a)/mx); return f"<td class='c {CAT[l]}' data-i='{i}' data-l='{l}' style='background:rgba(37,99,235,{0.10+0.75*t:.2f})' title='click to view the pose'>{a:.1f}</td>"
def table(key,mx,fmt):
    h='<tr><th rowspan=2>Protein</th><th rowspan=2>pTM</th>'+''.join(f"<th colspan={len(g)} class='gh {CAT[g[0]]}'>{n}</th>" for n,g in GROUPS)+'</tr><tr>'+''.join(f"<th class='{CAT[l]}'>{GRP[l]}<br><span>{l}</span></th>" for l in LIG)+'</tr>'
    for i in ids:
        r=rows[i]; d={l['id']:l for l in F[i]['ligands']}
        cs=''.join(cell(d[l][key],mx,i,l) if l in d else f'<td class="n {CAT[l]}" title="not docked">&middot;</td>' for l in LIG)
        low=' class="low"' if r['ptm']<0.5 else ''
        h+=f"<tr{low}><td><a href='{r['dir']}/{i}/index.html'>{i}</a><br><span>{r['tier']} &middot; {r['treatment']}</span></td><td>{r['ptm']:.2f}</td>{cs}</tr>"
    return f'<table>{h}</table>'
P={}
for i in ids:
    P[i]={'dir':rows[i]['dir'],'ptm':round(rows[i]['ptm'],2),'tier':rows[i]['tier'],'treat':rows[i]['treatment'],'relax':F[i]['pocket']['relax'],'vol':F[i]['pocket']['volume'],
          'lig':{l['id']:{'g':GRP[l['id']],'aff':l['affinity'],'le':l['le'],'null':l['null'],'modes':l['modes'],'pdb':l['pdb'],'hb':l['hb'],'names':l['names']} for l in F[i]['ligands']}}
open(f'{OUT}/assets/poses.js','w').write('window.POSES='+json.dumps(P,separators=(',',':'))+';')
def summ():
    import numpy as np
    rows_=[]
    for l in LIG:
        v=[x['affinity'] for i in ids for x in F[i]['ligands'] if x['id']==l]; e=[x['le'] for i in ids for x in F[i]['ligands'] if x['id']==l]
        rows_.append((l,len(v),np.mean(v),np.mean(e),[x['heavy'] for x in F[ids[0]]['ligands'] if x['id']==l][0]))
    rows_.sort(key=lambda r:r[2])
    return '<table><tr><th>Ligand</th><th>Proteins</th><th>Heavy atoms</th><th>Mean score</th><th>Mean LE</th></tr>'+''.join(f"<tr><td>{GRP[l]} <span>{l}</span></td><td>{n}</td><td>{h}</td><td>{m:.2f}</td><td>{e:.2f}</td></tr>" for l,n,m,e,h in rows_)+'</table>'
def mean(xs): return round(st.mean(xs),2) if xs else None
stat=[]
for l in ('cellobiose','PBAT_BTBA'):
    p=[x['affinity'] for i in ids for x in F[i]['ligands'] if x['id']==l]; n=[x['null'] for i in ids for x in F[i]['ligands'] if x['id']==l and x['null'] is not None]
    stat.append(f'{GRP[l]} ({l}): pocket mean {mean(p)} vs null-site mean {mean(n)} kcal/mol')
DRAWER=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'drawer.html')).read().replace('{{','{').replace('}}','}')
html=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Docking summary</title>
<script>(function(){{var t='dark';try{{t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');}}catch(e){{}}document.documentElement.setAttribute('data-theme',t);}})();</script>
<style>:root{{--bg:#0b0e14;--tx:#e8ecf4;--mu:#8b96ab;--ln:#222a3a;--ac:#6ea8fe;--pn:#121722;color-scheme:dark}}[data-theme=light]{{--bg:#f5f6fa;--tx:#161a25;--mu:#5b657a;--ln:#dde2ec;--ac:#2563eb;--pn:#fff;color-scheme:light}}
body{{margin:0;padding:24px 32px;background:var(--bg);color:var(--tx);font-family:Inter,system-ui,sans-serif;line-height:1.5}}a{{color:var(--ac);text-decoration:none}}h1{{margin:6px 0}}p{{color:var(--mu);max-width:60em}}
table{{border-collapse:collapse;margin:12px 0 28px;font-size:13px}}th,td{{border:1px solid var(--ln);padding:6px 10px;text-align:center;background:var(--pn)}}th{{font-weight:600}}th span,td span{{color:var(--mu);font-size:11px;font-weight:400}}td:first-child{{text-align:left}}td.n{{color:var(--mu)}}tr.low td:first-child,tr.low td:nth-child(2){{opacity:.7}}
button{{background:none;border:1px solid var(--ln);color:var(--mu);border-radius:8px;padding:4px 10px;cursor:pointer;float:right}}td.c{{cursor:pointer}}td.c:hover{{outline:2px solid var(--ac);outline-offset:-2px}}
#dr{{position:fixed;top:0;right:0;width:min(560px,100vw);height:100vh;background:var(--pn);border-left:1px solid var(--ln);box-shadow:-8px 0 30px #0005;transform:translateX(105%);transition:transform .25s;display:flex;flex-direction:column;z-index:10}}#dr.on{{transform:none}}
#dr header{{padding:12px 16px;border-bottom:1px solid var(--ln)}}#dr header b{{font-size:16px}}#dr .x{{float:right;margin:0}}#dv{{position:relative;flex:1;min-height:300px}}#dr .bar{{padding:8px 12px;border-top:1px solid var(--ln);font-size:12px;color:var(--mu)}}#dr .bar button{{float:none;margin:0 6px 4px 0;padding:2px 8px}}
.sw.f span{{color:var(--mu);font-size:12px;margin-right:6px}}th.gh{{background:var(--bg)}}td.c,td.n{{min-width:46px}}.tab{{display:none}}.tab.on{{display:block}}.sw button{{float:none;margin-right:8px}}.sw button.on{{color:var(--tx);border-color:var(--ac)}}</style></head><body>
<a href="index.html">&larr; Home</a><button id="theme">Theme</button>
<h1>Substrate docking summary</h1>
<p>AutoDock Vina 1.2.7 docking of {len(LIG)} substrate fragments into the largest buried pocket of each predicted structure (or the most buried surface cleft where no deep pocket exists, flagged on each protein page) ({len(ids)} proteins docked). More negative is better. <b>These are in-silico hypotheses</b>: structures are predictions without cofactors or metals, pockets are detected geometrically, and Vina scores are not binding energies and do not rank reliably across proteins. Faded rows have pTM below 0.5, where the pocket itself is unreliable. A dash means no favourable pose was found.</p>
<p>Control: {'; '.join(stat)}. Null site = same ligand docked at a surface site away from the pocket; a pocket score that is not clearly below its null suggests no real preference.</p>
<div class="sw"><button class="on" data-t="a">Affinity (kcal/mol)</button><button data-t="e">Ligand efficiency (per heavy atom)</button></div>
<div class="sw f"><span>Show columns:</span> <button class="on" data-f="all">All</button><button data-f="lig">Lignin linkages</button><button data-f="mon">Lignin monomers</button><button data-f="oth">Polysaccharides and plastics</button></div>
<div style="overflow-x:auto"><div class="tab on" id="a">{table('affinity',9,'{:.1f}')}</div><div class="tab" id="e">{table('le',0.4,'{:.2f}')}</div></div>
<h2>Lignin linkages: what the scores say</h2>
<p>Ligands were ranked by mean score over the proteins on which they were docked. The ordering is nearly identical for every enzyme, so it reflects properties of the ligand (rigid fused rings and many hydroxyls score well in Vina; small monomers score worst) and not a fit between a particular enzyme and linkage. Enzymes from lignin treatments do not score any linkage better than the others (all p &gt; 0.6), and the beta-O-4 trimer scores no better than the dimer. Treat all of it as a hypothesis generator.</p>
<img src="assets/lignin_linkage_summary.png" alt="Lignin linkage summary" style="max-width:100%;border:1px solid var(--ln);border-radius:8px;background:#fff">
{summ()}
<p style="font-size:12px">The beta-O-4 trimer was docked for the 11 Tier 1 proteins only (shown as a dot elsewhere). Table: <a href="lignin_linkage_scores.csv">lignin_linkage_scores.csv</a>.</p>
<p>Full table: <a href="docking_results.csv">docking_results.csv</a>. Substrates: cellobiose (cellulose), maltose (starch); lignin model compounds for beta-O-4 (guaiacyl and syringyl dimers and a trimer), beta-beta (pinoresinol), beta-5, 5-5, 4-O-5, alpha-O-4 and beta-1 linkages, a feruloyl-glucose lignin-carbohydrate ester, and vanillin and ferulic acid monomers; a PBAT terephthalate-adipate fragment and bis(4-hydroxybutyl) terephthalate (PBAT / Biobag); hexadecane (LDPE oligomer).</p>
<script>document.querySelectorAll('.sw button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.sw button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.tab').forEach(t=>t.classList.toggle('on',t.id===b.dataset.t));}});
document.querySelectorAll('.sw.f button').forEach(b=>b.onclick=()=>{{var f=b.dataset.f;document.querySelectorAll('.sw.f button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('table th.lig,table th.mon,table th.oth,table td.lig,table td.mon,table td.oth').forEach(c=>{{c.style.display=(f==='all'||c.classList.contains(f))?'':'none'}});}});
document.getElementById('theme').onclick=function(){{var t=document.documentElement.getAttribute('data-theme')==='light'?'dark':'light';document.documentElement.setAttribute('data-theme',t);try{{localStorage.setItem('theme',t);}}catch(e){{}}}};</script>{DRAWER}</body></html>"""
open(f'{OUT}/docking.html','w').write(html); print('docked',len(ids),stat)
