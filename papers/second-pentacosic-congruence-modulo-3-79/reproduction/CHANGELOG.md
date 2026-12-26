# Changelog

## 1.0.1 — 2026-12-24

- Removed the uncertified ten-level alternating-sequence phrase from the title and abstract; reported only the verifier-certified twin repunit coincidence at `m = 66` (`2*3^78 mod 3^79`) and vanishing at `m = 67`.
- Added explicit non-circular definitions for the quartic Hensel series `S(sigma)`, `T_k`, `q_k`, `Q(sigma)`, shift-lifting polynomial `F_B(x)` (`P_0(B)`, `S_1(B)`, `e_2(B)`), base block `m = 122` (`k = 366, 367, 368`), and fixed tower index formulas `k_1(m), k_2(m)`.
- Clarified source attribution (Granville 1997 Theorem 3 context, Rosen 2013, Koblitz 1984) and separated internal series definitions from cited literature.
- Narrowed Theorem 1 and abstract claims to the finite tested range `0 <= k < 120`, documented untruncated `Q_9(sigma)^25 mod 9` vanishing above degree `101`, recorded exact valuations `v_3(c_{25,26,27,28}) = 74, 77, 78, 81`, and noted the `v_3 = 5n - 1` engine-ceiling pattern in Open Question 3.
- Added Figure 1 caption note indicating that panel (b) plots the verifier-certified defect counts stored in `paper/generate_fig.py`.
- Upgraded the standalone verifier (`passed=99 failed=0 VERIFY_STATUS=PASS`) with quartic factorization residual checks, `S_defining_quadratic_exact`, `T_div27_all_k`, exact `c_{26..28}` valuations, untruncated `Q_9^25 mod 9` checks, `tower_m66_coincidence_2x3p78`, and strict CLI `--mutate {1,2,3}` (exit `1`) / unknown-argument rejection (exit `2`).
- Updated Page 1 author block with dual canonical URLs (`https://www.transoperability.com/` and `https://www.transoperability.org/`), Concept DOI `10.5281/zenodo.25542069`, previous version DOI `10.5281/zenodo.25542070`, and cleaned PDF keywords.

## 1.0.0 — 2026-12-21

- Certified the second level of the pentacosic window (`m = 25`) modulo `3^79` (`M_D = 3^76`).
- Documented exactness ceiling of `B = 3^16` (`defect = 2*3^79 mod 3^80`) and promoted to `B = 3^17 = 129140163` (`defect = 0 mod 3^80`).
- Verified `64/120` tetracosic truncation defects balanced `32+32` across `v_3 = 74` and `v_3 = 75`.
- Verified `Q_9(sigma)^25 mod 9` (`47/52` support on `[50,101]`, `5` gaps `{60,73,79,89,90}`).
