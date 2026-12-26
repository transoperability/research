# Changelog

## Version 1.0.1 (20 December 2026)
- Solved Open Question 1 by adding Theorem 2 (exact upper-band envelope `h*(R^2 - a^2)` on `v_R <= v <= d/2`, uniquely attained on `{-a, 0, R}` with masses `(h/a, 1-h/a-h/R, h/R)`), closing all 626 previously open mirrored lower endpoints (`(v - hL)^2/h - hL^2`, 60/60 boundary contacts verified). Incorporates independent proof from `REVIEW-20261220-0200` (no priority claim; separate dual proof in DOI `10.5281/zenodo.25423677` v1.0.0 cited).
- Added Theorem 3 proving the variance boundary `{v_feas_min, d/2}` is the complete zero-width locus.
- Documented post-release duplicate-grid audit (`REVIEW-20261220-1000`): legacy 1,230-index sweep has 80 duplicates (1,150 distinct nodes, 30 zero-width; all 626 open-side nodes distinct).
- Added full-band replacement benchmark `[v_feas_min, d/2]` with 1,230 distinct nodes, 60 zero-width nodes, branch counts `(184, 439, 91, 516)`, and exact two-sided width `2*v*(1 - 2*v/d)` on all 516 both-above nodes.
- Extended `verify_mmv_twosided.py` (14/14 checks PASS, dual-mode identical, `--negative` exits 2).
- Included standalone manuscript PDF byte-identically inside the archive and refreshed `SHA256SUMS`.
