# Changelog

## 1.0.2 — 2026-12-15
- Updated reference `[5]` (`\bibitem{zeng}`) and all in-text attributions from sole-author Zeng (SSRN) to the four-author August 2026 preprint by Z. Zeng, H. Liu, K. Ratnavelu, and S. H. Ong hosted on ResearchGate (`413600426`), explicitly noting that the cross-referenced SSRN record (`doi:10.2139/ssrn.7334758`) is marked `WITHDRAWN` and making no unverified priority claims.
- Explicitly separated local 16-row single-quadruple truth-table equivalence/irredundancy (`Proposition 2(a)`) from the finite small-instance `E(4)=5` (`n=4,5, k=4`) DPLL ablation (`Proposition 2(b)`).
- Aligned `paper/main.tex` with Paper Style v1.7.1 (removed `\hbadness`/`\vbadness`, `\usepackage[hidelinks]{hyperref}`) and updated `README.md`, `CITATION.cff`, and `RUN_RECORD.md` to `1.0.2`.

## 1.0.2 — 2026-12-13
- Added Proposition 2 establishing the exact 16-tuple signotope truth-table equivalence, irredundancy of all four forward indicator clauses on both the truth table and the `E(4)=5` (`n=5, k=4`) SAT/UNSAT ablation benchmark, and exact `n=33, k=7` four-set clause counts (`12*C(33,4)=491,040`).
- Added standalone integer-only verifier `witnesses/verify_es7_minimality_20261213.py` and cleaned `witnesses/verify_es7_20261201.py` to integer-only arithmetic with zero floats or divisions.
- Updated `paper/main.tex` to Paper Style v1.7.1 (`url` with `hyphens`, `transoperability.com`/`.org`, PDF metadata, visible `Keywords:` line).

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
