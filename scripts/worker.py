import sys,os,json,subprocess,time,numpy as np
from vina import Vina
from scipy.spatial import cKDTree
from pockets import find_pockets_relaxed as find_pockets,load_ca_atoms
from ligands import L
W='/home/claude/work'; wid,nw=int(sys.argv[1]),int(sys.argv[2])
rows=json.load(open(f'{W}/rows.json'))
rows=sorted(rows,key=lambda r:(r['tier']!='Tier 1',-r['ptm']))   # Tier1 first, then Tier2 by pTM desc
done=set()
for f in os.listdir('out'):
    if f.startswith('results_') and f.endswith('.jsonl'):
        for l in open('out/'+f): d=json.loads(l); done.add((d['id'],d['ligand'],d['site']))
res=open(f'out/results_{wid}.jsonl','a'); BOX=22
def null_center(pdb,pocket_c):
    xyz,_=load_ca_atoms(pdb); t=cKDTree(xyz); nb=np.array([len(t.query_ball_point(p,10)) for p in xyz])
    cen=xyz.mean(0); cand=[i for i in np.argsort(nb)[:max(10,len(xyz)//20)] if np.linalg.norm(xyz[i]-pocket_c)>=15]
    i=cand[0] if cand else int(np.argsort(nb)[0]); u=xyz[i]-cen; u/=np.linalg.norm(u)
    return (xyz[i]+5*u).tolist()
for n,r in enumerate(rows):
    if n%nw!=wid: continue
    pid=r['id']; pdb=f"{W}/site2/{r['dir']}/{pid}/{pid}.pdb"; od=f'out/{pid}'; os.makedirs(od,exist_ok=True)
    rp=f'rec/{pid}.pdbqt'
    if not os.path.exists(rp):
        pr=subprocess.run(['mk_prepare_receptor.py','--read_pdb',pdb,'-o',f'rec/{pid}','--write_pdbqt'],capture_output=True,text=True)
        if not os.path.exists(rp):
            pr=subprocess.run(['mk_prepare_receptor.py','--read_pdb',pdb,'-o',f'rec/{pid}','--write_pdbqt','--allow_bad_res'],capture_output=True,text=True)
            open(f'{od}/prep_note.txt','w').write('allow_bad_res used: residues failing template matching were removed from the receptor.\n'+'\n'.join(l for l in (pr.stdout+pr.stderr).splitlines() if 'residue' in l.lower() or 'removed' in l.lower())[:1500])
        if not os.path.exists(rp): print(pid,'receptor prep failed',flush=True); continue
    pk=find_pockets(pdb)
    if not pk: print(pid,'NO POCKET',flush=True); continue
    json.dump(pk[:3],open(f'{od}/pockets.json','w'))
    jobs=[('pocket1',pk[0]['center'],l) for l in L]+[('null',null_center(pdb,np.array(pk[0]['center'])),l) for l in ('cellobiose','PBAT_BTBA')]
    cur=None
    for site,c,l in jobs:
        if (pid,l,site) in done: continue
        if cur!=site:
            v=Vina(sf_name='vina',cpu=1,seed=7,verbosity=0); v.set_receptor(rp); v.compute_vina_maps(center=[float(x) for x in c],box_size=[BOX]*3); cur=site
        v.set_ligand_from_file(f'lig/{l}.pdbqt'); t=time.time(); v.dock(exhaustiveness=6,n_poses=5)
        e=v.energies()[:5]; v.write_poses(f'{od}/{l}_{site}.pdbqt',n_poses=5,overwrite=True)
        res.write(json.dumps(dict(id=pid,tier=r['tier'],ligand=l,site=site,center=[round(x,2) for x in c],best=round(float(e[0][0]),2),energies=[round(float(x[0]),2) for x in e],sec=round(time.time()-t)))+'\n'); res.flush()
    print(pid,'done',flush=True)
