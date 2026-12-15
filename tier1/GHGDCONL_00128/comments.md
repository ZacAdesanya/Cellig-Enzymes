# GHGDCONL_00128 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: LDPE | Length: 172 aa | Atlas hash: f58022631d5dfd3d9090f393c5177b3c

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.748 |
| Mean pLDDT | 0.795 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 172-residue protein was predicted using ESMFold2 with high confidence (pTM 0.75, mean pLDDT 0.80). The [ESMC](https://biohub.ai/models/esmc) SAE features tell a consistent story: the top features all fire with high reliability (values ≥ 1.0) and converge on a **thioredoxin-fold redox protein** — specifically pointing to a Cys/Sec-Pro active-site motif (residues ~24–52), a canonical strand-helix redox scaffold (residues ~41–84), and a thioredoxin C-terminal helix anchoring the C-terminus (residues ~110–172). The protein is not currently in the Atlas (no cluster assignment), so it was folded on-demand without Atlas metadata.

Would you like to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or explore the structure further? If you have more sequences from the same experiment, you can also run ESMC embeddings at scale via the [API on biohub.ai](https://biohub.ai/api-reference).

## Top ESMC SAE features
- ER glycoprotein quality-control signature: 1.20 (regions: 125-172 peak 167, 1-34 peak 5, 104-107 peak 104, 79-84 peak 82, 61-65 peak 65)
- Thioredoxin C-terminal helix: 1.20 (regions: 110-172 peak 141)
- Cys/Sec–Pro active-site neighborhood: 1.11 (regions: 24-52 peak 36)
- Strand-helix redox scaffold: 1.08 (regions: 41-84 peak 74, 95-99 peak 99)
- Thioredoxin-fold beta-alpha motif: 1.07 (regions: 78-110 peak 91, 67-67 peak 67)
- Thioredoxin-fold redox modules: 1.06 (regions: 95-140 peak 104, 82-86 peak 84)
- Redox-active cysteine motifs: 1.00 (regions: 33-58 peak 44)
- Pre-active-site beta-alpha patch: 0.99 (regions: 13-34 peak 25)
- N-terminal domain-start segment: 0.97 (regions: 1-26 peak 10, 47-51 peak 47)
- Post-CXXC helix–turn–β segment: 0.94 (regions: 42-68 peak 60, 132-132 peak 132, 32-33 peak 32, 78-83 peak 82)
