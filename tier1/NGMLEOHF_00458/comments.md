# NGMLEOHF_00458 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: Lignin_10 | Length: 265 aa | Atlas hash: 7eeaad67c84a097e8cab01a4d67266e5

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.949 |
| Mean pLDDT | 0.937 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 265-residue protein was predicted using ESMFold2 with high confidence (pTM 0.95, mean pLDDT 0.94). The [ESMC](https://biohub.ai/models/esmc) SAE features paint a very consistent picture: this is a multi-pass integral membrane protein, with all top features (all at value ≥ 1.0, so labels are reliable) pointing to catalytic and structural transmembrane helices characteristic of intramembrane proteases — most notably the CAAX prenyl protease / Rce1-family. The features fire across the full length, with catalytic TM helix signals peaking around residues 119–146 and 165–223, and cavity-lining gate helices covering residues 2–117.

This protein is not currently in the Atlas (no cluster assignment was returned), so it was folded on-demand without Atlas metadata. Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related membrane proteins?

## Top ESMC SAE features
- Catalytic TM helix and loop: 1.25 (regions: 119-146 peak 131, 180-189 peak 188)
- Lipid-exposed TM hairpins: 1.19 (regions: 104-254 peak 158)
- Cavity-lining TM gate helices: 1.15 (regions: 2-117 peak 76, 205-265 peak 230, 184-184 peak 184, 158-158 peak 158)
- C-terminal TM helices and tail: 1.13 (regions: 186-265 peak 218)
- Function-critical transmembrane helices: 1.11 (regions: 96-158 peak 116)
- Catalytic transmembrane helices: 1.10 (regions: 165-223 peak 194)
- Inter-TM juxtamembrane linkers: 1.08 (regions: 46-137 peak 93, 157-164 peak 161, 25-25 peak 25)
- Membrane interface helix linkers/caps: 0.99 (regions: 25-67 peak 47, 81-97 peak 91, 235-249 peak 243, 182-188 peak 188)
- N-terminal transmembrane helices: 0.90 (regions: 10-43 peak 31, 63-69 peak 64, 216-228 peak 220, 91-108 peak 99)
- N-terminal signal/leader and TM1: 0.87 (regions: 1-60 peak 10, 199-265 peak 236, 185-185 peak 185, 89-89 peak 89)
