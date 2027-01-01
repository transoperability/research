# Undecic truncation and Gauss-factorial balance modulo 3^(34) — Version 1.0.1

Reproduction bundle for Henry Chan Jung, *Undecic truncation and Gauss-factorial balance modulo 3^(34)* (January 1, 2027, Version 1.0.1).

## Contents
- `paper/main.tex` — LaTeX source (A4)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_undecic_3p34.pdf` — Figure asset
- `verification/verify_mod16677181699666569_undecic.py` — Pure standard-library Python verifier
- `README.md`, `RUN_RECORD.md`, `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`

## Quick Run
```bash
python3 -I -B verification/verify_mod16677181699666569_undecic.py
python3 -O -I -B verification/verify_mod16677181699666569_undecic.py
python3 -I -B verification/verify_mod16677181699666569_undecic.py --negative 1
python3 -I -B verification/verify_mod16677181699666569_undecic.py --negative 2
python3 -I -B verification/verify_mod16677181699666569_undecic.py --negative 3
```
Expected result: `SUMMARY: 68/68 PASS, 0 FAIL` (exit 0) for normal and `-O` modes with 0 byte difference; exit 1 (`67/68 PASS, 1 FAIL`) for each `--negative` mutation; exit 2 for unknown arguments.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858943
