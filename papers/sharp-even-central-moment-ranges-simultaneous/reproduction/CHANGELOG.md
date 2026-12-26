# Changelog

## Version 1.0.0 (22 December 2026)
- Initial release proving the Sharp Even Central Moment Range Theorem for every integer `k >= 1` on `[-L, R]` (`L + R = 1`) under prescribed mean `L` and mean absolute deviation `d = E|Y| in (0, 2LR]`.
- Derived the exact simultaneous three-point maximum `(d/2)(L^(2k-1) + R^(2k-1))` and exact piecewise two-point minimum (`d^(2k)` for `d <= S := min(L, R)` and `(d/2)(S^(2k-1) + (dS/(2S-d))^(2k-1))` for `d > S`), recovering the feasible variance trapezoid boundaries at `k = 1` and collapsing to the unique two-point law at `d = 2LR`.
- Verified with pure exact rational arithmetic (`verify_even_moment_range.py`, `PASSED=8 FAILED=0`, imports `fractions` and `sys` only).
