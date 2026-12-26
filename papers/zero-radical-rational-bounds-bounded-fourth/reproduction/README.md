# Zero-Radical Rational Bounds for Bounded Fourth Central Moments and Kurtosis

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
Version: 1.0.0 (20 December 2026)

## Contents
- `SELF-24961794-H77_1.0.0.pdf` — Two-page A4 manuscript
- `paper.tex` — Complete LaTeX source
- `fig1_kurtosis_envelope.pdf` — Vector two-panel envelope figure
- `verify_mmv_kurtosis_stieltjes.py` — Exact rational verifier (`fractions.Fraction`, `sys` only; zero floating-point literals, zero assert statements, zero radicals)
- `CHANGELOG.md` — Release notes
- `CITATION.cff` — Machine-readable citation metadata
- `RUN_RECORD.txt` — Reproduction record
- `SHA256SUMS` — SHA-256 checksums for all packaged files

## Verification
```bash
python3 verify_mmv_kurtosis_stieltjes.py
python3 -O verify_mmv_kurtosis_stieltjes.py
python3 verify_mmv_kurtosis_stieltjes.py --negative
```
Normal and `-O` modes exit with code `0` (`PASSED=10 FAILED=0`, identical output). Negative mode exits with code `2` (`PASSED=4 FAILED=6`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25429947
