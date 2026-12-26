# Changelog

## 1.0.1 (2026-12-25)
- Fixed CRITICAL `c_20` unit label: replaced erroneous `u_9 = u_27 = 8` with `u_9 = 8` (and explicitly noted exact rational `u_27 = 26`, undetermined modulo `3^60`) across Abstract, Theorem 1, Open Question 1, and verifier.
- Replaced self-checking `c20_u27` test with exact rational unit extraction (`c20_u9_exact = 8`, `c20_u27_exact = 26`) plus `c18/c19/c21/c22` exact unit checks, `T_div_27_all_k_2_to_119`, and `Q27_20_preview_summary` (76 total checks).
- Added strict CLI parsing (`--mutate 1`, `2`, `3`, `--negative` exiting `1`, invalid arguments exiting `2`).
- Added explicit monic quartic Hensel factorization, `Q(sigma)`, `Q_N(sigma)`, and `P_B^direct` definitions; completed Legendre valuation proof of Theorem 1 with `v_3(c_m) >= 3m - 3`; qualified `k = 64, 65` zeros in Table 1 and `m = 51` in Table 2 as modulus artifacts; scoped `B = 3^14` as external precomputation; narrowed Gessel (2016) and Rosen (2013) attributions; replaced Open Question 1 with the `Q_27^20` mod 27 preview; unified metadata URL (`transoperability.com`) and date (`2026-12-25`).

## 1.0.0 (2026-12-21)
- Initial release establishing the 2nd-level exact icosic (`m = 20`) closure modulo `3^63 = 1144561273430837494885949696427`.
- Enumerated the 38 nonzero terms and 4 interior zeros `{48, 54, 56, 64}` of `Q_9(sigma)^20 mod 9`.
- Certified the exact `B = 3^13` quadratic ceiling (`P_B^direct - P_B^quad == 2 * 3^65 mod 3^66`), base block `m = 122` lift over `3^62`, and twin repunit tower transition `48 <= m <= 51`.
