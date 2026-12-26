# Changelog

## 1.0.0 (2026-12-22)
- Formulated and proved the shifted C24 quartet index law `idx0 = mk/2` for even-width `C12` half-twisted toroidal grids in the fiber-dominated regime.
- Added 12 pure-integer witnesses (`vec_scale = 10^12`) across `(4,3)`, `(4,4)`, and `(6,3)` at `wz_base = 100000000` with non-overlapping integer inertia separators.
- Added pure-stdlib verifier `evidence/verify.py` checking AST constraints, scaled `LDL^T` inertia (`S = 2^120`), exact rational Rayleigh residuals, horizontal dominance (`E_y/E_x < 10^-6`), negative controls, and 3D cubical lower-star link Morse counts `(1,3,3,1)` for both `v` and `-v`.
- Included exploratory confirmation table for `(6,4)`, `(6,5)`, `(8,3)`, `(8,4)`, and `(10,3)`.
