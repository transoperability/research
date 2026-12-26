# Changelog

## 1.0.0 (2026-12-19)
- Initial release.
- Proved exact elimination of `a` and `b` reducing `F(r, a, b, t) = 0` to the monic quartic `Q(X, t) = X^4 + (4t - 20)X^3 + (2t^2 + 16t + 4)X^2 - 4t^2(t+1)X + t^4 = 0` (`X = r^2`).
- Proved exact 4-line triangular Hensel factorization `Q(X, t) = Q0(X, t) * Q1(X, t)` over `Z[1/2][[t]]` dividing solely by `4 = 2^2`.
- Proved all-order `Z[1/2]`-integrality of `P(t), R(t), rho(t) = -r(t)*rbar(t), r^(a)(t), c^(a)(t) = P(t)/2, S(t) = 6*r^(b)(t)^2` (strictly superseding earlier linear 3-adic lower bounds on `r_k^(a)` for all `k >= 5`, and holding for every odd prime `p >= 3` and every `k >= 0`).
- Derived one-line denominator corollary: `r_k^(b) in Z[1/6]` and `3^k * r_k^(b) in Z[1/2]` for all `k >= 0`.
- Added read-only exact verifier `verification/verify_hensel_half.py` (`461/461` checks, 4-way clean-room verified).
