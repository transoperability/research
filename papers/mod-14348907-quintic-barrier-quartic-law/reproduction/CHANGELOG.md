# Changelog

## 1.0.0 — 2026-12-19
- Initial release lifting the odd-cycle Luce-mixture Laurent tower perturbation analysis from modulus `3^14 = 4782969` to `3^15 = 14348907` (exact quintic barrier: `27^5 = 3^15 == 0 mod 3^15`).
- Activated `T_15 = 9565938 = 2*3^14` (v_3 = 14); confirmed `T_16, T_17, T_18 == 0 (mod 14348907)` (v_3 = 16, 18, 19).
- Lifted quartic coefficient from `+5*19683 (mod 9)` to `+23*19683 (mod 27)` (0/120 mismatches; old residue 5 gives 35/120 starting at k=8).
- Extended the excess-5 valuation cascade to nine levels with period-27 Lucas character laws on `d_3 = 1` (up to `k = 4706791`, `q' = 46` persists at `v_3 >= 15`) and `d_3 = 2` (up to `k = 9548809`).
- Added standalone read-only verifier (`59/59 PASS`, `DIFF=0`).
