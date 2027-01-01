## 1.0.10 — 2026-12-27

- Switched manuscript page geometry to A4 (`595.276 x 841.89 pts`), updated author URL line to compact `www.transoperability.com`, standardized verbatim AI disclosure text, replaced `\nolinkurl` with `\texttt`, and removed pre-release candidate tokens and internal status markers from shipped text files.

## 1.0.9 (2026-12-17)

- Added Theorem 9 (`thm:lp_sub_unit_trichotomy`): proved that for every $0<p<1$ and $w\in\mathbb R_{>0}^n$, $R_p^p(w)=2^{-2p}W$ with unique folded deep hole $\tfrac12\mathbf{1}$, completing the three-phase transition across $p\in(0,\infty)$ and extending both $\ell_p$--$\ell_q$ comparison laws to all $0<p<q<\infty$ (with strictness when $0<p<1$).
- Added Theorem 10 (`thm:lp_monotone_fptas`): proved strict coordinate-wise monotonicity, sharp $2^{-p}$-Lipschitz continuity of $R_p^p(w)$ in $\ell_1(w)$, weak NP-completeness for bounded weight ratios, and an $O(2^p n^2/\epsilon + n\log(1/\epsilon))$ FPTAS for every $p>1$.
- Added pure-rational verifier `verification/verify_lp_trichotomy_and_fptas.py` (1,984 sub-unit grid points, 12 sub-unit comparison pairs, 120 monotonicity checks, 123 Lipschitz checks, 9 asymptotic sharpness checks, 30 $\ell_p$ FPTAS checks, 2 negative controls; dual-mode 0-byte diff).

## [1.0.8] - 2026-12-16
- Added **Theorem 8** (`thm:sharp_nondom_lp` — Sharp non-dominant $\ell_p$ lower bound for every $p > 1$): proved $R_p^p(w) \ge \frac{2^{-p}+4^{-p}}{3}W = 2^{-(p+1)}\bigl(\frac{2+2^{1-p}}{3}\bigr)W$ for every $n \ge 2$ and every non-dominant $w \in \mathbb{R}_{>0}^n$ ($w_{\max} \le W/2$), with equality if and only if $n = 3$ and $w_1 = w_2 = w_3$.
- Added **Proposition 2** (`prop:nondom_inf_lp` — Sharp $\ell_p$ infimum for every $n \ge 4$ and $p > 1$) and **Remark 2** (`rem:unified_threshold` — Unified threshold $w_* = W/4 + r/2$ and exact $p=3$ witness $n=4, \epsilon=19/125, R_3^3(\epsilon,1,1,1)=19/125$).
- Added pure-rational AST-verifier `verification/verify_lp_sharp_nondom.py` (`LP_SHARP_NONDOM_PASS total=1668 eq_3=24 strict=1644 boundary=60 inf_lp=80 exact_p3=1 neg_controls=8`).
- Compiled `paper/main.tex` via 3-pass `pdflatex` (16 pages, 421,411 B, 0 warnings/overfulls/underfulls) and visually inspected rendered pages.

## [1.0.7] - 2026-12-16
- Added **Proposition 1** (`prop:nondom_inf` — Sharp $5W/48$ infimum for every $n \ge 4$): proved that for every $n \ge 4$ and $0 < \epsilon < 1/(n-1)$, $w^{(\epsilon)} = (\epsilon,\ldots,\epsilon,1,1,1)$ satisfies $w_{\max} < W/2$, zero $\epsilon$-edge intersections with $H$, and $R^2(w^{(\epsilon)})/W = (5+2(n-3)\epsilon+(n-3)^2\epsilon^2)/(16(3+(n-3)\epsilon)) \to 5/48$.
- Added **Theorem 7** (`thm:lp_comparison` — Weighted $\ell_p$ lower bound, dominant-weight collapse, and $\ell_p$–$\ell_q$ comparison laws): proved $R_p^p(w) \ge 2^{-(p+1)}(W-(1-2^{1-p})w_{\max}) > 2^{-2p}W$ ($n\ge 2$, $p>1$), exact $\ell_p$ dominant-weight collapse ($w_n \ge W/2$), normalized monotonicity $R_p(w)/W^{1/p} \le R_q(w)/W^{1/q}$, and unnormalized power monotonicity $(2R_q(w))^q \le (2R_p(w))^p$ with equality iff $w$ admits an equal-sum partition.
- Added pure-rational AST-verifier `verification/verify_lp_comparison_and_nondom_inf.py` (`LP_COMPARISON_AND_NONDOM_INF_PASS lp_strict_lb=1820 lp_dominant=256 lp_dom_unique=152 lp_lq_pairs=25 nondom_inf_instances=20 neg_controls=2`).
- Fixed Appendix A CLI block in `paper/main.tex` to include all 5 verification scripts and resolved all `Overfull \hbox` warnings (14 pages, 0 warnings).

