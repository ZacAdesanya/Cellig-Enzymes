# AENOLBKE_00069 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Cellulose | Length: 588 aa | Atlas hash: 6453a7ad59cc11a2dee9780b65ee6fdf

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.123 |
| Mean pLDDT | 0.426 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 588-residue sequence was folded on-demand by ESMFold2 (predicted, not found in the Atlas), with very low confidence — pTM 0.12 and mean pLDDT 0.43. These scores suggest [ESMC](https://biohub.ai/models/esmc) sees the sequence as largely disordered rather than well-folded, which is consistent across all top SAE features: the dominant signals are glycine-rich mixed-charge IDRs, polybasic disordered tails, and low-complexity disordered segments firing broadly across the full length. All feature values fall in the 0.5–0.95 range (moderate reliability), so the labels are hypotheses rather than firm assignments — but the convergent picture is a highly disordered, charge-rich protein with no clear catalytic or structured domain signal detected by ESMC. The sequence composition (heavy Arg/His/Gly/Ala/Asp/Glu) is visually consistent with this interpretation.

A few things worth noting: the protein has no cluster assignment in the Atlas, meaning it did not match any existing metagenomic cluster representative. Would you like to run a similarity search against the Atlas to see if any characterized or uncharacterized clusters share its feature profile? That might help identify what family, if any, it relates to.

## Top ESMC SAE features
- Glycine-rich mixed-charge IDRs: 0.94 (regions: 1-589 peak 297)
- Signal peptides and coiled-coils: 0.72 (regions: 448-458 peak 455, 282-286 peak 282, 515-515 peak 515, 550-563 peak 557, 54-58 peak 55, 142-161 peak 157, 19-35 peak 35, 428-439 peak 432, 376-394 peak 383, 221-235 peak 225)
- Alpha-helix caps and kinks: 0.69 (regions: 141-151 peak 143, 306-307 peak 306, 373-375 peak 374, 545-549 peak 546, 281-287 peak 285, 101-102 peak 101, 23-28 peak 27, 586-586 peak 586, 345-353 peak 351, 300-301 peak 300)
- Polybasic disordered loop motifs: 0.67 (regions: 170-172 peak 170, 111-111 peak 111, 416-420 peak 420, 38-39 peak 39, 149-154 peak 149, 117-117 peak 117, 558-558 peak 558, 448-449 peak 449, 165-165 peak 165, 473-474 peak 473)
- Hydrophobic alpha-helical signal/anchor motif: 0.65 (regions: 354-354 peak 354, 535-542 peak 542, 421-421 peak 421, 30-30 peak 30, 303-307 peak 303, 229-229 peak 229, 41-41 peak 41, 270-270 peak 270, 470-470 peak 470, 23-23 peak 23)
- Disordered low-complexity N-termini: 0.65 (regions: 415-417 peak 417, 84-86 peak 86, 138-148 peak 140, 542-548 peak 544, 355-357 peak 357, 167-174 peak 173, 20-25 peak 22, 526-528 peak 526, 194-202 peak 200, 179-181 peak 179)
- Polybasic low-complexity disordered tails: 0.64 (regions: 409-588 peak 577, 158-237 peak 166, 245-399 peak 347, 104-108 peak 108, 44-68 peak 56, 94-95 peak 95, 134-152 peak 144, 114-129 peak 116, 9-11 peak 9, 1-1 peak 1)
- C2H2 zinc-finger histidine detector: 0.58 (regions: 6-6 peak 6, 395-395 peak 395)
- N-terminal disordered low-complexity segments: 0.51 (regions: 450-457 peak 450, 423-437 peak 430, 153-162 peak 158, 222-237 peak 226, 52-57 peak 56, 377-396 peak 392, 276-285 peak 281, 30-37 peak 33, 486-494 peak 486, 184-203 peak 192)
- Ser/Thr/Gly-rich IDRs: 0.51 (regions: 400-400 peak 400, 326-326 peak 326, 480-480 peak 480, 370-372 peak 372, 20-20 peak 20, 236-236 peak 236, 346-349 peak 346, 534-540 peak 540, 13-13 peak 13, 4-8 peak 8)
