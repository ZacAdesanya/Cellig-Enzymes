# DDLHLLMG_00432 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 404 aa | Atlas hash: 35ad58f4a8402e4a2a532cbc23d8269e

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.158 |
| Mean pLDDT | 0.706 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 404-residue sequence was predicted using ESMFold2 (pTM 0.16, mean pLDDT 0.71), but the pTM is strikingly low despite a reasonable pLDDT — this combination often indicates a sequence that is globally disordered or lacks a compact tertiary fold even if local secondary structure is predicted confidently. The protein is not in the Atlas (no cluster membership data available).

The [ESMC](https://biohub.ai/models/esmc) SAE features (all in the moderate reliability range, so treat as hypotheses) consistently point to intrinsic disorder: low-complexity flexible segments, glycine-rich IDRs, polybasic disordered tails, and polybasic loop motifs fire across nearly the full length, with the strongest activations in the central and C-terminal regions (residues ~75–404). The sequence composition — heavily enriched in Arg, Ala, Gly, Pro, and Ser — is consistent with this picture. No features suggestive of a globular enzymatic or structural domain were detected.

Would you like to search for similar clusters in the Atlas to see if this sequence has metagenomic neighbors with known annotations? Alternatively, if you have more sequences from your own dataset, you can run ESMC embeddings at scale via the [API on biohub.ai](https://biohub.ai/api-reference).

## Top ESMC SAE features
- Low-complexity flexible segments: 0.75 (regions: 75-155 peak 122, 187-404 peak 270, 2-29 peak 20, 161-161 peak 161, 47-47 peak 47, 67-67 peak 67)
- Glycine-rich mixed-charge IDRs: 0.71 (regions: 1-132 peak 24, 324-338 peak 333, 358-372 peak 368, 294-294 peak 294, 318-318 peak 318, 258-270 peak 260, 345-351 peak 351, 399-402 peak 402, 237-237 peak 237, 154-154 peak 154)
- Polybasic low-complexity disordered tails: 0.71 (regions: 55-149 peak 82, 47-50 peak 50, 286-286 peak 286, 16-20 peak 17, 244-247 peak 247, 291-292 peak 291, 340-340 peak 340, 275-275 peak 275, 348-348 peak 348, 379-379 peak 379)
- Polybasic disordered loop motifs: 0.66 (regions: 54-57 peak 57, 2-6 peak 6, 67-78 peak 78, 11-11 peak 11, 37-47 peak 38, 310-310 peak 310, 27-28 peak 27, 223-228 peak 223, 400-400 peak 400, 339-341 peak 341)
- Hydrophobic alpha-helical signal/anchor motif: 0.60 (regions: 66-66 peak 66, 59-61 peak 61, 1-3 peak 3, 49-51 peak 49, 14-14 peak 14, 71-71 peak 71, 76-76 peak 76, 33-44 peak 33, 81-81 peak 81, 280-280 peak 280)
- Alpha-helix caps and kinks: 0.59 (regions: 74-76 peak 76, 10-18 peak 11, 42-54 peak 42, 59-69 peak 59, 24-37 peak 27, 81-84 peak 83, 1-5 peak 5, 148-150 peak 149, 220-224 peak 220, 394-398 peak 394)
- Short mixed-composition windows: 0.58 (regions: 1-46 peak 1, 205-208 peak 207, 228-243 peak 228, 216-216 peak 216, 284-286 peak 286, 324-331 peak 331, 374-374 peak 374, 76-76 peak 76, 277-277 peak 277)
- Low-complexity disordered segments: 0.55 (regions: 100-100 peak 100, 222-222 peak 222, 342-345 peak 345, 94-94 peak 94, 300-302 peak 300, 21-24 peak 24, 375-375 peak 375, 215-217 peak 215, 109-110 peak 109, 116-121 peak 116)
- Signal peptides and coiled-coils: 0.54 (regions: 24-28 peak 28, 8-17 peak 11, 43-57 peak 50, 251-254 peak 254, 219-223 peak 221, 296-299 peak 299, 69-70 peak 70, 90-97 peak 97, 84-85 peak 84, 335-342 peak 336)
- Disordered low-complexity N-termini: 0.54 (regions: 71-73 peak 73, 217-219 peak 217, 56-61 peak 61, 66-66 peak 66, 7-13 peak 13, 39-51 peak 39, 145-149 peak 147, 78-81 peak 80, 227-229 peak 227, 356-356 peak 356)
