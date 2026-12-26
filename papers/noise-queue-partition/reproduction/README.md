# Splitting a noise queue when the block count does not divide the length

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Links: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: 0009-0007-6512-3326
Version: 1.0.1 (22 December 2026)
Previous version: `10.5281/zenodo.25523928`

## Contents

- `main.pdf`: Compiled A4 paper.
- `main.tex`: LaTeX source.
- `fig_queue_partition.pdf`, `fig_queue_partition.png`: Dual-panel figure comparing balanced vs. tail-dumping ratios and the sharp `n = 2` vs. `n >= 3` boundary.
- `verify_queue_partition.py`: Pure standard-library exact integer / `fractions.Fraction` verifier (read-and-print only).
- `raw/make_figure.py`: Script used to generate the figures (uses `matplotlib`).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduce verification

```bash
python3 -I -B verify_queue_partition.py
python3 -I -B -O verify_queue_partition.py
```

Both commands produce identical output ending with `SUMMARY PASSED=23 FAILED=0 MUTATE=0`.
Negative-control mutation checks:

```bash
python3 -I -B verify_queue_partition.py --mutate 1
python3 -I -B verify_queue_partition.py --mutate 2
python3 -I -B verify_queue_partition.py --mutate 3
```

Each mutation exits with status `1`.

## Integrity

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547181
