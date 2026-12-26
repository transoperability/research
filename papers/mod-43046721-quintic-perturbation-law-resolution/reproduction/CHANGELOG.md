# Changelog

## 1.0.0 — 2026-12-19
- Established the mod-43,046,721 (`3^16`) quintic perturbation law (first active quintic term `+2 * 3^15 * Q_3^5 * gamma^(-9)`), verified `0/120` mismatches against direct Hensel extraction (`47/120` mismatches without quintic, first at `k = 10`).
- Proved the one-line excess-5 quintic cancellation theorem `t_5(9r + 7) == 0 (mod 3)` for all `r >= 0` (verified `0/200` nonzero for `0 <= r < 200`).
- Added checkpointed unit-factorial Granville-Lucas evaluation (`STEP = 59049`) with lifted inverse-power helpers `ginv5_mod2187`, `ginv7_mod81`, and `ginv9_mod3`.
- Resolved all 21 blocks left open at `3^15` in `0 <= t < 27` at exact valuation `v_3 = 15`, including `q' = 46` (`k = 100,969`, `y_100969 == 2 * 14,348,907 (mod 43,046,721)`).
- Packaged 3-page A4 preprint PDF, vector figure, and standalone read-only `50/50 PASS` verifier.
