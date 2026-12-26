# Changelog

## 1.1.0 (2026-12-25)
- Corrected two public-record statements from Version 1.0.0 (doi:10.5281/zenodo.25618939):
  1. Removed the false weighted-tree claim that T(3,2) gives the largest loss among all trees up to 10 vertices (4-vertex claw achieves 37/35 > 19/18).
  2. Replaced the literal-CDF wording for the S6 defense with the explicit compressed independent uniform two-trap measure mu*.
- Added exact classification of S3 and S6, strict-loss lower bounds for S4 and S5, large-star threshold m >= 20, certified finite-epsilon separation on T_{3,2}(epsilon) for epsilon < 11/2430, and universal k-trap partition guarantees (1/(k+1) for arbitrary reward measures; 19/42 for two-trap length rewards).
- Added exact rational verifier of record (check_two_trap_independent.py, 29/29) and renamed BoobyTrapTwoTraps.lean (18 integer-arithmetic lemmas only; not re-executed locally).
- Cited Rostami (arXiv:2612.38048v1), Lidbetter and Lin (doi:10.1287/opre.2024.1518), Barany, Edmonds, and Wolsey (1986), Perl and Schach (1981), and Version 1.0.0 (doi:10.5281/zenodo.25618939).
