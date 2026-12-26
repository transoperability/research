# Changelog

## Version 1.0.4 (December 2026)

Following post-release review of Version 1.0.3 (`doi:10.5281/zenodo.25561735`):

- **Concept DOI and metadata hygiene:** Corrected the concept DOI to `doi:10.5281/zenodo.25404542` across Page 1 of `bipartite-lorentzian-dcut.tex`, `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `CHANGELOG.md`; aligned all reported PDF and `.tex` byte sizes, SHA-256 hashes, and `sha256sum -c SHA256SUMS.txt` commands with the actual bundle files; and cleaned `pdfkeywords` and Page 1 URLs.
- **Proof closures and scope:** Completed the Section 1 `DCUT_n subsetneq Lor_n^+` (`n >= 5`) proof with the explicit `(ker M)^perp = range M` and `d_i > 0` contradiction steps; added the nontrivial active cut and `c_{AB} > 0` justifications in Corollary 3.2; added the convex-hull justification for `rho_CUT(p,q)` in Table 1 and Section 5, the `lambda_{r,s}` normalization in Theorem 2.2, Remark 4.3 (single-orbit divisibility criterion), the Abstract `(u_i, v_j)` scale note, the Figure 1 caption pointer to Table 1, and the `v_0 = 2, T = 2` footnote in Lemma 4.2.
- **Prior-work boundaries and verifier control:** Clarified the quadratic `L_n^2` specialization of Branden–Huh [1], specified chapter citations in Deza–Laurent [2], explicitly attributed the classical Bezout identity in Section 1, cross-cited the subsequent multi-block study [3] (`doi:10.5281/zenodo.25404621`) in Open Question 1, thanked Branden, Huh, Deza, and Laurent in Acknowledgments, and added a `--negative` falsification control (exit code 2) to `verify_bipartite_dcut.py`.

## Version 1.0.3 (December 2026) — `doi:10.5281/zenodo.25561735`

- Calibrated the opening Abstract sentence and replaced the Section 1 pentagonal-facet example with the unit-circle proof via Theorem 3.1.

## Version 1.0.2 (December 2026) — `doi:10.5281/zenodo.25546705`

- Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25511096`), clarified star-cut bridge rescaling, Lemma 4.1 moment conditions, Open Question 1 scope, and the Branden–Huh DOI.

## Version 1.0.1 (December 2026) — `doi:10.5281/zenodo.25511096`

- Corrected the `n = 3, 4` boundary remark, Lemma 2.1 coordinate exponent, and Corollary 3.2 `C`-invariance deduction.

## Version 1.0.0 (December 2026) — `doi:10.5281/zenodo.25404543`

- Initial release.
