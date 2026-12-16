import sys,json,os,numpy as np
from vina import Vina
W='/home/claude/work';wid,nw=int(sys.argv[1]),int(sys.argv[2])
rows=[r for r in json.load(open(f'{W}/rows.json')) if r['tier']=='Tier 1']
out=open(f'out2/seed_{wid}.jsonl','a');LIG=['GGE_b-O-4','pinoresinol','DDC_b-5','diarylether_4-O-5']
n=0
for r in rows:
    pid=r['id'];c=json.load(open(f'out/{pid}/pockets.json'))[0]['center']
    v=Vina(sf_name='vina',cpu=1,seed=11,verbosity=0);v.set_receptor(f'rec/{pid}.pdbqt');v.compute_vina_maps(center=c,box_size=[22]*3)
    for l in LIG:
        n+=1
        if n%nw!=wid: continue
        v.set_ligand_from_file(f'lig/{l}.pdbqt');v.dock(exhaustiveness=6,n_poses=5)
        out.write(json.dumps(dict(id=pid,ligand=l,best=round(float(v.energies()[0][0]),2)))+'\n');out.flush()
