# Changelog

## 1.0.0 — 2026-12-19
- Initial release lifting the odd-cycle Luce-mixture Laurent tower perturbation analysis from modulus `3^13 = 1594323` to `3^14 = 4782969`.
- Activated `T_13 = 1594323` and `T_14 = 3188646` (v_3 = 13); confirmed `T_15, T_16, T_17 == 0 (mod 4782969)` (v_3 = 14, 16, 18).
- Lifted the quartic perturbation coefficient from `+2 * 19683 (mod 3)` to `+5 * 19683 (mod 9)` (0/120 mismatches; old mod-3 value 2 yields 35/120 mismatches starting at k=8).
- Cracked the five-time-vanishing `d_3 = 1` branch (`q' = 81t + 46`) at `t mod 9 in {1, 2, 3}` (v_3 = 13) while `q' = 46 (k = 100969)` survives a sixth consecutive lift (v_3 >= 14).
- Extended the excess-5 valuation cascade to eight levels across `d_3 = 2` sub-branches `q' = 243t + 154` and `q' = 243t + 235` (`t not equiv 0 mod 3`, up to `k = 9548809`).
- Added standalone read-only verifier (`66/66 PASS`, `DIFF=0`).
