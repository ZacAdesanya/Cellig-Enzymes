# NGMLEOHF_00048 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 167 aa | Atlas hash: a3009b92bdaca1d24b1068e058cd83bc

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.136 |
| Mean pLDDT | 0.753 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 167-residue sequence was folded on-demand using ESMFold2 and is not currently in the Atlas (no cluster membership data available). The confidence metrics are notably discordant: mean pLDDT is high (0.75) at the per-residue level, but pTM is very low (0.14), suggesting the model is locally confident about residue geometry but has little confidence in a coherent global fold — consistent with an intrinsically disordered protein.

All [ESMC](https://biohub.ai/models/esmc) SAE feature activations fall in the 0.57–0.69 range, so treat these as hypotheses rather than firm annotations. The most notable signals are:
- **Methyltransferase active site helix** (residues 158–167) and **Cofactor pocket loop apex** (residues 136–157) — these co-activating features at the C-terminus hint at a possible SAM-dependent methyltransferase-like motif, though at moderate confidence.
- **Ser/Thr/Arg-rich targeting leaders** and **Low-complexity flexible segments** fire broadly across the middle of the sequence (residues ~3–137), consistent with the highly disordered, Arg/Ser/Pro-rich composition of this sequence.
- **Polybasic disordered loop motifs** activate at multiple scattered positions, reinforcing the low-complexity character.

The overall picture is a predominantly disordered protein with a possible structured C-terminal element that ESMC loosely associates with methyltransferase cofactor-binding geometry. Would you like to search for similar clusters in the Atlas to see if this C-terminal motif has well-characterized neighbors?

## Top ESMC SAE features
- Methyltransferase active site helix: 0.69 (regions: 158-167 peak 165)
- Ser/Thr/Arg-rich targeting leaders: 0.69 (regions: 82-82 peak 82, 87-106 peak 102, 3-24 peak 15, 76-76 peak 76, 117-117 peak 117, 133-133 peak 133)
- Low-complexity flexible segments: 0.68 (regions: 64-137 peak 124, 144-148 peak 144, 11-14 peak 11, 54-58 peak 58, 19-48 peak 47)
- Alpha-helix caps and kinks: 0.67 (regions: 50-74 peak 50, 28-39 peak 38, 3-9 peak 7, 104-104 peak 104, 81-86 peak 84, 14-20 peak 17, 109-117 peak 109, 96-99 peak 99)
- Polybasic disordered loop motifs: 0.64 (regions: 35-35 peak 35, 41-42 peak 41, 53-55 peak 55, 30-30 peak 30, 9-12 peak 11, 88-88 peak 88, 17-23 peak 19, 97-99 peak 99, 106-111 peak 107, 77-79 peak 79)
- Short disordered amphipathic helices: 0.63 (regions: 97-114 peak 97, 1-21 peak 5, 46-48 peak 48, 54-58 peak 58, 79-91 peak 91, 27-40 peak 34, 64-64 peak 64)
- Cofactor pocket loop apex: 0.59 (regions: 136-157 peak 146)
- Ser/Thr/Gly-rich IDRs: 0.57 (regions: 15-15 peak 15, 102-105 peak 105, 78-96 peak 94, 20-29 peak 22, 40-40 peak 40, 2-8 peak 3, 46-47 peak 47, 54-57 peak 54, 64-64 peak 64)
- Polybasic low-complexity disordered tails: 0.57 (regions: 69-130 peak 83, 52-56 peak 56, 21-21 peak 21)
- Hydrophobic alpha-helical signal/anchor motif: 0.56 (regions: 63-67 peak 63, 43-45 peak 45, 3-10 peak 9, 105-110 peak 110, 79-82 peak 79, 20-24 peak 20, 93-96 peak 93, 15-15 peak 15, 87-88 peak 87, 115-115 peak 115)
