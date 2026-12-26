## 1.0.2 (2026-12-25)
- Corrected Emek, Gil, and Harlev (DISC 2024) citation from Article No. 23 / `doi:10.4230/LIPIcs.DISC.2024.23` to Article No. 22, pp. 22:1--22:16 / `doi:10.4230/LIPIcs.DISC.2024.22` (resolves to the cited paper rather than Article 23, "Lock-Free Augmented Trees").
- Adjusted page margin slightly (`2.2cm` to `2.0cm`) so References [1]--[3] stay together on the final page.
- Updated `README.md` date/version and `CITATION.cff` version to `1.0.2`.

## 1.0.1 (2026-12-25)
- Added fifth co-author Will Rosenbaum to Artmann et al. (arXiv:2612.37302v1) across Abstract, Introduction, Acknowledgments, and References.
- Added all-n tail monotonicity remark justifying condition (1) for all n >= n_0(c) (and existence for c > 5), plus explicit j >= 1 / m = 1 boundary, conditional intersection probability note, and ln(1-x) < -x justification.
- Clarified helper O(n) local memory, integer constant c, tested small-n values, round 4+ell listening, fresh independent coins for Las Vegas restarts, and Lean 4 / verifier scope boundaries.
- Completed Emek et al. (DISC 2024, Article No. 23, DOI) and Feldmann et al. (DOI) citations; fixed README SHA256SUMS filename; added transoperability.org, Concept/Previous DOI line, and topical pdfkeywords.

# Changelog

## Version 1.0.0 (2026-12-23)
- Initial complete manuscript, exact rational failure-probability table and plot, explicit analytical thresholds `n_0(c)` for `c = 1..5`, Lean 4 theorem formalization, and cross-language Python/C99 verifiers.
- Clarified scope boundaries against the fixed-global-circuit lower bound (`arXiv:2612.37302v1`, §4.3) and local memory complexity (`O(n log log n)` bits per candidate in the basic protocol).
