# GHGDCONL_00079 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LDPE | Length: 441 aa | Atlas hash: 2faaaef643c88b43a6e97805fd646fd6

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.105 |
| Mean pLDDT | 0.484 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 441-amino acid sequence was folded on-demand by ESMFold2 but is not currently in the Atlas (no cluster assignment). Confidence is very low — pTM 0.10, mean pLDDT 0.48 — which is consistent with what the [ESMC](https://biohub.ai/models/esmc) SAE features are telling us: virtually every activated feature points to intrinsic disorder. The dominant signals are low-complexity flexible segments (activating across the full length), glycine-rich mixed-charge IDRs, polybasic disordered regions, and disordered C-terminal tails — and looking at the sequence itself, it's heavily enriched in Arg, Pro, and Gly repeats throughout, which is characteristic of a natively disordered or low-complexity protein. All feature values fall in the 0.53–0.83 range (moderate reliability), so treat the labels as hypotheses rather than firm assignments.

Worth noting: low pTM/pLDDT here likely reflects genuine disorder rather than a folding failure — ESMFold2 is correctly uncertain about a sequence that probably lacks a stable 3D fold. Would you like to search for similar clusters in the Atlas to see if there are related sequences with any functional annotation?

## Top ESMC SAE features
- Low-complexity flexible segments: 0.83 (regions: 176-441 peak 315, 1-171 peak 31)
- Sparse mid-protein residue activations: 0.78 (regions: 39-53 peak 44, 210-219 peak 215, 10-14 peak 10, 115-127 peak 124, 367-367 peak 367, 86-86 peak 86, 187-193 peak 187, 161-161 peak 161, 63-77 peak 67, 148-153 peak 148)
- Hydrophobic alpha-helical signal/anchor motif: 0.77 (regions: 120-124 peak 122, 129-129 peak 129, 78-78 peak 78, 83-83 peak 83, 40-48 peak 44, 103-105 peak 103, 195-195 peak 195, 209-209 peak 209, 217-217 peak 217, 222-226 peak 222)
- Alpha-helix caps and kinks: 0.65 (regions: 122-129 peak 127, 14-14 peak 14, 63-64 peak 63, 209-228 peak 219, 71-71 peak 71, 37-50 peak 47, 188-190 peak 188, 199-203 peak 202, 19-21 peak 19, 76-89 peak 81)
- Polybasic disordered loop motifs: 0.65 (regions: 184-184 peak 184, 214-214 peak 214, 131-133 peak 131, 189-193 peak 193, 157-157 peak 157, 112-124 peak 123, 141-151 peak 144, 65-76 peak 67, 43-59 peak 45, 35-35 peak 35)
- Glycine-rich mixed-charge IDRs: 0.62 (regions: 1-199 peak 153, 226-294 peak 233, 315-328 peak 321, 299-299 peak 299, 419-436 peak 428, 308-308 peak 308)
- Disordered juxtamembrane C-terminal tails: 0.57 (regions: 408-441 peak 439, 198-201 peak 201, 356-356 peak 356, 18-20 peak 20, 26-26 peak 26, 297-297 peak 297, 9-12 peak 12, 46-47 peak 46, 162-164 peak 162, 309-309 peak 309)
- Disordered low-complexity N-termini: 0.57 (regions: 119-126 peak 124, 45-47 peak 47, 35-40 peak 40, 184-187 peak 186, 206-217 peak 216, 393-393 peak 393, 60-61 peak 60, 294-297 peak 297, 134-141 peak 140, 11-18 peak 18)
- Signal peptides and coiled-coils: 0.56 (regions: 196-214 peak 196, 105-116 peak 108, 134-142 peak 138, 79-90 peak 86, 58-65 peak 61, 44-49 peak 44, 150-157 peak 157, 262-262 peak 262, 72-72 peak 72, 171-175 peak 171)
- Polybasic low-complexity disordered tails: 0.53 (regions: 140-305 peak 240, 66-71 peak 69, 333-413 peak 360, 125-130 peak 128, 101-119 peak 115, 311-311 peak 311, 321-324 peak 324, 76-76 peak 76, 91-94 peak 94, 418-418 peak 418)
