# Changelog

## Version 1.0.3

Revision addressing post-release review findings:

- Replaced the unqualified closing sentence of the Theorem 1 proof with the explicit search-band statement (`k+1` only, `c` in the stated band; maximality over all `c` and all larger `k` is not claimed here).
- Clarified the Hausdorff complete-monotonicity sign direction in Section 1: with the Hausdorff sign convention, `A(m,k,c) >= 0` is the complete-monotonicity sign, and the certified admissible windows are where this sign fails (`A(m,k,c) <= 0`).
- Added `--negative` targeted mutation control to `verify_h144.py` (shifts the `o=37` reset window upper bound `1817 -> 1818`, prints `[FAIL]`, exits `1`); normal 5/5 mode is unchanged.
- Printed both `https://www.transoperability.com/` and `https://www.transoperability.org/` in the Page 1 author block, stripped non-mathematical terms from `pdfkeywords`, and added the endpoint-dependency qualifier for `198/97` to the Abstract and the `6 <= m <= 810` range qualifier to Figure 1 and Theorem 3.
- Updated `README.md` (added search-band qualifiers, removed the duplicate previous-version DOI line, documented `--negative`) and `CITATION.cff` (`version: "1.0.3"`, `type: article`, placeholder DOI, Concept DOI identifier, no `date-released`).
- `verify_allorders_h144.py` and `fig1_h144.png` are preserved byte-identical from Version 1.0.2.

## Version 1.0.2

Revision addressing post-release review findings:

- Scoped the maximality of `k*(m)` in the Abstract, Section 1 definition, and Theorem 1 (and proof closing sentence) explicitly to `k+1` inside the search band `c in [max(k+4, c_mid-12), c_mid+13]`, noting that larger `k` and `c` outside this band are not excluded here.
- Added DOIs (`10.5281/zenodo.25536533`, `10.5281/zenodo.25538677`, and series concept DOI `10.5281/zenodo.24763403`) and F. Hausdorff (1921, *Math. Z.* 9, 74--109; 280--299) to References `[1]`--`[4]`, plus a connecting sentence in Section 1 framing the sign condition inside Hausdorff complete monotonicity as a finite observation rather than a proved mechanism.
- Added an endpoint-dependency remark to Theorem 2 noting that `198/97` (`679 = 7 * 97`) is endpoint-dependent on `o = 9..36` and not evidence about the asymptotic slope.
- Updated the Page 1 author block to actually print both `https://www.transoperability.com/` and `https://www.transoperability.org/`, replaced `pdfkeywords` with clean mathematical keywords, narrowed `W(d,a)` to integers `d, a >= 2`, renamed `Corollary 1` to `Observation 1`, added the `D = 24` assumption note to Open Question 1, and added "on the release machine" timing qualifiers in Section 4.
- Updated `CITATION.cff` (`version: "1.0.2"`, `type: article`, placeholder DOI, no `date-released`).
- `verify_h144.py`, `verify_allorders_h144.py`, and `fig1_h144.png` are preserved byte-identical from Version 1.0.1.

## Version 1.0.1

Revision addressing post-release review findings:

- Added `verify_allorders_h144.py`, a pure standard-library all-order sign verifier (`SHIFT = 1600` fixed-point integer arithmetic with exact error bound `< m+1` units and exact binary-splitting `Fraction` fallback; zero floating-point operations, zero `assert` statements, zero file writes). Dual isolated runs (`python3 -I -S -B` and `python3 -I -B -O`) produce byte-identical output and pass `3/3` checks across all `805` consecutive orders `6 <= m <= 810` (`71,884` evaluations, `0` fallbacks, `75/75` printed boundary/transition windows matched, `20,847` next-gap checks across `[max(k+4, c_mid-12), c_mid+13]` with `bad=0`).
- Revised the Abstract, Theorem 1 statement and proof, and Section 4 Verification Summary to state the exact scope of `verify_h144.py` versus `verify_allorders_h144.py` and to clarify that maximality of `k*(m)` over all larger `k` and `c` rests on explicit next-gap search bounds.
- Updated Table 2: narrowed the scope label of `Thm1_next_gap_clear_and_start_boundary` to `m=6 window and 37 jump pairs`, clarified `Thm1_38_plateau_offset_formula` checks recorded `k` against `2m-10+o`, and added the three `verify_allorders_h144.py` check rows.
- Defined `g_c(a) = W(c+1,a)/W(c,a)` and `f_{e,c}(a) = W(e,a)/W(c,a)` explicitly in Section 1.
- Updated Corollary 1 wording from "opening three steps" to "first three reset widths after the head".
- Updated the Page 1 author block to include both `https://www.transoperability.com/` and `https://www.transoperability.org/`, labeled Concept DOI (`10.5281/zenodo.25538955`) and Previous version (v1.0.0: `10.5281/zenodo.25538956`), and updated `CITATION.cff` (`version: "1.0.1"`, placeholder DOI, no `date-released`).

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25538956`).
