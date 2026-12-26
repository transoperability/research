# Reproduction Bundle (1.0.0)

**Title:** Denominator Weighting, Hyperbolic Mixing Bias, and Keeling Intercept Overshoot
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Contents
- `Jung_2026_keeling-denominator-weighting_1.0.0.pdf`: 4-page compiled PDF
- `main.tex`: LaTeX source
- `verify_bounds.py`: Pure rational (`fractions.Fraction`) 5-gate verification script (448 Keeling configurations, AST self-audit)
- `expected.txt`: Expected stdout from `verify_bounds.py`
- `SHA256SUMS`: SHA-256 checksums

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_bounds.py > out.txt
diff -u expected.txt out.txt
python3 -I -B -O verify_bounds.py > out_opt.txt
diff -u expected.txt out_opt.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141065
