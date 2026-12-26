# Changelog

## 1.0.3 (2026-12-25)
- Post-release review revision of version 1.0.2 (`doi:10.5281/zenodo.25615240`).
- Updated `evidence/verify.py` docstring to match certified lower-bound scoping (removing legacy asymptotic/extinction phrasing), added `--negative` mutation controls (sign flip, mode-index shift, bracket shift; 3/3 caught, exit 1), and added strict CLI rejection for unknown flags (exit 2).
- Added the complete Neumann/Weyl scaled $LDL^\top$ residual inertia derivation inside the proof of Theorem 1 matching `certified_ldl_inertia`.
- Replaced the unminted DOI line and duplicate page-1 header, cited the verified `H19` DOI (`10.5281/zenodo.25615155`, concept `10.5281/zenodo.25615154`), marked post-release and affine-slope numerical checks as unarchived, and refined the title to "Three Certified Point-Inversion Witnesses".
- Cleaned `pdfkeywords` to topical terms only and added `www.transoperability.org` to the author block.

## 1.0.2 (2026-12-24)
- Post-release review revision: fixed the Davis-Kahan inequality scale error in Theorem 1 and `evidence/verify.py` (`norm2 * norm2` instead of `norm2 * norm2 * norm2`, homogeneous of degree 8), replacing the `10^11`-scale witnesses with refined `10^30`-scale witnesses (`WITNESS_SHA16=a9fcd5af0816ffe6`; all 23/23 pass).
- Revised Title, Abstract, Introduction, Open Question, `README.md`, and `evidence/verify.py` docstring to remove overclaimed "Asymptotic" and "Point-Inversion Extinction" wording, distinguish certified lower bounds from numerical full-spectrum counts, and report the post-release `10^8`--`10^10` point-inversion numerical check (`7 [2,2,3]`).
- Fixed Table 1 row `116,000` and Abstract: `P = 8 [2,4,2]` (corrected from `7 [2,3,2]`).
- Added full operator/symbol definitions in Section 1, separated Q- vs F2-perfection for point inversion, and cited Davis-Kahan (1970) and Forman (1998).
- Qualified the `109,000..115,300` / `115,400` sweep as sampled points (unarchived numerical checks).
- Corrected Concept DOI to `10.5281/zenodo.25509341`, removed duplicate DOI header line, and separated `H17` (`25543401`), `H18` (`25544896`), and `H19` references.

## 1.0.1 (2026-12-22)
- Previous public version (`doi:10.5281/zenodo.25546445`).
