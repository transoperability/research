# Changelog

## 1.0.0 (2026-12-19)
- Initial release proving the exact AM-GM tangent upper bound `S_lin(R,d,v) = (D_ir + R^4)/(2R^2)` with peak `35/27 R^2 < 4/3 R^2` at `u = 1/3`.
- Derived the closed-form rational secant lower root `v_sec(R,d)` strictly below `v_edge(R,d)` via concavity of `P_edge`.
- Proved strict dominance over both prior variance-independent bounds (`2R^2` and `U(u)R^2`) and asymptotic exactness of `g_kc^lin` as `v -> (v_2pt^R)^-`.
- Added strict pure-`Fraction` verifier `verify_mmv_tangent_secant.py` (`14/14 ALL_CHECKS_PASSED`, `DIFF_BYTES=0`, `AST_COUNTS=0`) and 2-panel vector figure `tangent_secant.pdf`.
