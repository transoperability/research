# Clamped-Laplacian Evaluation, Weighted Extensions, and Polynomial-Time Realization of the Caro-Yuster k-Independence Bound

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
Links: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `clamped_laplacian_k_independence.pdf` — compiled manuscript (6 pages)
- `clamped_laplacian_k_independence.tex` — LaTeX source
- `independent_check_k_independence.py` — exact-rational verifier (`fractions.Fraction`, no `os` import, no file writes)
- `independent_screen_n7.c` — optional C99 double-precision screening helper for n=7
- `WeightedLaplacianKIndependence.lean` — Lean 4.35.0 certificate (16 scalar algebra lemmas, pure `Init`, no `sorry`)
- `SHA256SUMS` — SHA-256 checksums for all files above

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B independent_check_k_independence.py
python3 -I -B -O independent_check_k_independence.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627132
