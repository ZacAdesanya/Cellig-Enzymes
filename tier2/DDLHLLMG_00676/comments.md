# DDLHLLMG_00676 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 347 aa | Atlas hash: 7b982b1cf605ee681b94a83a847bc05d

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.134 |
| Mean pLDDT | 0.436 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 347-residue sequence was predicted using ESMFold2 with very low confidence (pTM 0.13, mean pLDDT 0.44), suggesting it is largely intrinsically disordered rather than well-folded — the structure prediction reflects that, not a failure of the model. It was not found in the Atlas, so no cluster metadata is available.

The [ESMC](https://biohub.ai/models/esmc) SAE features are consistent with that assessment: the dominant signals across the full length are Ser/Thr/Arg-rich disordered regions, polybasic low-complexity segments, and Gly-rich mixed-charge IDRs — with no features pointing to a folded catalytic or binding domain. Notably, the N-terminal region (roughly residues 1–84) and several internal stretches fire strongly for targeting-leader-like motifs (transit peptides, NLS-like basic patches), which could be worth investigating if this protein is expected to localize to a specific compartment.

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or do you have more context about this sequence (organism, expected function) you'd like to work from?

## Top ESMC SAE features
- Ser/Thr/Arg-rich targeting leaders: 0.89 (regions: 263-283 peak 273, 105-139 peak 130, 332-346 peak 346, 44-84 peak 77, 2-4 peak 4, 210-210 peak 210, 292-292 peak 292, 158-158 peak 158, 171-171 peak 171, 150-150 peak 150)
- Alpha-helix caps and kinks: 0.84 (regions: 282-287 peak 283, 188-192 peak 188, 197-198 peak 197, 15-22 peak 19, 304-316 peak 308, 249-271 peak 257, 143-147 peak 143, 158-168 peak 161, 183-183 peak 183, 29-44 peak 36)
- Polybasic low-complexity disordered tails: 0.79 (regions: 270-348 peak 334, 177-263 peak 210, 141-169 peak 154, 96-133 peak 109, 37-76 peak 40, 21-26 peak 25, 1-9 peak 6)
- Ser/Thr/Gly-rich IDRs: 0.75 (regions: 273-277 peak 273, 283-283 peak 283, 139-139 peak 139, 346-346 peak 346, 267-268 peak 268, 123-133 peak 127, 68-83 peak 81, 113-118 peak 114, 163-163 peak 163, 54-61 peak 54)
- Glycine-rich mixed-charge IDRs: 0.74 (regions: 1-348 peak 204)
- Short disordered amphipathic helices: 0.69 (regions: 279-279 peak 279, 58-75 peak 67, 284-290 peak 284, 112-132 peak 120, 259-274 peak 274, 137-144 peak 137, 342-347 peak 342, 102-104 peak 104, 45-53 peak 53, 80-88 peak 85)
- Hydrophobic signal and transmembrane helices: 0.67 (regions: 106-110 peak 107, 286-293 peak 289, 244-244 peak 244, 228-237 peak 228, 141-143 peak 141, 190-192 peak 190, 254-265 peak 265, 45-45 peak 45, 170-181 peak 171, 77-100 peak 92)
- Disordered low-complexity N-termini: 0.65 (regions: 185-189 peak 187, 155-165 peak 162, 171-174 peak 173, 120-126 peak 122, 209-212 peak 212, 219-223 peak 221, 276-284 peak 280, 74-77 peak 77, 115-115 peak 115, 324-331 peak 329)
- Signal peptides and coiled-coils: 0.63 (regions: 246-254 peak 250, 292-300 peak 296, 30-40 peak 37, 115-148 peak 137, 265-276 peak 268, 12-23 peak 16, 86-104 peak 89, 306-317 peak 309, 219-231 peak 223, 61-69 peak 63)
- Polybasic disordered loop motifs: 0.61 (regions: 301-301 peak 301, 215-219 peak 217, 163-172 peak 168, 228-234 peak 228, 20-33 peak 24, 129-136 peak 129, 272-280 peak 272, 9-13 peak 13, 287-289 peak 287, 177-183 peak 178)
