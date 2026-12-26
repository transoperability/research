# More limit cycles in reversible planar chemical systems of every degree n >= 5

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Web: https://b2agi.com · https://www.transoperability.com · https://www.transoperability.org
Version: 1.0.1 (December 25, 2026)

## Contents

- `INTAKE-LM-07_1.0.1.pdf` — typeset manuscript (6 pp., A4)
- `INTAKE-LM-07_1.0.1.tex` — LaTeX source
- `fig1_tropical_polygons.pdf` — vector figure
- `verify_reversible_limit_cycles.py` — stdlib-only exact-rational verifier (`python3 -I -S -B -W error` and `-O`; includes strict polygon convexity checks)
- `raw/verify_reversible_limit_cycles.c` — independent float-free ISO C99 checker
- `raw/make_fig_polygons.py` — figure generator
- `RUN_RECORD.txt` — verification run record
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all files in the package

## Running the verifier

```bash
python3 -I -S -B -W error verify_reversible_limit_cycles.py
python3 -I -S -B -W error -O verify_reversible_limit_cycles.py
python3 -I -S -B -W error verify_reversible_limit_cycles.py --negative
```

Concept DOI: https://doi.org/10.5281/zenodo.25549362
Previous public version DOI: https://doi.org/10.5281/zenodo.25549363

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619850
