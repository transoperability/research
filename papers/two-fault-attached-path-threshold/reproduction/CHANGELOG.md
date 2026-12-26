# Changelog

## 1.0.13 — 2026-12-24
- Post-release review fixes to `paper/main.tex` and the verification scripts (all theorem statements remain valid):
  1. Theorem 4 proof (and `build_gr` / `dp_min_weighted_fort` in `verify_seed_rigidity_dp_v109.py`, `verify_cross_fault_universality_v110.py`, `verify_cross_fault_seed_rigidity_v111.py`, and `build_gr` in `verify_all_k_sharpness.py`): at `r = 0` the attached path is the direct edge `(0,1)`; set `f_P = sigma(1)`, `b_P = sigma(0)`, `h_P = 0` with zero cost, dropped the `r >= 1` guard on adding `f_P` at `u = 0` and `b_P` at `u = 1`, and added edge `(0,1)` in `build_gr(k, 0)`. Verified indicator weight of `S = {0,2,3}` returns `0` at `k=3,4, r=0` across all three DP scripts.
  2. Theorem 5 proof, item (1) (`j=1, r=2`): replaced the invalid lower-bound triple `{F_even, {7,p_1,p_2}, {0,1,6,p_1,p_2}}` with the valid forts `F_even`, `{7,p_1,p_2}`, and `{0,1,6,p_1}` (`F_even` disjoint from the other two, which intersect only in `p_1`), giving `|S| >= 2 + (2 + 2 - 1) = 5` and hence `Z_1(G_2^{(k)}) = 5`.
  3. Theorem 5 proof, lower bounds: corrected the size of `V(G_r^{(k)}) \ A = {0,1,6,7} U P` from `2j + 2 + r` to `r + 4` (noting `|V(G_r^{(k)})| = 2k + 2 + r`).
- Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1 and bumped version to `1.0.13` (prior version `1.0.12`: `doi:10.5281/zenodo.25572766`).

## 1.0.11 — 2026-12-17
- Added Theorem 6 (`thm:cross-fault-seed-rigidity`): classified every minimum-size $j$-fault-tolerant seed set $S = V(G_r^{(k)}) \setminus (X_A \sqcup X_{\mathrm{ext}})$ across all $3 \le j \le k$ and $r \in \{2j-2, 2j-1, 2j\}$, proving exact product factorization where $X_A \subseteq L$ ranges over the $\binom{2k-j-3}{2(k-j)}$ disjoint monotone-pair sets $\bigsqcup_{i=1}^{k-j} \{v_{2a_i}, v_{2b_i+1}\}$ ($0 \le a_1 \le b_1 < \dots < a_{k-j} \le b_{k-j} \le k-4$) and $X_{\mathrm{ext}}$ ranges over $\{\{0\},\{1\},\{6\}\}$, $\{\{0\},\{1\},\{6\},\{p_2\},\dots,\{p_{2j-2}\}\}$, and $\{\{0,1,7\}\}$, yielding exact fibre counts $3\binom{2k-j-3}{2(k-j)}$, $(j+2)\binom{2k-j-3}{2(k-j)}$, and $\binom{2k-j-3}{2(k-j)}$ (and exact collapse factor $j+2$ at $r=2j-1 \to 2j$).
- Added pure-integer verifier `verification/verify_cross_fault_seed_rigidity_v111.py` (3,355 structural forts for $3 \le j \le k \le 12$, 2,563 exhaustive $A$-projection subsets and 592 DP verifications for $3 \le j \le k \le 7$, 6,425 unconstrained subsets at $k=3,4$, and 3 negative controls; AST 7-ZERO, dual-mode `-I -B` vs `-I -B -O` 0-byte diff).

## 1.0.9 — 2026-12-16
- Added Theorem 3 (`thm:seed-rigidity`): classified every minimum-size $k$-fault-tolerant seed set $S = V(G_r^{(k)}) \setminus X$ across the three finite regimes below stabilization ($r = 2k-2$: $3$ singletons $\{0,1,6\}$; $r = 2k-1$: $k+2$ singletons $\{0,1,6,p_2,\dots,p_{2k-2}\}$; $r = 2k$: unique triple $X = \{0,1,7\}$).
- Added Theorem 4 (`thm:weighted-fort-dp`): proved that for arbitrary nonnegative vertex weights $w$, the minimum weighted fort $\min_{F \neq \varnothing \text{ fort}} \sum_{v \in F} w(v)$ on $G_r^{(k)}$ is computable in $O(k+r)$ arithmetic operations via bounded-state chain dynamic programming.
- Added pure-integer verifier `verification/verify_seed_rigidity_dp_v109.py` (90 DP-vs-brute comparisons, exhaustive rigidity classification for $k=3..8$, 690 structural fort checks for $k=3..25$, and 3 negative controls).

## 1.0.8 — 2026-12-16
- Changes since 10.5281/zenodo.25270430: corrected the first sentence of the upper-bound proof of Theorem 2 (counterexample k=3, r=4 by independent review); statement unchanged.
- Updated `verification/verify_nonmonotone_profile_v107.py` with the `k=3, r=4` counterexample check (`F={2,3,4,5}`, `P={8,9,10,11}`: unconditional claim false, conditional claim true).

