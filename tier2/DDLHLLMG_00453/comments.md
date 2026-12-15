# DDLHLLMG_00453 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 264 aa | Atlas hash: 73b264f579e7c363451ba5adada569db

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.430 |
| Mean pLDDT | 0.550 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 264-amino acid sequence was folded on-demand by ESMFold2 (pTM 0.43 / mean pLDDT 0.55 — low-to-medium confidence, so interpret the structure cautiously). It is not currently in the Atlas, so no cluster context is available.

The [ESMC](https://biohub.ai/models/esmc) SAE features tell a consistent story: all top 10 features (normalized values 1.0–1.65, all high-reliability) point to an **SF1/SF2 helicase motor core** — specifically the C-terminal RecA-like lobe (HELICc, motifs IV–VI) and inter-lobe coupling regions that transduce ATP hydrolysis into nucleic-acid translocation. These features activate broadly across the sequence, with the strongest signals in the central-to-C-terminal region (roughly residues 99–264), and secondary activations in the N-terminal low-complexity stretch (residues 1–79). The sequence is notably Arg/Cys-rich at the N-terminus, which the helicase features activate on less strongly — that region may represent an accessory or regulatory module not fully captured by the current feature labels.

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related helicase families?

## Top ESMC SAE features
- Helicase C-terminal module: 1.65 (regions: 99-264 peak 256, 70-87 peak 77, 46-56 peak 48)
- SF2 helicase inter-lobe hinge: 1.56 (regions: 1-217 peak 102)
- RecA-like helicase core activation: 1.36 (regions: 141-222 peak 172, 128-128 peak 128)
- RecA1-RecA2 coupling hinge: 1.27 (regions: 11-102 peak 65)
- Helicase motif II-III coupling: 1.25 (regions: 1-79 peak 11)
- Hel2 motif V-VI coupling: 1.20 (regions: 185-236 peak 198, 31-40 peak 36)
- Helicase C-terminal RecA-like subdomain: 1.17 (regions: 45-163 peak 113, 28-28 peak 28, 237-239 peak 237)
- RecA2 strand-helix coupling motif: 1.12 (regions: 53-112 peak 90, 121-130 peak 123)
- Conserved helicase motor core: 1.11 (regions: 118-168 peak 136, 178-183 peak 180, 106-109 peak 106, 191-196 peak 195, 211-215 peak 211)
- SF1/SF2 HELICc beta-strand: 1.05 (regions: 148-174 peak 167, 195-200 peak 198, 181-181 peak 181)
