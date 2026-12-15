# NGMLEOHF_00083 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 192 aa | Atlas hash: 9c73a79d07db9ecfe76f6d8ff5794159

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.671 |
| Mean pLDDT | 0.758 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 192-residue sequence was predicted using ESMFold2 with medium pTM (0.67) and high mean pLDDT (0.76), suggesting a reasonably confident structural model overall. It is not currently in the Atlas (no cluster assignment), so it was folded on-demand.

The [ESMC](https://biohub.ai/models/esmc) SAE features converge strongly on a **multi-pass integral membrane protein** identity. The top reliable feature (organelle-targeting amphipathic motifs, value 1.03) activates across the full sequence, while the hydrophobic TM helix feature (value 0.70) fires on five discrete windows — residues 1–14, 55–73, 97–115, 123–141, and 157–179 — consistent with 4–5 transmembrane helices. Additional features highlight TM1–TM2 helix-loop junctions, pre-TM cytosolic caps, and hydrophobic TM cores enriched in energy-converting or redox membrane complexes (feature 547).

Would you like to search the Atlas for similar clusters using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related membrane proteins?

## Top ESMC SAE features
- Organelle-targeting amphipathic motifs: 1.03 (regions: 0-192 peak 10)
- Hydrophobic topogenic membrane helices: 0.70 (regions: 1-14 peak 3, 97-115 peak 107, 55-73 peak 64, 157-179 peak 166, 123-141 peak 131)
- Diffuse whole-protein catalytic-core activation: 0.60 (regions: 1-192 peak 64)
- TM1-TM2 helix-loop junction: 0.55 (regions: 72-89 peak 81, 9-27 peak 19)
- Pre-TM cytosolic amphipathic caps: 0.52 (regions: 40-52 peak 46, 86-90 peak 90)
- Hydrophobic transmembrane helix cores: 0.51 (regions: 94-148 peak 134, 58-76 peak 67, 158-177 peak 166, 1-11 peak 4)
- Membrane helix-entry catalytic motifs: 0.49 (regions: 93-106 peak 98, 154-171 peak 158)
- Multi-pass transmembrane helix detector: 0.49 (regions: 65-78 peak 71, 4-15 peak 8)
- TM helix-loop interface hotspots: 0.47 (regions: 142-155 peak 147)
- TM helix and juxtamembrane flanks: 0.47 (regions: 167-192 peak 182)
