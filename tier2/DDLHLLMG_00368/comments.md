# DDLHLLMG_00368 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Lignin_5 | Length: 207 aa | Atlas hash: effefdc114e01e473bd084602c800a1a

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.854 |
| Mean pLDDT | 0.819 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 207-residue protein folds with high confidence (pTM 0.85, mean pLDDT 0.82, predicted by ESMFold2), and the [ESMC](https://biohub.ai/models/esmc) SAE features paint a very consistent picture: it is a **class I SAM-dependent methyltransferase** with a Rossmann-like fold. The two highest-confidence features (both above 1.0, "high" reliability) identify a SAM/SAH-binding pocket lid (activating strongly over residues 85–160) and a SAM-binding core (residues 196–208). Multiple corroborating features pin down the canonical glycine-rich motif I loop (around residues 168–186) that coordinates the AdoMet cofactor. Feature 3618 also flags the N-terminal region (residues 2–157) as a noncatalytic accessory subdomain, possibly involved in substrate engagement or localization rather than catalysis.

This protein is not currently in the Atlas (no cluster assignment), so it was folded on-demand. Would you like to search for similar methyltransferase clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity?

## Top ESMC SAE features
- SAM-pocket helix-loop lid: 1.02 (regions: 85-160 peak 149, 174-178 peak 174, 194-194 peak 194, 24-24 peak 24)
- SAM binding methyltransferase pocket: 1.01 (regions: 196-208 peak 207)
- SAM-dependent methyltransferase motif I: 0.88 (regions: 144-169 peak 161, 178-186 peak 183, 137-139 peak 139)
- Rossmann SAM-binding loop: 0.87 (regions: 167-208 peak 190, 160-162 peak 160)
- Conserved methyltransferase SAM-binding loop: 0.86 (regions: 168-181 peak 173, 196-196 peak 196)
- SAM-binding Rossmann motif I: 0.85 (regions: 188-188 peak 188)
- Substrate recognition and assembly interfaces: 0.85 (regions: 197-208 peak 207)
- Class I MTase N-terminal activation: 0.84 (regions: 70-156 peak 125, 63-63 peak 63)
- Noncatalytic N-termini of SAM enzymes: 0.79 (regions: 2-157 peak 105, 191-207 peak 205, 177-177 peak 177)
- Motif I SAM-binding beta-strand: 0.75 (regions: 181-186 peak 184)
