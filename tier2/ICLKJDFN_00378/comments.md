# ICLKJDFN_00378 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LoamySoil | Length: 499 aa | Atlas hash: 69eb2879716400de29e6b9a83337401e

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.243 |
| Mean pLDDT | 0.657 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 499-aa sequence was folded on-demand by ESMFold2 (pTM 0.24 — low; mean pLDDT 0.66 — medium), and is not currently represented in the Atlas. Despite the modest structural confidence, the [ESMC](https://biohub.ai/models/esmc) SAE features paint a coherent picture: all five top high-reliability features point consistently to **UvrC**, the bacterial nucleotide excision repair endonuclease — covering the GIY-YIG nuclease core (residues 1–409), the central linker region, and a Tyr/Arg-rich basic patch (most prominent at residues 181–246). Two additional features flag a **helix-hairpin-helix (HhH) DNA-backbone binding motif** localizing strongly to residues 342–394, and a moderate-confidence signal for **polytopic membrane helices** at the C-terminus (412–499), which is an unusual combination for a canonical UvrC.

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to see what related proteins look like across metagenomic space?

## Top ESMC SAE features
- UvrC central region activation: 1.54 (regions: 1-332 peak 74)
- UvrC GIY-YIG nuclease core: 1.45 (regions: 1-409 peak 75)
- Duplex nucleic acid-binding interfaces: 1.18 (regions: 1-273 peak 99)
- Small-residue hinge/turn detector: 1.17 (regions: 353-353 peak 353, 383-386 peak 386)
- UvrC linker peaks near GIY-YIG: 1.09 (regions: 1-308 peak 43, 321-348 peak 332, 314-315 peak 315)
- UvrC Tyr/Arg basic patch: 1.03 (regions: 181-246 peak 215, 276-311 peak 294, 126-162 peak 139, 54-80 peak 69)
- HhH DNA-backbone binding motif: 1.02 (regions: 342-363 peak 353, 370-394 peak 386, 255-260 peak 256, 5-8 peak 8)
- Polytopic membrane helix signature: 1.00 (regions: 412-499 peak 443)
- Accessory helical DNA-binding modules: 0.98 (regions: 336-411 peak 368, 272-279 peak 275)
- Charged nucleic-acid channel clamps: 0.94 (regions: 35-167 peak 95, 1-4 peak 2)
