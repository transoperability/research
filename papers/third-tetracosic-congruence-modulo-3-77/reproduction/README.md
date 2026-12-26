# MOD5474401089420219382077155933569751763-TETRACOSIC

Exact 3-adic certification of the third tetracosic congruence ($m = 24$) modulo
$3^{77} = 5474401089420219382077155933569751763$ ($M_D = 3^{74}$, active modulo $27$).

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (v1.0.2)
- `paper/main.pdf` — compiled 5-page A4 PDF
- `paper/generate_fig.py` — figure generator
- `paper/fig1_tetracosic_3p77.pdf` — two-panel vector figure
- `verification/verify_mod5474401089420219382077155933569751763_tetracosic.py` — standalone exact verifier (87 checks, `--mutate {1,2,3}`, `--negative`, invalid-arg exit `2`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod5474401089420219382077155933569751763_tetracosic.py
python3 -I -B -O verification/verify_mod5474401089420219382077155933569751763_tetracosic.py
python3 -I -B verification/verify_mod5474401089420219382077155933569751763_tetracosic.py --mutate 1
python3 -I -B verification/verify_mod5474401089420219382077155933569751763_tetracosic.py --mutate 2
python3 -I -B verification/verify_mod5474401089420219382077155933569751763_tetracosic.py --mutate 3
python3 -I -B verification/verify_mod5474401089420219382077155933569751763_tetracosic.py --negative
```

Concept DOI: https://doi.org/10.5281/zenodo.25542304 (prior v1.0.0 release: https://doi.org/10.5281/zenodo.25542305)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612526
