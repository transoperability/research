# Weight-Invariant Three-Date Mixture Discrimination (1.0.0)

Exact rational verification archive for:
*Weight-Invariant Three-Date Mixture Discrimination and Kantorovich Minimax Bounds*.

## Contents
- `paper/main.tex`: LaTeX manuscript source.
- `paper/Jung_2026_weight-invariant-three-date-discrimination.pdf`: Compiled PDF manuscript.
- `verification/verify_weight_invariance.py`: Pure-Python (`fractions.Fraction`, `ast`) five-condition verifier (9 gates).
- `SHA256SUMS`: SHA-256 digests of the archive files.

## Verification
Run from the archive root in both normal and `-O` modes:
```bash
python3 -I -B verification/verify_weight_invariance.py
python3 -I -B -O verification/verify_weight_invariance.py
```
Both commands print `SUMMARY 9 9` and exit with status `0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141028
