# Changelog

## 1.0.1 — 2026-12-15
- Sharpened the common nilpotency-class bound in the normal-stabilizer proof sketch (Appendix A) from `D = b + b^2` to `c_0 = 2b - 1` (`b = ceil(1/tau) - 1 >= 1`) via Engel's theorem on a maximal abelian ideal `A` of the rational Mal'cev Lie algebra `L` (`gamma_m(L) <= A`, hence `gamma_{2m}(L) = 0`), with explicit treatment of the lower central series convention (`gamma_1 = L`), the trivial quotient (`Q_J = 1`), the `m = 1` abelian case, Baker–Campbell–Hausdorff transfer back to `Q_J`, and the scope boundary separating nilpotent quotients/lattices from virtually nilpotent quotients as a whole.
- Added standalone exact-integer verifier `verification/verify_nilpotent_class.py` (standard library only, zero asserts, zero floats, zero true division, zero dynamic evaluation).
- Updated author metadata block, institutional URLs, and keyword metadata.

## 1.0.0 — 2026-12-09
- First public release (`doi:10.5281/zenodo.24942177`).
