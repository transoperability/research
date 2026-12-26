# Discriminant-Free Global Dual Admissibility for Asymmetric Bounded Fourth Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
Version: 1.0.2 (20 December 2026)

## Contents
- `SELF-24961794-H80_1.0.2.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_discriminant_free.pdf`: 2-panel vector figure.
- `raw/make_fig1.py`: Matplotlib figure generator (shipped for provenance, not executed by verifier).
- `verify_mmv_discriminant_free.py`: Pure-rational stdlib exact verifier (`fractions.Fraction` and `sys` only; zero floats, zero asserts, zero cubic discriminants).
- `RUN_RECORD.txt`: Verification execution record.
- `CHANGELOG.md`: Version history.
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksums for archived files.

## Verification
```bash
python3 -I -B verify_mmv_discriminant_free.py
python3 -I -B -O verify_mmv_discriminant_free.py
python3 -I -B verify_mmv_discriminant_free.py --negative
```
Normal and `-O` modes exit with status `0` and identical stdout (`PASSED=13 FAILED=0`, `UNIV_OK=B:81/81,S:81/81,C:81/81`, `SWEEP=TOTAL:1881,CERT:1881,B:211,S:1227,C:443`, `HIGHER_MOMENTS=LAWS:833,SEAMS:104,CERTS:4165,PHASES:{'B': 81, 'S': 589, 'C': 163}`). The `--negative` mode perturbs `t`, `Delta_C`, and certificate curvature and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552812
