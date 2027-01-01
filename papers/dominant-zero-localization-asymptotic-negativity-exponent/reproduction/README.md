# Dominant Zero Localization and Asymptotic Negativity

Companion package for *Dominant Zero Localization and Asymptotic Negativity of the Exponent Gap Coefficients* (Version 1.0.1).

## Contents

- `dominant-zero-localization-25476524-1.0.1.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `verify_dominant_zero.py`: Pure exact rational verifier (`fractions.Fraction`, `sys`).
- `certify_winding_interval.py`: Interval-arithmetic winding-number and Cauchy tail certificate on `|z| = 0.95` (`mpmath.iv`, `sys`).
- `raw/make_fig1.py`: Script that generates Figure 1.
- `raw/fig1_dominant_zero.png`: 300 DPI two-panel figure.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.txt`: Verification run log and AST import record.
- `SHA256SUMS`: SHA-256 checksums for all files in this package.

## Reproduction

Run the exact rational verifier in isolated stdlib-only and optimized modes:

```bash
python3 -I -S -B -W error verify_dominant_zero.py
python3 -O verify_dominant_zero.py
python3 -I -B verify_dominant_zero.py --negative
python3 -I -B verify_dominant_zero.py --bogus
```

The first two commands produce byte-identical output with exit status `0` (`STATUS=PASS`). `--negative` breaks the upper rational bracket at `u = 0.6456` (exit status `1`), and any unknown flag exits with status `2`.

Run the interval-arithmetic winding and Cauchy tail certificate (`mpmath`):

```bash
python3 -I -B -W error certify_winding_interval.py
python3 -O certify_winding_interval.py
python3 -I -B certify_winding_interval.py --negative
python3 -I -B certify_winding_interval.py --bogus
```

The first two commands produce byte-identical output with exit status `0` (`STATUS=PASS`). `--negative` breaks the winding upper bound (exit status `1`), and any unknown flag exits with status `2`.

To regenerate Figure 1:

```bash
python3 raw/make_fig1.py
```

Prior version (1.0.0): https://doi.org/10.5281/zenodo.25476524

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25860827
