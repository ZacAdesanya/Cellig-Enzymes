# GHGDCONL_00235 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LDPE | Length: 223 aa | Atlas hash: 55eb1c49ea467942c57284c80baf2cf7

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.162 |
| Mean pLDDT | 0.719 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 223-residue sequence was folded on demand using ESMFold2 (predicted structure is now rendered), but it is not currently indexed in the Atlas, so no cluster data is available. The confidence metrics tell an interesting story: mean pLDDT is 0.72 (reasonably high at the residue level) but pTM is only 0.16 (very low), which suggests locally ordered segments without a coherent global fold — consistent with a partly disordered protein.

The [ESMC](https://biohub.ai/models/esmc) SAE features (all moderate reliability, values 0.5–1.0) point to two distinct regions. The N-terminus (roughly residues 2–76) activates features for Ser/Thr/Arg-rich targeting leaders and low-complexity flexible segments — the sequence is visibly Arg/Ser-rich there. The C-terminal half (residues 108–224) activates a PNPO-like split-barrel fold signature, active-site rim β-loops, and charged helical active-site motifs quite strongly, hinting at a structured enzymatic domain related to FMN-binding oxidoreductases or heme oxygenase-like folds.

Would you like to search for similar clusters in the Atlas to see if this C-terminal fold is represented in metagenomic data, or do you have more context about the source of this sequence?

## Top ESMC SAE features
- Active-site rim β-loops: 1.00 (regions: 168-222 peak 197)
- Charged helical active-site motifs: 0.97 (regions: 188-224 peak 222, 109-119 peak 109)
- PNPO-like split-barrel fold: 0.88 (regions: 108-224 peak 186, 49-49 peak 49, 38-38 peak 38)
- Transporter transmembrane helices: 0.85 (regions: 74-108 peak 92)
- Binding-cleft rim anchor: 0.78 (regions: 155-195 peak 171)
- Ser/Thr/Arg-rich targeting leaders: 0.76 (regions: 2-21 peak 9, 28-34 peak 30)
- Beta-sheet strand-turn motif: 0.75 (regions: 134-170 peak 151, 190-191 peak 190)
- Pore-lining transmembrane helices: 0.57 (regions: 74-108 peak 83)
- Low-complexity flexible segments: 0.56 (regions: 12-76 peak 58, 81-83 peak 83, 6-6 peak 6)
- Helix-loop-strand domain cap: 0.55 (regions: 112-156 peak 138)
