# The Weighted Second-Difference Vanishing-Functional Lemma and Two-Block Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID `0009-0007-6512-3326`)  
**Version:** 1.0.0  
**Placeholder DOI:** `10.5281/zenodo.25467555`

## Contents

- `main.pdf`: Compiled manuscript (6 pages, 437233 bytes, SHA-256 `cdca9970e3ac2eb3e79724e43e7f9fa732051422090c736d797b3e9bf4b95578`).
- `main.tex`: LaTeX source for `main.pdf`.
- `fig_weighted_diff.pdf`: Two-panel vector figure (two-block single-lift coverage and certified heights against $\lfloor Q/2 \rfloor$).
- `verify_weighted_diff.py`: Pure standard-library exact-rational verifier (`fractions.Fraction`, `sys` only; zero floats, zero `assert` statements; SHA-256 `73154923cd58ad47116654d1b97204cabab914e853f090e653e596b06d39f2bc`).
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Exact build and verification transcript.
- `SHA256SUMS.txt`: Cryptographic checksums for all files in this archive.

## Reproducing the Exact Rational Verification

```bash
python3 -I -S -B verify_weighted_diff.py
python3 -I -S -B -O verify_weighted_diff.py
python3 -I -S -B verify_weighted_diff.py --negative
```

Both normal and `-O` runs exit with code `0` and emit byte-identical stdout (SHA-256 `61edb30df601797efde8f090f7ce201ec59d649825fbb6df83a9f3b3b0a6db86`), auditing 36 weighted second-difference identities, 385 two-block single-lift certificates (`200` with `q1 >= 2c` and `185` with `q1 < 2c`), and 16 all-composite Case-B certificates (`401` full-rank certificates total, zero exceptions). The `--negative` falsification control exits with code `2`, confirming the `s = 2` even-weight parity collapse on `p = (4, 4)`, `q = (2, 7)`, `u = (2, 2)`, `v = (1, 2)` (`rank = 3 < 4`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467555
