# Changelog

## Version 1.0.0 (2026-12-20)
- Initial complete manuscript establishing the exact global piecewise-quartic dual certificate for the outer-regime kurtosis minimizers `{-a, b, x}` (`0 < a < b < 3a`, `x = a(3a+b)/(b-a)`) on all of `R`.
- Closed-form dual coefficients (`beta = 2a(s_1+2a)^2 > 0`, `alpha_1 = -2a^2(s_1+4a) < 0`), exact quartic slack factorizations on all of `R`, strict improvement over Pearson's `1 + S^2`, and continuous merger into `{-a, 3a}` at `b -> 3a-`.
- Added pure stdlib exact rational verifier `verify_kurt_outer.py` (`fractions.Fraction`, dual-mode identical, negative control) and figure script `raw/make_fig1.py` (`pathlib.Path`).
