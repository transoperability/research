# Changelog

## Version 1.0.1 (2026-12-24) — post-release review

- **Full-window tie scan**: Expanded `verify_h125.py` tie scan from `c <= 5h + 20` to the entire windows `I_h^(1)` and `I_h^(2)` for all `6 <= h <= 100`; updated Abstract and Section 3 accordingly.
- **Corollary IV & Theorem 2 proofs**: Added explicit proof of Corollary 3 with all-positive shifted expansions in `t = h - 11 >= 0` at `c = h^2 - 2h - 3` (proving upper-island survival for all `h >= 11`), added Descartes' rule of signs expansion in `s = c - h - 2 >= 0` (proving a unique crossing on `c >= h + 2`), and noted citation dependencies for Regimes II and III.
- **Regime I qualification**: Clarified that the common window is empty for `3 <= h <= 5`, while `I_5^(2) = {9,10,11,12}` is already non-empty for `D_2`.
- **Normalization & metadata**: Aligned Section 1 normalization constants to `C_1 = h + 2c - 2`, `C_2 = h + 2c - 1`; corrected Concept DOI to `10.5281/zenodo.25546393` (previous v1.0.0: `10.5281/zenodo.25546394`); updated bibliography with concept DOI `10.5281/zenodo.25546386` and follow-up `10.5281/zenodo.25459546`; added `CC-BY-4.0` license and `doi: "10.5281/zenodo.25611525"` placeholder in `CITATION.cff`.
- **Negative control & CLI**: Added `--negative` flag (exit 1) and strict CLI argument parsing (exit 2) to `verify_h125.py`, plus `C_i` and `(8,14)` tie checks.
- **Open Questions & layout**: Updated Open Question 1 to the `h^(3/2)` scaling; refined Table 1 caption, keywords, `pdfkeywords`, and Acknowledgments; added both `.com` and `.org` URLs on Page 1.
