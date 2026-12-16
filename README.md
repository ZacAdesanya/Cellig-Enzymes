# Predicted structures of metagenomic enzyme candidates

This repository documents structures of novel enzymes identified during biodegradation metagenomic analysis of cellulose-lignin bioplastics. The KBase narrative supporting this work is https://doi.org/10.25982/279291.254/17433039. The live site for this repository is Live site: https://zacadesanya.github.io/Cellig-Enzymes/

It is an interactive structure viewer for 49 protein candidates from a soil and sand biodegradation metagenome (cellulose-lignin films, bioplastic and LDPE treatments). None of the proteins was in the ESM Atlas, so each was folded on demand from its sequence with ESMFold2 and annotated with the Atlas's ESMC sparse-autoencoder (SAE) features.

**Live site:** `https://OWNER.github.io/REPO/` (replace after publishing)

| Set | Proteins | Mean pTM | Mean pLDDT | Notes |
|---|---|---|---|---|
| Tier 1, catalytic candidates | 11 | 0.78 | 0.88 | 6 with pTM >= 0.8 |
| Tier 2, true unknowns | 38 | 0.38 | 0.70 | 27 with pTM < 0.5, 6 with pTM >= 0.8 |

## What is on the site
- **Landing page** with a spotlight that cycles through the ten highest-confidence structures and colours each by pLDDT and its top Atlas features. Light and dark themes.
- **Per-protein pages** modelled on the Atlas viewer: colour the 3D structure by pLDDT, N-to-C position, or any of the top-10 SAE features; click a feature to see its description and highlighted regions; linked sequence grid and activation track.
- **Downloads** for every protein: `.pdb`, `.cif`, two 300 dpi ray-traced renders, `data.json`, and the Atlas comment (`comments.md`).
- **Tables**: `manifest.csv` and `spreadsheets/` (source tables with Atlas comment columns added).

## Repository layout
```
index.html            landing page
browse.html           filterable table of all 49 proteins
manifest.csv          one row per protein with metrics and file paths
assets/               3Dmol.js and hero data
tier1/<id>/           11 protein folders
tier2/<id>/           38 protein folders
spreadsheets/         source tables + Atlas comments
docs/DATA_DICTIONARY.md
docking.html          docking summary heatmap
docking_results.csv   all pocket results (17 substrate fragments) + control scores
lignin_linkage_scores.csv   lignin-linkage set with contacts and ligand descriptors
notebooks/            Jupyter notebook that reproduces the pipeline
docking/              ligand PDBQTs and per-protein poses
scripts/              build scripts (provenance)
```
Column and file definitions are in [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md).

## Publish on GitHub Pages
1. Create a new repository and push the contents of this folder to `main`.
2. **Settings > Pages**: set the source to either *Deploy from a branch* (`main`, `/ (root)`) or *GitHub Actions* (the included workflow `.github/workflows/pages.yml` then deploys on every push).
3. Open `https://<user>.github.io/<repo>/`.
4. Replace `OWNER/REPO` in this README and in `CITATION.cff`.

The site is fully static; `.nojekyll` is included so GitHub does not process it. The repository is about 70 MB, well inside GitHub's limits (no single file is over 100 MB).

## Method
1. Sequences from `tier1_catalytic_candidates.xlsx` and `tier2_true_unknowns.csv` were submitted to the Biohub ESM Atlas (biohub.ai). All 49 were absent from the Atlas and folded on demand with ESMFold2; returned sequences were checked to match the input exactly.
2. For each protein the Atlas returned pTM, per-residue pLDDT, the top-10 SAE features with per-residue activations, and a text comment.
3. PDB files are as returned; mmCIF files were converted with gemmi. Renders were made with PyMOL (ray-traced, 2400 x 1800, 300 dpi).

## Reproduce it in a notebook
[`notebooks/esm_structures_and_docking.ipynb`](notebooks/esm_structures_and_docking.ipynb) runs the whole pipeline: load the Tier 1/Tier 2 tables, fold (Atlas API, local ESMFold or existing PDBs), metrics and mmCIF, interactive py3Dmol views, optional PyMOL renders, pocket detection, Vina docking with the surface-site control, heatmap and pose viewer. The Atlas SAE feature highlights and text comments come from the Atlas agent and are not reproduced by the fold itself.

