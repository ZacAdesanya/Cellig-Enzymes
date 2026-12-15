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
