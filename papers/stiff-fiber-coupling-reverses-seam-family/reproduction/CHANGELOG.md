# Changelog

## 1.0.4 (2026-12-26)
- Aligned PDF metadata and house block with CHANGELOG: stripped non-topical keywords from `pdfkeywords` (keeping only the 7 domain keywords) and added `www.transoperability.org` to the page-1 author block.
- Omitted unminted own-version DOI line on page 1 and in `CITATION.cff`; retained Concept DOI `10.5281/zenodo.25507205` and added `1.0.3` (`10.5281/zenodo.25637188`) to previous public versions.
- Tightened the `evidence/verify.py` docstring to match the certified lower-bound wording in the manuscript (all executable logic and witness JSON unchanged).

## 1.0.3 (2026-12-26)
- Corrected the intermediate proof identity to `||v||_2^3 r` and matching verifier docstring.
- Corrected witness scale labels across package files from `10^10` to `10^18` with verifier scale check.
- Removed obsolete pending-DOI header line; added complete Laplacian edge-weight formulas in Section 1.
- Added 4-mutation negative controls (`--negative`) and renamed `ORDER_CHECK` to `PROFILE_CHECK`.
- Added PL Morse and Wang sequence references and reported the minimum Davis-Kahan margin (~9.73e6).
