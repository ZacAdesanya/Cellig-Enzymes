# ICLKJDFN_00144 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LoamySoil | Length: 415 aa | Atlas hash: 1a6d3474a04bc629deceeca0c6c4512f

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.173 |
| Mean pLDDT | 0.560 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 415-residue sequence was predicted using ESMFold2 with a low pTM (0.17) and medium mean pLDDT (0.56), suggesting the overall fold is not highly confident — likely due to the heavily disordered N-terminal region (residues 1–153), which the [ESMC](https://biohub.ai/models/esmc) SAE features flag as a low-complexity, Arg/Pro-enriched flexible segment. The structured core (roughly residues 174–302) fires very consistently across five high-confidence features all pointing to a **tyrosine recombinase / phage integrase** identity — specifically the N-terminal core-binding HTH domain that contacts recombination-site DNA, a hallmark of Xer/Cre/Flp-family enzymes. This protein is not currently in the Atlas (no cluster assignment), so it was folded on-demand without Atlas metadata.

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related recombinases or integrases?

## Top ESMC SAE features
- Recombinase core-binding HTH hairpins: 1.25 (regions: 217-277 peak 247, 283-289 peak 285, 200-206 peak 206, 212-212 peak 212)
- HTH-like nucleic-acid recognition motif: 1.14 (regions: 213-245 peak 229)
- Basic helix-loop phosphate-binding patch: 1.10 (regions: 248-274 peak 257, 206-217 peak 212, 235-235 peak 235)
- Tyrosine recombinase core-binding domain: 1.04 (regions: 206-299 peak 268, 162-162 peak 162, 177-177 peak 177)
- Tyrosine recombinase core-binding domain: 1.03 (regions: 244-300 peak 268, 221-234 peak 231, 203-206 peak 204, 175-178 peak 175, 162-162 peak 162)
- Tyrosine recombinase DNA-binding helix: 0.99 (regions: 274-302 peak 295, 246-249 peak 246)
- Noncatalytic DNA-binding domains: 0.98 (regions: 232-250 peak 240, 258-299 peak 277, 217-220 peak 220, 183-200 peak 200)
- Recombinase/integrase N-terminal DNA-binding module: 0.96 (regions: 174-262 peak 215, 162-162 peak 162, 302-302 peak 302, 167-168 peak 167)
- Tyrosine recombinase core-binding HTH: 0.84 (regions: 225-297 peak 235, 212-217 peak 212, 192-192 peak 192)
- Low-complexity flexible segments: 0.83 (regions: 1-153 peak 55, 275-305 peak 301, 312-316 peak 316, 172-179 peak 176, 269-269 peak 269, 397-402 peak 397, 386-386 peak 386, 348-348 peak 348)
