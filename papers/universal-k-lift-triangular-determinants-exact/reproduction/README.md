# Universal k-Lift and Triangular Determinants, the Exact Asymptotic Limit lim c*(r) = 1/4, and Exact Closed-Form Constants c*(4m) = 1/4 and c*(4m - 1) = m/(4m - 1) on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents

- `main.pdf`: Compiled 6-page manuscript (A4, PDF 1.5).
- `main.tex`: LaTeX source of the manuscript.
- `fig_asympquarter.pdf`: Two-panel vector figure illustrating the exact asymptotic sandwich and exact closed-form families `c*(4m) = 1/4` and `c*(4m - 1) = m/(4m - 1)` together with the two-regime all-Q determinant certificate at `r = 12, d = 3`.
- `verify_asympquarter.py`: Self-contained Python 3 standard-library (`fractions.Fraction`, `sys`) exact rational verifier with zero floats and zero `assert` statements.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Dual-mode and negative-control verification transcript.
- `SHA256SUMS.txt`: SHA-256 digests of the release files.

## Verification

Run the verifier in both standard and optimized isolated modes, plus the negative-control check:

```bash
python3 -I -S -B verify_asympquarter.py > run_norm.txt
python3 -I -S -B -O verify_asympquarter.py > run_opt.txt
cmp -s run_norm.txt run_opt.txt && echo "DUAL_MODE_IDENTICAL"
python3 -I -S -B verify_asympquarter.py --negative
```

The standard and `-O` runs exit with status `0` and identical stdout certifying all 1,011 audited checks (268 universal `k`-lift determinants, 709 universal `v = (d, ..., d)` triangular determinants, and 34 asymptotic sandwich & exact-family checks across `r in [7, 40]`). The `--negative` control exits with status `2` and certifies the exact extremal witnesses at `r in {7, 8, 11, 12}` (`c*(7) = 2/7`, `c*(8) = 1/4`, `c*(11) = 3/11`, `c*(12) = 1/4`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466828
