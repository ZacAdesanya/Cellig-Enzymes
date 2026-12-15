# DDLHLLMG_00028 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 171 aa | Atlas hash: 2d6e25438b53b8e0dc969766f15cc92c

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.607 |
| Mean pLDDT | 0.768 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 171-residue sequence was predicted using ESMFold2 with medium structural confidence (pTM 0.61, mean pLDDT 0.77). It is not currently in the Atlas (no cluster membership data available), so the structure was folded on-demand.

The [ESMC](https://biohub.ai/models/esmc) SAE features paint a very coherent picture of a **multi-pass integral membrane protein**, likely a transporter or permease subunit. At high confidence (values ≥ 1.0), the top features flag a hydrophobic N-terminal transmembrane helix (residues 1–25), a large extracytoplasmic/periplasmic loop spanning roughly residues 51–130, and additional TM-associated segments toward the C-terminus (121–172). The pattern — TM anchor → extracellular loop → TM re-entry — is characteristic of ABC-type permease modules or related secretion/export systems, though the cysteine-rich C-terminal tail is unusual and could indicate disulfide-mediated stabilization or a metal-binding motif.

Would you like to search for similar clusters in the Atlas to get a better sense of what protein family this belongs to?

## Top ESMC SAE features
- First extracellular loop after TM1: 1.45 (regions: 1-164 peak 51)
- Extracytoplasmic loops of membrane proteins: 1.38 (regions: 51-130 peak 86)
- Extracytoplasmic membrane interface loops: 1.28 (regions: 71-170 peak 123, 34-35 peak 34, 43-44 peak 43, 51-53 peak 51)
- Transmembrane helix-loop junctions: 1.25 (regions: 121-172 peak 158, 1-55 peak 22, 100-108 peak 104, 87-91 peak 87)
- Hydrophobic transmembrane helices: 1.03 (regions: 1-25 peak 11, 163-171 peak 170, 128-128 peak 128)
- Transmembrane gating helices and caps: 0.88 (regions: 8-46 peak 23, 1-1 peak 1)
- Cytosolic TM helix starts: 0.72 (regions: 1-10 peak 1)
- Transporter TM helix cores: 0.62 (regions: 152-172 peak 170, 17-17 peak 17)
- Internal transmembrane alpha-helices: 0.58 (regions: 1-27 peak 8, 171-171 peak 171)
- Extracytoplasmic juxtamembrane loop signature: 0.57 (regions: 127-160 peak 148)
