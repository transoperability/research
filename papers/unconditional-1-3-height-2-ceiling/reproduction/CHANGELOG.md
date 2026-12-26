# Changelog

## Version 1.0.4 (December 2026)

Revisions following post-release review of Version 1.0.3 (`doi:10.5281/zenodo.25615304`; concept `doi:10.5281/zenodo.25472791`):

1. **All-centers proofs for exact drop and runner-up gaps (Lemma 3.3, Theorem 3.4, Theorem 4.1, Corollary 4.4):** Added Lemma 3.3 proving exact drop `d_m = 1 + h + kappa`, unique maximizer `C* = 5m + h`, and exact runner-up gap `Delta = kappa + 1` across all centers `C in Z` for both midpoint-augmented hybrids `H*_{h,q}(K)` (`Delta = 2q + 2`) and formally defined even-core hybrids `H^{even}_{h,q}(K)` (Definition 3.2, `Delta = 2q + 1`); added the complete all-centers proof inside Theorem 4.1 (`C* = 5m + h - 2`, `Delta = 1`); and recorded the resulting `Delta`-invariance in Corollary 4.4.
2. **Optimality and verification scope precision (Abstract, Theorem 3.4(3), Figure 1, Section 5):** Narrowed exact integer optimality claims to the Theorem 2.1(2) height-2 class (`R_2 = M`, `t(S) = |R_2|`) while contrasting with the unconditional bound `(d^2 - d - 2)/3` of part (1), and distinguished finite script checks from all-parameter proofs in Sections 2–4. Added Open Question 4 on asymmetric height-2 excess (`R_2 != M`).
3. **Prior-work DOIs, definition continuity, and classical citations (Introduction, Section 2, Definition 3.1, References):** Added a definition-continuity paragraph in Section 1 linking the syzygy-box and unrestricted Apéry drop definitions; cited Erdős–Turán (1941, `doi:10.1112/jlms/s1-16.4.212`) in Definition 3.1; pinpointed Rosales–García-Sánchez Proposition 2.20 and Corollary 2.23 in Section 2; and replaced `"Preprint, 2026"` with verified Zenodo DOIs for six companion papers.
4. **Verifier and metadata alignment:** Expanded `verify_univonethird.py` with Check 6 (even-core `s = 2..5`) and Check 7 (the four Section 6 sporadic examples at `d = 3..6`); fixed the broken page-1 placeholder line and included both `www.transoperability.com` and `www.transoperability.org`; cleaned `pdfkeywords`; omitted `date-released` and unminted version `doi` in `CITATION.cff` (Concept DOI placed in `identifiers`); and unified the archive manifest filename as `SHA256SUMS.txt`.

## Version 1.0.3 (2026-12-24)

Updates from post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25547492`): added two-realization characterization at `d = 3s`.

## Version 1.0.2 (2026-12-23)

Updates from post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25513291`).

## Version 1.0.1 (2026-12-22)

Updates from post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25472792`).
