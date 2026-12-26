# Heptacosic Expansion Modulo 3^84

Exact third-level heptacosic (`m <= 27 = 3^3`) expansion modulo `M_Y = 3^84 = 11972515182562019788602740026717047105681` (`M_D = 3^81 = 443426488243037769948249630619149892803`).

## Contents
- `paper/main.tex` — LaTeX manuscript source (version 1.0.1).
- `paper/main.pdf` — Compiled 5-page PDF manuscript.
- `paper/generate_fig.py` — Figure 1 generator (`paper/fig1_heptacosic_3p84.pdf`).
- `paper/fig1_heptacosic_3p84.pdf` — Exact 3-adic valuation profiles for `Q_27(sigma)^27 mod 27` and `Q_81(sigma)^26 mod 81`.
- `verification/verify_mod11972515182562019788602740026717047105681_heptacosic.py` — Pure stdlib (`fractions`, `math`, `sys`) dual-mode verifier with strict CLI modes (`--mutate {1,2,3}`, `--negative`, invalid args exit 2).
- `README.md`, `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod11972515182562019788602740026717047105681_heptacosic.py
python3 -I -B -O verification/verify_mod11972515182562019788602740026717047105681_heptacosic.py
python3 -I -B verification/verify_mod11972515182562019788602740026717047105681_heptacosic.py --mutate 1
python3 -I -B verification/verify_mod11972515182562019788602740026717047105681_heptacosic.py --negative
python3 paper/generate_fig.py
cd paper && pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25539370

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619930
