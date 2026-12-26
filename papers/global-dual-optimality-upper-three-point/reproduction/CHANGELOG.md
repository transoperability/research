# Changelog

## 1.0.1 — 20 December 2026
- Fixed degree/homogeneity typo in Theorem 2 item 2 and proof: replaced `2M^2 d(M-d)/(2M-d)^2` with `2M^3 d(M-d)/(2M-d)^2`.
- Fixed typo in Proof of Theorem 2: replaced `M-2a = 2M(M-d)/(2M-d)` with `M-a = 2M(M-d)/(2M-d)`.
- Added non-unit scaling seam witnesses (`M=2, d=4/5, v_0=1, gamma=3/2` in Table 1 and verifier; `M=3, d=2, v_0=9/2, gamma=27/4` in verifier).

## 1.0.0 — 20 December 2026
- Initial release proving global strong duality for the upper three-point skewness ceiling on `v_0(M,d) = M^2*d/(2*M-d) <= v < M*d`, attained uniquely on `{-a, 0, M}` with `a = 2*v/d - M` and `gamma_max = (2*v/d)*(M*d - v)`.
- Established exact seam continuity along both `v = v_0(M,d)` (triple junction at `(2M/3, M^2/2)`) and the lower two-point edge `p_3 = 0` on `{-a, x}`.
- Added pure-stdlib exact rational verifier (`verify_global_upper_ceiling.py`) and vector figure script (`raw/make_fig1.py`).
