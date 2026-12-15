# NGMLEOHF_00323 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 220 aa | Atlas hash: abd5a8455d45ac48c6e657f53bba132f

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.199 |
| Mean pLDDT | 0.639 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 220 aa sequence was predicted using ESMFold2 (pTM 0.20 — low; mean pLDDT 0.64 — medium), suggesting the model has very low confidence in the overall fold, which is consistent with what the [ESMC](https://biohub.ai/models/esmc) SAE features are telling us: every top feature (all in the 0.5–0.95 normalized range, so treat labels as hypotheses) points to intrinsically disordered, low-complexity character — Ser/Thr/Arg-rich segments, polybasic patches, and disordered tails firing across nearly the entire length of the sequence. There is no strong signal for a folded catalytic domain, binding pocket, or known protein family; the sequence reads as largely disordered with scattered amphipathic helix-prone stretches and polybasic targeting-like motifs. This protein was not found in the Atlas, so no cluster context is available.

A few things worth noting: the sequence is heavily enriched in Arg, Ser, Leu, and Val repeats, which is characteristic of low-complexity regions or possibly an artificial/designed construct — worth verifying the source. Would you like to run a similarity search against Atlas clusters to see if anything biologically similar exists in the metagenomic database?

## Top ESMC SAE features
- Ser/Thr/Gly-rich IDRs: 0.95 (regions: 33-33 peak 33, 16-24 peak 20, 147-147 peak 147, 200-219 peak 219, 88-99 peak 94, 6-10 peak 6, 42-48 peak 48, 155-155 peak 155, 71-71 peak 71, 133-142 peak 142)
- Ser/Thr/Arg-rich targeting leaders: 0.87 (regions: 200-218 peak 207, 82-95 peak 88, 2-46 peak 33, 139-152 peak 147, 178-186 peak 178, 128-128 peak 128, 121-121 peak 121)
- Alpha-helix caps and kinks: 0.78 (regions: 55-58 peak 57, 29-38 peak 33, 99-112 peak 105, 10-14 peak 13, 117-132 peak 117, 141-141 peak 141, 186-196 peak 195, 63-68 peak 64, 3-3 peak 3, 73-77 peak 76)
- Polybasic disordered loop motifs: 0.75 (regions: 36-43 peak 38, 13-21 peak 13, 26-31 peak 28, 51-53 peak 51, 199-209 peak 206, 214-217 peak 214, 190-190 peak 190, 2-5 peak 2, 81-96 peak 83, 118-119 peak 118)
- Short disordered amphipathic helices: 0.70 (regions: 1-18 peak 11, 23-34 peak 30, 130-149 peak 145, 39-49 peak 47, 93-103 peak 93, 54-59 peak 59, 176-215 peak 212, 78-88 peak 87, 115-123 peak 115, 71-71 peak 71)
- Polybasic low-complexity disordered tails: 0.65 (regions: 73-162 peak 136, 208-221 peak 218, 170-199 peak 175, 24-40 peak 32, 48-53 peak 50, 12-16 peak 12, 1-6 peak 6, 61-61 peak 61)
- Disordered low-complexity N-termini: 0.64 (regions: 53-55 peak 53, 29-35 peak 33, 2-10 peak 8, 61-61 peak 61, 150-152 peak 151, 122-129 peak 129, 114-114 peak 114, 73-73 peak 73, 96-100 peak 98, 186-192 peak 192)
- Disordered juxtamembrane C-terminal tails: 0.61 (regions: 185-220 peak 217, 171-175 peak 174, 52-52 peak 52, 180-180 peak 180)
- Transmembrane and low-complexity helices: 0.59 (regions: 97-136 peak 108, 48-82 peak 67, 156-176 peak 165, 187-199 peak 195, 204-206 peak 204, 38-38 peak 38, 2-2 peak 2)
- Signal peptides and coiled-coils: 0.57 (regions: 43-47 peak 44, 84-93 peak 88, 138-148 peak 144, 204-215 peak 205, 156-166 peak 162, 102-129 peak 106, 18-30 peak 20, 64-77 peak 65, 180-197 peak 186, 4-12 peak 8)
