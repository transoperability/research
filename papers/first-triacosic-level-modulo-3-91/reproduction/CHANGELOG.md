# Changelog

## 1.0.1 — 2026-12-22
- Following post-release review, clarified the truncation wording in Theorem 1 (and aligned the Abstract) to match the verifier's `build_d(m_max)` checks exactly: `m <= 29` (omitting `m = 30`; `c_31 = c_32 = 0`) gives 42/120, `m <= 28` (omitting `m = 29, 30`) gives 62/120, and `m <= 27` (omitting `m = 28, 29, 30`) gives 63/120.
- No verifier code or numerical results changed.

## 1.0.0 — 2026-12-22
- Initial release opening the triacosic regime (`m <= 30`) modulo `M_Y = 3^91` (`M_D = 3^88`).
- Activated `c_30 = 3^87` and the Frobenius-cube skeleton `Q_3(sigma)^30 mod 3` (`8/58` on `[60,117]`, split `(8,0,0)`), producing exact balanced `42/120` truncation mismatches on `[60,119]` (`(14,14,14)`, all `v_3 = 87`).
- Lifted `Q_27(sigma)^29` to `Q_81(sigma)^29 mod 81`, closing all 8 remaining gaps `{66,73,76,80,83,94,98,101}` at `v_3 = 3` for full contiguous closure `61/61` on `[58,118]` (`(20,21,20)`, `(15,13,25,8)`).
- Lifted `Q_729(sigma)^28` to `Q_2187(sigma)^28 mod 2187`, skipping `v_3 = 5` and adding `k = 117` at `v_3 = 6` (`62/62` on `[56,117]`, `(21,20,21)`, `(9,9,34,5,4,0,1)`).
- Confirmed locked `B_19 = 3^19` engine exactness (`defect == 0 mod 3^91, 3^94`, `2*3^94 mod 3^95`).
- Added standalone pure-stdlib verifier (`174/174` checks, dual-mode identical, `3/3` mutations rejected).
