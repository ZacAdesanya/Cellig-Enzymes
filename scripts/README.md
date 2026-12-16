# Build scripts (provenance)

These are the scripts used to generate the site from the Atlas outputs. They are included for transparency; the generated site is already committed, so you do not need to run them to publish.

| Script | Purpose |
|---|---|
| `render_batch.py` | PyMOL batch renderer (`pymol -cq render_batch.py -- list.txt outdir`), pLDDT and rainbow cartoons |
| `build2.py` | Builds every per-protein page, mmCIF, `data.json`, `comments.md`, thumbnails and `manifest.csv` from the Atlas JSON records |
| `landing.py` + `landing_tmpl.html` | Builds the spotlight landing page, `assets/hero.js` and `browse.html` |
| `template.html` | Per-protein page template (light and dark themes) |
| `sheets.py` | Adds the Atlas comment columns to the Tier 1 and Tier 2 tables |

Paths inside the scripts point at the original working directory (`/home/claude/work`); edit the `W`/`S` constants before running. The raw Atlas JSON records (`db/*.json`) are not in this repository; they can be regenerated from the sequences via the Atlas.
Requirements: Python 3, `gemmi`, `Pillow`, `openpyxl`, PyMOL (open-source) and 3Dmol.js 2.4.2.

Docking: `ligands.py` (substrates), `pockets.py` (geometric pocket finder), `worker.py` (Vina runs, resumable), `dock_post.py` and `dock_site.py` (summaries, `docking.html`). Requires `vina` (build with Boost headers), `meeko`, `rdkit`, `gemmi`.


## Lignin linkage round
`ligands2.py` defines and prepares the 10 added ligands; `worker2.py` docks them at the stored pockets (add `trimer` as a third argument for the trimer); `seedcheck.py` repeats 44 dockings with another seed to estimate search noise; `lig_analysis.py` builds `lignin_linkage_scores.csv` including pose contacts; `lig_fig.py` draws the summary figure. `dock_post.py` and `dock_site.py` now cover all 17 ligands.
