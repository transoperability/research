# Changelog

## 1.0.1 — 2026-12-25
- **Must-Fix 1 (definitions & citations):** restored explicit definitions of `W(d,a)`, `f_{d,c}(a)`, and `g_c(a)` for `d, a >= 2` in Section 1 with citation to `doi:10.5281/zenodo.25461831`; added citations to companion releases `25462245`, `25463835`, `25536678`, `25536692`; cited `knuth1997` and `graham1994` in the body.
- **Must-Fix 2 (claim scope):** narrowed Abstract, Section 1, Theorem 1, Table 1, and Section 3 to state that `verify_h168.py` checks outer positive brackets, three interior nonpositive probes, and three sampled next-gap clearance points (plus exhaustive `m=6`), while full interior contiguity, maximality of `k`, and intermediate orders remain open.
- **Must-Fix 3 (sign convention):** renamed Table 1 column header to `L_res(o)-L_res(o-1) / milestone` so backward table differences do not collide with the forward difference `Delta L_res(o) = L_res(o+1)-L_res(o)` in Theorem 3.
- **Must-Fix 4 (plateau count & jump wording):** clarified `210` duration-determined transitions plus `m=6` and ongoing plateau at `m=5020`; restated Section 1 jump as offset `o(m)` jumping by `+1` (`k_res - k_pre = 3`).
- **Must-Fix 5 (verifier usability):** added `--part 1|2`, `--tail-only`, `--negative-test`, progress output every 25 rows, and strict rejection of unknown flags (exit `2`) to `verify_h168.py`; documented estimated runtime (`~7-15 minutes` single-core unsplit; `<1 s` tail-only).
- **Must-Fix 6 (stale labels):** updated stale failure labels `Thm1_201_...` / `Thm1_202_...` and Check 3 label to `Thm1_211_transitions_offset_relation (transitions=211, bad=0)`.
- **Must-Fix 7 & metadata alignment:** stripped legacy terms from `pdfkeywords`, added `https://www.transoperability.org/` alongside `.com` on Page 1, removed self-DOI line, updated `CITATION.cff` (`version: "1.0.1"`, `license: "CC-BY-4.0"`, omitted unassigned version DOI), fixed `README.md` figure range (`150 <= o <= 211`), fixed Abstract `"Five milestones"` -> `"Four milestones"`, and clarified Open Questions item 2 (`L_res(204)=13 -> 33`, record `31 -> 33`).
- **Recommended 1, 3, 4:** scoped records as `"through o=211"`, explained dyadic floor/ceil enclosure soundness and fallback in Section 3, and confirmed `150 <= o <= 211` in Figure 1 caption.
- **Unchanged:** `TRANSITIONS`, `alt_diff_sign`, and `fig1_h168.png` remain byte-identical to v1.0.0.

## 1.0.0 — 2026-12-22
- Initial release (`doi:10.5281/zenodo.25518573`).
