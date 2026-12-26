# Optimal Achiral Side-Information Bits in an Ideal Digital Chiral Assay (v1.0.0)

**Author:** Henry Chan Jung (ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))  
**Affiliation:** B2AGI · TRANSOPERABILITY ([transoperability.com](https://www.transoperability.com/), [transoperability.org](https://www.transoperability.org/))  
**Date:** December 15, 2026

## Contents

- `Jung_2026_digital-chiral-assay-optimal-bit_1.0.0.pdf` — Compiled manuscript.
- `paper/main.tex` — Complete LaTeX source.
- `verification/tail.py` — Rational normal tail constants and 301,950 exact integer fixed-count tests ($s \le 1099$).
- `verification/finite.py` — Exact integer shifted-polynomial positivity certificates eliminating $a \ge 3$ and all competing 1-bit and monotone cuts at $a = 2$, plus global upper and localization bounds for all five readout classes.
- `verification/unique.py` — Rational interval arithmetic certifying uniqueness, strict negative log-curvature on $|\lambda - m| \le 10^{-5}$, and optimal loading brackets of width $2\times 10^{-10}$ (efficiency width $10^{-13}$) for all five zero-excess optima.
- `verification/checks.py` — Exact binomial series verification (180 cases) of the dilute nonzero-excess BSC noise switch ($c = 1$) and rational brackets for the unique clean-bit excess crossover $e_a$ ($a \in \{2,3,4,5,10,20,50\}$).
- `SHA256SUMS` — SHA-256 checksums of the other package files.

## Verification

All verification scripts use only the Python standard library (`fractions`, `math`) and require no external dependencies.

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/tail.py
python3 -I -B verification/finite.py
python3 -I -B verification/unique.py
python3 -I -B verification/checks.py
```

All four scripts produce identical output under both standard (`python3 -I -B`) and optimized (`python3 -I -B -O`) modes.

## Primary Reference

J. Tanadi, N. Byrnes, and M. R. Foreman, *Statistical limits for the estimation of enantiomeric excess in digital chiral assays*, arXiv:2612.12432v1 [physics.data-an], December 8, 2026. https://arxiv.org/abs/2612.12432

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25226437
