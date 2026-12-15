# ICLKJDFN_00068 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LoamySoil | Length: 227 aa | Atlas hash: a56ed441c715f1e232a403e779e10c13

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.214 |
| Mean pLDDT | 0.460 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 227-residue sequence was not found in the Atlas, so the structure was predicted on-demand using ESMFold2 — confidence is low (pTM 0.21, mean pLDDT 0.46), which may reflect a diverged or unusual sequence rather than a poorly ordered protein.

The two high-reliability [ESMC](https://biohub.ai/models/esmc) SAE features tell a coherent story: the N-terminal segment (residues 2–64) fires strongly for "Small/polar beta-strand repeats," while the C-terminal bulk (residues 59–227) activates "Retroviral capsid helical assembly." Supporting this, several moderate-confidence features converge on the same theme — retrotransposon/Gag capsid segments, Gag-like basic helical patches, and helical oligomerization interfaces — suggesting ESMC reads this sequence as a Gag/capsid-like fold with nucleic acid-binding character. The nucleic-acid binding feature activates over residues 84–159, hinting at an RNA-binding surface typical of retroviral capsid proteins.

Since this protein isn't in the Atlas, would you like me to run a similarity search to find the nearest characterized clusters? That could help identify whether this is related to known retroelement or viral capsid families.

## Top ESMC SAE features
- Small/polar beta-strand repeats: 1.15 (regions: 2-64 peak 35)
- Retroviral capsid helical assembly: 1.12 (regions: 59-227 peak 140)
- Aromatic-basic nucleic-acid binding hotspots: 0.92 (regions: 84-159 peak 108)
- Extracatalytic beta-sheet regional activation: 0.91 (regions: 1-20 peak 8, 40-61 peak 47)
- Short helical recognition elements: 0.88 (regions: 121-194 peak 167, 199-205 peak 200, 213-213 peak 213)
- Helical oligomerization interfaces: 0.75 (regions: 124-225 peak 187, 96-99 peak 97)
- Retrotransposon capsid N-proximal segment: 0.72 (regions: 63-218 peak 133, 227-227 peak 227)
- Nucleic-acid enzyme cores and dsRNA: 0.66 (regions: 45-227 peak 108)
- Gag-like basic helical patch: 0.60 (regions: 163-194 peak 178, 145-156 peak 152, 118-118 peak 118, 208-208 peak 208)
- Domain-edge fold nucleators: 0.60 (regions: 59-112 peak 86)
