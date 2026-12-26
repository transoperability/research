# The Coupled Positive-Negative Second-Difference Lemma, Exact Congruence-Mirror Collisions, and Complementary Two-Block Strict-Floor Bounds on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID `0009-0007-6512-3326`)  
**Version:** 1.0.0  
**Placeholder DOI:** `10.5281/zenodo.25466867`

## Contents

- `main.pdf`: Compiled manuscript (6 pages, 441931 bytes, SHA-256 `809824f9771f60aa0fcb291b40dc6fb28fc6da3286b7082cff4420c423dac584`).
- `main.tex`: LaTeX source for `main.pdf`.
- `fig_coupled_diff.pdf`: Two-panel vector figure (complementary `q1 < 2c` structural decomposition and certified heights against floor(Q/2)).
- `verify_coupled_diff.py`: Pure standard-library exact-rational verifier (`fractions.Fraction`, `sys` only; zero floats, zero `assert` statements; SHA-256 `8ae713e09c031e576e1ba3d6089b37332b5cffe302544e2df80f3be78b43a6a3`).
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Exact build and verification transcript.
- `SHA256SUMS.txt`: Cryptographic checksums for all files in this archive.

## Reproducing the Exact Rational Verification

```bash
python3 -I -S -B verify_coupled_diff.py
python3 -I -S -B -O verify_coupled_diff.py
python3 -I -S -B verify_coupled_diff.py --negative
```

Both normal and `-O` runs exit with code `0` and emit byte-identical stdout (SHA-256 `94d0334941999502a3bbd509af0c5edae48c1284e0b64e8319020612450cbae6`), auditing 36 coupled second-difference identities, all 126 even-coprime instances, and all 394 complementary `q1 < 2c` partitions (`d in [4, 12]`, `2d < Q <= 2d + 15`, including 100 odd-S non-collinear coupled instances and 168 minimal `t = 1` shifts) with zero exceptions. The `--negative` falsification control exits with code `2`, confirming the odd-sum congruence-mirror collision on `p = (5, 5)`, `q = (5, 8)`, `u = (4, 5)`, `v = (1, 5)` (`col1 == col3` identically, `rank = 3 < 4`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466867
