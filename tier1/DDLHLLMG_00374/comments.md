# DDLHLLMG_00374 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: Lignin_5 | Length: 244 aa | Atlas hash: a70eecae897dfbd15e4ae3b5583fa609

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.793 |
| Mean pLDDT | 0.809 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 244-residue protein was predicted using ESMFold2 with high confidence (pTM 0.79, mean pLDDT 0.81). It is not currently in the Atlas, so no cluster context is available.

The [ESMC](https://biohub.ai/models/esmc) SAE features paint a very coherent picture: all eight high-reliability features (normalized values ≥ 1.0) converge on a **metal-dependent phospho/sulfate hydrolase** active site — specifically pointing to an arylsulfatase, alkaline phosphatase, or ENPP-type phosphodiesterase architecture. The features localize the catalytic machinery across the full sequence, with the nucleophile/metal-coordination loop activating strongly at the N-terminus (residues 1–71), an active-site-flanking helix at residues 137–180, and a D–H–G-rich extracytoplasmic motif prominent at residues 157–201. The "secreted/extracytoplasmic" theme appearing in multiple features (5179, 2321, 12297) suggests this may be a periplasmic or secreted enzyme rather than a cytosolic one.

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related metagenomic proteins?

## Top ESMC SAE features
- Secreted anionic-ester remodelers: 1.35 (regions: 164-245 peak 229, 3-30 peak 18, 35-35 peak 35, 149-149 peak 149)
- Metal-assisted phosphate catalysis: 1.29 (regions: 1-145 peak 77, 238-238 peak 238, 245-245 peak 245)
- Metal-dependent phospho/sulfate catalysis: 1.20 (regions: 1-245 peak 198)
- Active-site flanking loop motif: 1.09 (regions: 113-164 peak 143, 57-66 peak 62, 241-241 peak 241)
- Active site flanking helix: 1.07 (regions: 137-180 peak 159, 108-130 peak 116)
- Extracytoplasmic metallo-phospho/sulfohydrolase motif: 1.06 (regions: 157-201 peak 179, 206-207 peak 206)
- Secretory-pathway anion-processing alpha/beta cores: 1.04 (regions: 1-124 peak 36)
- Phospho/sulfate metalloenzyme nucleophile loop: 1.02 (regions: 1-71 peak 2, 234-234 peak 234, 240-240 peak 240)
- Membrane-interface headgroup-processing enzymes: 0.94 (regions: 212-245 peak 245, 9-18 peak 13)
- Oxyanion-stabilizing active-site clusters: 0.94 (regions: 218-245 peak 245, 29-30 peak 30)
