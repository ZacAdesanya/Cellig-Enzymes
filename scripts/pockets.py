import numpy as np, gemmi
from scipy import ndimage
from scipy.spatial import cKDTree
def load_ca_atoms(pdb):
    st=gemmi.read_structure(pdb); xyz=[];res=[]
    for ch in st[0]:
        for r in ch:
            for a in r:
                if a.element.name!='H': xyz.append(a.pos.tolist()); res.append(r.seqid.num)
    return np.array(xyz),np.array(res)
DIRS=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1)]
def find_pockets(pdb,spacing=1.0,reach=10,min_pts=25,min_score=6,min_d=3.0):
    xyz,res=load_ca_atoms(pdb); lo=xyz.min(0)-8; hi=xyz.max(0)+8
    n=np.ceil((hi-lo)/spacing).astype(int)+1
    g=np.stack(np.meshgrid(*[np.arange(k) for k in n],indexing='ij'),-1)*spacing+lo
    tree=cKDTree(xyz); d,_=tree.query(g.reshape(-1,3),k=1); d=d.reshape(n)
    occ=d<2.0                                  # protein-occupied voxels
    score=np.zeros(n,int)
    for dv in DIRS:
        fw=np.zeros(n,bool); bw=np.zeros(n,bool)
        for s in range(1,reach+1):
            sh=[(s*c) for c in dv]
            fw|=np.roll(occ,[-x for x in sh],(0,1,2)); bw|=np.roll(occ,sh,(0,1,2))
        score+=(fw&bw)
    pts=(score>=min_score)&(~occ)&(d>=min_d)             # buried, free, ligand-accessible
    lab,k=ndimage.label(pts,structure=np.ones((3,3,3)))
    out=[]
    for i in range(1,k+1):
        idx=np.argwhere(lab==i)
        if len(idx)<min_pts: continue
        xyzp=lo+idx*spacing
        cen=xyzp.mean(0); ext=xyzp.max(0)-xyzp.min(0)
        near=tree.query_ball_point(cen,max(8,ext.max()/2+4))
        lining=sorted(set(res[j] for j in tree.query_ball_point(xyzp[::3].mean(0),0.1)) ) if False else None
        # lining residues: any residue with an atom within 4 A of any pocket point
        t2=cKDTree(xyzp); dd,_=t2.query(xyz,k=1); li=sorted(set(res[dd<=4.0].tolist()))
        out.append(dict(center=cen.tolist(),size=len(idx),volume=float(len(idx)*spacing**3),extent=ext.tolist(),lining=li,mean_bury=float(score[tuple(idx.T)].mean())))
    out.sort(key=lambda p:-(p['size']*p['mean_bury']))
    return out
LEVELS=[(6,3.0,25),(5,3.0,15),(4,2.8,10),(3,2.6,8),(2,2.6,8)]
def find_pockets_relaxed(pdb):
    for lv,(sc,dd,mp) in enumerate(LEVELS):
        p=find_pockets(pdb,min_pts=mp,min_score=sc,min_d=dd)
        if p:
            for x in p: x['relax_level']=lv
            return p
    return []
if __name__=='__main__':
    import sys
    P=find_pockets(sys.argv[1]); 
    for p in P[:5]: print(round(p['volume']),[round(x,1) for x in p['center']],[round(x) for x in p['extent']],len(p['lining']),round(p['mean_bury'],2))
