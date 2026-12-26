# Global Minimum Edge Counts and Monotone Cyclomatic-Excess Collapse for Non-Monotone Uniform Blow-Up Defect Ratios

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ | https://www.transoperability.org/
Predecessor paper (concept DOI): 10.5281/zenodo.24763403

## Summary

This package proves the exact closed-form formula for the minimum edge count `e_min(c)` over all finite simple loopless connected `C_4`-free graphs with uniform two-valued blow-up weights `k in {1, c}^V` (`c >= 3`) whose defect ratio `R(a)` is globally strictly U-shaped on `Z_{>= 2}` with unique minimum `a_hat = 3`:

- `c = 3`: `e_min = 16` (`n_min = 14`, `beta_1^min = 3`)
- `c = 4`: `e_min = 13` (`n_min = 12`, `beta_1^min = 2`) — strictly improving the prior `14`-edge witness via two non-isomorphic graphs `G_{12,13}^{(4,a)}` and `G_{12,13}^{(4,b)}`
- `c = 5`: `e_min = 11` (`n_min = 11`, `beta_1^min = 1`)
- `c = 6`: `e_min = 10` (`n_min = 10`, `beta_1^min = 1`)
- `c >= 7`: `e_min(c) = n_min(c) - 1` (`beta_1^min = 0`, trees)

## Contents

- `main.tex`: LaTeX manuscript source.
- `main.pdf`: Compiled A4 PDF (typeset with `pdflatex`).
- `verify_h116.py`: Pure-integer/rational verification script (zero `assert` statements, zero `float` calls).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksums of the package files.

## Reproduction

```bash
python3 -I -S -B verify_h116.py
python3 -I -B -O verify_h116.py
```

Both modes produce byte-identical output ending with `checks=18 errors=0` and `STATUS=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445742
