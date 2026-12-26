# Changelog

## Version 1.0.1 (2026-12-20)
- Added Theorem 3 giving a self-contained proof of the sharp global third-moment width cap `v(1 - v/(LR)) <= 1/16` (and `D^3/16` for interval length `D`), exact deficit identity `(L - 1/2)^2/4 + (v - LR/2)^2/(LR)`, MAD-equality locus (`L = R` or `v = LR`), and unique peak witness `(L, d, v) = (1/2, 1/3, 1/8)` (`mu_3 = +/-1/32`, width `1/16 > 1/17`), bypassing the invalid hybrid interpretation in [16].
- Explicitly stated full-domain coverage pairing Theorem 1 (`v < v_2pt,R`) with the complementary boundary branch `v >= v_2pt,R`.
- Extended `verify_mmv_stieltjes_split.py` with 4 new exact rational checks covering all 380 `(L, v)` sharp-cap grid pairs and the peak/mirror witnesses (`22/22` pass in `-I -B` and `-I -B -O` modes; `--negative` exits `2` with `12` failures).
- Placed Figure 1 after Table 1 (`[ht]`) for clean single-column A4 flow.

## Version 1.0.0 (2026-12-20)
- Replaced the linear cap in the affine Cauchy-Schwarz split envelope with the exact two-moment Stieltjes-Markov-Krein upper bound on `[0, R]`.
- Proved exact global optimality via three-point primal attainment `{-y, x*(y), R}`, derivative factorization yielding the convex quadratic `Q(y) = (2R-d)y^2 + R(R-2d)y + R(v-Rd) = 0`, and piecewise-quadratic dual certificates at interior extrema.
- Certified all 1,230 feasible grid points (2,460 one-sided problems), 30/30 left and 30/30 right two-point boundary sharpnesses, 1,206/1,230 strict wins over `W_cs` (24 ties, 0 losses), and exact lower-wall collapse `W_st = 0`.
