# Data dictionary

## `manifest.csv`
One row per protein (49 rows).

| Column | Meaning |
|---|---|
| tier | `Tier 1` (catalytic candidates) or `Tier 2` (true unknowns) |
| id | Gene/protein ID from the source spreadsheet, e.g. `AENOLBKE_00545` |
| treatment | Soil/sand amendment the protein was recovered from (Biobag, Cellulose, LDPE, Lignin_5, Lignin_10, LoamySoil) |
| length_aa | Sequence length in residues |
| ptm | Predicted TM-score from ESMFold2, 0-1. Below about 0.5 the overall fold is uncertain |
| mean_plddt | Mean per-residue confidence, 0-1 (stored in the PDB B-factor column on the same 0-1 scale) |
| atlas_status | `Not in Atlas (folded on demand)` for all 49 |
| top_feature | Top-ranked ESMC sparse-autoencoder (SAE) feature label from the Atlas |
| page, pdb, mmcif, image_plddt, image_rainbow, comments | Relative paths to the per-protein files |

## Per-protein folder (`tier1/<id>/`, `tier2/<id>/`)
| File | Content |
|---|---|
| `index.html` | Interactive page: colour by pLDDT, N-to-C position, or any of the top-10 SAE features; linked sequence view and activation track |
| `<id>.pdb`, `<id>.cif` | Predicted structure (PDB as returned by the API; mmCIF converted with gemmi) |
| `<id>_plddt.png`, `<id>_rainbow.png` | Ray-traced PyMOL renders, 2400 x 1800 px, 300 dpi, white background |
| `<id>_thumb.jpg` | 360 px thumbnail used on the landing page |
| `data.json` | Sequence, pLDDT per residue, pTM, Atlas hash and the top-10 SAE features with per-residue activations and peak regions |
| `comments.md` | The Atlas assistant's text comment plus metrics and feature regions |

### pLDDT colour bins (renders and pages)
Dark blue > 0.9, light blue 0.7-0.9, yellow 0.5-0.7, orange < 0.5.

## `spreadsheets/`
The two source tables with five appended columns: `atlas_status`, `esmfold2_ptm`, `esmfold2_mean_plddt`, `atlas_top_features`, `atlas_comment`.

## SAE feature activations
`features[].act` in `data.json` has one value per residue (index = residue number - 1). The pages normalise each feature to its own maximum when colouring. `regions` lists contiguous stretches with the feature's peak residue and mean activation.
