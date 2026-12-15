# NGMLEOHF_00047 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 241 aa | Atlas hash: 77dd65b8e827345bf6c8a643babf4af6

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.129 |
| Mean pLDDT | 0.832 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This sequence was folded on-demand by ESMFold2 — it is not currently in the Atlas (no cluster membership data available). The structure shows an interesting tension in its confidence metrics: mean pLDDT is high (0.83), suggesting locally well-defined secondary structure elements, but pTM is very low (0.13), meaning ESMFold2 has little confidence in how those elements pack together globally. Given the sequence's heavily repetitive, Arg/Pro/Ser-rich character, this likely reflects a disordered or extended architecture rather than a compact globular fold.

The [ESMC](https://biohub.ai/models/esmc) SAE features tell a coherent two-domain story:

- **N-terminal region (~residues 2–128):** Four independent FHA-related features fire at high reliability (values 1.0–1.3), covering the pre-FHA aromatic-hydrophobic motif, the phosphothreonine-binding β-sandwich core, and the N-terminal β-hairpin binding interface. This is a consistent signal for an FHA domain — a small module that recognizes phosphothreonine and mediates phospho-dependent protein-protein interactions in DNA damage and checkpoint signaling.
- **Central linker (~residues 105–187):** An FHA/forkhead C-terminal linker feature and an acidic Ser/Thr-rich regulatory linker feature both activate here, consistent with a disordered coupling region connecting the FHA module to a downstream domain.
- **C-terminal region (~residues 154–238):** Two HTH/helix-turn-helix features (moderate reliability, values 0.77–0.81) activate, suggesting a DNA-binding helix-turn-helix element, possibly resembling a homeodomain or LuxR-type regulator.

Taken together, the features suggest an FHA domain linked to an HTH DNA-binding module — a combination seen in checkpoint and transcriptional regulatory proteins. That said, since this protein was folded on-demand and is not in the Atlas, there's no cluster context to draw on for further biological grounding.

Would you like to search for similar protein clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or run your own sequences through the ESMC embeddings API? The latter is available via the [API on biohub.ai](https://biohub.ai/api-reference).

## Top ESMC SAE features
- Pre-FHA aromatic-hydrophobic motif: 1.31 (regions: 2-75 peak 42, 136-156 peak 151, 86-88 peak 88, 130-130 peak 130)
- FHA phosphothreonine binding domain: 1.28 (regions: 49-128 peak 80, 172-172 peak 172, 7-7 peak 7)
- FHA/forkhead C-terminal linkers: 1.25 (regions: 105-152 peak 126, 93-95 peak 95, 87-87 peak 87, 22-22 peak 22, 2-2 peak 2, 55-55 peak 55)
- FHA phosphothreonine-binding hairpin: 1.15 (regions: 30-76 peak 55, 151-153 peak 153)
- HTH C-terminal basic tail: 1.14 (regions: 203-235 peak 219)
- FHA phosphothreonine-binding domain: 1.08 (regions: 82-123 peak 103, 172-172 peak 172, 69-71 peak 71, 60-60 peak 60)
- Beta-edge loop binding motif: 1.05 (regions: 59-88 peak 69, 105-105 peak 105, 181-181 peak 181, 51-52 peak 52)
- Acidic Ser/Thr-rich regulatory linkers: 1.00 (regions: 127-187 peak 144, 2-7 peak 7, 241-241 peak 241, 14-40 peak 18, 220-232 peak 231, 210-213 peak 210, 192-196 peak 193, 88-90 peak 90, 50-50 peak 50)
- HTH recognition helix: 0.81 (regions: 177-213 peak 192)
- HTH/homeodomain DNA-binding core: 0.77 (regions: 154-200 peak 168, 205-208 peak 205, 233-238 peak 233)
