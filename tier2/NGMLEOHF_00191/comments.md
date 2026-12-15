# NGMLEOHF_00191 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 254 aa | Atlas hash: 15cf801439bfc757239b070cfa52ad8c

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.259 |
| Mean pLDDT | 0.626 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 254-residue sequence was predicted using ESMFold2 (pTM 0.26 — low; mean pLDDT 0.63 — medium), suggesting the model has limited confidence in the overall fold, which may reflect intrinsic disorder or a predominantly membrane-embedded topology that ESMFold2 handles less reliably. The [ESMC](https://biohub.ai/models/esmc) SAE features paint a consistent picture: the N-terminal region (~residues 1–70) activates strongly for transmembrane helix and helix-loop junction motifs, while the C-terminal half (~residues 71–254) fires for cytosolic regulatory domains — a signature consistent with a multi-pass membrane transporter with a large intracellular C-tail (features referencing SLC12-family cation-chloride cotransporters and SLC26/STAS-domain carriers are among the top hits). Note that this protein was not found in the Atlas, so no cluster metadata is available.

Want me to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related transporters?

## Top ESMC SAE features
- Transporter/channel cytosolic C-terminal tails: 1.13 (regions: 71-254 peak 225)
- C-terminal cytosolic domains: 1.06 (regions: 76-226 peak 151)
- Cytoplasmic loop–TM junction hotspot: 0.99 (regions: 1-37 peak 22, 84-84 peak 84, 45-45 peak 45)
- SLC12 cytoplasmic C-terminal domain: 0.93 (regions: 1-254 peak 236)
- TM juxtamembrane interface regions: 0.84 (regions: 1-91 peak 70)
- Transmembrane helix-loop junctions: 0.82 (regions: 12-53 peak 44)
- Glycine-rich transmembrane helix motif: 0.74 (regions: 21-68 peak 44)
- Kinked transmembrane helices: 0.72 (regions: 19-40 peak 29, 56-59 peak 57)
- Regulatory domains in membrane transporters: 0.72 (regions: 65-148 peak 103, 179-180 peak 180)
- Transporter transmembrane helix bundle: 0.69 (regions: 1-13 peak 1, 56-73 peak 64)
