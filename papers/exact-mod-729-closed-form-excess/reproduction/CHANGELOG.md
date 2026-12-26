# Changelog

## 1.0.1 — 2026-12-21
- Post-release review fix in Theorem 3 (statement, proof, and abstract): corrected the flanking-index justification from the erroneous claim `v_3(gamma_{3m}) = v_3(gamma_{3m+2}) = 3` and `v_3(delta_tilde) >= 1` to the true statement `v_3(gamma_{3m}) = v_3(gamma_{3m+2}) = t >= 4`, so `y_{3m} == 27*delta_tilde_{3m}` and `y_{3m+2} == 27*delta_tilde_{3m+2} (mod 81)`.
- Qualified the `(3, >=6, 3)` and `(3, 5, 3)` outer-barrier triples as holding whenever `delta_tilde_{3m}, delta_tilde_{3m+2}` are units mod 3 (verified directly across all 31 blocks with `4 <= t <= 8` and `3m+2 <= 30000`), while keeping the proved middle-term results `v_3(y_{3m+1}) >= 6` at `t=5` and `v_3(y_{3m+1}) = 5` for all `t >= 6` unconditional.
- All other theorems, tables, figures, and the 97/97 exact verifier remain unchanged.

## 1.0.0 — 2026-12-19
- Initial exact mod-729 lift of the odd-cycle Luce-mixture Laurent tower.
- Proved `S_6 = -45291/16` vanishes mod 729, establishing degree-5 `P_27(sigma)` linearisation.
- Proved exact middle-term congruence `delta_tilde_{3m+1} == -9*b_{m-1} (mod 27)` for all `m == 5 (mod 9)`.
- Proved excess-5 cancellation to middle valuation `>= 6` at `m = 729*q' + 122` and permanent drop to middle valuation `5` for all `t >= 6` (first instance `m = 365`).
- Added standalone 97/97 pure-Python exact verifier and two-panel vector figure.
