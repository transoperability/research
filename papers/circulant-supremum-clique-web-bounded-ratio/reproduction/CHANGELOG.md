## 1.0.2 (2026-12-25)

Post-release review remediation addressing both required items, three recommended items, and metadata polish:

1. **Theorem 4(2) Schur-complement derivation (`thm:cut`):** Replaced the unproved limit assertion with the full eigenvalue and `2x2` apex-block Schur-complement derivation (`mu_1 = 1 - r + pr + (q-r)d`, `t^2 >= mu_1/p`, equality attaining `p(1+lambda_2)/(d+(p-1)lambda_2)`), and explicitly identified the `3x3` principal submatrix giving `q <= 2t^2 - 1 < 2t^2`.
2. **Definition of `f_rk3`:** Added explicit definition of `f_rk3(alpha)` analogously to `f_rk2(alpha)` over unit-diagonal rank-`<= 3` Lorentzian matrices with positive entries, linking the boundary sequence of Theorem `thm:cw7`(2) to the lower bound.
3. **Dual LP attainment, notation cleanup, and bibliography date:** Added one sentence noting `Cut_n` is closed and contains `1` (so the dual LP infimum is attained); replaced internal verifier shorthand `D=k+T` with `M_b=k+e(b)`; standardized HHSW `arXiv:2510.25030v3` date to `6 November 2026`.
4. **Metadata polish:** Unified `README.md`, `RUN_RECORD.md`, and `CITATION.cff` headers to `Version 1.0.2`, and replaced `pdfkeywords` with pure mathematics terms.

## 1.0.1 — December 24, 2026 (post-release review of v1.0.0)

- Fixed Table 1 rank from 7 to 6 for `P(284,701,20)` and `P(1720,4500,50)` and noted that rows 6 and 7 coincide (`e_6 - e_7` in kernel).
- Closed the `r < q` upper bound in Theorem 3(2) with the explicit inequality `q/t^2 <= 5q/(1+2r+2q) < (5+sqrt(5))/4` and boundary sequence.
- Added `d >= 1` and the explicit matrix definition of `P_G(r,q,t)` in Theorem 4(2), stating the general upper bound `<= 4` and boundary limit value.
- Added definitions of `L_n^{>0}`, `f_rk2`, `pi(alpha)`, `P(r,q,t)`, and `S-G` inside Section 1/3; narrowed Theorem 4(1) to `L_n^{>0}`.
- Separated variable vector `beta` from integer vector `b` in Theorem 1, cited the single Schur term expansion in Theorem 2, added the exact inequality comparing `1.8` to Zhou's value (`36.2^2 = 1310.44 > 1125`), and marked Vaseghi/Zhou page-level citations conditional pending independent retrieval.
- Clarified `on grid` scope for check C4 and fixed literal bold markdown in Section 5.

# Changelog

All notable changes to *Circulant Supremum for the Clique-Web Bounded Ratio $\mathrm{CW}_7^1$ and Independent Rank-Two Hypermetric Proofs* are documented here.

## Version 1.0.0 (2026-12-24)

- Initial release.
- Proved the exact supremum $((5+\sqrt{5})/4)^{5/4} \approx 2.097989$ of the normalized $\mathrm{CW}_7^1$ bounded ratio over the Baldi–Kummer circulant family $P(r,q,t)$, approached by rank-$\le 3$ boundary matrices over $\mathbb{Q}(\sqrt{5})$, with explicit integer witness $P(1720,4500,50)$ achieving $1.8^{5/4} \approx 2.08493$.
- Included independent proofs matching Vaseghi (`doi:10.5281/zenodo.24346395`) for all integral hypermetric exponents at rank two and for $\mathrm{CW}_7^1$ at rank two.
- Recorded an LP-duality restatement of Huang–Huh–Soskin–Wang (`arXiv:2510.25030v3`, footnote 3) and a two-apex regular-graph family bounded by $4$ when $\lambda_2(G)\ge 0$.
- Added `scripts/check_independent_lorentzian_bounded_ratios.py` as the primary reproduction entry point (checking Lorentzian eigenvalues and exact `648 / 628 / 20` monomial counts), companion C99 and Python verifiers, and `scripts/RankTwoBoundedRatios.lean` (arithmetic side facts only).
