# Linear and Quadratic Lists Below Capacity for Prime-Field Reed-Solomon Codes at Every Rate

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Version: 1.0.0 (2026-12-23)

## Contents

- `paper/main.tex`, `paper/main.pdf`: Full manuscript (byte-identical to the standalone PDF distributed alongside this archive).
- `code/verify_allrate_rs.py`: Read-only pure-integer Python 3.9+ verifier (stdlib only, no file writes) checking Theorems 1 and 2 and modular non-vanishing of `M(q, m)`.
- `code/verify_allrate_rs.c`: Read-only integer-only ISO C99 verifier performing exhaustive `p^2`-pair scans for Theorem 2 at `p = 53, 107, 131` and 508/508 modular non-vanishing checks.
- `code/check_theorem1_direct.py`: Standalone direct checker for Theorem 1 (constructs `g_a(X)` explicitly and verifies degree `< k`, agreement `ct`, and distinctness).
- `lean/AllRateRSListProof.lean`: Pure-`Init` Lean 4.35.0 formalization file (included for independent compilation; `lean` was not installed in the final packaging environment).
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 digests for all files in this archive (excluding `SHA256SUMS` itself).

## Reproduction Commands

```bash
python3 -I -B code/verify_allrate_rs.py
python3 -I -B code/check_theorem1_direct.py
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_allrate_rs.c -o /tmp/verify_allrate_rs && /tmp/verify_allrate_rs
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25550983

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25607314