## [1.0.6] - 2026-12-16
- Added **Theorem 6** (`thm:sharp_nondom` — Sharp non-dominant lower bound): proved $R^2(w) \ge 5W/48$ for every $n \ge 2$ and every $w$ with $w_{\max} \le W/2$, with equality if and only if $n = 3$ and $w_1 = w_2 = w_3$ (improving the prior $3W/32$ bound).
- Replaced `total // 2` with `divmod(total, 2)[0]` in `verification/verify.py` (strict AST `FloorDiv=0` cleanup).
- Added pure-rational AST-verifier `verification/verify_sharp_nondom.py` (`SHARP_NONDOM_PASS nondom=417 eq_3=6 strict=411 boundary=15 neg_controls=2`).

# Changelog

## 1.0.4 — 2026-12-15
- Added Theorem 5 (general weighted l_p metric for p >= 1): proved the p=1 phase transition R_1(w) = W/4 across the full equal-distance hyperplane and, for every p > 1, proved via the strictly convex reparametrization u_i = t_i^p - (1-t_i)^p that every folded deep hole still lies on a one-dimensional cube edge under the exact same subset-sum condition 0 <= d <= w_i.
- Added Remark 1 (exact rational cubic-norm witness w=(3,4,27) at p=3 with folded deep holes (1,1,1/3) and (0,0,2/3), R_3^3 = 1).
- Added pure-rational verifier `verification/verify_lp_covering.py` (zero floats, zero divisions, zero asserts; `-I -B` vs `-I -B -O` 0-byte diff; 1,144 convexity triples, 6 l_1 checks, 686 cubic-norm grid checks, 3 exact rational witnesses).
- Removed `\hbadness`/`\vbadness` suppression in `paper/main.tex` and verified clean 2-pass `pdflatex` compilation (10 pages, 0 warnings/overfulls/underfulls) and Page-1 visual layout.

## 1.0.3 — 2026-12-14
- Added Theorem 4 (strict lower bound `R^2(w) >= W/8 - w_max/16 > W/16` for all `n >= 2`, and closed-form collapse `R^2(w) = W^2/(16*w_n)` with unique complementary deep holes when a dominant weight `w_n >= W/2` replaces the bounded-ratio assumption of Theorem 3).
- Added pure-rational verifier `verification/verify_dominant_and_strict_lb.py` (`AST: floats=0, float_calls=0, asserts=0, truedivs=0, floordivs=0, eval_exec=0`; `-I -B` vs `-I -B -O` 0-byte diff; 455 strict lower-bound checks, 72 dominant-weight checks, 43 strict-unique deep-hole checks, 3 asymptotic checks).
- Updated `paper/main.tex`, `paper/main.pdf` (8 pages), `README.md`, `CITATION.cff`, `RUN_RECORD.md`, `verification/VERIFY.log`, and `SHA256SUMS`.

## 1.0.2 — 2026-12-13
- Upgraded the four proof sketches to complete formal statements and self-contained proofs (Theorems 1–3 and Lemma 1, establishing the complementation symmetry that justifies selecting the largest subset sum `s <= W/2` per coordinate).
- Added the third worked example `w = (5, 6, 6, 10, 10)` to Section 2 with all four folded deep holes and an explanation of why global gap minimization across coordinates fails.
- Upgraded `verification/verify.py` to pure-rational arithmetic with zero floating-point literals, zero `assert` statements, and zero `/` division operators, adding explicit complementation symmetry checks, ratio-bounded (`<= 11/10`) partition checks, center lower-bound checks, and all four deep holes of `(5, 6, 6, 10, 10)`.
- Aligned PDF metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`), portable `xurl`/`url` loading, keywords, and institution links.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-06
- First public release.
