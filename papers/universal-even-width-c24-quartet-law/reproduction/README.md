# Even-Width C24 Quartet Index Law on Half-Twisted Discrete Tori

Package version: `1.0.4`
Concept DOI: `10.5281/zenodo.25510276`
Previous versions: `1.0.3` (`10.5281/zenodo.25776106`), `1.0.2` (`10.5281/zenodo.25739250`), `1.0.1` (`10.5281/zenodo.25697997`), `1.0.0` (`10.5281/zenodo.25510277`)
License: `CC-BY-4.0`
Keywords: discrete Morse theory, twisted torus, graph Laplacian, fiber bundle, exact integer verification, C24 quartet, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents
- `c12-even-quartet-law-1.0.4.pdf` — 4-page A4 manuscript.
- `c12-even-quartet-law-1.0.4.tex` — LaTeX source.
- `evidence/verify.py` — Pure-stdlib exact integer verifier (read-and-print only, zero floats, zero AST `Div`/`FloorDiv`/`Assert`, `pathlib`-only; unchanged from `1.0.1`–`1.0.3`).
- `evidence/explore_table2.py` — Exploratory float64 full-spectrum reproduction script for Table 2, `||L_xy||_2` bounds, and competitor gap predictions (requires NumPy; separated from the integer verifier and not used for certification).
- `witnesses/c12_even_quartet_1e8_witnesses.json` — 12 refined exact integer witnesses on `(4,3)`, `(4,4)`, and `(6,3)` at `wz_base = 100000000` (scaled by `10^24`; unchanged from `1.0.1`–`1.0.3`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
Run from the package root:
```sh
sha256sum -c SHA256SUMS
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -W error -O evidence/verify.py
python3 -I -S -B -W error evidence/verify.py --negative
```
The first two runs produce byte-identical stdout ending with `SUMMARY passed=12 total=12` and `OVERALL=PASS` (exit 0, stderr 0 bytes). The `--negative` run tests an index-shifted witness mutation and exits 1. Unknown CLI arguments exit 2.

To reproduce the exploratory Table 2 counts and gaps (optional, requires NumPy):
```sh
python3 -I -B evidence/explore_table2.py
```

Concept archive: https://doi.org/10.5281/zenodo.25510276

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25875789
