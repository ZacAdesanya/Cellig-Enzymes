import json,glob,os,numpy as np,pandas as pd
from scipy import stats
from scipy.spatial import cKDTree
W='/home/claude/work'
rows={r['id']:r for r in json.load(open(f'{W}/rows.json'))}
meta2=json.load(open('lig2_info.json'))
old={'GGE_b-O-4':('Lignin beta-O-4 dimer',23),'pinoresinol':('Lignin beta-beta dimer',26)}
LIG={k:dict(cls=v[0],heavy=v[1]) for k,v in old.items()}
for k,v in meta2.items(): LIG[k]=dict(cls=v['cls'],heavy=v['heavy'])
SHORT={'GGE_b-O-4':'b-O-4 (G)','SGE_b-O-4':'b-O-4 (S)','pinoresinol':'b-b','DDC_b-5':'b-5','biphenyl_5-5':'5-5','diarylether_4-O-5':'4-O-5','benzylether_a-O-4':'a-O-4','diarylpropane_b-1':'b-1','LCC_feruloyl-glucose':'LCC ferulate-Glc','vanillin':'vanillin','ferulic_acid':'ferulic acid','b-O-4_trimer':'b-O-4 trimer'}
rec=[]
for f in glob.glob('out/results_*.jsonl')+glob.glob('out2/results_*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d['site']=='pocket1' and d['ligand'] in LIG: rec.append(d)
df=pd.DataFrame(rec).drop_duplicates(['id','ligand'])
fin={}
for i in rows:
    p=f'final/{i}.json'
    if os.path.exists(p):
        j=json.load(open(p)); fin[i]=dict(vol=j['pocket']['volume'],relax=j['pocket']['relax'])
df['treatment']=df.id.map(lambda i:rows[i]['treatment']);df['ptm']=df.id.map(lambda i:rows[i]['ptm'])
df['vol']=df.id.map(lambda i:fin.get(i,{}).get('vol',np.nan));df['relax']=df.id.map(lambda i:fin.get(i,{}).get('relax',np.nan))
df['heavy']=df.ligand.map(lambda l:LIG[l]['heavy']);df['le']=df.best/df.heavy;df['name']=df.ligand.map(SHORT)
df['lignin_enz']=df.treatment.isin(['Lignin_5','Lignin_10'])
# ---- contacts from poses
def pdb_atoms(p):
    A=[]
    for l in open(p):
        if l.startswith(('ATOM','HETATM')): A.append((l[17:20].strip(),int(l[22:26]),l[12:16].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]),l[76:78].strip() or l[12:16].strip()[0]))
    return A
def first_pose(p):
    X=[]
    for l in open(p):
        if l.startswith('ENDMDL'): break
        if l.startswith(('ATOM','HETATM')): X.append((l[12:16].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]),l[77:79].strip()))
    return X
AROM={'PHE','TRP','TYR','HIS'};HYD={'ALA','VAL','LEU','ILE','MET','PRO','GLY'};CH={'ASP','GLU','LYS','ARG'};POL={'SER','THR','ASN','GLN','CYS'}
recs={}
def contacts(pid,lig):
    d='out' if lig in old else 'out2'
    pp=f'{d}/{pid}/{lig}_pocket1.pdbqt'
    if not os.path.exists(pp): return None
    if pid not in recs: recs[pid]=pdb_atoms(f"{W}/site2/{rows[pid]['dir']}/{pid}/{pid}.pdb")
    R=recs[pid];xyz=np.array([a[3] for a in R]);t=cKDTree(xyz)
    P=[x for x in first_pose(pp) if not x[2].startswith('H') and x[2] not in('HD','HA')]
    L=np.array([x[1] for x in P]);near=set()
    for q in L: near.update(t.query_ball_point(q,4.0))
    res={(R[i][0],R[i][1]) for i in near}
    hb=0
    lig_p=[x[1] for x in P if x[2] in('OA','N','NA','O','OS')]
    rec_p=[i for i,a in enumerate(R) if a[4] in('N','O')]
    pairs=set()
    for q in lig_p:
        for i in rec_p:
            if np.linalg.norm(xyz[i]-q)<=3.5: pairs.add(i)
    n=len(res);c=lambda S:sum(1 for r in res if r[0] in S)
    return dict(n_res=n,f_arom=c(AROM)/n if n else np.nan,f_hyd=c(HYD)/n if n else np.nan,f_charged=c(CH)/n if n else np.nan,f_polar=c(POL)/n if n else np.nan,n_polar=len(pairs))
C=[contacts(a,b) for a,b in zip(df.id,df.ligand)]
for k in ['n_res','f_arom','f_hyd','f_charged','f_polar','n_polar']: df[k]=[c[k] if c else np.nan for c in C]
df.to_csv('lignin_linkage_scores.csv',index=False)
print(df.groupby('name').agg(n=('best','size'),mean=('best','mean'),le=('le','mean'),heavy=('heavy','first')).round(2).sort_values('mean'))
