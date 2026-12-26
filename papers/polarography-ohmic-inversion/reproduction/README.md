# Polarographic Ohmic-Drop Inversion and Interval Sensitivity (1.0.0)

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY

## Contents
- `Jung_2026_polarography-ohmic-inversion_1.0.0.pdf`: 5-page compiled manuscript
- `main.tex`: LaTeX source
- `verify_bounds.py`: 10-gate pure-rational (`fractions.Fraction`) verification script
- `expected.txt`: Reference stdout from `python3 -I -B verify_bounds.py`
- `SHA256SUMS`: SHA-256 checksums for all packaged files

## Clean Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_bounds.py | diff -u expected.txt -
python3 -I -B -O verify_bounds.py | diff -u expected.txt -
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141063
