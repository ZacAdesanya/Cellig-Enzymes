# NGMLEOHF_00058 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 390 aa | Atlas hash: e904f93f33f5e6627bc0b56a94815b04

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.135 |
| Mean pLDDT | 0.698 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 390-residue sequence was folded on-demand using ESMFold2 but is not currently in the Atlas (no cluster membership data available). The confidence metrics tell a clear story: pTM of 0.14 is very low, and while mean pLDDT sits in the medium band (~0.70), the combination strongly suggests the sequence is largely intrinsically disordered rather than a compact globular fold.

The [ESMC](https://biohub.ai/models/esmc) SAE features reinforce this consistently — every top feature points to disorder and low complexity: glycine-rich mixed-charge IDRs (activating across the full length), polybasic low-complexity disordered tails, and low-complexity flexible segments (particularly strong in the C-terminal half, residues 237–390). The sequence composition itself — heavy in Arg, His, Pro, Gly, and Ala repeats — matches this profile well.

Would you like to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or do you have more context about what this sequence is from?

## Top ESMC SAE features
- Glycine-rich mixed-charge IDRs: 0.97 (regions: 1-390 peak 72)
- Polybasic low-complexity disordered tails: 0.86 (regions: 60-366 peak 306, 26-54 peak 54, 14-21 peak 18, 378-390 peak 388)
- Disordered loops and maturation junctions: 0.76 (regions: 278-284 peak 280, 194-213 peak 200, 24-31 peak 31, 180-186 peak 180, 260-264 peak 260, 299-303 peak 299, 156-166 peak 159, 136-143 peak 139, 225-232 peak 232, 58-58 peak 58)
- Signal peptides and coiled-coils: 0.75 (regions: 181-186 peak 181, 220-238 peak 234, 153-168 peak 161, 56-66 peak 60, 102-148 peak 141, 8-13 peak 9, 358-359 peak 359, 281-286 peak 285, 26-43 peak 32, 200-210 peak 201)
- Low-complexity flexible segments: 0.74 (regions: 237-390 peak 327, 67-73 peak 72, 61-62 peak 61, 50-51 peak 51, 23-23 peak 23, 128-129 peak 128, 194-194 peak 194, 106-106 peak 106, 217-231 peak 222, 208-208 peak 208)
- Sparse mid-protein residue activations: 0.66 (regions: 225-225 peak 225, 147-147 peak 147, 280-280 peak 280, 60-75 peak 66, 272-274 peak 274, 133-136 peak 133, 141-141 peak 141, 250-250 peak 250, 291-291 peak 291, 182-182 peak 182)
- Disordered juxtamembrane C-terminal tails: 0.61 (regions: 360-389 peak 388, 46-46 peak 46, 4-7 peak 5, 206-206 peak 206)
- Disordered low-complexity N-termini: 0.57 (regions: 280-288 peak 282, 294-303 peak 296, 208-214 peak 212, 128-132 peak 130, 149-157 peak 153, 27-62 peak 44, 20-22 peak 22, 197-202 peak 202, 252-261 peak 258, 72-79 peak 75)
- Polybasic disordered loop motifs: 0.56 (regions: 206-206 peak 206, 172-178 peak 176, 19-19 peak 19, 191-198 peak 195, 285-285 peak 285, 154-154 peak 154, 261-264 peak 261, 135-137 peak 137, 120-120 peak 120, 56-57 peak 56)
- Alpha-helix caps and kinks: 0.55 (regions: 213-217 peak 213, 45-47 peak 47, 282-291 peak 284, 54-65 peak 56, 31-39 peak 35, 133-147 peak 133, 297-304 peak 297, 152-205 peak 172, 8-26 peak 25, 361-362 peak 361)
