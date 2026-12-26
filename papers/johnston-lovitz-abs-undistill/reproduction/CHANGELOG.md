# Changelog

## Version 1.0.2 (2026-12-23)

- Post-release review repairs: aligned manuscript header and `CITATION.cff` to Version `1.0.2` (with concept DOI `10.5281/zenodo.25554042` and reference to previous archived version `1.0.1` / `doi:10.5281/zenodo.25555455`).
- Added the complete proof of Theorem 3A ($R_d(p) = 2d$ and exact factorization $Q(d,p) = (d-1)(d+1)(d-5)/(2d-1) \ge 0$ for all $d \ge 5$).
- Closed the all-$d$ strict dominance proofs in Theorem 2(1) analytically: exact shifted polynomial certificates $P(8+u) > 0$ ($d \ge 8$) and $P_3(18+u) > 0$ ($d \ge 18$) over Theorem 5, exact rational checks for $d = 3..7$, and monotonicity $R_d'(p) < 0$ with $p_8 - 1/19 = 111/176947 > 0$ over Theorem 7 ($d \ge 8$).
- Added the explicit eigenvalue trace-norm computation $\|W_{\mathrm{swap}}(d,p)\|_{\mathrm{tr}} = (d+p)/(dp+1)$ and Lemma 10 bound $\varepsilon \le 2/(\|W\|_{\mathrm{tr}}-1)$ in Theorem 3B.
- Added the $d = 18$ universal-tier ($p_3$) row to Table 1, clarified the finite-grid scope of Suites B1/B3/B4 in Appendix A, and added `verification/verify_all_d_dominance.py`.

## 1.0.1 (2026-12-23)
- Released as 1.0.1: version 1.0.0 was already published (10.5281/zenodo.25554043); this is candidate 1.0.0 under the next version number.
- Initial private preprint draft.
- Exact piecewise quadratic solution of Johnston and Lovitz (`arXiv:2612.34897v1`) inequality (A5) / Lemma 11 (Theorem 1).
- Multi-tier threshold table integrating Faisal (`arXiv:2611.34921v2`, Table I) dimension tiers and two explicit new NPT witnesses: $\omega_{7,3/20}$ and $\omega_{8,3/22}$ (Theorem 2).
- Two-sided structural ceilings on Lemma 11 ($O(1/\sqrt{d})$) and the covariant swap dual-cone witness in Lemma 10 (Theorems 3A–3B).
- Packaged Python 6-ZERO, ISO C99, and Lean 4.35.0 verification files.
