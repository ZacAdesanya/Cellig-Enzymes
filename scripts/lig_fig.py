import pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats
d=pd.read_csv('lignin_linkage_scores.csv');tri=d[d.name=='b-O-4 trimer'];d=d[d.name!='b-O-4 trimer']
dim=['b-b','LCC ferulate-Glc','b-5','b-1','5-5','4-O-5','b-O-4 (G)','a-O-4','b-O-4 (S)','ferulic acid','vanillin']
SH={'b-b':'β-β','LCC ferulate-Glc':'LCC ester','b-5':'β-5','b-1':'β-1','5-5':'5-5','4-O-5':'4-O-5','b-O-4 (G)':'β-O-4 (G)','a-O-4':'α-O-4','b-O-4 (S)':'β-O-4 (S)','ferulic acid':'ferulic acid','vanillin':'vanillin'}
LAB={'b-b':'β-β (pinoresinol)','LCC ferulate-Glc':'LCC ferulate–glucose','b-5':'β-5','b-1':'β-1','5-5':'5-5','4-O-5':'4-O-5','b-O-4 (G)':'β-O-4 (G)','a-O-4':'α-O-4','b-O-4 (S)':'β-O-4 (S)','ferulic acid':'ferulic acid (monomer)','vanillin':'vanillin (monomer)'}
P=d.pivot(index='id',columns='name',values='best')
INK='#222';GR='#6b6b6b';BL='#1f6fb5'
cm=LinearSegmentedColormap.from_list('d',['#1f6fb5','#efefef','#c8452d'])
fig=plt.figure(figsize=(14.5,8.2),facecolor='white')
gs=fig.add_gridspec(2,3,width_ratios=[1.15,1.35,1],height_ratios=[1,1],hspace=.55,wspace=.5)
# A ranking
a=fig.add_subplot(gs[:,0]);rng=np.random.default_rng(2)
for i,c in enumerate(dim):
    v=P[c].values;a.scatter(v,i+rng.uniform(-.2,.2,len(v)),s=9,color=BL,alpha=.28,lw=0)
    m=v.mean();ci=1.96*v.std(ddof=1)/np.sqrt(len(v));a.plot([m-ci,m+ci],[i,i],color='black',lw=2);a.scatter([m],[i],s=38,color='black',zorder=3)
    a.text(-3.2,i,f"{m:.2f}",va='center',ha='left',fontsize=8.5,color=GR)
a.set_yticks(range(len(dim)));a.set_yticklabels([LAB[c] for c in dim],color=INK,fontsize=9.5);a.invert_yaxis()
a.set_xlim(-9.5,-3);a.set_xlabel('Vina score (kcal/mol, lower = stronger)',color=GR,fontsize=9.5)
for s in ['top','right']:a.spines[s].set_visible(False)
a.spines['left'].set_color('#cfcfcf');a.spines['bottom'].set_color('#cfcfcf');a.tick_params(colors=GR,length=0)
a.set_title('A  Linkage ranking over 49 enzymes\n   (dot = enzyme; bar = mean ± 95% CI)',loc='left',fontsize=11,fontweight='bold',color=INK)
# B residual heatmap
b=fig.add_subplot(gs[:,1]);cols=dim[:9]
R=P[cols].sub(P[cols].mean(axis=1),axis=0).sub(P[cols].sub(P[cols].mean(axis=1),axis=0).mean(axis=0),axis=1)
Z=(P[cols]-P[cols].mean())/P[cols].std();order=Z.mean(axis=1).sort_values().index
R=R.loc[order]
im=b.imshow(R.values,cmap=cm,vmin=-1.2,vmax=1.2,aspect='auto')
b.set_xticks(range(len(cols)));b.set_xticklabels([SH[c] for c in cols],rotation=40,ha='right',fontsize=9,color=INK)
b.set_yticks([]);b.set_ylabel('49 enzymes, best general binder at top →',color=GR,fontsize=9)
tr=d.drop_duplicates('id').set_index('id').loc[order,'lignin_enz'].values
for i,t in enumerate(tr): b.add_patch(plt.Rectangle((-1.2,i-.5),.7,1,color='#222' if t else '#d8d8d8',clip_on=False))
b.set_title('B  Enzyme-specific linkage preference\n   (means removed; black strip = lignin-origin)',loc='left',fontsize=11,fontweight='bold',color=INK);b.set_xlim(-.5,len(cols)-.5)
for s in b.spines.values():s.set_visible(False)
b.tick_params(length=0)
cb=fig.colorbar(im,ax=b,fraction=.04,pad=.02);cb.set_label('enzyme × linkage residual (blue = stronger than expected)',fontsize=8.5,color=GR);cb.outline.set_visible(False)

# C lignin-origin vs other
c=fig.add_subplot(gs[0,2]);L=[];
for i,k in enumerate(dim[:9]):
    g=d[d.name==k];x=g[g.lignin_enz].best;y=g[~g.lignin_enz].best;dif=x.mean()-y.mean();se=np.sqrt(x.var(ddof=1)/len(x)+y.var(ddof=1)/len(y))
    c.plot([dif-1.96*se,dif+1.96*se],[i,i],color='black',lw=2);c.scatter([dif],[i],s=34,color='black',zorder=3)
c.axvline(0,color='#cfcfcf',lw=1,zorder=0);c.set_yticks(range(9));c.set_yticklabels([SH[k] for k in dim[:9]],fontsize=8.5,color=INK);c.invert_yaxis()
c.set_xlim(-1.6,1.6);c.set_xlabel('Δ score, lignin-origin − other (kcal/mol)\n← lignin-origin binds stronger',fontsize=8.5,color=GR)
for s in ['top','right']:c.spines[s].set_visible(False)
c.spines['left'].set_color('#cfcfcf');c.spines['bottom'].set_color('#cfcfcf');c.tick_params(colors=GR,length=0)
c.set_title('C  Do lignin-origin enzymes\n   prefer any linkage? (n=30 vs 19)',loc='left',fontsize=11,fontweight='bold',color=INK)
# D polar contacts
e=fig.add_subplot(gs[1,2]);g=d.groupby('name').agg(sc=('best','mean'),np_=('n_polar','mean'));
for k in dim: e.scatter(g.loc[k,'np_'],g.loc[k,'sc'],s=36,color=BL);e.annotate(SH[k],(g.loc[k,'np_'],g.loc[k,'sc']),fontsize=7.5,color=INK,xytext=(4,2),textcoords='offset points')
e.set_xlabel('mean polar contacts (N/O pairs ≤ 3.5 Å)',fontsize=8.5,color=GR);e.set_ylabel('mean score',fontsize=8.5,color=GR)
for s in ['top','right']:e.spines[s].set_visible(False)
e.spines['left'].set_color('#cfcfcf');e.spines['bottom'].set_color('#cfcfcf');e.tick_params(colors=GR,labelsize=8)
e.set_title('D  Polar contacts vs score',loc='left',fontsize=11,fontweight='bold',color=INK)
fig.suptitle('Lignin linkages vs predicted enzymes: ranking is a ligand property, not an enzyme–linkage fit (AutoDock Vina, in silico, same pocket per enzyme)',x=.01,ha='left',fontsize=12.5,fontweight='bold',color=INK)
fig.savefig('/home/claude/work/lignin_linkage_summary.png',dpi=200,facecolor='white',bbox_inches='tight')
