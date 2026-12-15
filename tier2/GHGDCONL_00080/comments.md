# GHGDCONL_00080 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LDPE | Length: 374 aa | Atlas hash: 9950595f7b76c174f1c47ed9eeb379cd

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.118 |
| Mean pLDDT | 0.622 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 374-residue sequence was folded on-demand using ESMFold2 (pTM 0.12 — low; mean pLDDT 0.62 — medium), and it is not currently in the Atlas. The very low pTM is a strong signal that ESMFold2 has little confidence in a globular fold, which aligns well with what the [ESMC](https://biohub.ai/models/esmc) SAE features are showing: every top-firing feature points to intrinsic disorder and low-complexity regions — Ser/Thr/Arg-rich targeting leaders, polybasic disordered loops, Gly-rich IDRs, and flexible low-complexity segments, all activating broadly across the full length of the sequence. There is also a cysteine-centered motif feature firing at several isolated Cys positions (residues 126, 190, 203, 213, 222, 312), which may be worth noting if redox or metal coordination is relevant to your work.

Overall, the [ESMC](https://biohub.ai/models/esmc) SAE features consistently describe this as a largely intrinsically disordered, low-complexity protein — no folded domain signal is apparent from the data. Would you like to search the Atlas for similar clusters, or do you have more context about what this sequence is?

## Top ESMC SAE features
- Alpha-helix caps and kinks: 0.86 (regions: 350-355 peak 353, 88-93 peak 92, 175-175 peak 175, 30-39 peak 36, 294-294 peak 294, 105-119 peak 114, 182-183 peak 183, 326-333 peak 326, 369-373 peak 373, 136-139 peak 136)
- Ser/Thr/Arg-rich targeting leaders: 0.70 (regions: 374-374 peak 374, 343-369 peak 359, 38-74 peak 64, 163-190 peak 179, 9-20 peak 12, 304-316 peak 315, 134-141 peak 136, 3-3 peak 3, 198-234 peak 205, 268-276 peak 269)
- Low-complexity flexible segments: 0.66 (regions: 124-373 peak 234, 42-45 peak 45, 9-10 peak 10)
- Disordered low-complexity N-termini: 0.65 (regions: 347-352 peak 350, 85-92 peak 87, 109-116 peak 114, 172-172 peak 172, 69-69 peak 69, 179-180 peak 180, 269-271 peak 269, 7-8 peak 8, 323-330 peak 326, 152-154 peak 152)
- Polybasic disordered loop motifs: 0.64 (regions: 107-112 peak 110, 367-369 peak 369, 353-361 peak 358, 90-101 peak 90, 170-189 peak 178, 329-336 peak 329, 45-61 peak 45, 341-348 peak 346, 68-68 peak 68, 73-84 peak 84)
- Glycine-rich mixed-charge IDRs: 0.63 (regions: 1-82 peak 3, 371-374 peak 373, 176-243 peak 234, 293-347 peak 305, 125-171 peak 166, 250-254 peak 250, 271-271 peak 271, 357-359 peak 357, 285-286 peak 286, 263-263 peak 263)
- Ser/Thr/Gly-rich IDRs: 0.62 (regions: 374-374 peak 374, 179-179 peak 179, 188-196 peak 196, 8-12 peak 8, 17-19 peak 19, 345-363 peak 345, 41-70 peak 54, 169-171 peak 171, 263-269 peak 267, 313-316 peak 315)
- Signal peptides and coiled-coils: 0.61 (regions: 356-370 peak 363, 133-137 peak 133, 308-318 peak 311, 328-338 peak 334, 58-68 peak 58, 98-106 peak 102, 149-156 peak 149, 73-80 peak 80, 257-287 peak 281, 8-31 peak 16)
- Cysteine-centered motif signal: 0.60 (regions: 312-312 peak 312, 222-222 peak 222, 203-203 peak 203, 213-213 peak 213, 190-190 peak 190, 126-127 peak 126)
- Basic S/T low-complexity regions: 0.59 (regions: 87-94 peak 89, 104-120 peak 108, 293-293 peak 293, 271-285 peak 273, 325-332 peak 330, 166-194 peak 181, 349-374 peak 352, 255-263 peak 261, 1-1 peak 1, 7-21 peak 10)
