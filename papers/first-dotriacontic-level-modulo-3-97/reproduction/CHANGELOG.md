# Changelog

## 1.0.1 — 2026-12-25
- Fixed `c_31` unit statement in Section 1: replaced erroneous `u_243 = 10` with `u_81 = 10` (`M_D = 3^94` determines `c_31` only modulo `3^(94-90) = 81`); exact rational unit `u_243(c_31) = 172` is stated separately and verified in the script.
- Added explicit unit checks for `c_28` (`u_243 = 128`), `c_29` (`u_243 = 17`), `c_30` (`u_243 = 235`), `c_31` (`u_81 = 10`, exact rational `u_243 = 172`), and upgraded `c_32` unit check to `u_81 = 67`.
- Added explicit definitions of the coupled Hensel system for `S(sigma)`, `Q(sigma)`, `Q_N(sigma)`, `gamma(sigma)`, `y(sigma)`, `d(sigma)`, `Q_3(sigma) = sigma^2 + 2 sigma^3 + 2 sigma^4 (mod 3)`, and the `B_20` block-engine symbols `P_0(B), S_1(B), e_2(B)`.
- Replaced self-comparison in the verifier truncation checks with direct comparison against `d_exact = ((y_k - gamma_k) mod M_Y) // 27`, and explicitly scoped frozen closures and the third period-27 cluster `[118, 119]` to the tested window `0 <= k <= 119`.
- Qualified `T_98 = q_98 = 0` as modulus-truncation zeros forced by the `3^(k-1)` factor, and added strict CLI validation (invalid args exit `2`).
- Updated `CITATION.cff` (`type: article`, topical `keywords`, version `1.0.1`), `README.md` / `RUN_RECORD.md` (exact `paper/main.pdf` size `307,748` bytes, `PASSED=77 FAILED=0`, stdout SHA-256 `e9eb618e10c7fe6697cfe95f6a69ec243157997873f82c03c5414d8aa3694366`), Zhao/Rosen citation scope + Legendre formula note, `pdfkeywords`, `transoperability.org`, and removed `\nolinkurl` on Page 1.

## 1.0.0 — 2026-12-22
- Certified the first dotriacontic level (`m <= 32`) modulo `3^97` (`M_D = 3^94`) under the locked `B_20 = 3^20` block engine.
- Showed `Q_3(sigma)^32 mod 3` activates with `20/56` support across three period-27 clusters, `Q_81(sigma)^31 mod 81` lifts to `55/58`, and `m = 28, 29, 30` remain frozen at `64/64`, `62/62`, `60/60`.
