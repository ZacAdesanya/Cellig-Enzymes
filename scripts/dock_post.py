import json,os,glob,numpy as np,gemmi
from scipy.spatial import cKDTree
from ligands import L
from ligands2 import L2
ALL={**L,**L2}
from rdkit import Chem
W='/home/claude/work'; D=f'{W}/dock'
HEAVY={'cellobiose':23,'maltose':23,'GGE_b-O-4':23,'pinoresinol':26,'PBAT_BTBA':28,'BHBT':22,'hexadecane':16}
HEAVY.update({k:v['heavy'] for k,v in json.load(open(f'{D}/lig2_info.json')).items()})
def load_results():
    R={}
    for f in glob.glob(f'{D}/out/results_*.jsonl')+glob.glob(f'{D}/out2/results_*.jsonl'):
        for l in open(f):
            d=json.loads(l); R[(d['id'],d['ligand'],d['site'])]=d
    return R
def pose_to_pdb(pdbqt,model=1):
    out=[];cur=0
    for l in open(pdbqt):
        if l.startswith('MODEL'): cur=int(l.split()[1])
        if cur==model and l.startswith(('ATOM','HETATM')):
            t=l[77:79].strip()
            el={'OA':'O','NA':'N','A':'C','SA':'S','HD':'H','NS':'N'}.get(t,t[:1]) 
            if el=='H': continue
            out.append('HETATM%5d %-4s LIG L   1    %s%s%s  1.00  0.00          %2s'%(len(out)+1,l[12:16].strip(),l[30:38],l[38:46],l[46:54],el))
    return '\n'.join(out)
def pose_atoms(pdbqt,model=1):
    xyz=[];cur=0
    for l in open(pdbqt):
        if l.startswith('MODEL'): cur=int(l.split()[1])
        if cur==model and l.startswith(('ATOM','HETATM')) and l[77:79].strip()!='HD': xyz.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return np.array(xyz)
def summarize(pid,tier,ddir,R):
    od=f'{D}/out/{pid}'; pk=json.load(open(f'{od}/pockets.json')) if os.path.exists(f'{od}/pockets.json') else None
    if not pk: return None
    d=json.load(open(f'{W}/site2/{ddir}/{pid}/data.json')); st=gemmi.read_structure(f'{W}/site2/{ddir}/{pid}/{pid}.pdb')
    ra=[(a.pos.tolist(),r.seqid.num) for ch in st[0] for r in ch for a in r if a.element.name!='H']
    rn={r.seqid.num:r.name for ch in st[0] for r in ch}
    polar=[(a.pos.tolist(),r.seqid.num,a.name) for ch in st[0] for r in ch for a in r if a.element.name in ('N','O')]
    ptree=cKDTree(np.array([p[0] for p in polar]))
    tree=cKDTree(np.array([a[0] for a in ra])); resn=np.array([a[1] for a in ra])
    ligs=[]
    for lig,(grp,smi) in ALL.items():
        r=R.get((pid,lig,'pocket1'))
        if not r: continue
        pq=f"{D}/{'out2' if lig in L2 else 'out'}/{pid}/{lig}_pocket1.pdbqt"; atoms=pose_atoms(pq)
        near=sorted(set(resn[np.unique(np.concatenate([np.array(x,dtype=int) for x in tree.query_ball_point(atoms,4.0)]+[np.zeros(0,int)]))].tolist()))
        hits=[]
        for f in d['features'][:5]:
            inreg=[x for x in near if any(a<=x<=b for a,b in [(g['start'],g['end']) for g in f['regions']])]
            if inreg: hits.append(dict(label=f['label'],n=len(inreg)))
        hb=[]
        for ln in pose_to_pdb(pq).splitlines():
            el=ln[76:78].strip()
            if el not in ('N','O'): continue
            xyz=[float(ln[30:38]),float(ln[38:46]),float(ln[46:54])]
            for j in ptree.query_ball_point(xyz,3.5):
                p=polar[j]; hb.append(dict(a=[round(x,2) for x in xyz],b=[round(x,2) for x in p[0]],d=round(float(np.linalg.norm(np.array(xyz)-np.array(p[0]))),2),r=f'{rn[p[1]]}{p[1]} {p[2]}'))
        hb=sorted(hb,key=lambda h:h['d'])[:10]
        names={x:rn[x] for x in near}
        n=R.get((pid,lig,'null'))
        ligs.append(dict(id=lig,group=grp,heavy=HEAVY[lig],affinity=r['best'],le=round(r['best']/HEAVY[lig],3),modes=r['energies'],
            null=n['best'] if n else None,contacts=near,names=names,hb=hb,feat_hits=hits,pdb=pose_to_pdb(pq)))
    if not ligs: return None
    p=pk[0]; ptm=d.get('ptm')
    return dict(pocket=dict(relax=p.get('relax_level',0),volume=round(p['volume']),center=[round(x,1) for x in p['center']],n_lining=len(p['lining']),lining=p['lining']),ligands=ligs,ptm=ptm,box=22)
if __name__=='__main__':
    R=load_results(); rows=json.load(open(f'{W}/rows.json')); n=0
    os.makedirs(f'{D}/final',exist_ok=True)
    for r in rows:
        s=summarize(r['id'],r['tier'],r['dir'],R)
        if s and len(s['ligands'])>=16: json.dump(s,open(f"{D}/final/{r['id']}.json",'w')); n+=1
    print('complete proteins:',n)
