# Changelog

## 1.0.2-rc2 (2026-12-14)
- Populated `pdftitle` and `pdfauthor` in `paper/main.tex` `\hypersetup` so `pdfinfo` reports full Title, Author, and Keywords metadata; recompiled `paper/main.pdf` and resealed `SHA256SUMS`.

## 1.0.2-rc1 (2026-12-13)
- Added the exact bank-0 forcing proof (`52*xi_0 + 49*xi_2 >= 81/500`, minimum `81/26000` vs `>= 81/24500` when `xi_0 = 0`, strict gap `243/1274000`) directly on Page 1 (Abstract and Section 1).
- Added Section 4.1 (`Proposition 1`) and a threshold-hierarchy table separating the positive dual-margin range `0 < E < 355/3469`, the unique-feasibility range `70/851 < E < 355/3469` (`F(E) = {{2}}`), and the Round-2 stall ceiling `E <= 30/259`, with exact blocking constraints at both ends (`140*U_1 + 50*L_2 + 87*(r_0 >= 1-E) + 104*(r_2 >= l_2(E))` at `70/851` and `Delta(E) = 0` at `355/3469`).
- Added standalone exact rational verifier `verification/verify_e10_tolerance_ranges.py` (101 `Fraction` checks, `floats=0, asserts=0, divs=0`, verified under `-I -B` and `-I -B -O`).
- Updated Appendix A archive/script filenames (`1.0.2-rc1.zip`, `verify_cds_select_20261203_v2.py`, `verify_e10_tolerance_ranges.py`) and aligned institutional metadata (`B2AGI · TRANSOPERABILITY`, `https://www.transoperability.com/` before `https://www.transoperability.org/`, four common keywords).
- Preserved `verification/CdsSelectObstruction.lean` byte-identical from `v1.0.1`.

## 1.0.1 (2026-12-09)
- Corrected and consolidated Lean 4 and exact rational verification record (`doi:10.5281/zenodo.24984996`).

## 1.0.0 (2026-12-04)
- Initial release establishing failure of greedy clip-set selection at a three-bank inverter stall (`E = 1/10`), union-closure obstruction on Proposition L.7 (`E = 17/100`), and single-bank branching invariant.
