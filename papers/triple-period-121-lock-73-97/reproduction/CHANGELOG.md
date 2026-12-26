# Changelog

## Version 1.0.3 (2026-12-24, revision after post-release review of v1.0.2)

Concept DOI: `10.5281/zenodo.25537552`
Previous version (v1.0.2): `10.5281/zenodo.25573407`

1. **Section 1 definitions & failure direction**: Added explicit definitions of `k*(m)` (largest admissible `k`, following `k_max(m)` in `doi:10.5281/zenodo.25463835`), forward difference `Delta`, the failure direction `A(m,k,c) <= 0`, `J_40 = (m_1, ..., m_40)` before first use, and `cycle head` (`D_o = 25` starting a saturated-tail block). Identified `TRANSITIONS` in `verify_h145.py` as the source of `[c_min, c_max]` defining `L_pre` and `L_res`.
2. **Page 1 URL & `pdfkeywords` alignment**: Placed both `https://www.transoperability.com/` and `https://www.transoperability.org/` on Page 1; pruned non-topical `pdfkeywords` to mathematical terms only; updated `CITATION.cff` to v1.0.3.
3. **`verify_h145.py` CLI guard, negative trap, and token rename**: Added strict `sys.argv` handling (unknown args print usage to stderr and exit `2`), `--tail-only` (Checks 3-5), and `--negative` (mutating `o=40` `cmax_res` from `1983` to `1982` so Check 5 fails with exit `1`). Renamed Check 3 output token from `Thm1_41_plateau_offset_formula (plateaus=41, bad=0)` to `Thm1_40_plateau_offset_formula (transitions=40, bad=0)` and aligned Table 2 and Proof of Theorem 1. Checks 1-2 rational arithmetic logic is unchanged from v1.0.2 and was not re-executed in full in this revision.
4. **Refinements & bibliography**: Added `"Tabulated"` to title, `pdftitle`, `CITATION.cff`, and `README.md`; clarified why `m_12` (`L_res = 4`, opening the first `97`-block) is excluded from the six saturated-tail cycle heads after `m_12`; noted follow-up `doi:10.5281/zenodo.25496656` (`o=72`, `L_res=19`, cycle-head trough `7`) in Observation 1 and Open Question 2; removed `"placeholder for this revision"` wording from `README.md`; narrowed Acknowledgments to Hausdorff and Liu--Pego; added Liu & Pego's 2026 corrigendum (`Trans. Amer. Math. Soc. 379, 3009--3010`, `doi:10.1090/tran/9582`).

## Version 1.0.2 (2026-12-23, revision after post-release review of v1.0.1)

Concept DOI: `10.5281/zenodo.25537552`
Previous version (v1.0.1): `10.5281/zenodo.25551474`

1. Qualified `"largest width"` claims strictly to `1 <= o <= 40` across title, `pdftitle`, figure panel (a), Table 1, `CITATION.cff`, and `README.md`.
2. Separated tabulated sequence `J_40` from unproved jump-list completeness, intermediate orders (`797` of `878`), untested window interiors (`1727` of `1960`), and maximality of `k*(m)`.
3. Added definitions of `W(d,a)`, `f_{d,c}(a)`, `g_c(a)`, `o`, `m_o`, `k_pre`, `k_res`, `L_pre`, `L_res`, `D_o`, `Delta L_res`, and `saturated tail`.
4. Added origin DOIs (`25461831`, `25463835`, `25464255`, `25496656`), `Hausdorff (1921)`, and `Liu & Pego (2016)`.
5. Demoted Corollary 1 to Observation 1, clarified Table 2 row 3, and updated `fig1_h145.png` panel (a).

## Version 1.0.1 (revision after post-release review of v1.0.0)

Concept DOI: `10.5281/zenodo.25537552`
Previous version (v1.0.0): `10.5281/zenodo.25537553`

1. Corrected the three `97^3` block ceilings from `(7,7,8)` to `(6,7,8)`.
2. Narrowed scope to `81` evaluated orders and qualified `"largest width through o=40"`.
3. Aligned Page 1 author block and `CITATION.cff`.