## 1.0.7 — 2026-12-16
- Added Theorem 2 (`thm:nonmonotone-profile`): established the complete five-regime non-monotone profile of `Z_k(G_r^{(k)})` across all path lengths `r >= 0` for every `k >= 3` (`+inf` for `0 <= r <= 2k-3`, `4k-1` at `r = 2k-2`, `4k` at `r = 2k-1`, `4k-1` at `r = 2k`, and `4k` for all `r >= 2k+1`).
- Added pure-integer verifier `verification/verify_nonmonotone_profile_v107.py` (`0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `NONMONOTONE_PROFILE_PASS infeasible=40 r_2km2=5 r_2km1=5 controls=2`).

## 1.0.6 — 2026-12-15
- Added Section 5 (`thm:allk`) proving sharpness of the `2k+1` attached-path stabilization threshold for every integer `k >= 1` via the uniform `(2k+2)`-vertex family `Q^{(k)}` (`Z_k(G_{2k}^{(k)}) <= 4k-1 < 4k = Z_k(G_{2k+1}^{(k)})` for all `k >= 3`).
- Added pure-integer verifier `verification/verify_all_k_sharpness.py` (pure-integer, dual-mode 0-byte diff, `k=3..7` fort cover + `k=3..5` direct deletion survival + 2 negative controls).

## 1.0.4 — 2026-12-15
- Resolved the four-loss ($k=4$, $r=8$ vs $r=9$) sharpness question via an explicit 10-vertex, 11-edge exterior $Q''$ ($e''=17600861462598$, edges $\{(0,2),(0,3),(0,7),(1,6),(1,7),(2,5),(2,6),(3,4),(3,6),(4,8),(8,9)\}$) satisfying $Z_4(G_8'')=15$ and $Z_4(G_9'')=Z_4(G_{10}'')=16$, establishing sharpness of $2k+1$ at $k=4$.
- Added a structural lower bound $Z_4(G_9'') \ge 15$ via a partition of $V(G_9'')$ into three pairwise disjoint forts ($F_1''=\{2,3,4,5,8,9\}$, $F_2''=\{7,10,12,14,16,18\}$, $F_3''=\{0,1,6,11,13,15,17\}$), lifted to exact optima $15, 16, 16$ at $r=8, 9, 10$ via minimal-fort minimization ($85$, $111$, $147$ minimal forts) and direct four-deletion survival of $S_8''$ (mask $262012$) and $S_9''$ (mask $524156$).
- Added `verification/verify_k4_sharpness.py` (pure-integer/bitmask, AST-clean 0/0/0, dual-mode 0-byte diff, 2 negative controls) and integrated it into `verification/verify.py`.
- Removed `\hbadness=10000\vbadness=10000` from `paper/main.tex` and verified clean compilation with zero overfull boxes and zero warnings.

## 1.0.3 — 2026-12-14
- Resolved the three-loss ($k=3$, $r=6$ vs $r=7$) open question from Section 3 via an explicit 8-vertex, 9-edge exterior $Q'$ ($e'=1415238$, edges $\{(0,2),(0,3),(0,7),(1,6),(1,7),(2,5),(2,6),(3,4),(3,6)\}$) satisfying $Z_3(G_6')=11$ and $Z_3(G_7')=Z_3(G_8')=12$, establishing sharpness of $2k+1$ at $k=3$ and proving order 8 is the minimum exterior order for a three-loss witness.
- Added a computer-free lower bound proof for $Z_3(G_7') \ge 12$ via a partition of $V(G_7')$ into three pairwise disjoint forts ($F_1'=\{2,3,4,5\}$, $F_2'=\{7,8,10,12,14\}$, $F_3'=\{0,1,6,9,11,13\}$), contrasting with $G_6'$ where the corresponding forts overlap at vertex $13$.
- Added `verification/verify_k3_sharpness.py` (pure-integer/bitmask, AST-clean, dual-mode 0-byte diff) and integrated it into `verification/verify.py`.

## 1.0.2 — 2026-12-14
- Separated the Zenodo Concept DOI (`doi:10.5281/zenodo.24866796`) from the v1.0.1 version-specific DOI (`doi:10.5281/zenodo.24985534`) on page 1 of `paper/main.tex` and updated release metadata to `1.0.2`.

## 1.0.2 — 2026-12-14
- Added an explicit, computer-free lower bound proof for $Z_2(G_5) \ge 9$ via a partition of $V(G_5)$ into three pairwise disjoint forts ($F_1=\{3,4,5\}$, $F_2=\{6,7,9,11\}$, $F_3=\{0,1,2,8,10\}$), explaining the contrast with $G_4$ where the corresponding forts overlap at vertex $10$.
- Added the exact structural breakdown of the $42$ order-seven distinguishing classes ($34$ with $(8,9)$ and $8$ with $(9,10)$, with $e=44148$ as the unique $8$-edge witness).
- Updated `verification/indep_check.py` and `verification/verify.py` to check the disjoint-fort partition, the 42-class distribution, and to support GCC as well as Clang under `--full`.
- Updated LaTeX (`\IfFileExists{xurl.sty}`), `pdfkeywords`, visible `Keywords:`, and `CITATION.cff` metadata.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-06
- First public release.
