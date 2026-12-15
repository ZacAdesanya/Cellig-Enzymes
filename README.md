# Predicted structures of metagenomic enzyme candidates

This repository documents structures of novel enzymes identified during biodegradation metagenomic analysis of cellulose-lignin bioplastics. The KBase narrative supporting this work is https://doi.org/10.25982/279291.254/17433039. The live site for this repository is **Live site:** https://zacadesanya.github.io/Cellig-Enzymes/

It is an interactive structure viewer for 49 protein candidates from a soil and sand biodegradation metagenome (cellulose-lignin films, bioplastic and LDPE treatments). None of the proteins was in the ESM Atlas, so each was folded on demand from its sequence with ESMFold2 and annotated with the Atlas's ESMC sparse-autoencoder (SAE) features.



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
scripts/              build scripts (provenance)
```
Column and file definitions are in [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md).


## Method
1. Sequences from `tier1_catalytic_candidates.xlsx` and `tier2_true_unknowns.csv` were submitted to the Biohub ESM Atlas (biohub.ai). All 49 were absent from the Atlas and folded on demand with ESMFold2; returned sequences were checked to match the input exactly.
2. For each protein the Atlas returned pTM, per-residue pLDDT, the top-10 SAE features with per-residue activations, and a text comment.
3. PDB files are as returned; mmCIF files were converted with gemmi. Renders were made with PyMOL (ray-traced, 2400 x 1800, 300 dpi).

## Reading the confidence values
pTM and pLDDT are on a 0-1 scale. A low pTM (most Tier 2 proteins) means the global fold is uncertain, so SAE feature colours there are hints, not evidence of function. The Atlas feature calls sometimes disagree with the Pfam annotation in the source tables (for example GHGDCONL_00175 and DDLHLLMG_00487); both are shown, and neither has been experimentally validated.

## Credits and licence
- Structures and annotations: Biohub ESM Atlas / ESMFold2, released under CC BY 4.0. Please credit Biohub when reusing them.
- Supporting analysis: [KBase narrative](https://kbase.us/n/279291/254/).
- Viewer: [3Dmol.js](https://3dmol.csb.pitt.edu/) (BSD-3-Clause).
- Code and page templates: MIT, see [`LICENSE`](LICENSE).
- Cite this dataset with [`CITATION.cff`](CITATION.cff).

Author: Taiwo Zacchaeus Adesanya, Department of Chemical Engineering, University of Illinois Chicago.
