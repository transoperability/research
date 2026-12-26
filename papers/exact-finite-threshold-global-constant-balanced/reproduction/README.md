# Exact Finite-Threshold Global Constant for Balanced Two-Part Non-Diagonal Partitions, the 1/4 Limit, and the Grand Dichotomy on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0  
**License:** CC-BY-4.0  
**DOI:** `10.5281/zenodo.25466840` (placeholder prior to archival minting)

## Overview

This archival package contains the LaTeX manuscript (`main.tex`), compiled PDF (`main.pdf`), vector figure and generator (`fig_balancedquarter.pdf`, `make_fig.py`), and standalone exact rational verifier (`verify_balancedquarter.py`) proving that for every balanced two-part non-diagonal positive partition `p = (2^{r1}, 3^{r2})` with `r1, r2 >= 4` and total mass `P = 2*r1 + 3*r2 >= 52`, the global worst-case normalized weight height `c*(2^{r1}, 3^{r2})` on the Lorentz cut-cone boundary is uniquely attained at `q = (2, 2)`, equals `ceil((2*r1 + 3*S(r2))/4) / P`, and satisfies `lim_{r1, r2 -> inf} c*(2^{r1}, 3^{r2}) = 1/4`.

## Reproducing the Exact Rational Verification

Requires Python 3 (standard library only: `fractions.Fraction` and `sys`; zero floating-point operations; zero `assert` statements):

```bash
python3 -I -S -B verify_balancedquarter.py
python3 -I -S -B -O verify_balancedquarter.py
python3 -I -S -B verify_balancedquarter.py --negative
```

The first two commands produce byte-identical stdout and exit with code `0` (2,628 positive checks). The `--negative` control certifies the exact parity-emptiness obstruction below `H*(2^{r1}, 3^{r2}; 2, 2)` across 100 pairs and exits with code `2`.

## Contents

- `main.pdf` — Compiled 8-page preprint.
- `main.tex` — Complete LaTeX source.
- `fig_balancedquarter.pdf` — Vector 2-panel figure.
- `make_fig.py` — Reproducible matplotlib script for `fig_balancedquarter.pdf`.
- `verify_balancedquarter.py` — Pure-stdlib exact rational verifier (2,728 total checks).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.txt` — Recorded verification outputs and environment details.
- `SHA256SUMS.txt` — SHA-256 digests of all package files.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466840
