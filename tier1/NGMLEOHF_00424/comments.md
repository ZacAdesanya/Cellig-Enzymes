# NGMLEOHF_00424 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 1 | Treatment: Lignin_10 | Length: 524 aa | Atlas hash: e7e552ae5bd9ded02f29fdadae97bde2

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.460 |
| Mean pLDDT | 0.814 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 524-residue protein was predicted using ESMFold2 and is not currently in the Atlas (no cluster match found). The confidence metrics tell an interesting story: mean pLDDT is high (0.81), suggesting locally well-ordered regions, but pTM is low (0.46), indicating the global fold topology is uncertain — a pattern common in multi-domain membrane proteins with flexible tails.

The [ESMC](https://biohub.ai/models/esmc) SAE features paint a clear picture: the N-terminal half (~residues 1–270) is a classic multi-pass transmembrane domain, with high-confidence features for aromatic-rich TM helices, inter-TM loop caps, GxxxG-type helix-helix packing motifs, and juxtamembrane interface segments firing repeatedly across this region. The C-terminal half (~270–524) lacks TM features entirely, suggesting a large cytoplasmic soluble domain — likely a regulatory or signaling tail.

Would you like to search the Atlas for similar clusters using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or do you have additional context about this protein (e.g., an accession) you'd like to look up? Also, since this sequence is 524aa, folding can be done on biohub.ai — note that for multimeric assemblies, [Fold on biohub.ai](https://biohub.ai/tools/fold) supports multi-chain inputs.

## Top ESMC SAE features
- Hydrophobic helix-loop interface; glycine hinge: 1.27 (regions: 150-226 peak 175, 1-46 peak 6)
- Juxtamembrane helix-loop transitions: 1.21 (regions: 190-270 peak 255, 155-172 peak 167, 81-94 peak 81, 184-184 peak 184, 11-11 peak 11, 41-64 peak 48, 33-34 peak 33, 70-70 peak 70)
- Aromatic-rich transmembrane helices: 1.18 (regions: 137-175 peak 157, 61-93 peak 79, 226-261 peak 244)
- Hydrophobic transmembrane alpha-helices: 1.16 (regions: 1-270 peak 122)
- TM boundary interfacial caps: 1.13 (regions: 46-133 peak 97, 156-190 peak 174, 246-269 peak 266, 1-17 peak 5)
- Transmembrane interface helix caps: 1.04 (regions: 154-206 peak 191, 97-124 peak 112, 2-33 peak 20)
- N-terminal cytoplasmic and first TM: 0.99 (regions: 1-123 peak 27, 238-270 peak 266, 173-200 peak 196)
- Inter-TM loop-helix caps: 0.91 (regions: 34-74 peak 56, 204-242 peak 224, 122-152 peak 134)
- Transmembrane helix end interface: 0.86 (regions: 151-180 peak 164, 79-95 peak 86, 246-262 peak 254)
- Multipass TM helix-helix interface motifs: 0.77 (regions: 195-222 peak 207, 111-156 peak 122, 25-45 peak 37, 228-246 peak 238, 66-79 peak 75)
