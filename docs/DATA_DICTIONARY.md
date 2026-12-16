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

## Docking files
`docking_results.csv`: one row per protein and ligand. Columns: tier, id, treatment, ptm, pocket_volume_A3, ligand, substrate_class, vina_kcal_mol (best of 5 modes, more negative is better, positive means no favourable pose), ligand_efficiency (kcal/mol per heavy atom), null_site_kcal_mol (control, cellobiose and PBAT_BTBA only), n_contacting_residues (within 4 A of the best pose), overlapping_atlas_feature (first Atlas feature whose regions contain a contacting residue).
`docking/ligands/*.pdbqt`: prepared substrates. `docking/<id>/<ligand>_pocket1.pdbqt`: five poses at the detected site; `*_null.pdbqt`: control poses; `pockets.json`: the top three detected pockets (centre, volume, lining residues, relax_level 0 = deep pocket, higher = weaker enclosure).


## lignin_linkage_scores.csv

One row per protein and lignin-set ligand (pocket site only). Columns: `id`, `ligand`, `best` (best Vina score, kcal/mol), `energies`/`center`/`site`/`tier`/`sec` as in the raw docking output, `treatment`, `ptm`, `vol` (pocket volume, A^3), `relax` (pocket relax level), `heavy` (heavy atoms), `le` (score per heavy atom), `name` (short linkage label), `lignin_enz` (enzyme came from a Lignin_5 or Lignin_10 treatment), and pose descriptors from the best pose: `n_res` (residues within 4 A), `f_arom`, `f_hyd`, `f_charged`, `f_polar` (residue-class fractions), `n_polar` (receptor N/O atoms within 3.5 A of ligand N/O atoms; not all are hydrogen bonds). The beta-O-4 trimer was docked for Tier 1 only.
