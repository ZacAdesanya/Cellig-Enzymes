import sys, os
from pymol import cmd
listfile, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
for line in open(listfile):
    pdb = line.strip()
    if not pdb: continue
    pid = os.path.basename(pdb)[:-4]
    if os.path.exists(f'{outdir}/{pid}_rainbow.png'): continue
    cmd.reinitialize(); cmd.load(pdb,'p')
    cmd.bg_color('white'); cmd.hide('everything'); cmd.show('cartoon')
    cmd.set('cartoon_fancy_helices',1); cmd.set('cartoon_smooth_loops',1); cmd.set('cartoon_loop_radius',0.25)
    cmd.set('antialias',2); cmd.set('ray_trace_mode',1); cmd.set('ray_trace_gain',0.1)
    cmd.set('ray_opaque_background',1); cmd.set('depth_cue',0); cmd.set('light_count',2)
    cmd.set('specular',0.2); cmd.set('ray_shadows',1); cmd.set('ambient',0.5); cmd.set('spec_reflect',0.3)
    cmd.orient('p'); cmd.zoom('p',0.5)
    cmd.color('0xFF7D45','p'); cmd.color('0xFFDB13','p and b>0.5'); cmd.color('0x65CBF3','p and b>0.7'); cmd.color('0x0053D6','p and b>0.9')
    cmd.ray(2400,1800); cmd.png(f'{outdir}/{pid}_plddt.png',dpi=300)
    cmd.spectrum('resi','rainbow','p')
    cmd.ray(2400,1800); cmd.png(f'{outdir}/{pid}_rainbow.png',dpi=300)
    print('done',pid,flush=True)
