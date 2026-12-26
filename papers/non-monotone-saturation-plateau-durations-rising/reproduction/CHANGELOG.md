# Changelog

## 1.0.2 (2026-12-23)

Revisions following post-release review of v1.0.1 (`doi:10.5281/zenodo.25555698`; Concept DOI `doi:10.5281/zenodo.25535623`):

- **Search-range qualification (Abstract, Theorem 1, `README.md`)**: Explicitly stated the verified search range `k <= k_0(m) + 6` and `2 <= c - k <= 220` wherever plateau certification and maximality are claimed, and aligned Theorem 1 item 2 with the full range actually checked by `verify_allorders_h136.py` alongside the exact `Q` check in `verify_h136.py`.
- **Asymptotic slope wording (Abstract, Theorem 2, Remark 1, `README.md`)**: Softened the slope remark from "indicating an effective asymptotic slope" to "giving an empirical tail density consistent with, but not proving, an asymptotic slope above 2", and clarified that "saturated" refers to the four observed plateaus `o in {9,10,11,12}`.
- **External reference (Section 1 & References)**: Added Hausdorff (1921), *Summationsmethoden und Momentfolgen*, *Math. Z.* 9, 74–109; 280–299, anchoring alternating forward differences in classical complete monotonicity.
- **Table 1 indexing convention**: Added explicit definitions `L_pre(o) := L(m_o - 1)` and `L_res(o) := L(m_o)` in the Table 1 caption and renamed the column header to `L_pre(o+1)`.
- **House layout & metadata**: Added both `https://www.transoperability.com/` and `https://www.transoperability.org/` to Page 1; reordered end matter to Open Questions, Acknowledgments., Use of AI tools., References; stripped internal `pdfkeywords` metadata; updated `CITATION.cff` (`type: article`, placeholder DOI `10.5281/zenodo.25563773`, omitted `date-released`).
- **Unchanged**: `verify_h136.py`, `verify_allorders_h136.py`, and `fig1_h136.png` remain byte-identical to v1.0.1.

## 1.0.1 (2026-12-23)

Revisions following post-release review of v1.0.0 (`doi:10.5281/zenodo.25535624`; Concept DOI `doi:10.5281/zenodo.25535623`):

- Added `verify_allorders_h136.py` using rigorous 1200-bit scaled integer interval bounds to verify every order `6 <= m <= 240` across `k_0 <= k <= k_0 + 6` and `2 <= c - k <= 220`.
- Scoped `k_max(m)`, `c_min(m)`, and `c_max(m)` in Section 1 to the verified search range.

## 1.0.0 (2026-12-23)

- Initial public release (`doi:10.5281/zenodo.25535624`).
