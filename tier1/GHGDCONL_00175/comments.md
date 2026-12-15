# GHGDCONL_00175 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: LDPE | Length: 270 aa | Atlas hash: 4a6e7f2819dbc81fba91237ba3a19820

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.366 |
| Mean pLDDT | 0.817 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 270 aa sequence was predicted using ESMFold2 with a notably split confidence profile: mean pLDDT is high (0.82), suggesting well-structured local geometry, but pTM is low (0.37), indicating low confidence in the overall global fold — consistent with a protein that may have a structured catalytic core flanked by disordered or low-complexity regions. It was not found in the Atlas, so no cluster data is available.

The [ESMC](https://biohub.ai/models/esmc) SAE features tell a very coherent story: the top signals (all at high reliability, normalized values ≥1.0) converge on a **CE4/NodB-family polysaccharide N-deacetylase**. Specifically, features for glucosamine N-deacetylase catalytic core, CE4 catalytic loop motifs, and deacetylase catalytic-groove helices all fire strongly over residues ~95–271, with the acidic active-site cluster (Asp/Glu-rich metal-binding center) peaking around residues 178–198. The N-terminal region (roughly 1–84) shows weaker signal, consistent with an accessory or targeting stem.

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related deacetylases?

## Top ESMC SAE features
- CAZyme terminal accessory stems: 1.14 (regions: 84-172 peak 97, 263-265 peak 265, 204-207 peak 207, 244-257 peak 253, 222-231 peak 229, 270-271 peak 271, 186-186 peak 186, 215-215 peak 215, 76-76 peak 76, 60-60 peak 60)
- Glucosamine N-deacetylase catalytic core: 1.13 (regions: 162-271 peak 202)
- Catalytic alpha-helical scaffold: 1.13 (regions: 92-271 peak 216)
- Polysaccharide deacetylases and hydrolases: 1.02 (regions: 213-271 peak 250, 180-180 peak 180)
- CE4/NodB catalytic loop motif: 0.96 (regions: 95-187 peak 147, 262-268 peak 266, 236-241 peak 236, 252-253 peak 253)
- Active-site-adjacent pocket scaffolds: 0.84 (regions: 231-271 peak 270, 93-115 peak 109)
- Deacetylase catalytic-groove helices: 0.81 (regions: 202-226 peak 214, 268-271 peak 270, 244-244 peak 244)
- CE4 polysaccharide N-deacetylases: 0.79 (regions: 212-260 peak 225, 158-170 peak 162)
- N-terminal core beta-strand scaffold: 0.77 (regions: 118-205 peak 170, 259-260 peak 259, 233-234 peak 233)
- D/E-rich active-site clusters: 0.76 (regions: 178-198 peak 188, 158-167 peak 163, 113-115 peak 114, 252-253 peak 252, 222-226 peak 226)
