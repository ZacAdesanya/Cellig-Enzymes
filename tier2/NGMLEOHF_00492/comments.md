# NGMLEOHF_00492 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 187 aa | Atlas hash: f77e10f63801f547ee210a5dc320b0b2

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.751 |
| Mean pLDDT | 0.877 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 187-residue sequence was predicted using ESMFold2 with high confidence (pTM 0.75, mean pLDDT 0.88), suggesting a well-defined fold. The [ESMC](https://biohub.ai/models/esmc) SAE features paint a very consistent picture: every top feature (all with normalized values ≥ 1.0, indicating high reliability) points to a **Major Facilitator Superfamily (MFS) multi-pass membrane transporter**. Key signals include the 12-TM MFS intracellular gate (residues 162–188), a central glycine-zipper TM helix (residues 55–120), the TM3/TM9 hydrophobic gate (residues 133–149), and amphipathic pre-TM cytosolic linkers (residues 31–68) — all hallmarks of a canonical MFS alternating-access fold.

This protein was not found in the Atlas as a cluster member, so it was folded on-demand without cluster metadata. Would you like to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related transporters?

## Top ESMC SAE features
- C-terminal transporter TM bundle: 1.34 (regions: 89-188 peak 133, 7-19 peak 11, 51-51 peak 51)
- Central glycine-zipper TM helix: 1.30 (regions: 55-120 peak 82, 1-12 peak 7, 172-172 peak 172)
- Multi-pass membrane transporter helices: 1.25 (regions: 1-188 peak 18)
- 12-TM MFS intracellular gate detector: 1.23 (regions: 162-188 peak 178, 1-2 peak 1, 65-81 peak 73, 115-120 peak 120, 18-18 peak 18)
- Amphipathic pre-TM cytosolic helix: 1.19 (regions: 31-68 peak 52)
- Transporter cytosolic helix–loop junctions: 1.10 (regions: 7-45 peak 31, 128-129 peak 129)
- Transporter transmembrane helices: 1.08 (regions: 1-35 peak 18, 103-111 peak 110, 162-163 peak 163, 145-145 peak 145, 157-157 peak 157)
- MFS TM3/TM9 hydrophobic gate: 1.05 (regions: 133-149 peak 140, 12-16 peak 15)
- MFS TM helix-loop boundaries: 1.04 (regions: 141-155 peak 151)
- C-terminal TM helix-loop junctions: 1.04 (regions: 118-132 peak 127, 2-2 peak 2)
