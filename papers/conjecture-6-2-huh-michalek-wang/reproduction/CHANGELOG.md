# Changelog

## 1.0.2 (2026-12-25)

Post-release review remediation addressing all four required items and two recommended checks:

1. **Header and PDF metadata consistency:** Confirmed both `https://www.transoperability.com/` and `https://www.transoperability.org/` appear visibly on page 1, set `pdftitle` to use `Michałek`, and kept `pdfkeywords` free of internal/project labels.
2. **Verifier tokens, headers, and Lean header alignment:** Updated Python docstring and `VAMOS_V8_PASS` token to explicitly state 1 basis `(0,1,2,4)` of 65 across 5 nonclassical indecomposable cover types (`18,080` monomial checks). Updated C99 header and tokens to state `coeff_checks_nonzero_rhs=41649801/41649801` (sum of `|supp f_M^2|`, out of `92,466,484` total `(basis, monomial)` pairs), removed unimplemented standalone benchmark claims from the C header, and scoped `VAMOS_V8_C99_PASS` to `x = 1` (`r=1,m=4` and one `2+1+1` partition `r=1,m=3`). Scoped `Huh2610Rank3MatroidCorrelation.lean` header to arithmetic fragments only (not recompiled for v1.0.2).
3. **Step 1 enumeration proof:** Replaced the faulty intermediate claim in the third branch (`a_i = 0`, `b_j = 0`) with the `a_i = b_i` identity and decomposability contradiction argument, and added the `d = 1, 2` boundary sentences.
4. **Abstract and bibliography:** Replaced the dangling phrase `"classical cases above"` with `"classical bipartition, dual-cover, and r = m - 1 cases"`. Corrected Zhao–Zhou (arXiv:2611.15512) to `Q. Zhao and X. Zhou, Every rank-three matroid is Z-Rayleigh`. Added one sentence in Related Work clarifying that pointwise nonnegativity of a homogeneous polynomial does not imply coefficient-wise nonnegativity.
5. **CLI argument validation:** Both verifiers now reject unknown arguments with a usage message and exit code `2` while preserving `--negative` returning exit code `1` (`4/4 CAUGHT`).


## 1.0.1-rc1 (2026-12-24)
- Post-release review revision of version 1.0.0 (`10.5281/zenodo.25550408`; Concept DOI `10.5281/zenodo.25550407`).
- Added Wagner (2005, `arXiv:math/0403216`) basis-Rayleigh attribution and Zhao–Zhou (`arXiv:2611.15512`); repositioned our contribution as the strictly stronger coefficient-wise positivity plus exact equality characterization (`si(M) ≅ U_{3,3}`).
- Scoped Vámos `V_8` verifier statements accurately to match the shipped code: Python checks one basis `(0,1,2,4)` across the 5 nonclassical indecomposable cover types (`18,080` checks); C checks all 65 bases at `x = 1` for `r=1,m=4` and one `2+1+1` partition per basis (`r=1,m=3`).
- Clarified monomial check counts (`41,649,801` C checks and `2,442,368` Python checks are nonzero-RHS support sums, not all degree-6 pairs).
- Added the proof of the 4 indecomposable cover types for `1 <= d <= 3`, stated `1 <= d <= 3` and `1 <= r <= m` explicitly, clarified empty-set removal direction, and noted the `strict_x1` check.
- Corrected `U_{2,K}` deletion wording, qualified the two verifiers as independent implementations of the same generation scheme, added extension-completeness / canonical-invariance justification, and cited Step 2's support argument and the coloop line in Theorem 2's proof.
- Narrowed Lean 4 scope strictly to arithmetic fragments (not recompiled).
- Added `https://www.transoperability.org/`, fixed `Michałek` spelling in `CITATION.cff`, cleaned `pdfkeywords`, documented C `--negative`, renamed archive directory to public slug `rank3-matroid-correlation_1.0.1-rc1`, and refreshed `SHA256SUMS`.

## 1.0.0 (2026-12-23)
- Initial release presenting the coefficient-wise rank-at-most-three theorem and equality characterization.
