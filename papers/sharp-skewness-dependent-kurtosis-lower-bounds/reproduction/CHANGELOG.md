# Changelog

## Version 1.0.2 (January 1, 2027) — Post-release review revision
- Theorem 1: clarified equality characterization at the boundary $p_0 = 0$ (unique minimizer $\mu^\star$ supported on $\{-a,0,x\}$, two-point on $\{-a,x\}$ when $p_0 = 0$).
- Corollary 1 (universal validity): extended hypothesis from $v > d^2$ to $v \ge d^2$, recording the symmetric two-point equality case $X = \pm d$ at $v = d^2$.
- Corollary 2 (bounded-support compatibility): explicitly defined $\mathcal{M}_{[-M,M]}(d,v,\gamma)$, scoped to hypothesis (1), and added a short proof.
- Section 6 (Limitations and Scope): added the tightness and lower-semicontinuity argument proving the strict gap over Pearson's bound for every realizable triple outside (1), and cited the companion outer-regime record (doi:10.5281/zenodo.25467104).
- Figure 1 caption (b): changed "vanishing strictly at" to "vanishing exactly on".
- Updated the AI-use disclosure to the standard verbatim paragraph before References.
- `verify_kurt_lower.py`: updated `--negative` to include `SUMMARY` and return exit code 3 if main checks fail during a negative control run.

## Version 1.0.1 (2027-01-01)
- Clarified boundary wording in the abstract: the dual slack zero set is `{-a, 0, x}`, while the unique minimizer is two-point on `{-a, x}` at the boundary `p_0 = 0`.
- Added Corollary `cor:universal` proving `Kurt(X) >= v/d^2 + (3/4) S^2` universally for all zero-mean laws with finite fourth moment and `v > d^2` (via Pearson's inequality outside the three-point regime).
- Updated the Section 4 out-of-regime benchmark `(27/20, 9/4, 27/8)` to invoke Corollary `cor:universal` instead of Theorem 1, displayed its explicit `7/3` law `{-1, 3/2, 3}` with weights `{27/40, 1/5, 1/8}`, and clarified that `p_0 >= 0` is required for sharpness and strict improvement over Pearson rather than validity.
- Added the excess-kurtosis convention note for Klaassen-Mokveld-van Es (2000) in the Introduction, defined `d` as mean absolute deviation about the mean at first appearance, and noted in Limitations that the sharp lower bound strictly exceeds `1 + S^2` in the complementary region `S^2 > 4(v - d^2)/d^2`.
- Made `verify_kurt_lower.py` fail closed (exit code `2`) on unknown CLI arguments and computed the `7/3` benchmark directly from its explicit three-point law.
- Standardized the author block, removed the p. 1 own-DOI line, and bumped package version to `1.0.1`.

## Version 1.0.0 (2026-12-20)
- Initial complete manuscript establishing the sharp global skewness-dependent kurtosis lower bound `Kurt(X) >= v/d^2 + (3/4) S^2` on all of `R` under `S^2 <= 4(v - d^2)/d^2`.
- Closed-form piecewise-quartic dual certificate, exact rational inverse map `(d, v, gamma) -> (a, x)`, unique three-point minimizer `{-a, 0, x}`, and exact comparison identity against Pearson's `1 + S^2`.
- Added exact rational verifier `verify_kurt_lower.py` (`fractions.Fraction`, dual-mode identical, negative control) and figure script `raw/make_fig1.py` (`pathlib.Path`).
