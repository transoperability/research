# Changelog

## Version 1.0.0 (2026-12-20)
- Initial complete manuscript establishing the sharp global skewness-dependent kurtosis lower bound `Kurt(X) >= v/d^2 + (3/4) S^2` on all of `R` under `S^2 <= 4(v - d^2)/d^2`.
- Closed-form piecewise-quartic dual certificate, exact rational inverse map `(d, v, gamma) -> (a, x)`, unique three-point minimizer `{-a, 0, x}`, and exact comparison identity against Pearson's `1 + S^2`.
- Added exact rational verifier `verify_kurt_lower.py` (`fractions.Fraction`, dual-mode identical, negative control) and figure script `raw/make_fig1.py` (`pathlib.Path`).
