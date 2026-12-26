# Four-Point Impossibility and Exact Zero-Radical Upper Bounds for Asymmetric Bounded Fourth Central Moments

Version: 1.0.0 (20 December 2026)
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY

## Contents
- `paper.tex` — Two-page A4 LaTeX manuscript source.
- `fig1_kurtosis_asym.pdf` — Two-panel vector figure of the exact envelope slice and 1,230-point regime partition.
- `verify_mmv_kurtosis_asym.py` — Pure-rational Python verifier (`Fraction`, `sys`; zero floats, zero asserts).
- `SELF-24961794-H78_1.0.0.pdf` — Compiled PDF manuscript (2 pages, A4).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
```bash
python3 verify_mmv_kurtosis_asym.py
python3 -O verify_mmv_kurtosis_asym.py
python3 verify_mmv_kurtosis_asym.py --negative
pdflatex -interaction=nonstopmode paper.tex
```
Normal and `-O` runs exit `0` with `9/9` checks passed (`1,230/1,230` dual-certified, `0` uncovered). The `--negative` mode perturbs `a_2` by `-1/2` in the cubic dual gate and exits `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25430233
