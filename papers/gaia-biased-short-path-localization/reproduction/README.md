# Straight and two-leg paths for scalar-map localisation with constant measurement bias

Exact rational verification archive for `arXiv:2611.36872` (Zenodo concept DOI `10.5281/zenodo.24748759`; baseline v1.0.1 `10.5281/zenodo.24983264`).

## Contents
- `paper/main.tex`: Manuscript source with Proposition 1 (straight-path quintic benchmark), Proposition 2 (three rational Pythagorean two-leg paths), Proposition 3 (symmetric four-leg isotropic paths surpassing `1/60`), and Appendix A.
- `verification/verify_biased_localization_20261202.py`: Pure-stdlib exact rational verifier (`fractions.Fraction`, zero floats, zero asserts, zero division operators, Python 3.9+).
- `witnesses/biased_localization_witnesses_20261202.json`: Rational parameters and expected values.
- `inputs/REPORT.md`: Scope note.
- `RUN_RECORD.md`: Verification run log.
- `SHA256SUMS`: Integrity manifest.

## Quick Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_biased_localization_20261202.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638302
