# Run Record — Version 1.0.1

Date: 2027-01-01  
Paper: Pure-octic truncation and block constancy modulo 3^(27)  
Verifier: `verification/verify_mod7625597484987_octic.py`  
Environment: Python 3 standard library only (`fractions`, `math`, `sys`), zero floating-point operations.

## Commands and Results

- Standard mode: `python3 -I -B verification/verify_mod7625597484987_octic.py`
  - Exit code: `0`
  - Summary: `ALL CHECKS PASSED: 61/61`
  - Stdout SHA-256: `8c095cd8c0f643f15797750180ea8a67c0fcfa7fcf26c8135d15b5b51b2f245d`
- Optimized mode: `python3 -I -B -O verification/verify_mod7625597484987_octic.py`
  - Exit code: `0`
  - Diff vs. standard mode: `0` bytes
- Negative control 1 (mutate `T_27` expected value by +1): `python3 -I -B verification/verify_mod7625597484987_octic.py --negative 1`
  - Exit code: `1` (`CHECKS FAILED: 1 failed, 60 passed`)
- Negative control 2 (mutate `c_8` expected value by +1): `python3 -I -B verification/verify_mod7625597484987_octic.py --negative 2`
  - Exit code: `1` (`CHECKS FAILED: 1 failed, 60 passed`)
- Negative control 3 (mutate tower `m = 14` expected value by +1): `python3 -I -B verification/verify_mod7625597484987_octic.py --negative 3`
  - Exit code: `1` (`CHECKS FAILED: 1 failed, 60 passed`)
- Unknown argument rejection: `python3 -I -B verification/verify_mod7625597484987_octic.py --bogus xyz`
  - Exit code: `2` (`ERROR: unknown argument: --bogus`)

## Scope Notes

- Divisibility guards `27 | T_k` (`2 <= k <= 120`) and `27 | (y_k - gamma_k)` (`0 <= k <= 120`) are explicitly asserted.
- Block constancy `P_B(rB) = P_B(0)(1 + 5*3^29*(r + r^2) + O(3^49))` is checked directly modulo `3^34` for `r = 1, 2`.
- Base block `k = 366, 367, 368` is verified directly by Hensel inversion (`k <= 368`) without `eval_yk_fast`.
- Twin repunit tower entries (`m = 4..15`) are conditional outputs of `eval_yk_fast`; level `m = 15` vanishes trivially modulo `3^27`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25869072
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 139183 bytes, SHA-256 8b4bca3735496bbee36526d92bd40a124577ca512cc1053ce08bf6dfbb411a90. SHA256SUMS lists the deposited bytes.
