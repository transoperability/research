# Changelog

## Version 1.0.0 (2026-12-16)
- Proved exact 1D shifted-balance reduction (Theorem 1) across all w_1 >= 0, including the exact below-balance partial derivative and the boundary identity p_max - t_max = Delta_1.
- Proved infinite-slope corner exclusion for pure Pauli+EB mixtures (Theorem 2) and sharpened 1D interval lower bounds at (7/10, 3/20), (18/25, 3/20), and (3/4, 1/5).
- Proved upward-detuned (gamma_1 > gamma) hybrid dominance in intermediate damping gamma < gamma_c across five rational test points (Proposition 1).
- Verified all theorems and witnesses deterministically with `evidence/verify.py` (pure stdlib, zero floating-point operations).
