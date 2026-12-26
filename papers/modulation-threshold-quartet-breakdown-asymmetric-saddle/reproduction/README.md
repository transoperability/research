# Modulation-Threshold Quartet Breakdown and Asymmetric Saddle Creation in C12 Half-Twisted Grids at wz_base = 1e8

Package version: `1.0.1`
Concept DOI: `10.5281/zenodo.25510495` (https://doi.org/10.5281/zenodo.25510495)
Previous version (1.0.0): `10.5281/zenodo.25510496` (https://doi.org/10.5281/zenodo.25510496)

## Contents
- `c12-quartet-threshold-1.0.1.pdf` — Revised A4 manuscript.
- `c12-quartet-threshold-1.0.1.tex` — LaTeX source.
- `CITATION.cff` — Citation metadata (Concept DOI and previous version).
- `evidence/verify.py` — Pure-stdlib exact integer verifier (stdout-only, zero floats, zero AST `Div`/`FloorDiv`/`Assert`, `pathlib`-only, strict CLI argument guard, exact Davis-Kahan residual and margin checks).
- `witnesses/c12_quartet_threshold_1e8_witnesses.json` — 8 exact integer witnesses on `(4,3)` and `(4,4)` bracketing the quartet breakdown thresholds (`vec_scale = 10^12`, `wz_base = 100000000`).
- `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
Run from the package root:
```sh
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -O -W error evidence/verify.py
```
Both runs produce byte-identical stdout ending with `SUMMARY passed=8 total=8` and `OVERALL=PASS`.
Passing any extra CLI argument prints `usage: verify.py` and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641058
