# Dominant Zero Localization and Asymptotic Negativity

Companion release package for *Dominant Zero Localization and Asymptotic Negativity of the Exponent Gap Coefficients* (Version 1.0.0).

## Contents

- `dominant_zero_v1.0.0.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `verify_dominant_zero.py`: Pure exact rational verifier (`fractions.Fraction`, `sys`).
- `raw/make_fig1.py`: Script that generates Figure 1.
- `raw/fig1_dominant_zero.png`: 300 DPI two-panel figure.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.txt`: Verification run log and AST import record.
- `SHA256SUMS.txt`: SHA-256 checksums for all files in this package.

## Reproduction

Run the exact rational verifier in standard and optimized modes:

```bash
python3 -I -B verify_dominant_zero.py
python3 -O verify_dominant_zero.py
python3 -I -B verify_dominant_zero.py --negative
```

The first two commands produce byte-identical output with exit status `0` (`STATUS=PASS`). The third command breaks the rational upper bracket at `u = 0.6456` and exits with status `1`.

To regenerate Figure 1:

```bash
python3 raw/make_fig1.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25476524
