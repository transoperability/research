# Changelog

## 1.0.1 (23 December 2026)

Post-release review update:

- Replaced the unnamed "five-source found-range sweep" phrasing in the Abstract and Section 1 with five named, dated sources (Çelik et al. 2026, Meng et al. 2023/2025, Berman & Plemmons 1994, Hofbauer & Sigmund 1998, and a targeted web/arXiv query dated 23 Dec 2026).
- Added journal bibliographic data (*Cell Systems* 16, 101297, 2025) to the Meng et al. citation and added bibliography entries for Berman & Plemmons (1994) and Hofbauer & Sigmund (1998).
- Clarified in Corollary 2 that interior instances with strictly positive off-cycle entries (such as $G_7, G_8, G_9$) preserve all sign inequalities on an open neighborhood of payoff matrices.
- Documented in Appendix A and `README.md` that `verify_parity_free_eco_6zero.py --negative` returns exit code `0` when `NEGATIVE_CAUGHT=4/4`.
- Standardized manuscript PDF filename to `paper/main.pdf`, updated header metadata (dual URLs, inline ORCID, Version 1.0.1, Concept DOI, previous version DOI), and refreshed `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS`. Verifier scripts and their deterministic digests are unchanged.

## 1.0.0 (23 December 2026)

- Initial release packaging the parity-free inverse-trace impossibility theorem for permuted $M$-matrix GLV ecologies, removing the odd-$k$ restriction of Theorem 3.4 and the even-$k$ restriction of Theorem 3.7 of arXiv:2609.09286v1.
- Added Corollary 2 and exact uniform-Nash certificates for explicit $7	imes 7$, $8	imes 8$, and $9	imes 9$ even-$k$ symmetric two-player games.
- Added exact $3	imes 3$ Routh-Hurwitz sharpness witnesses (Theorem 3), explicitly labeled extensions beyond the strict ecology sign pattern (Proposition 4, without ESS claims), and explicit scope boundary for Theorems 3.5 and 3.6.
- Bundled pure `Init` Lean 4.35.0 formalization, stdlib-only exact rational Python verifier, and ISO C99 exact integer verifier.
