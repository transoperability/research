# Changelog

## Version 1.0.5 (December 2026)

Following post-release review of Version 1.0.4 (`doi:10.5281/zenodo.25574242`), Version 1.0.5 reconciles the archive metadata and tightens four proof and exposition steps while leaving `verify_bipartite_dcut.py` and `LICENSE` unchanged:

- **Archive record and metadata alignment:** Reconciled all reported byte sizes and SHA-256 hashes in `README.md` and `RUN_RECORD.md` with the packaged files, standardized the checksum manifest filename to `SHA256SUMS.txt` matching `sha256sum -c SHA256SUMS.txt`, added concept DOI `10.5281/zenodo.25404542` to `CITATION.cff` (omitting unminted version `doi` and `date-released`), restored both official URLs (`transoperability.com` and `transoperability.org`) on Page 1, removed organization tags from `pdfkeywords`, and labeled `[3]` (`Jung2026MultiBlock`) with its concept DOI `10.5281/zenodo.25404620`.
- **Exposition and proof polish:** Explicitly selected a nontrivial active cut `S` in the Section 1 `n >= 5` strictness argument, added the algebraic identity for `r(q-s) + (p-r)s <= pq` in Theorem 2.2, stated the `1/c_{r,s}` rescaling explicitly in Theorem 4.4 Case 1, noted the continuous `delta(A)` sweep of `(0, rho_CUT(p,q)]` in Figure 1, and clarified the all-singleton condition `n = k >= 5` in Open Question 1.

## Version 1.0.4 (December 2026) — `doi:10.5281/zenodo.25574242`

- Corrected the concept DOI to `doi:10.5281/zenodo.25404542`, completed the Section 1 `n >= 5` proof and Corollary 3.2 justifications, added Remark 4.3 and the `--negative` verifier control, and refined prior-work citations.

## Version 1.0.3 (December 2026) — `doi:10.5281/zenodo.25561735`

- Calibrated the opening Abstract sentence and replaced the Section 1 pentagonal-facet example with the unit-circle proof via Theorem 3.1.

## Version 1.0.2 (December 2026) — `doi:10.5281/zenodo.25546705`

- Clarified star-cut bridge rescaling, Lemma 4.1 moment conditions, Open Question 1 scope, and the Branden–Huh DOI.

## Version 1.0.1 (December 2026) — `doi:10.5281/zenodo.25511096`

- Corrected the `n = 3, 4` boundary remark, Lemma 2.1 coordinate exponent, and Corollary 3.2 `C`-invariance deduction.

## Version 1.0.0 (December 2026) — `doi:10.5281/zenodo.25404543`

- Initial release.
