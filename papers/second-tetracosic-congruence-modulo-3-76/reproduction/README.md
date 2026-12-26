# MOD1824800363140073127359051977856583921-TETRACOSIC

Exact 3-adic certification of the second tetracosic congruence ($m = 24$) modulo
$3^{76} = 1824800363140073127359051977856583921$ ($M_D = 3^{73}$, active modulo $9$).

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (version 1.0.1)
- `paper/main.pdf` — compiled 4-page PDF
- `paper/generate_fig.py` — figure generator
- `paper/fig1_tetracosic_3p76.pdf` — two-panel vector figure
- `verification/verify_mod1824800363140073127359051977856583921_tetracosic.py` — standalone exact verifier (84 checks + `--mutate {1,2,3}` negative controls)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod1824800363140073127359051977856583921_tetracosic.py
python3 -I -B -O verification/verify_mod1824800363140073127359051977856583921_tetracosic.py
python3 -I -B verification/verify_mod1824800363140073127359051977856583921_tetracosic.py --mutate 1
```
Expected: `passed=84 failed=0` (stdout SHA-256 `79e001224fcd2936be3466e47808fc7096ecbb6b642733669ccc92ef913a8c22`, byte-identical across `-I -B` and `-I -B -O`). Each `--mutate {1,2,3}` exits `1` (`passed=83 failed=1`); invalid arguments exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540603

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618675
