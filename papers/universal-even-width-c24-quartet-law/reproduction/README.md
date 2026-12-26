# Universal Even-Width C24 Quartet Law in C12 Twisted-Fiber 3D Morse Perfection at wz_base = 1e8

Package version: `1.0.0` (DOI series: `10.5281/zenodo.24780883`).

## Contents
- `c12-even-quartet-law-1.0.0.pdf` — 2-page A4 manuscript.
- `c12-even-quartet-law-1.0.0.tex` — LaTeX source.
- `evidence/verify.py` — Pure-stdlib exact integer verifier (stdout-only, zero floats, zero AST `Div`/`FloorDiv`/`Assert`, `pathlib`-only).
- `witnesses/c12_even_quartet_1e8_witnesses.json` — 12 exact integer witnesses on `(4,3)`, `(4,4)`, and `(6,3)` at `wz_base = 100000000` (scaled by `10^12`).
- `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
Run from the package root:
```sh
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```
Both runs produce byte-identical stdout ending with `SUMMARY passed=12 total=12` and `OVERALL=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510277
