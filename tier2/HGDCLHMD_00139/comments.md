# HGDCLHMD_00139 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Biobag | Length: 363 aa | Atlas hash: 8d3a6eedabcac7f9b242521fa0018bec

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.892 |
| Mean pLDDT | 0.896 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 363-residue protein was predicted using ESMFold2 with high confidence (pTM 0.89, mean pLDDT 0.90), suggesting a well-ordered structure. It is not currently in the Atlas (no cluster assignment), so no cluster context is available. The [ESMC](https://biohub.ai/models/esmc) SAE features paint a picture of a cofactor-dependent metabolic enzyme: the strongest signal is a C-terminal functional extension (residues ~290–363, high reliability), with moderate signals pointing to a phosphate-binding α/β core, a phosphotransacetylase-like DAAxV motif (residues ~241–294), and both ThDP-enzyme and NAD/sirtuin-like binding signatures in the C-terminal lobe — collectively consistent with a Rossmann-fold metabolic enzyme involved in acyl-group or phosphate transfer.

Want me to search the Atlas for similar protein clusters using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related sequences and their biological context?

## Top ESMC SAE features
- C-terminal functional extensions: 1.10 (regions: 290-363 peak 350, 254-285 peak 277, 205-247 peak 237, 200-200 peak 200)
- Cofactor-centric energy metabolism enzymes: 0.96 (regions: 1-211 peak 123, 218-233 peak 229, 260-272 peak 264, 291-295 peak 294, 309-363 peak 341, 277-284 peak 278, 300-302 peak 300, 244-251 peak 247)
- Phosphotransacetylase DAAxV motif: 0.76 (regions: 241-294 peak 265, 220-230 peak 227)
- Phosphate-ligand catalytic core scaffold: 0.71 (regions: 156-363 peak 250, 49-148 peak 116)
- Phosphate-binding β–α loop-helix core: 0.69 (regions: 190-269 peak 217, 41-41 peak 41)
- ThDP enzyme middle-domain activation: 0.66 (regions: 297-362 peak 318, 191-191 peak 191, 166-186 peak 174)
- Sirtuin NAD-binding core signature: 0.61 (regions: 304-363 peak 343, 299-299 peak 299)
- C-terminal strand-to-helix motif: 0.61 (regions: 308-347 peak 324)
- Regulatory regions outside active sites: 0.61 (regions: 1-81 peak 5)
- Noncatalytic regulatory appendages: 0.59 (regions: 1-100 peak 12, 363-363 peak 363)
