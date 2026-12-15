# DDLHLLMG_00261 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 325 aa | Atlas hash: 6a3f93425ae800e7c43eea2b41cddee3

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.966 |
| Mean pLDDT | 0.924 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 325-residue protein was folded on-demand using ESMFold2 with very high confidence (pTM 0.97, mean pLDDT 0.92), and is not currently in the Atlas. The [ESMC](https://biohub.ai/models/esmc) SAE features paint a consistent, high-confidence picture: the top features (all with normalized values ≥ 1.0) converge on a **metallo-beta-lactamase (MBL)/beta-CASP fold** with a dinuclear metal-binding active site. The HxH/HxHxD metal-coordinating motif activates most strongly in the N-terminal region (residues ~28–85), while a broader metallohydrolase scaffold feature lights up across residues ~113–326, suggesting the C-terminal half scaffolds the active site. A "regulatory C-terminal tail" feature also fires over residues 224–326, hinting at a non-catalytic C-terminal module.

Would you like to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related MBL-fold proteins in metagenomic data?

## Top ESMC SAE features
- MBL/MPP metallophosphoesterase catalytic cores: 1.30 (regions: 2-173 peak 122, 180-180 peak 180, 187-187 peak 187)
- MBL/MPE dinuclear hydrolase scaffold: 1.11 (regions: 76-134 peak 95, 1-36 peak 17, 224-257 peak 248, 293-293 peak 293, 176-176 peak 176, 43-52 peak 49, 66-66 peak 66, 143-143 peak 143, 165-167 peak 165, 274-274 peak 274)
- Metallohydrolase scaffold activation: 1.09 (regions: 113-326 peak 265, 1-13 peak 2, 76-108 peak 101, 19-33 peak 21, 57-70 peak 60)
- MBL/beta-CASP HxH/HxHxD motif: 0.99 (regions: 28-70 peak 46, 95-104 peak 98)
- MBL motif 1 metal site: 0.97 (regions: 18-83 peak 38, 131-135 peak 135)
- MBL/PDEase early beta-hairpin scaffold: 0.92 (regions: 1-36 peak 24, 101-114 peak 112)
- MBL fold binuclear hydrolases: 0.91 (regions: 1-233 peak 66, 313-326 peak 324, 305-305 peak 305)
- Pre-active-site rim segment: 0.90 (regions: 1-81 peak 28, 118-127 peak 122, 293-296 peak 294, 145-145 peak 145, 153-153 peak 153)
- MBL HxH/HxHxD active site: 0.85 (regions: 28-85 peak 63, 192-206 peak 195)
- Regulatory C-terminal tails: 0.84 (regions: 224-326 peak 292, 12-12 peak 12, 2-2 peak 2)