## Substrate docking (in silico)
Seventeen substrate fragments were docked into every structure with AutoDock Vina 1.2.7 (exhaustiveness 6, 22 A box): cellobiose (cellulose), maltose (starch), a PBAT terephthalate-adipate fragment and bis(4-hydroxybutyl) terephthalate (PBAT / Biobag), hexadecane (LDPE oligomer), and a lignin set covering beta-O-4 (guaiacyl and syringyl dimers, plus a trimer for Tier 1), beta-beta (pinoresinol), beta-5, 5-5, 4-O-5, alpha-O-4 and beta-1 linkages, a feruloyl-glucose lignin-carbohydrate ester, and vanillin and ferulic acid monomers. Each protein page has a Docking panel that shows the pose in the 3D viewer, the contacting residues and any overlap with Atlas feature regions. [`docking.html`](docking.html) summarises all proteins and substrates with column-group filters; click any score to open an interactive view of the pose with contacting residues and polar contacts; every number is in `docking_results.csv`, and the poses are in `docking/`.

### Lignin linkages

The ranking of linkages is nearly identical for every enzyme (Friedman p ~ 1e-35 over 49 enzymes): beta-beta (pinoresinol, mean -6.7 kcal/mol) and the ferulate-glucose ester (-6.65) score best, beta-O-4 and alpha-O-4 dimers about -6.0, ferulic acid -5.5 and vanillin -4.8. This follows ligand properties (rigid fused rings and many hydroxyls score well in Vina, small monomers score worst) and not an enzyme-linkage fit. Enzymes from the lignin treatments do not score any linkage better than the others (all p > 0.6), a beta-O-4 trimer scores no better than the dimer, and larger predicted pockets score better for every ligand. A repeat docking with a different random seed (44 runs) differed by about 0.08 kcal/mol, so search noise is small compared with the unvalidated scoring error. The summary figure is `assets/lignin_linkage_summary.png`; the table is `lignin_linkage_scores.csv`.


**How to read it**
- The site is the largest buried pocket found geometrically, not a known active site. For 24 proteins no deep pocket existed, so the most buried surface cleft was used and the page says so.
- Receptors are ESMFold models without cofactors or metal ions, and a few residues that failed template matching were dropped from three receptors (`docking/<id>/prep_note.txt`).
- Control: the same pocket vs a surface site away from it (cellobiose and PBAT only). The pocket scored better in 48 of 49 (cellobiose) and 49 of 49 (PBAT) cases, mean -5.6 vs -3.3 and -5.6 vs -2.8 kcal/mol. This shows the sites are more enclosed than the surface, not that they bind the substrate.
- Mean scores are almost the same for every substrate class and for Tier 1 vs Tier 2, so these scores do not discriminate between substrates or enzymes. They are most useful for checking whether a plausible pose sits near catalytic residues, as a hypothesis for follow-up (MD, mutagenesis, activity assays). No crystal-ligand redocking control was possible.

## Reading the confidence values
pTM and pLDDT are on a 0-1 scale. A low pTM (most Tier 2 proteins) means the global fold is uncertain, so SAE feature colours there are hints, not evidence of function. The Atlas feature calls sometimes disagree with the Pfam annotation in the source tables (for example GHGDCONL_00175 and DDLHLLMG_00487); both are shown, and neither has been experimentally validated.

## Credits and licence
- Structures and annotations: Biohub ESM Atlas / ESMFold2, released under CC BY 4.0. Please credit Biohub when reusing them.
- Supporting analysis: [KBase narrative](https://kbase.us/n/279291/254/).
- Viewer: [3Dmol.js](https://3dmol.csb.pitt.edu/) (BSD-3-Clause).
- Code and page templates: MIT, see [`LICENSE`](LICENSE).
- Cite this dataset with [`CITATION.cff`](CITATION.cff).

Author: Taiwo Zacchaeus Adesanya, Department of Chemical Engineering, University of Illinois Chicago.
