# Changelog

## Version 1.0.0 (20 December 2026)
- Initial release deriving the exact closed-form piecewise-quartic dual slack `Psi_4(t) - t^4` for the asymmetric three-point law `{-a, x, M}` under fixed `(1, 0, d, v, gamma)`.
- Proved exact `(a + x)` cancellation yielding `r = a^2(2M + x + 3a)/D`, `B = Mx^2(2M + x + 3a)/D`, and `C = r - M - 2x - 2a`.
- Gave an elementary one-line concavity proof that `Psi_4(t) >= t^4` holds globally on `[-M, M]` iff `D > 0`.
- Proved the exact primal boundary: `Y` maximizes `E[X^4]` over `P(M, d, v, gamma)` iff `D >= 0` (unique for `D > 0`, singleton fiber at `D = 0`, feasible four-atom improvement for `D < 0`).
- Verified an exact same-moment four-atom competitor at `(M, a, x) = (1, 3/10, 49/100)` increasing `E[X^4]` by `164332443987/298100000000000 > 0` while `Psi_4(0) = -7325451/1000000 < 0`.
