# Changelog

## 1.0.2 — 2026-12-24
- Concept DOI: `10.5281/zenodo.24763403`
- Previous version (v1.0.1): `doi:10.5281/zenodo.25548945`
- Prior version (v1.0.0): `doi:10.5281/zenodo.25487245`
- **Scope alignment (post-release review):**
  - Narrowed the title, Abstract (opening and closing), `Theorem 2`, `Theorem 3`, and Figure 1 caption so all spacing, block-pattern, record, and biconditional statements are explicitly conditional on completeness of the tabulated jump set `J_60` and full-`c` contiguity with no stray islands (neither certified across intermediate orders or all `c` by `verify_h152.py`).
  - Replaced `"all-time record"` wording with series-table phrasing (`"largest value in the tabulated series through o=60"`).
  - Clarified immediately after the definition of `L(m,k)` that `L_pre` and `L_res` denote widths of tabulated brackets `[c_min, c_max]` rather than exhaustively certified full-`c` sets.
  - Added the definition/origin of `Phi_m(k,c) = (-1)^m Delta^m (k g_c + f_{c-k,c})(2)`, rationale for `c >= k + 3` (`c - k >= 3` keeps `W(c-k, .)` in the positive defect regime), and an explicit note that existence/finiteness of `k*(m)` are not proved analytically here.
  - Corrected the `m = 1367` (`o = 60`) statement in the Abstract and `README.md` from `"crossing c=3000"` to `"lying entirely above c=3000"` (`[3017,3102]` and `[3054,3070]`).
  - Fixed mixed departure/arrival indexing in `Theorem 3(3)` (`"breaking Delta L_res(44) = +11, attained on arrival at o=45"`) and added a clarifying Table 1 caption/header note for `D_{o-1}` and `Delta L_res(o-1)`.
- **Verifier and citations (post-release review):**
  - Renamed Check 3 in `verify_h152.py` and Table 2 from `Thm1_61_plateau_offset_formula` to `tabulated_offset_arithmetic`.
  - Added `--negative` tamper control to `verify_h152.py` (perturbs `o = 60` reset endpoint `3070 -> 3071`, expects exit code `1`) and added the `Eq. (1)` equivalence note to the docstring.
  - Added Hausdorff (1921, `doi:10.1007/BF01279032`) and Widder (1941) references; added verified DOI for the block-6 paper (`10.5281/zenodo.25477955` / `10.5281/zenodo.25545601`) and marked unverified individual DOIs transparently.
- **House metadata:**
  - Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1.
  - Updated `CITATION.cff` to version `1.0.2` with placeholder DOI `10.5281/zenodo.25580906` (omitting `date-released`) and cleaned PDF metadata keywords.
- All 60 transition-pair data rows, `J_60`, window bounds, and `fig1_h152.png` remain unchanged.

## 1.0.1 — 2026-12-23
- Narrowed `Theorem 1` to the 121 evaluated orders; restructured `Open Questions` into four parts (`doi:10.5281/zenodo.25548945`).

## 1.0.0
- Initial release (`doi:10.5281/zenodo.25487245`).
