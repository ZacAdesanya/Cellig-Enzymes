import json, glob, os, csv, openpyxl
from openpyxl.styles import Alignment, Font
W='/home/claude/work'
DB={os.path.basename(p)[:-5]:json.load(open(p)) for p in glob.glob(f'{W}/db/*.json')}
OUT=f'{W}/sheets'; os.makedirs(OUT,exist_ok=True)
NEW=['atlas_status','esmfold2_ptm','esmfold2_mean_plddt','atlas_top_features','atlas_comment']
def extra(pid):
    r=DB.get(pid)
    if not r: return ['not run','','','','']
    st='not found in Atlas; folded on demand (ESMFold2)' if r['folded_on_demand'] else 'found in Atlas'
    tf='; '.join(f"{f['label']} ({f['value']:.2f})" for f in r['features'][:5])
    return [st,round(r['ptm'],3),round(r['mean_plddt'],3),tf,' '.join(r['comment'].split())]
# Tier 1 xlsx
wb=openpyxl.load_workbook('/mnt/user-data/uploads/4706179f-tier1_catalytic_candidates.xlsx'); ws=wb.active
hdr=[c.value for c in ws[1]]; n=len(hdr); idc=hdr.index('id')
for j,h in enumerate(NEW): c=ws.cell(row=1,column=n+1+j,value=h); c.font=Font(bold=True)
for r in range(2,ws.max_row+1):
    pid=ws.cell(row=r,column=idc+1).value
    if not pid: continue
    for j,v in enumerate(extra(pid)):
        c=ws.cell(row=r,column=n+1+j,value=v)
        if NEW[j]=='atlas_comment': c.alignment=Alignment(wrap_text=True,vertical='top')
for j,w in enumerate([34,9,12,60,110]): ws.column_dimensions[openpyxl.utils.get_column_letter(n+1+j)].width=w
wb.save(f'{OUT}/tier1_catalytic_candidates_with_atlas_comments.xlsx')
# Tier 1 csv copy
with open(f'{OUT}/tier1_catalytic_candidates_with_atlas_comments.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(hdr+NEW)
    for row in ws.iter_rows(min_row=2,values_only=True):
        if row[idc]: w.writerow(list(row[:n])+extra(row[idc]))
# Tier 2 csv
rows=list(csv.reader(open('/mnt/user-data/uploads/b7cb5527-tier2_true_unknowns.csv',newline='')))
h=rows[0]; ic=h.index('id')
with open(f'{OUT}/tier2_true_unknowns_with_atlas_comments.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(h+NEW)
    for r in rows[1:]:
        if r and r[ic]: w.writerow(r+extra(r[ic]))
print('ok')
