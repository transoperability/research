# Changelog

## Version 1.0.1 (20 December 2026)
- Replaced Theorem 2 conclusion with the exact primal boundary characterization: a strictly positive zero-mean law on `{-a, x, M}` maximizes every objective in the convex-derivative cone over the fixed four-moment fiber if and only if `D = 2a^2 - M(x - a) >= 0` (unique for `D > 0` in the strict cone, singleton fiber at `D = 0`, strictly improvable by a feasible four-atom perturbation for `D < 0`).
- Case 2 (`x <= s < M`, including `s = x`): replaced the `H_+(s) > 0, H_+'(s) > 0` argument with the elementary identity `(M - s)(t - x) - (M - x)(t - s) = (s - x)(M - t) >= 0`.
- Case 3 (`a < s < x`): replaced finite-grid inference with the explicit full-interval Hermite interpolant `Psi_s(t) = (t - s)^2 + K(t - x)^2(M - t)` and `Psi_s(-u) = (u - a)^2(B + Ku)`.
- `D = 0`: added the exact singleton moment fiber proof transferring the skewness majorant slack `(t - x)^2(M - t)` and `(u - a)^2(M + 2x + 2a + u)` from companion working manuscript H88.
- `D < 0`: added the implicit-function-theorem perturbation argument for `g(u) = u^3` (`Psi_3(0) = -64827/19750 < 0`) and an exact rational four-atom competitor at `(M, a, x) = (1, 3/10, 49/100)` with `y = 1435229/2981000`, `p_0 = 760173/21600196450`, and exact gain `2m(b^2 - a^2) = 124407/500000000 > 0`.
- Updated Figure 1(a) to distinguish the open nonsingular Hermite certificate region (`D > 0`) from the closed primal universality region (`D >= 0`), and refined Remark 5 scope wording.

## Version 1.0.0 (20 December 2026)
- Initial release establishing the determinant factorization `det A = 2(M - x)^2(a + x)D(M, a, x)`, closed-form `Phi_M`, super-critical witness `(3, 1, 3/2)`, and hinge dual failure witness `(1, 3/10, 49/100)`.
