# Changelog

## 1.0.1 (2026-12-25)
- Retitled manuscript and separated certified witness lower bounds (`12/4/4`; no upper-bound certificate excludes unlisted modes) from exploratory full-spectrum float64 counts.
- Removed unminted version DOI line and duplicate page-1 DOI line; corrected Concept DOI to `10.5281/zenodo.25615154` in `.tex`, `README.md`, and `CITATION.cff`.
- Wrote out exact horizontal (`w_h(i,j)+13z+3i`), vertical (`w_v(i,j)+17z+5j`), and fiber/seam (`w_{z,base}+((7z+3i+5j) mod 11)`) edge weights in Section 1.
- Added `evidence/sweep_float64.py` and `evidence/sweep_float64_out.txt` reproducing the full-spectrum float64 sweep across all `873` nonconstant modes (no `(1,3,3,1)`-perfect mode above index `39`).
- Strengthened Davis-Kahan gap exposition (`neg(lo)=idx`, `neg(hi)=idx+1`, non-eigenvalue endpoints), cited Grunert-Kuhnel-Rote (2023), clarified witness generation is not archived/relied upon, updated `H17` (`10.5281/zenodo.25543401`) and `R2026` (v1.0.1, `10.5281/zenodo.25544896`), and sharpened the Open Question.
- Upgraded `evidence/verify.py`: renamed `ORDER_CHECK` to `PROFILE_CHECK`, added 3-mutation `--negative` CLI (exit `1`), and rejected unknown CLI flags (exit `2`).
- Cleaned `pdfkeywords` and updated author block to include `www.transoperability.org`.

## 1.0.0 (2026-12-24)
- New ultrastiff-coupling extension testing `w_{z,base} = 10^6` on `(6,4)`, `(7,3)`, `(7,4)` with `C_12` fiber (`873` nonconstant modes).
- Refined all `20` witnesses to integer scale `10^18` using 55-digit decimal shifted inverse iteration so every witness passes the homogeneous Davis-Kahan inequality and exact scaled LDL^T + Neumann/Weyl inertia brackets.
- Added exploratory float64 sweep across `w_{z,base}` in `{10^4, 10^5, 2e5, 5e5, 10^6}`.
