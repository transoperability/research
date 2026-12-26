# Changelog

## 1.0.3 (2026-12-23)
- Diff-only post-release review revision against Zenodo record `10.5281/zenodo.25552812` (baseline `1.0.2`).
- Added classical external references [22] Krein and Nudelman (1977, *The Markov Moment Problem and Extremal Problems*, AMS) and [23] Pearson (1916, *Philos. Trans. R. Soc. A* 216: 429–457), situated the paper relative to Chebyshev–Markov–Krein moment theory in Section 1, and stated under References that companion items [1]–[21] use descriptive topic labels by persistent DOI rather than verbatim archived titles.
- Scoped the Section 4 and Abstract verification statements strictly to the finite exact-rational test sets (81 triples per regime, 1,881-point sweep, Hermite certificates for `p in {3,4,6,8,12}`), stating that the full-domain and general `F''' > 0` claims rest on the analytic proofs.
- Added explicit uniqueness justification for zero-mass atoms at phase seams and explicit `C^2([0,M])` verification (`F''(0)=0` continuous) for `F(u)=u^p` (`2 < p < 3`) in the proof of Theorem 3.
- Added `s + M = 1` normalization directly to the domain in Theorem 3, replaced branding keywords with domain-only keywords in PDF metadata and `CITATION.cff`, added `type: article` and removed release-date field in `CITATION.cff`, and aligned the 4-part Open Questions block, `Use of AI tools.`, and `Acknowledgments.`.

## 1.0.2 (2026-12-20)
- Added Theorem 3 proving that the exact same three-point phase laws (B, S, C) uniquely maximize E[F(|Y|)] for every F in C^2([0,M]) with F''' > 0 on (0,M), including all absolute moments E[|Y|^p] (p > 2) and higher even central moments E[Y^(2k)] (k >= 3), resolving Open Question 5(i).
- Aligned displayed Page 1 version to Version 1.0.2 (clean version header on Page 1).
- Updated Reference [21] from pending preprint to published DOI 10.5281/zenodo.25432241.
- Extended `verify_mmv_discriminant_free.py` with exact rational Hermite-certificate verification across 833 laws (104 phase-seam inputs, 4,165 certificates at p=3,4,6,8,12) plus reversed-curvature negative control (`PASSED=13 FAILED=0` in `-I -B` and `-I -B -O`; `--negative` exits `2` with `5` failures).
- Placed Figure 1 after Table 1 (`[ht]`) for clean single-column A4 flow.

## 1.0.0 (2026-12-20)
- Initial release eliminating the cubic discriminant gate completely across all three regimes (B, S, C) of the asymmetric bounded fourth central moment problem.
- Proved universal regime (B) admissibility via strict monotonicity of `q_B(u)` on `[0, s]` and positive-shift factorization of `s * q_B(s)`.
- Proved universal regime (C) admissibility via dominance on `[0, s]` with `Delta_C > 0` and strict concavity `f''(u) < 12(s^2 - u^2) <= 0` on `[s, M]`.
- Added pure-rational verifier (`81/81` universal triples per regime, `1,881/1,881` interior sweep points).
