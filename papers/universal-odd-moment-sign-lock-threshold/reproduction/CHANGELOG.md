# Changelog

## Version 1.0.1 (22 December 2026)
- Post-release review revision correcting Corollary 1's variance-branch inequality from `v_min(L,d) >= L*d/4` to `v_min(L,d) >= R*d/4`.
- Clarified in the Abstract and Section 3 that the `287/287` grid checks orient each case so the locked side is the smaller endpoint (`d > R` and reflected `d > L`), with equality on all `47/47` checks at `v` equal to the two-point variance of the locked side.
- Updated Page 1 author/version metadata (`Version 1.0.1`, full ORCID URL, `Previous public version DOI: doi:10.5281/zenodo.25515354`), structured Section 4 into the four-part Open Questions format, and harmonized Acknowledgements and `Use of AI tools.`.
- No theorem formula, table entry, figure, or verifier file changed.

## Version 1.0.0 (22 December 2026)
- Initial release proving the Universal Odd-Moment Sign-Lock and Exact Two-Point Attainment Theorem: for every integer `k >= 1`, centered distributions on `[-L, R]` (`L + R = 1`) with mean absolute deviation `d = 2 R x` satisfy `E[Y^(2k+1)] <= J_{2k+1}(R, d) = R^(2k+1) * x * (1 - (x / (1 - x))^(2k))`.
- Proved that the sign-lock threshold `d_k^*(R) = R` is independent of `k` and universally sharp across all `k >= 1`, with exact simultaneous two-point attainment whenever `L >= d R / (2R - d)`.
- Proved for `k = 1` that `U_kc(L, d, v) <= J_3(R, d)` across all `287` eligible `(L, d, v)` triples on the `1,230`-point benchmark grid, with exact equality at `v = R^2 d / (2R - d)` (`47` boundary triples).
- Verified with pure exact rational arithmetic (`verify_odd_sign_lock.py`, `PASSED=11 FAILED=0`, imports `fractions` and `sys` only).
