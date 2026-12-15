# NGMLEOHF_00270 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 242 aa | Atlas hash: 42b3dba8c95c655a952525ce0eed4dff

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.214 |
| Mean pLDDT | 0.648 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 242-residue sequence was predicted using ESMFold2 but is not currently in the Atlas (no cluster context available). The structural confidence is notably low — pTM 0.21 and mean pLDDT 0.65 — consistent with what the [ESMC](https://biohub.ai/models/esmc) SAE features are telling us: the dominant signal (value 1.03, high reliability) is "Ser/Thr/Arg-rich targeting leaders," firing across large stretches of the sequence (residues 75–122 and 155–225 most strongly), and nearly every other top feature points to intrinsic disorder — low-complexity IDRs, polybasic disordered loops, and disordered tails. Together this paints a picture of a largely unstructured, Arg/Ser/Thr-enriched sequence with characteristics of a targeting or transit peptide-like region, rather than a globular folded protein.

A few things worth noting: the very low pTM (0.21) reflects ESMFold2's low confidence in a coherent global fold, which aligns with the disorder signals. Do you have any annotation context for this sequence — organism of origin, known function, or whether it's a designed or natural protein? That would help interpret whether the targeting-leader signal is meaningful here. If you'd like, I can search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to see what known proteins share this profile.

## Top ESMC SAE features
- Ser/Thr/Arg-rich targeting leaders: 1.03 (regions: 242-242 peak 242, 232-236 peak 232, 75-122 peak 104, 155-225 peak 225, 129-132 peak 129, 55-55 peak 55, 46-46 peak 46, 19-19 peak 19)
- Disordered loops and maturation junctions: 0.95 (regions: 121-128 peak 121, 175-178 peak 178, 192-192 peak 192, 102-102 peak 102, 155-160 peak 159, 240-240 peak 240, 109-109 peak 109, 80-87 peak 87, 63-63 peak 63, 8-15 peak 8)
- Alpha-helix caps and kinks: 0.91 (regions: 85-89 peak 88, 34-34 peak 34, 39-64 peak 63, 3-16 peak 15, 95-95 peak 95, 108-113 peak 109, 24-27 peak 26, 123-126 peak 126, 71-75 peak 71, 204-238 peak 227)
- Ser/Thr/Gly-rich IDRs: 0.86 (regions: 165-174 peak 173, 225-235 peak 225, 180-180 peak 180, 99-120 peak 114, 186-189 peak 189, 242-242 peak 242, 83-92 peak 92, 159-159 peak 159, 198-219 peak 202, 130-131 peak 130)
- Short disordered amphipathic helices: 0.80 (regions: 170-206 peak 187, 212-241 peak 222, 75-86 peak 84, 109-128 peak 119, 152-164 peak 162, 91-104 peak 101, 67-67 peak 67, 36-48 peak 48, 10-16 peak 16, 55-61 peak 61)
- Glycine-rich mixed-charge IDRs: 0.76 (regions: 1-212 peak 26, 218-224 peak 219, 229-243 peak 237)
- Polybasic disordered loop motifs: 0.67 (regions: 18-18 peak 18, 58-58 peak 58, 28-29 peak 29, 47-47 peak 47, 88-103 peak 103, 183-231 peak 195, 66-81 peak 66, 136-138 peak 136, 144-144 peak 144, 3-10 peak 3)
- Polybasic low-complexity disordered tails: 0.61 (regions: 63-169 peak 86, 196-243 peak 242, 182-186 peak 186, 28-35 peak 32, 41-45 peak 45, 17-17 peak 17, 58-58 peak 58)
- Hydrophobic alpha-helical signal/anchor motif: 0.61 (regions: 117-117 peak 117, 17-19 peak 17, 65-68 peak 65, 50-50 peak 50, 12-12 peak 12, 26-26 peak 26, 96-96 peak 96, 59-60 peak 59, 171-178 peak 178, 146-147 peak 146)
- Basic low-complexity disordered regions: 0.55 (regions: 87-243 peak 113, 69-81 peak 79, 33-35 peak 35, 18-18 peak 18, 55-61 peak 58, 1-11 peak 7, 49-49 peak 49)
