# Changelog

## 1.0.2 (26 December 2026)
- Corrected Concept DOI attribution on page 1, README.md, and RUN_RECORD.txt from 10.5281/zenodo.24731867 to 10.5281/zenodo.25315083 (separating the companion series Concept DOI 10.5281/zenodo.24731867).
- Defined right-hand block endpoints x_j, step overhangs delta_k := x_k - x_{k+1} >= 0, and total overhang S = sum_k delta_k = x_1 explicitly in Section 1 and the Abstract.
- Clarified the one-on-one (spinal) model scope and added external bibliography entries: Hall (2005, doi:10.1119/1.2074007), Paterson--Zwick (2009, doi:10.1080/00029890.2009.11920907), and Paterson--Peres--Thorup--Winkler--Zwick (2009, doi:10.4169/000298909X474855).
- Replaced the shorthand Abel-summation reference in Theorem 1 with a complete three-line dual-weight proof (lambda_k = 1/M_k - 1/M_{k+1}, lambda_N = 1/M_N) including uniqueness.
- Added the monotonicity proof for r(k) = q/(q-1) - k/(q^k - 1) and explicit "sharp in both senses" limit arguments in Theorems 2(3) and 3(3).
- Added the S_geo,2(delta) column to Table 1 and updated the caption; upgraded Open Questions "Start here" with the closed optimal value 4/5 for delta=0, eps=1/5, N=4.
- Extended Appendix A with an explicit theorem numbering map and honest verification coverage statement; expanded verification/verify_release.py with dual-weight checks (dual=144), full Table 1 checks (tab1=30), geometric sharpness witnesses (thm3=4), and 6 negative controls (neg_ctrl=6).

## 1.0.1 (23 December 2026)
- Revised the Abstract to distinguish the overhang-maximizing tipping-step cutoffs (Theorem 2) from arbitrary-step floor feasibility, and added Theorem 2' (sharp free-step cutoffs and geometric persistence threshold).
- Corrected Table 1, row N=32, column S_lin(delta) from 3.082620 to 3.082621.
- Added exact rational checks for Theorem 2' cutoffs and Table 1 N=32 rounding inside verification/verify_release.py.

## 1.0.0 (16 December 2026)
- Initial release establishing Theorem 1 (exact contact-margin scaling), Theorem 2 (tipping-step collapse vs. geometric persistence), Table 1 at delta = 1/1000, and exact rational verification script.
