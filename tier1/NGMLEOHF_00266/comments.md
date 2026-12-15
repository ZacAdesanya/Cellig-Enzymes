# NGMLEOHF_00266 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: Lignin_10 | Length: 271 aa | Atlas hash: e485b371ce4fd783b91021122842c91b

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.609 |
| Mean pLDDT | 0.813 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 271-amino acid sequence was predicted using ESMFold2 with medium structural confidence (pTM 0.61) but high mean pLDDT (0.81), suggesting the core helical region is well-defined even if the termini are less certain. The sequence is not currently in the Atlas (no cluster match was found), so no cluster context is available.

The [ESMC](https://biohub.ai/models/esmc) SAE features paint a remarkably consistent picture: virtually all top features point to a **tetratricopeptide repeat (TPR) alpha-solenoid scaffold**. Multiple independent features — TPR register, A–B loop/turn, helix-A ladder residue, packing positions — fire periodically at roughly residues 9–16, 42–51, 81–91, 117–127, and 151–165, which is consistent with approximately 4–5 tandem 34-residue TPR units. Feature values sit in the 0.75–0.99 range (moderate reliability), but the convergence of so many TPR-specific features makes this a strong hypothesis. The C-terminal region (~residues 173–271) is notably sparse for TPR features, suggesting it may adopt a distinct or disordered conformation.

Would you like to search the Atlas for similar clusters to see what characterized or uncharacterized proteins share this TPR-solenoid signature?

## Top ESMC SAE features
- TPR-like helical adaptor scaffolds: 0.99 (regions: 41-119 peak 86)
- TPR register detector: 0.88 (regions: 60-60 peak 60, 97-97 peak 97, 133-133 peak 133, 25-25 peak 25)
- Helical repeat core hydrophobic register: 0.82 (regions: 47-47 peak 47, 84-84 peak 84, 120-124 peak 120, 12-12 peak 12, 157-157 peak 157, 152-152 peak 152)
- TPR A-B loop/turn: 0.80 (regions: 127-127 peak 127, 54-54 peak 54, 88-91 peak 91, 160-164 peak 160)
- Alpha-solenoid loop-to-helix transitions: 0.79 (regions: 14-28 peak 22, 52-65 peak 58, 88-101 peak 94)
- Tetratricopeptide repeat helices: 0.77 (regions: 83-83 peak 83, 118-119 peak 119, 42-46 peak 46, 151-156 peak 156, 7-15 peak 11)
- TPR repeat positional signature: 0.77 (regions: 81-81 peak 81, 117-117 peak 117, 44-44 peak 44, 9-13 peak 9, 154-154 peak 154, 124-124 peak 124)
- TPR linker and terminal helices: 0.76 (regions: 157-172 peak 165, 125-135 peak 130, 87-97 peak 92, 18-25 peak 22, 57-59 peak 59)
- TPR helix-A ladder residue: 0.75 (regions: 124-124 peak 124, 88-88 peak 88, 51-51 peak 51, 16-16 peak 16, 157-161 peak 157)
- TPR alpha-solenoid packing residues: 0.75 (regions: 123-123 peak 123, 87-87 peak 87, 50-50 peak 50, 15-16 peak 15, 160-160 peak 160)
