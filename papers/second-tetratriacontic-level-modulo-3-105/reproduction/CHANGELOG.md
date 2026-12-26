# Changelog

## 1.0.1 (2026-12-25)

- Clarified the block defect attribution: renamed to `\delta_{22} := B_{22} S_1(B_{22}) - B_{22}^2 e_2(B_{22})` with exact 3-adic valuation 109 (read modulo `3^{112}`), so it vanishes modulo `3^{109}` and is independent of the lower-layer closure statements.
- Replaced the tautological `m <= 34` truncation check with a valuation proof in Theorem 1 (`v_3(c_m) = 3m - 3 + v_3(C_{m-1}) >= 102` for `m >= 35`) and a direct Hensel extraction comparison (`trunc_m34_vs_direct`) in the verifier.
- Added complete self-contained definitions for the quartic factorization `(u^2 + p_0 u + r_0)(u^2 - P u + R)` and all sequences `T_k, q_k, Q_M, \gamma, y, d, P_0, S_1, e_2`.
- Explicitly scoped empirical support and gap claims to the tested window `0 <= k <= 119` across the abstract, text, Table 1, and Figure 1.
- Extended the verifier from 90 to 103 exact checks (`u_{243}` checks for `m = 28..33`, full valuation count tuples for `m = 28..32`, `Q_{27}^{34}` full 52/52 check, and `trunc_m34_vs_direct`).
- Enforced strict CLI parsing (invalid arguments print usage to `stderr` and exit with code `2`).
- Added Concept DOI `10.5281/zenodo.25539431`, Hensel (1908) citation, explicit `p >= 5` scoping for Zhao (2008) and Rosen (2013), and comparison bases for `mod 9` vs `mod 3` and `mod 243` vs `mod 81`.
- Fixed a minor overfull line in the `m = 33` bullet so `pdflatex` compiles with zero warnings.
- Updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS`.

## 1.0.0 (2026-12-25)

- Initial reproduction archive (DOI `10.5281/zenodo.25539434`).
