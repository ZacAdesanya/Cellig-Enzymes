# DDLHLLMG_00433 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 281 aa | Atlas hash: 84ae4687bf47dd213daa03178e2bfc3c

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.432 |
| Mean pLDDT | 0.793 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 281-residue sequence was predicted using ESMFold2 (pTM 0.43 / mean pLDDT 0.79) and is not currently in the Atlas — no cluster context is available. The low pTM despite high mean pLDDT is a classic coiled-coil signature: local helical geometry is well-defined, but the global fold topology is uncertain, which the model reflects in its assembly confidence.

The [ESMC](https://biohub.ai/models/esmc) SAE features tell a consistent story: virtually the entire sequence (residues 1–245) is dominated by multiple high-confidence coiled-coil features — elongated rods, oligomerization segments, hinge linkers, and amphipathic initiators — all firing well above the reliability threshold (values 1.0–1.5). The C-terminal tail (residues ~183–282) additionally activates a charged disordered linker feature and a glycine-rich surface beta-loop feature, suggesting a short non-coiled-coil extension that may form a beta-rich or loopy C-terminal module. The N-terminus (residues 1–63) is flagged as an amphipathic coiled-coil initiator, consistent with a signal-peptide-adjacent or membrane-proximal assembly interface.

Overall, the sequence looks like a predominantly coiled-coil scaffold protein with a structurally distinct C-terminal region. Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or explore what the C-terminal module might resemble?

## Top ESMC SAE features
- Coiled-coil and TM helix boundaries: 1.47 (regions: 43-177 peak 119, 182-182 peak 182, 17-17 peak 17, 24-24 peak 24)
- Coiled-coil oligomerization segments: 1.44 (regions: 114-245 peak 178, 1-97 peak 41)
- Extended alpha-helical rods: 1.41 (regions: 11-88 peak 47)
- N-terminal amphipathic coiled-coil initiators: 1.32 (regions: 1-63 peak 14)
- Charged disordered linkers: 1.27 (regions: 159-268 peak 221, 1-32 peak 8)
- Extracytoplasmic glycan-binding scaffolds: 1.26 (regions: 183-282 peak 250)
- Elongated coiled-coil scaffolds: 1.21 (regions: 122-187 peak 156, 32-33 peak 33, 40-40 peak 40)
- Coiled-coil hinge linker: 1.12 (regions: 64-131 peak 102)
- Coiled-coil scaffolding helices: 1.09 (regions: 39-145 peak 75)
- Glycine-rich surface beta loops: 1.00 (regions: 229-282 peak 266)
