# Changelog

## 1.0.0 (2026-12-19)
Revision addressing review findings on `1.0.0`:
- **Theorem 1 proof, Step 2 (`EXACT_CAUCHY_SCHWARZ`), and Corollary 3:** Replaced the incorrect inequality `d < 2LR <= min(L, R)` with the exact support feasibility condition `d <= min(L, R)` (counterexample inside the sweep: `(1/5, 4/15, 16/225)` yields `mu - d = -1/15 < 0`). Added explicit `support_ok` flag to `EXACT_CAUCHY_SCHWARZ` in `verify_mmv_dispatcher.py` and reported the exact 27/3 split across the 30 `EXACT_CAUCHY_SCHWARZ` sweep points.
- **Theorem 1 statement:** Corrected the branch count from "eleven mutually exclusive classes" to "fourteen mutually exclusive classes" (`4 + 2 + 4 + 3 + 1 = 14`).
- Added unit check `BRANCH_CS_INFEAS_SUPPORT` and sweep assertion `CS_SUPPORT_SPLIT` (`19/19 PASSED`, `DIFF_BYTES=0`, `NEG_RC=2`).

## 1.0.0 (2026-12-19)
- Initial complete manuscript and exact rational dispatcher verifier covering the 1,230-point five-mean, six-MAD sweep.
