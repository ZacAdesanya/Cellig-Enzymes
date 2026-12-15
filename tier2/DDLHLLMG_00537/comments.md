# DDLHLLMG_00537 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 249 aa | Atlas hash: 76d6f3b14c7802118d0b2173d4502380

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.859 |
| Mean pLDDT | 0.878 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 249-residue protein was predicted using ESMFold2 with high confidence (pTM 0.86, mean pLDDT 0.88), suggesting a well-defined fold. The [ESMC](https://biohub.ai/models/esmc) SAE features tell a very consistent story: all top features (all with normalized values ≥ 1.0, in the reliable range) point to a **Venus flytrap (VFT) / periplasmic binding protein (PBP) ligand-binding domain**. These features activate across the full length of the sequence, with the N-terminal lobe covered by features 3170 and 12663 (residues ~2–108), the central hinge region by feature 117 (residues ~101–176), and the C-terminal lobe by features 6650 and 14259 (residues ~181–249) — the classic bilobal clamshell architecture. This fold is used widely for small-molecule sensing in bacterial solute-binding proteins, Class C GPCRs, and ionotropic glutamate receptor extracellular domains.

The protein was folded on-demand and is not currently in the Atlas (no cluster assignment). Would you like to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity? If you have more sequences like this to analyze, you can also run ESMC embeddings at scale via the [API on biohub.ai](https://biohub.ai/api-reference).

## Top ESMC SAE features
- Extracytosolic ligand-binding ectodomains: 1.38 (regions: 0-249 peak 201)
- PBP/VFT C-terminal hinge: 1.29 (regions: 183-240 peak 216, 162-172 peak 169)
- Venus flytrap ligand-binding ectodomains: 1.29 (regions: 2-108 peak 66, 146-155 peak 147)
- VFT/SBP-like extracellular sensors: 1.28 (regions: 101-176 peak 139, 242-248 peak 247, 9-9 peak 9, 188-188 peak 188, 234-234 peak 234)
- Helix–strand–helix micro-motif: 1.27 (regions: 2-67 peak 37, 86-86 peak 86)
- Extracellular VFT/PBP ligand-binding domains: 1.20 (regions: 0-63 peak 1, 112-137 peak 125, 218-218 peak 218)
- VFT/Cache ligand-binding domains: 1.19 (regions: 44-140 peak 103)
- Extracellular VFT/PBP hinge helices: 1.13 (regions: 147-204 peak 179, 93-99 peak 94)
- Extracellular bilobal clamshell LBDs: 1.11 (regions: 181-249 peak 213, 72-72 peak 72, 83-83 peak 83)
- Extracytosolic ligand-binding ectodomains: 1.04 (regions: 204-249 peak 244)
