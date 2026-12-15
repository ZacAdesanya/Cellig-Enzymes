# HGDCLHMD_00116 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: Biobag | Length: 195 aa | Atlas hash: d93e927b4f1edfd93b03b15195104a16

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.953 |
| Mean pLDDT | 0.942 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 195-residue sequence folds with high confidence (pTM 0.95, mean pLDDT 0.94, predicted by ESMFold2), suggesting a well-ordered globular structure. The top [ESMC](https://biohub.ai/models/esmc) SAE features — "Helical lid over pocket" (activating strongly across residues 35–149), "Active site pocket rim elements" (spanning the full length), and "C-terminal assembly helix" (residues 70–195) — are all high-reliability signals pointing to an enzyme with a small-molecule or cofactor-binding pocket and a helical gating element. Moderate-confidence features further hint at a flavin/F420-dependent oxidoreductase-like fold (glycine-rich lid, TIM-barrel-adjacent beta-strand scaffolds).

That said, this protein is not currently in the Atlas (no cluster assignment was returned), so it was folded on-demand without Atlas metadata. Would you like me to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find its nearest neighbors?

## Top ESMC SAE features
- Helical lid over pocket: 1.24 (regions: 35-149 peak 99, 0-0 peak 0, 163-166 peak 166, 172-172 peak 172)
- Active site pocket rim elements: 1.23 (regions: 0-195 peak 33)
- C-terminal assembly helix: 1.15 (regions: 70-195 peak 187, 32-43 peak 43, 18-18 peak 18, 57-57 peak 57)
- Glycine-rich active site lid: 0.89 (regions: 0-23 peak 1, 28-56 peak 36, 96-114 peak 105)
- Active-site beta-strand scaffolds: 0.53 (regions: 3-7 peak 5, 22-26 peak 24, 54-63 peak 58, 153-158 peak 155, 128-130 peak 130)
- N-terminal beta1-alpha1 cofactor-binding loop: 0.48 (regions: 0-195 peak 0)
- Catalytic pocket scaffold residues: 0.48 (regions: 73-73 peak 73, 146-146 peak 146, 17-17 peak 17, 186-190 peak 186, 113-113 peak 113, 42-42 peak 42, 3-3 peak 3)
- Beta-strand active-site scaffolds: 0.46 (regions: 2-4 peak 2, 153-156 peak 154, 23-25 peak 23, 55-61 peak 57)
- C-terminal helical cap motif: 0.45 (regions: 164-195 peak 187, 35-46 peak 39)
- Domain-edge acidic interface helix: 0.41 (regions: 131-148 peak 139)
