# Changelog

## 1.0.4 (2026-12-25)
- Fixed the remaining two q=3 direct-series verification overclaims (Introduction item 4 and Section 6 closing sentence) to state accurately that q=4 values are cross-checked by direct generating-function expansion while q=3 values (including (51,22) = -124,587,320) are verified by the Eq. (50) recurrence evaluator only.
- Removed non-topic tags (B2AGI, Transoperability, Theory of Transoperability, ToT) from PDF metadata keywords and removed the redundant version-DOI pending line on page 1.
- Added explicit universal quantifier "for every 1 <= r <= k - 1" to Theorem 2 and "for every 1 <= r <= i" to the even-index alpha bound in Section 2.
- Clarified Section 4 Lean scope (thm4 states the cross-multiplied identity; M_8 r-dominance is verified by the Python sweep, not in Lean) and added "conditional on the printed form" to the thm2 comment in lean/KUniformShadowBounds.lean.
- Added NMAX >= 2 argument validation and expected q=4 exception list check (exit non-zero on mismatch) in code/check_series_product.py.
- Fixed CHANGELOG.md ordering (1.0.4 -> 1.0.3 -> 1.0.2 -> 1.0.1 -> 1.0.0) and added the arXiv title note to the SNZZ25 bibliography entry.
- Updated README.md and CITATION.cff to Version 1.0.4 (prior version 1.0.3 = 10.5281/zenodo.25619584; omitting unpublished version 1.0.4 DOI).

## 1.0.3 (2026-12-25)
- Scoped the odd-k same-index LP denominator refinement in the Introduction, Section 3 title/text, and Theorem 2 explicitly to the positivity gate C_{k-2}(n,k-1,q) > 0 and alpha_{k-1,r} <= C(n-r,k-1-r), adding the out-of-gate counterexample (q,n,k) = (3,14,5) where C_3(14,4,3) = -344 and C(14,4)/M_4 = 110/93 < 5/4.
- Scoped direct series-product verification claims (Abstract, Section 6, Settled, README) to q = 4 (n <= 400); documented that the five q = 3 exceptions are verified by the Eq. (50) recurrence evaluator (gate G3C) and explicitly listed the sweep counts/ratios not gated individually inside verify_kuniform_shadow.py.
- Unified Lemma V.7 conditional wording across the Worked Example, Section 5 title/text, and the Use of AI tools statement (noting Lemma IV.3 numbering and verbatim Lemma V.7 wording remain pending direct full-text confirmation).
- Added boundary definitions C_{-1} := 0, alpha_{i,0}(n,q), positivity M_i > 0, the Theorem IV.1 formula -alpha_{i,0}/C(n,i), and the exact Section 4 even-k sweep convention.
- Corrected the Guo et al. (arXiv:2507.19018) bibliography entry to K. Guo, F. Shi, Y. Zhou, and Q. Zhao, "Approximate k-uniform states: definition, construction and applications."
- Unified README.md and CITATION.cff to Version 1.0.3 (prior 1.0.2 = 10.5281/zenodo.25618223), clarified Lean file non-machine-checked scope and fixed Lean comments (n=42 i=20, same-index baseline).
- Added failure counter and non-zero exit code on V.7 FAIL in code/check_series_product.py.

## 1.0.2 (2026-12-25)
- Corrected odd-k improvement baseline throughout (Abstract, Worked Example, Intro, Section 3, Theorem 2, Table 1, Settled) to same-index denominator refinement C(n,k-1)/M_{k-1}; separated b_{k-1} > b_k counts (115/117, 34/40, 2/7) and flagship b_{k-1}/b_k ratios.
- Added explicit definition of alpha_{i,r}(n,q), corrected M_i range to 1 <= r <= i, added alpha_{i,0} < 0 gate on b_i, and restricted alpha_{i,r} <= C(n-r,i-r) to even i (noting odd-i counterexample (3,9,3,1)).
- Renamed G3D exception check from irreducibility to sign audit ((-1)^i * i * alpha_{i,0} >= 0).
- Aligned Lemma V.7 claim strength with the source-verification caveat in Abstract, Intro, Section 5, and Settled.
- Added Guo et al. (arXiv:2507.19018), Rains (1999), and Scott (2004) references; filled large-witness r* values (43, 45, 46) and minimum same-index ratios (5, 9, 21); stated even-k LP@k counts (90/15/0); aligned Section 3 assumption to n >= 2k.

## 1.0.1 (2026-12-24)
- Added explicit definitions of alpha_{i,r}(n,q), M_i, and b_i = (-alpha_{i,0})/M_i.
- Replaced the incorrect odd-k ratio identity with the exact per-term upper bound ((k-r)/k) * C(n, k-1), distinguishing the guaranteed bound-improvement factor k/(k-1) from the witnessed factor k (when r*=k-1 dominates with alpha_{k-1,k-1}=1).
- Added explicit hypotheses (2k <= n, positivity gate C_{i-1}(n,i,q) > 0, q range) and scoped the even-k first crossover to n <= 60.
- Corrected Lean thm3 scope to eight of nine exception values (noting (51,22) is verified by both Python evaluators).
- Added Concept DOI 10.5281/zenodo.25574656, removed duplicate author URL, unified version 1.0.1 metadata, added irreducibility definition (gate G3D), and added Lemma V.7 quote-check caveat.

## 1.0.0 (2026-12-23)
- Initial release.
