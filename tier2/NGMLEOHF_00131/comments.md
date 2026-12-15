# NGMLEOHF_00131 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 315 aa | Atlas hash: d48f4f15626ef9bda1713c95312400dc

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.452 |
| Mean pLDDT | 0.734 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 315-aa sequence was folded on-demand by ESMFold2 and is not currently in the Atlas (no cluster membership data). The structure shows moderate local confidence (mean pLDDT 0.73) but low global fold confidence (pTM 0.45), suggesting the protein may contain flexible or disordered regions — notably the charged Ser/Thr/Arg-rich C-terminal tail (~270–315) flagged by the [ESMC](https://biohub.ai/models/esmc) SAE features.

The top [ESMC](https://biohub.ai/models/esmc) SAE features (all high-reliability) point strongly toward a **nucleotide-processing enzyme**:
- A **Gly/Ser-rich nucleotidyltransferase active-site loop** (highest activation, residues 118–315) and **metal-assisted phosphate-binding interface** (peaking at 218–316) together suggest an NTP-binding/catalytic core in the C-terminal half.
- An **Obg N-terminal domain** feature fires broadly over 107–316, hinting at a possible translation-associated GTPase relationship (Obg/CgtA family).
- A **C-terminal hydrophobic oligomerization interface** at 270–315 suggests a self-assembly surface, though this overlaps with the low-complexity charged tail.
- The N-terminal region (~1–115) carries **Ser/Thr/Arg-rich targeting leader** signals, consistent with a transit peptide or intrinsically disordered segment.

The combination of nucleotidyltransferase and Obg-domain signals is notable — Obg GTPases are involved in ribosome assembly and stress responses, and some carry nucleotidyltransferase-like folds. Would you like to search for similar clusters in the Atlas to get a broader evolutionary context for this protein?

## Top ESMC SAE features
- Gly/Ser-rich nucleotidyltransferase active-site loop: 1.49 (regions: 118-315 peak 228, 109-111 peak 111)
- Metal-assisted phosphate-binding interface: 1.35 (regions: 218-316 peak 265, 116-152 peak 130, 86-86 peak 86, 109-109 peak 109, 208-213 peak 208)
- Obg N-terminal domain: 1.31 (regions: 107-316 peak 213, 86-86 peak 86)
- C-terminal hydrophobic oligomerization interface: 1.19 (regions: 270-316 peak 315, 176-178 peak 176, 159-162 peak 162, 128-148 peak 139, 171-171 peak 171)
- β–α junction binding loops: 1.12 (regions: 124-233 peak 200, 243-277 peak 257, 309-312 peak 309, 118-118 peak 118)
- Nucleic-acid recognition helix: 1.12 (regions: 119-261 peak 227, 268-309 peak 294, 316-316 peak 316, 109-111 peak 111)
- Helix–coil boundary hinge motifs: 0.99 (regions: 116-316 peak 193, 86-86 peak 86, 108-111 peak 109, 99-99 peak 99)
- Charged nuclease cleft flanks: 0.63 (regions: 307-316 peak 316, 121-165 peak 130, 174-184 peak 181, 226-226 peak 226, 253-253 peak 253, 264-264 peak 264, 93-93 peak 93, 113-113 peak 113)
- Ser/Thr/Arg-rich targeting leaders: 0.59 (regions: 26-31 peak 26, 37-43 peak 43, 78-95 peak 83, 8-14 peak 8, 64-67 peak 67, 20-21 peak 21, 55-58 peak 57, 48-48 peak 48, 1-1 peak 1, 113-113 peak 113)
- Nucleic acid interaction helices: 0.57 (regions: 262-316 peak 315, 219-219 peak 219)
