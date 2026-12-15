# NGMLEOHF_00409 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_10 | Length: 223 aa | Atlas hash: ec90de0437cf8eb87abdf28e97495614

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.229 |
| Mean pLDDT | 0.772 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 223-residue protein was predicted using ESMFold2 with a mean pLDDT of 0.77 (high band) but a very low pTM of 0.23 — suggesting reasonable local residue-level confidence but poor overall fold confidence, which often indicates an elongated, multi-domain, or partially disordered structure rather than a compact globular fold.

The [ESMC](https://biohub.ai/models/esmc) SAE features tell a strikingly consistent story: the C-terminal half (~residues 148–223) is dominated by **ABC ATPase nucleotide-binding domain (NBD)** features, all firing at high reliability (normalized values ≥ 1.0). Specifically, the Walker A P-loop maps tightly to residues 195–200, the pre-P-loop segment peaks around 154–172, and the post-Walker A helix localizes to 202–212 — the full canonical ABC NBD architecture is present. The N-terminal ~147 residues carry no strong SAE activations, which may reflect a transmembrane or low-complexity region (consistent with the hydrophobic stretch visible around residues 108–130).

This protein is not currently in the Atlas (no cluster assignment), so it was folded on-demand without cluster context. Want to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related ABC-family proteins?

## Top ESMC SAE features
- ABC NBD pre-P-loop loop: 1.13 (regions: 151-187 peak 172)
- Post–Walker A Q-loop linker: 1.12 (regions: 209-210 peak 209)
- ABC NBD beta1 hydrophobic motif: 1.09 (regions: 178-180 peak 178, 160-160 peak 160, 155-155 peak 155)
- ABC NBD ATPase core: 1.08 (regions: 155-223 peak 209)
- ABC ATPase NBD linkers: 1.05 (regions: 148-172 peak 154)
- ABC NBD Walker A P-loop: 1.04 (regions: 195-200 peak 196)
- ABC NBD post-Walker A segment: 1.04 (regions: 202-212 peak 209, 191-191 peak 191)
- ABC Walker A N-terminal edge: 1.00 (regions: 191-196 peak 194, 184-184 peak 184)
- ABC NBD pre-P-loop segment: 1.00 (regions: 185-185 peak 185)
- ABC NBD pre-Walker A beta-strand: 0.99 (regions: 174-186 peak 181, 162-165 peak 165, 218-218 peak 218)
