# Changelog

## 1.0.1 (January 2, 2027)
- Fixed critical definition error in Section 1 from post-release review: replaced the false identity `s_edge = (2R-d)v_edge/R` with `s_edge := sqrt(D_ir(R,d,v_edge)) = ((2R-d)sqrt(R^2+6Rd+d^2) - d(R+d))/2`, verified identically in `Q(u)[sqrt(1+6u+u^2)]`.
- Closed Theorem 1 proofs of `P'_edge(v_sec) < 0` and `v_newt < v_2pt^R` across the entire domain `u = d/R in (0, 2/3)` using the dimensionless substitution `w = v/R^2` and exact rational Bernstein control coefficients for `W_D > 0`, `Q_1 < 0`, and `Q_2 < 0` on `[0, 2/3]`.
- Added explicit sign justification `0 < 8R*v_edge - B < 4R(v + v_edge) - B` in Corollary 2 proof and clarified the defensive role of `min` in `sigma_ub` for non-feasible inputs `v <= v_newt`.
- Replaced the unquantified "cubic error contraction" phrase in the abstract with the explicit bracket-width bound `v_edge - v_rf < v_newt - v_rf`.
- Narrowed `ALGEBRA_CHORD_SLOPE` message in `verify_mmv_newton_secant.py` to match the midpoint check across 8 pairs, and added two exact algebraic/Bernstein checks (`ALGEBRA_FULL_DOMAIN_Q1_Q2`, `ALGEBRA_S_EDGE_IDENTITY`) bringing the suite to `16/16 ALL_CHECKS_PASSED`.
- Added DOIs for `Jung26g` (`10.5281/zenodo.25411188`) and `Jung26h` (`10.5281/zenodo.25410849`), and defined `k_u, k_a, k_l, k_ns` in Table 1 caption.
- Standardized cover author block, US date format, and removed the standalone own-DOI line from the cover (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 (December 19, 2026)
- Initial release establishing the two-sided Newton–Secant bracket and chord-slope edge gap.
