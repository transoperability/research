# Explicit Four-Orbit Determinant Certificates, Complete Resolution of the Shifted Divisibility Loci, and the Unconditional Case A Two-Block Diagonal Strict-Floor Theorem on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents

- `main.pdf`: 6-page compiled manuscript (A4, PDF 1.5).
- `main.tex`: LaTeX source for the manuscript.
- `fig_shiftedloci.pdf`: Two-panel vector figure (complete Case A exact Q-rank breakdown for d in [4, 10], and distribution of all 1,346 four-orbit determinant certificates for d in [4, 24]).
- `verify_shiftedloci.py`: Pure-rational Python standard-library verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff`: Citation metadata (`version: "1.0.0"`).
- `RUN_RECORD.txt`: Exact verification command log and output.
- `SHA256SUMS.txt`: SHA-256 checksums for all bundled files.

## Verification

Run the pure-rational verifier in both normal and optimized modes:

```bash
python3 -I -S -B verify_shiftedloci.py
python3 -I -S -B -O verify_shiftedloci.py
python3 -I -S -B verify_shiftedloci.py --negative
```

- Normal and optimized runs produce byte-identical stdout and exit with code 0.
- The `--negative` falsification control verifies rank drop at `t = 0` (`rank = 3 < 4`) vs. full rank 4 with exact four-orbit determinant `432` at `t = 1` for `(4, 4; 4, 7)` (`c = 4, S = 8`), exiting with code 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467498
