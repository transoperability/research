# Asymptotic Sign Reversal and Universal $-1/m_0$ Law

Companion release package for *Asymptotic Sign Reversal and Universal $-1/m_0$ Law of the Mixed-Regime Boundary-Locking Exponent Gap* (Version 1.0.0).

## Contents

- `gap_sign_reversal_v1.0.0.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `verify_gap_sign_reversal.py`: Pure exact rational verifier (`fractions.Fraction`, `sys`).
- `raw/make_fig1.py`: Script that generates Figure 1.
- `raw/fig1_gap_sign_reversal.png`: 300 DPI two-panel figure.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.txt`: Verification run log and AST import record.
- `SHA256SUMS.txt`: SHA-256 checksums for all files in this package.

## Reproduction

Run the exact rational verifier in standard and optimized modes:

```bash
python3 -I -B verify_gap_sign_reversal.py
python3 -O verify_gap_sign_reversal.py
python3 -I -B verify_gap_sign_reversal.py --negative
```

The first two commands produce byte-identical output with exit status `0` (`STATUS=PASS`). The third command injects a sign-flipped witness at `m_0 = 36` and exits with status `1`.

To regenerate Figure 1:

```bash
python3 raw/make_fig1.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25474498
