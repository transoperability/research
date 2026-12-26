# Exact completion in odd regular polygons reduces to sum covers from defect 79

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper.
- `paper/main.tex` — LaTeX source.
- `certificates/sc_19_7.cnf`
- `certificates/sc_19_7.drat`
- `certificates/sc_23_8.cnf`
- `certificates/sc_23_8.drat`
- `inputs/PRESEAL.md`
- `inputs/PRESEAL.sha256`
- `proof_files/mapping_polygon_cutoff.md`
- `raw/cutoff_witnesses.json`
- `verification/PolygonCutoffBounds.lean`
- `verification/check_strict_cover_encoding.py`
- `verification/verify_boundary_78_79.py`
- `verification/verify_polygon_cutoff.py`
- `RUN_RECORD.md`

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS`
- `lean -DwarningAsError=true verification/PolygonCutoffBounds.lean`
- `python3 -I -B -O verification/verify_polygon_cutoff.py`
- `python3 -I -B -O verification/verify_boundary_78_79.py`
- `python3 -I -B -O verification/check_strict_cover_encoding.py`
- `drat-trim certificates/sc_19_7.cnf certificates/sc_19_7.drat`
- `drat-trim certificates/sc_23_8.cnf certificates/sc_23_8.drat`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25278641
