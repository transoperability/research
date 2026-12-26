# Exact Benesi–Hildebrand Overestimation Maxima and Rational Bounds for Supramolecular Host–Guest Equilibria

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea
- **Version:** 1.0.0

## Contents
- `paper/main.tex`: LaTeX source of the manuscript.
- `paper/Jung_2026_benesi-hildebrand-supramolecular-bounds_1.0.0.pdf`: Compiled 3-page PDF.
- `verification/verify_bounds.py`: Zero-float, 9-gate pure-rational (`fractions.Fraction`) Python 3 verification script (including 10,404 rational `(t, theta)` pairs for Theorem 2).
- `verification/expected.txt`: Expected deterministic output.
- `SHA256SUMS`: SHA-256 manifest for all files.

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_bounds.py | diff -u verification/expected.txt -
python3 -I -B -O verification/verify_bounds.py | diff -u verification/expected.txt -
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141113
