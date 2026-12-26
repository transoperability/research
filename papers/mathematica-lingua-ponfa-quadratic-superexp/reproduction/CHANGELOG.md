# Changelog

## 1.0.3 — 2026-12-14
- Credited the proof of Theorem 2 in Butoi and Cotterell for the depth argument. Restated the complementary upper bound $L(k,s) \le k(s-1)$ by counting strict state increases along accepting runs (valid over any finite alphabet and vacuously for empty intersections) and the induced binary cardinality bound $N(k,s) \le 2^{k(s-1)+1}-1$.
- Added Corollary 1 establishing exact two-factor sharpness $L(2,s) = 2(s-1)$ for every $s \ge 1$ and proving that $\ell(s)/(s^2-1)$ is strictly less than $3/4$ for every $s \ge 3$ while converging to $3/4$ from below as $s \to \infty$.
- Added companion exact integer/Fraction verifier `verification/verify_ponfa_upper_bound.py` while preserving `verification/verify_ponfa_quadratic.py` and baseline witnesses byte-for-byte.
- Corrected `facets` to `factors` in Open Questions, removed duplicate DOI (`25022759`) in favor of the baseline version DOI (`10.5281/zenodo.25079402`) and concept DOI (`10.5281/zenodo.25022757`), cleaned up duplicate checksum/appendix-tail notices, and aligned metadata with 2026-12-14 standards.

## 1.0.2 — 2026-12-11
- Clarified the public verification labels and matched them to the reproducibility record. Refined the typography. The mathematical results are unchanged.

## 1.0.1 — 2026-12-11
- Updated the names and references of the reproduction files and corrected their checksum lists. The mathematical results and verification logic are unchanged.

## 1.0.0 — 2026-12-10
- First public release.
