# Changelog

## 1.0.0 — 2026-12-19

- Initial release candidate resolving the left-clipped dual handoff equivalence across `(L, d, v) in Q^3`.
- Proved exact polynomial identities linking `Q(-L)` and `D - S_L^2`, the closed-form handoff variance `v_handoff(L, d) = (C_0 - S_L^2)/K`, the `d`-independent contact deviation `y_2*(L) = L(1+L)/(1-L)`, and the one-third exclusion barrier `L < 1/3`.
- Added pure exact-rational verifier `verify_mmv_handoff.py` (7/7 checks passed, 1,230/1,230 sweep points, 30/30 exact handoff pairs, zero floats, zero asserts, identical normal and `-O` outputs).
- Generated two-panel vector figure `fig1_handoff_curve.pdf` and compiled two-page A4 manuscript with zero warnings and zero errors.
