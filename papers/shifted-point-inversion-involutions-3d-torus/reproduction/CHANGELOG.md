# Changelog

## 1.0.2 (2026-12-22)
Changes from version 1.0.1 (`doi:10.5281/zenodo.25507152`):
- **Scale-invariant Davis–Kahan bound**: Removed the spurious `||v||^2` factor from Theorem 2 and `evidence/verify.py`, enforcing `8||Lv - mu*v||_2^2 < gamma0^2 * dmin(v)^2`. Regenerated all integer witnesses at scale `10^16` with exact Rayleigh quotients `mu = v^T L v / v^T v`.
- **Scope and comparison corrections**: Retitled the paper and revised the abstract, Section 1, Section 2, and Theorem 2 to refer specifically to the two half-period shifts (`sigma_(floor(m/2),0)` and `sigma_(0,floor(k/2))`), removing the overbroad "record" and "refuting combined >15/191" claims. Added exact verification of non-half-period shifts `(4,3):(3,1)`, `(5,3):(0,0)`, `(5,4):(0,1)`, and `(6,3):(5,2)` certifying `18/191 > 15/191` (including `5/59` on `(5,4)` for `sigma_(0,1)`).
- **Exact all-mode counts**: Added exhaustive exact `LDL^T` inertia, scale-invariant Davis–Kahan, and 3D octahedron Morse verification across all 191 nonconstant modes for both half-period shifts (382 modes total) in `evidence/verify.py` and `witnesses/shifted_inversion_3d_all_modes.json`, certifying exact counts `8/191 [1,3,1,3]` and `14/191 [3,4,4,3]`.
- Added the definition of the weights and of the Morse vector; corrected the DOIs of the two earlier papers.

## 1.0.1 (2026-12-22)
Changes from version 1.0.0 (`doi:10.5281/zenodo.25395743`):
- Distinguished `beta(Q) = (1,1,1,1)` from `beta(F2) = (1,3,3,1)` with `beta_3(Q) = beta_3(F2) = 1`.
- Stated the exact parity condition for translation-conjugacy of `sigma_(s_i,s_j)` to `sigma_(0,0)`.

## 1.0.0 (2026-12-21)
- Initial public release.
