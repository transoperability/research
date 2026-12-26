# Reproducibility Package: Equality Separation in Debye Dielectric Relaxation (1.0.0)

## Contents
- `Jung_2026_debye-relaxation-equality-separation_1.0.0.pdf`: Compiled manuscript (1.0.0).
- `main.tex`: LaTeX source.
- `verify_bounds.py`: Pure-rational (`fractions.Fraction`) 4-gate verification suite.
- `expected.txt`: Expected stdout from `verify_bounds.py`.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_bounds.py
python3 -I -B -O verify_bounds.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141061
