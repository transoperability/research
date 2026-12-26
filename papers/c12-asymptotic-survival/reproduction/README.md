# Twisted-Seam Resurgence at wz_base = 10^8: Certified 3D Morse-Perfect Modes on T_{m,k} x_sigma C_{12}

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY (www.transoperability.com · www.transoperability.org, ORCID 0009-0007-6512-3326)
Version: 1.0.1
Concept DOI: 10.5281/zenodo.25614116
Previous version (1.0.0): 10.5281/zenodo.25614117

## Contents
- `c12-asymptotic-survival-1.0.1.pdf` — Typeset preprint (A4)
- `c12-asymptotic-survival-1.0.1.tex` — LaTeX source
- `evidence/verify.py` — Pure-stdlib exact integer verifier (zero floats, zero division, zero asserts; unchanged from 1.0.0)
- `witnesses/c12_asymptotic_wz1e8_witnesses.json` — 27 certified integer witnesses (scale 10^20, wz_base = 100000000; unchanged from 1.0.0)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -W error -O evidence/verify.py
```
Expected result: `AST_SELF_AUDIT=PASS viols=[]`, `TOTALS untwisted=12 half_twist=8 point_inv=7`, `NEGATIVE_CONTROLS=PASS`, `ORDER_CHECK=PASS`, `OVERALL=PASS`, zero stderr, byte-identical output between standard and `-O` modes.

## Key Result
At interlayer coupling `wz_base = 10^8` across `(6,4)`, `(7,3)`, and `(7,4)` (`873` nonconstant modes per seam, aggregated over the three grids; denominators `287`, `251`, `335` per grid), we certify the following lower bounds (for `point_inv`, perfection is over F_2 on the orientable mapping torus):
- `untwisted`: at least `12/873` (`1.37%`), `[4, 4, 4]`
- `half_twist`: at least `8/873` (`0.92%`), `[4, 2, 2]`
- `point_inv`: at least `7/873` (`0.80%`), `[2, 2, 3]`

Concept DOI: https://doi.org/10.5281/zenodo.25614116

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619097
