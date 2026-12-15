# HGDCLHMD_00132 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Biobag | Length: 179 aa | Atlas hash: 09b3244867fc71baac56c95d9357af6e

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.130 |
| Mean pLDDT | 0.467 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 179-residue sequence was folded on-demand by ESMFold2 but is **not currently in the Atlas** — no cluster data is available. Confidence is very low (pTM 0.13, mean pLDDT 0.47), which is consistent with what ESMC sees here: all top [ESMC](https://biohub.ai/models/esmc) SAE features (normalized values 0.5–0.75, treat as hypotheses) describe **low-complexity, intrinsically disordered regions** — Ser/Gly/Ala-rich tracts, disordered linkers, and amphipathic targeting-like segments spanning most of the sequence. The C-terminal GAGAGAG/GGGGLG repeats are particularly striking and drive strong activation of the low-complexity disordered tracts feature (residues 99–179, mean activation 10.5). This compositional profile is reminiscent of structural repeat proteins (e.g., intermediate filament-like or silk-like sequences), though the features alone don't confirm a specific family.

Since it's not in the Atlas, there's no cluster context to explore — but I can run a similarity search to find the nearest Atlas clusters. Would you like to try that, or do you have more context about where this sequence comes from?

## Top ESMC SAE features
- Acidic low-complexity linkers: 0.76 (regions: 1-122 peak 96, 144-152 peak 147, 177-177 peak 177)
- Ser/Thr/Arg-rich targeting leaders: 0.71 (regions: 55-59 peak 55, 105-110 peak 107, 22-50 peak 37, 10-17 peak 17, 176-176 peak 176, 66-96 peak 86, 115-118 peak 118)
- Single-residue motif anchors: 0.65 (regions: 65-69 peak 67, 12-54 peak 33, 77-81 peak 79, 86-92 peak 90, 60-60 peak 60, 2-2 peak 2, 179-180 peak 179)
- Ser/Thr/Gly-rich IDRs: 0.64 (regions: 75-75 peak 75, 105-107 peak 105, 93-97 peak 97, 55-62 peak 61, 33-48 peak 35, 80-87 peak 86, 10-20 peak 17, 176-179 peak 179, 27-27 peak 27, 70-70 peak 70)
- Ser-rich secretory IDRs: 0.60 (regions: 102-179 peak 160, 84-95 peak 95, 16-17 peak 17, 76-77 peak 77)
- Low-complexity disordered tracts: 0.58 (regions: 99-179 peak 172, 25-29 peak 29, 60-60 peak 60, 3-7 peak 7, 65-67 peak 67, 79-84 peak 80, 72-74 peak 72, 90-94 peak 91, 13-18 peak 15, 49-51 peak 51)
- Short disordered amphipathic helices: 0.57 (regions: 2-33 peak 31, 38-117 peak 87, 173-178 peak 173)
- Basic low-complexity disordered regions: 0.55 (regions: 1-134 peak 101, 158-158 peak 158, 175-180 peak 179, 143-153 peak 144, 165-170 peak 170)
- Disordered low-complexity N-termini: 0.54 (regions: 39-48 peak 41, 74-76 peak 76, 82-91 peak 83, 61-68 peak 64, 21-32 peak 28, 98-102 peak 102, 109-110 peak 110, 8-8 peak 8, 53-53 peak 53)
- Polybasic disordered loop motifs: 0.53 (regions: 34-74 peak 73, 79-99 peak 81, 18-29 peak 19, 7-11 peak 11, 113-115 peak 115, 171-171 peak 171)
