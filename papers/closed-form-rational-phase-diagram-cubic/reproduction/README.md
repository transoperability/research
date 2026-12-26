# Closed-Form Rational Phase Diagram and Cubic-Free Dispatch for Asymmetric Bounded Fourth Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
Version: 1.0.0 (20 December 2026)

## Contents
- `paper.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_phase_diagram.pdf`: 2-panel vector figure.
- `raw/make_fig1.py`: Matplotlib figure generator (shipped for provenance, not executed by verifier).
- `verify_mmv_phase_diagram.py`: Pure-rational stdlib exact verifier (`fractions.Fraction` and `sys` only; zero floats, zero asserts).
- `RUN_RECORD.txt`: Verification execution record.
- `CHANGELOG.md`: Version history.
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksums for archived files.

## Verification
```bash
python3 verify_mmv_phase_diagram.py
python3 -O verify_mmv_phase_diagram.py
python3 verify_mmv_phase_diagram.py --negative
```
Normal and `-O` modes exit with status `0` and identical stdout (`PASSED=10 FAILED=0`, `TOTAL=1881 OK_ALL=1881 FACT_CNT=99`). The `--negative` mode perturbs `v_low` by `+1/50` and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25432241
