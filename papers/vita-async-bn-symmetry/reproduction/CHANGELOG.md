# Changelog

## 1.0.2 — 2026-12-14
- Added Proposition 5 and Remark 2 (Section 6): all-dimension (`N >= 2`) coordinatewise OR-recovery giving `B_N`-equivariant bijections among synchronous, single-node asynchronous, and general non-empty-subset asynchronous families (so all three share `a_{N,K}` for every `N, K`), proving exact fixed-wiring stabilizers `A_{async1}(S) = A_{gen_async}(S) = (Z_2)^N \rtimes Aut(S)` of order `2^N |Aut(S)|`, and establishing `B_N` completeness for unweighted permutation-closed full-table wiring ensembles, with explicit scope boundaries.
- Added Proposition 7, Table 3, and Remark 4 (Section 6): exact gauge-quotient ordinary generating function and integer recurrence for `K=1` signed-coordinate orbits `a_{n,1}` for arbitrary `n >= 1` (`n=0..15`, ending at `a_{15,1} = 19,310,603`), avoiding signed-cycle-type summation at `K=1` while leaving `K >= 2` and ordinary graph isomorphism open.
- Added standalone zero-float, zero-assert, zero-true-division verifier `verification/verify_all_n_and_k1.py` (340 OR-recovery pairs for `N=1..4`, exact `n=0..15` OGF recurrence, and direct `B_n`-generator BFS across all 10,552 `K <= 1` maps for `n=1..4`).
- Updated manuscript title to reflect all-dimension results and orbit counts, tightened the Abstract to fit completely on Page 1 with Keywords, and enabled `hidelinks` in `hyperref`. Preserved all `1.0.2-rc2`, `1.0.2-rc1`, and `1.0.1` verifiers, certificates, witnesses, and Lean files byte-identical.

## 1.0.2-rc2 — 2026-12-14
- Added Proposition 6, Table 2, and Remark 3 (Section 6): exact evaluation and proof of the signed-coordinate (`B_N`) conjugation Burnside orbit counts `a_{N,K}` for `1 <= N <= 6` and `0 <= K <= N`, including `a_{5,5}` (~3.806 x 10^44, 45 digits) and `a_{6,6}` (~8.551 x 10^110, 111 digits), strictly distinguished from ordinary directed-graph isomorphism classes.
- Added Proposition 8 (Section 6): complete 256-map (`a_{2,2} = 43` signed-coordinate orbits) comparison of terminal strongly connected components at `N=2` (`67/16/63/12` maps, `12/3/11/2` orbits, explicit witness `[3, 0, 0, 0]`).
- Added standalone exact integer verifier `verification/verify_burnside_and_tscc.py`.

## 1.0.2-rc1 — 2026-12-13
- Strengthened Proposition 4 (Section 5) with a self-contained analytical prime-valuation proof that the single product Bernoulli law at p = (0.11, 0.23, 0.41) selects `B_3` at tolerance `10^-11` in exact rational and IEEE-754 binary64 arithmetic, plus `verification/verify_single_law_proof.py`.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references.

## 1.0.0 — 2026-12-01
- First public release.
