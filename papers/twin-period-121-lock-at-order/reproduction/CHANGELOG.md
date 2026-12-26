# Changelog

## 1.0.3 (2026-12-23)

Revisions following post-release review of v1.0.2 (`doi:10.5281/zenodo.25567308`; Concept DOI `doi:10.5281/zenodo.25538677`):

- **Author block & metadata alignment**: Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on Page 1 of `main.tex` (previously only `.com` appeared in v1.0.1 and v1.0.2 despite earlier changelog notes); updated `Previous version (v1.0.2)` to `doi:10.5281/zenodo.25567308`; cleaned `pdfkeywords` to mathematical terms only; set `CITATION.cff` to `version: "1.0.3"` with placeholder DOI `10.5281/zenodo.25584630`.
- **Package surface wording & figure regeneration**: Updated `README.md` Overview with the explicit maximality search-band qualifier (`k+1`, `c in [max(k+4, c_mid-12), c_mid+13]`) and lowered Key result 3 from `"Trough Trigger"` to `"Trough-Threshold Consistency (L_res <= 4 at every cycle head so far; no mechanism proved)"`. Regenerated `fig1_h143.png` from the exact `TRANSITIONS` data so panel (b) title and legend read `"trough threshold (observed)"` instead of `"trough trigger"`. Also updated Section 1 prose from `"trough-trigger threshold"` to `"trough-threshold pattern"`.
- **Verifier hardening (`--negative` & `find_window`)**: Added optional `--negative` self-test mode (exit code `1` on tampered final reset window `1650 -> 1651`) to both `verify_h143.py` and `verify_allorders_h143.py`; widened `find_window`'s lower hint to `max(k + 3, prev_c0 - 30)` (increasing sign evaluations from `63,336` to `82,295`, `0` fallbacks) and corrected the `verify_allorders_h143.py` docstring to reflect that `o(m)` is supplied via `J_34`. The existing check identifier `Thm3_trough_trigger_and_25_biconditional` is retained in this patch release for continuity.
- **Hausdorff qualification & DOIs**: Qualified the Section 1 Hausdorff connection as the `a=2` shadow of classical complete monotonicity and added DOIs `10.1007/BF01378337` (I) and `10.1007/BF01279032` (II).
- **Corollary 1 arithmetic**: Corrected the expected whiplash delta from `"+9 or +10"` to `"+9 to +11"` to match the stated peak range `11--13` from `L_res(34)=2`.
- **Changelog cleanup**: Removed a duplicate `# Changelog` heading and corrected earlier `.org` notes in the v1.0.1 and v1.0.2 entries below.

## 1.0.2 (2026-12-23)

Revisions following post-release review of v1.0.1 (`doi:10.5281/zenodo.25558208`; Concept DOI `doi:10.5281/zenodo.25538677`):

- **Search-range qualification (Abstract, Section 1, Theorem 1)**: Explicitly scoped `k^*(m)` to `k+1` only inside `c in [max(k+4, c_mid-12), c_mid+13]`, noting that larger `k` and `c` outside this band are not excluded here.
- **Trough-threshold wording (Title, Abstract, Section 3, Theorem 3, Corollary 1, Figure 1 caption)**: Lowered `"Confirmation of the Trough-Trigger Mechanism"` / `"directly validating"` to `"Trough-Threshold Consistency"` / `"consistent with the trough-threshold pattern (L_res <= 4 at every cycle head so far); no mechanism deriving the threshold is proved here."` (README and figure panel (b) labels were subsequently updated in v1.0.3.)
- **References & external anchor**: Added H142 concept DOI `10.5281/zenodo.25536533`, series concept DOI `10.5281/zenodo.24763403`, and F. Hausdorff (1921), *Summationsmethoden und Momentfolgen I, II*, Math. Z. 9, 74–109; 280–299, with a connecting sentence in Section 1.
- **Domain, timing & metadata hygiene**: Narrowed `W(d,a)` domain to `d, a >= 2`; added `"on the release machine"` qualifier to Verification Summary runtimes; updated Page 1 date and `Previous version (v1.0.1): doi:10.5281/zenodo.25558208` (the `.org` URL was added to `main.tex` in v1.0.3); updated `CITATION.cff` to `version: "1.0.2"`, `type: article`, omitted `date-released`.
- **Unchanged**: Both verification scripts (`verify_h143.py`, `verify_allorders_h143.py`) and `fig1_h143.png` remained byte-identical to v1.0.1.

## Version 1.0.1

Revision addressing post-release review findings:

- Added `verify_allorders_h143.py`, a pure standard-library all-order sign verifier (`SHIFT = 1600` fixed-point integer arithmetic with exact error bound `< m+1` units and exact binary-splitting `Fraction` fallback; zero floating-point operations, zero `assert` statements, zero file writes). Dual isolated runs (`python3 -I -S -B` and `python3 -I -B -O`) produce byte-identical output and pass `3/3` checks across all `732` consecutive orders `6 <= m <= 737` (`63,336` evaluations, `0` fallbacks, `69/69` printed boundary/transition windows matched, `18,949` next-gap checks across `[max(k+4, c_mid-12), c_mid+13]` with `bad=0`).
- Revised the Abstract, Theorem 1 statement and proof, and Section 4 Verification Summary to state the exact scope of `verify_h143.py` versus `verify_allorders_h143.py` and to clarify that maximality of `k*(m)` over all larger `k` and `c` rests on explicit next-gap search bounds.
- Updated Table 2: narrowed the scope label of `Thm1_next_gap_clear_and_start_boundary` to `m=6 window and 34 jump pairs`, clarified `Thm1_35_plateau_offset_formula` checks recorded `k` against `2m-10+o`, and added the three `verify_allorders_h143.py` check rows.
- Defined `g_c(a) = W(c+1,a)/W(c,a)` and `f_{e,c}(a) = W(e,a)/W(c,a)` explicitly in Section 1.
- Updated Page 1 with `https://www.transoperability.com/`, Concept DOI (`10.5281/zenodo.25538677`), and Previous version (v1.0.0: `10.5281/zenodo.25538678`), and updated `CITATION.cff` (`version: "1.0.1"`, no `date-released`). (The `.org` URL was added to `main.tex` in v1.0.3.)

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25538678`).
