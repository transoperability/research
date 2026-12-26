# Changelog

## 1.0.2 — 2026-12-22

- Post-release review corrections:
  - Clarified in the Abstract, Section 1, Theorem 1(2) proof, and Figure 1 caption that `[v_feas_min(L, d), v_2pt^R]` is the two-point sweep window while the full feasible variance range is `[v_feas_min(L, d), d/2]` (with proof line `Y^2 <= L Y^- + R Y^+`). Noted `1,150` distinct `(L, d, v)` triples among `1,230` grid indices.
  - Added the explicit ordering `0 < a^o <= b^o` and rational data hypothesis `(d, v)` in Theorem 1(1), corrected `M_3(d, v) in Q_{>=0}` (zero iff `v = d^2`), and stated the reflected orientation `a^o > b^o` (`mu_3 = -sqrt(M_3)`).
  - Scoped Theorem 1(2) support equivalence cleanly into `d <= R` (ordered pair) vs. `d > R` (reflected law at `v = v_2pt^R` with `mu_3 = -sqrt(M_3)`).
  - Renamed the Section 2 heading, `pdfsubject`, and `verify_mmv_below_edge.py` docstring from "minimal-denominator" to "Stern--Brocot rational" enclosures.
  - Standardized the page-1 house block (both websites, full ORCID URL, `Previous public version DOI`), added `T1`/`lmodern`, added the 4-part `Open questions` lead-in (`Settled.`, `Open.`, `Decisive step.`, `Start here.`), and corrected `SHA256SUMS.txt` to `SHA256SUMS` in `README.md`.

## 1.0.1 — 2026-12-22

- Post-release review corrections:
  - Abstract, Section 3, and Section 4: Corrected the Stern--Brocot denominator-sum reduction count from `281/286` irrational points (`98.3%`) to `280` of the `286` irrational points (`97.9%`), noting that `281` of all `305` points includes the exact-square witness `(1/2, 1/4, 1/15)`.
  - Table 1 (`Decimal 10^-3 bracket` column): Replaced exact values on the three exact-square rows with their true width-`10^-3` decimal brackets: `[1/125, 9/1000]` for `(1/2, 1/2, 8)`, `[1/125, 9/1000]` for `(1/2, 2/3, 4)`, and `[3/500, 7/1000]` for `(1/2, 1/2, 5)`.
  - `verify_mmv_below_edge.py`: Separated the non-square (irrational) comparison count (`SB_BEATS_DEC_IRRAT=280/286`) from the total count (`SB_BEATS_DEC_ALL=281/305`).

## 1.0.0 — 2026-12-19

- Re-indexed the 1,230-point canonical sweep directly onto `[v_feas_min(L, d), v_2pt^R]` (100% feasible, 0 empty; 30/30 left-clipped pocket points dual-certified).
- Proved the exact interior two-point radical-squared third-moment law `M_3(d, v) = 4v^3(v - d^2)/d^2`, support equivalence, and exact rational-square parametrization `v = d^2/(1 - s^2)` (19/305 grid points).
- Certified width-`10^-3` decimal and Stern--Brocot enclosing brackets on all 305/305 `BELOW_EDGE_INTERIOR_2PT` points.
- Added pure exact-rational verifier `verify_mmv_below_edge.py` (`9/9` checks passed, `DIFF_BYTES=0`, `NEG_RC=2`, zero floats, zero asserts) and two-panel vector figure `fig1_below_edge.pdf`.
- Compiled two-page A4 manuscript with zero warnings, zero overfull boxes, and zero errors.
