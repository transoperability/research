# Changelog

## 1.0.0 (2026-12-16)
- Fixed missing leading minus signs in the step-2 proof formulas $q_1 = -i(a+x)(b-y)/w_1$ and $q_3 = -i(a-x)(b+y)/w_3$ on Page 3 (Proof of Theorem 1), resolving the peer-review `REVISE_REQUIRED` audit item.
- Extended `evidence/verify.py` to explicitly verify all step-2 ($q_0,\dots,q_3$) and step-3 ($r_0,\dots,r_3$) complex vertex formulas against `pedal_poly_2d` across all 37 two-dimensional cases.

## 1.0.0-rc1 (2026-12-16)
- Relaxed equal-half-width hypercube assumption $C_d=[-1,1]^d$ to arbitrary anisotropic orthotopes $R(\mathbf{a})=\prod_{i=1}^d[-a_i,a_i]$.
- Proved Theorem 1 (universal rectangle similarity and exact $Q_{a,b}(z)$ complex vertex law in $d=2$) and Corollary 2 (focal rectangular hyperbola homothety locus $x^2-y^2=a^2-b^2$).
- Proved Theorem 3 (arbitrary-dimension $P=0$ log-palindromic similarity criterion for $D_0^2$, universal homothety of $D_0^4$, and off-center $P=(t,0,\dots,0)$ frustum splitting).
- Added pure standard-library exact rational verifier `evidence/verify.py` (`37/37` 2D, `7/7` centered $d=2..5$, `4/4` 3D off-center, positive/negative/sharpness controls).
