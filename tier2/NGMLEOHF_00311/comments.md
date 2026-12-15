# NGMLEOHF_00311 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 246 aa | Atlas hash: 4e22dfc7580a21324c957ebe726f9621

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.104 |
| Mean pLDDT | 0.712 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 246-residue sequence was folded on-demand using ESMFold2 but is **not currently in the Atlas** (no cluster membership data available). The confidence metrics tell an interesting story: mean pLDDT is high (0.71) suggesting locally well-defined residue geometries, but pTM is very low (0.10), indicating poor global fold confidence — the model doesn't converge on a coherent overall topology. This pattern is consistent with the sequence itself, which is heavily enriched in Arg, Pro, Gly, and Ala repeats.

The [ESMC](https://biohub.ai/models/esmc) SAE features (all in the 0.5–1.0 range, so treat as hypotheses) reinforce this picture: a "low-complexity flexible segments" feature fires broadly across the N-terminus (residues 2–28), a central region (84–116), and strongly across the C-terminal tail (155–246), consistent with the repetitive Arg/Pro-rich sequence. Mid-sequence (roughly 120–175), several beta-strand/beta-sandwich features activate — including a "capsid jelly-roll beta-strand motif" (residues 128–175, peak at 142) — suggesting a locally structured beta-rich core flanked by disordered low-complexity regions.

Do you know the origin of this sequence? The composition (arginine-rich repeats, potential beta-core) could point to a viral structural protein, a nucleic-acid-binding domain, or a synthetic/designed construct. I can run a similarity search using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find the nearest Atlas clusters if you'd like context on what it resembles.

## Top ESMC SAE features
- Noncatalytic beta-strand accessory domains: 0.74 (regions: 32-63 peak 51, 105-105 peak 105)
- Noncatalytic beta-loop surface patches: 0.70 (regions: 71-112 peak 95, 30-43 peak 40, 117-117 peak 117, 134-146 peak 141, 125-127 peak 125)
- C-terminal beta-sandwich edge strand: 0.68 (regions: 124-175 peak 140, 26-30 peak 29, 182-182 peak 182)
- Noncatalytic extracellular/secretory binding modules: 0.66 (regions: 111-130 peak 117, 58-62 peak 61, 164-168 peak 168, 149-149 peak 149)
- Exposed beta-edge binding loops: 0.64 (regions: 120-130 peak 124, 68-68 peak 68)
- Conserved extracellular GSDP motifs: 0.64 (regions: 40-91 peak 76)
- Acidic beta-strand loop motif: 0.64 (regions: 124-138 peak 128, 71-71 peak 71, 143-150 peak 148, 85-85 peak 85, 117-117 peak 117)
- Low-complexity flexible segments: 0.62 (regions: 155-246 peak 185, 84-116 peak 101, 2-28 peak 23, 131-131 peak 131)
- Capsid jelly-roll beta-strand motif: 0.62 (regions: 128-175 peak 142, 180-180 peak 180)
- Beta-sandwich edge strands: 0.62 (regions: 128-146 peak 138, 76-76 peak 76)
