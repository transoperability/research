# Run record — version 1.0.6, 24 December 2026

Replay from `informatica-nq-zhu-1.0.6` (extending version 1.0.5, 23 December 2026).

| Step | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` (root, single manifest) | PASS | All 21 archive files verified (`witnesses/SHA256SUMS` removed so the archive contains exactly one `SHA256SUMS`) |
| `gcc -std=c11 -O2 -Wall -Wextra -Werror verification/zhu_exact_explorer.c` | UNCHANGED | Unmodified from 1.0.5; `witnesses/zhu_exact_out.txt` unchanged |
| `python3 -I -B verification/verify_nq_zhu.py` | PASS | `ALL CHECKS PASS (0 FAIL)` (0-byte diff vs `-I -B -O`, `stderr=0`) |
| `python3 -I -B verification/verify_nq_zhu_v2.py` | PASS | `ALL CHECKS PASS (0 FAIL)` (0-byte diff vs `-I -B -O`, `stderr=0`) |
| `python3 -I -B verification/verify_nq_zhu_v3.py` | PASS | `ALL CHECKS PASS (0 FAIL) -> ZHU Q1+Q2 finite cells + arithmetic identities for general t (q>=t+1), q=4 t=4, q=3 t=3; general formulas remain conjectures (paper, Appendix A)` (0-byte diff vs `-I -B -O`, `stderr=0`) |
| `python3 -I -B verification/verify_zhu_census.py` | PASS | `CENSUS VERIFIED: 9 recorded maxima + (4, 1, 3, 8, 4) witness N=44 (maximality by C census).` (0-byte diff vs `-I -B -O`, `stderr=0`) |
| `python3 -I -B verification/verify_zhu_n9_exact.py` | PASS | `EXACT N_3(9,2,3,4) = 47; 11560 pairs, 8289 satisfy the third distance test.` (0-byte diff vs `-I -B -O`, `stderr=0`) |
| `python3 -I -B verification/verify_zhu_n9_exact_ext.py` | PASS | `N_3(9,1,3,4)=61`, `N_3(9,1,4,4)=57`, `N_3(9,2,3,3)=15`, `N_3(9,2,3,5)=55` (`ALL 4 N=9 EXACT CHECKS PASS (0 FAIL)`, 0-byte diff vs `-I -B -O`, `stderr=0`) |
| `pdflatex paper/main.tex` (2 passes) | PASS | `13 pages`, `0` errors, `0` warnings, `0` overfull boxes |
| Visual PNG audit (130 DPI) | PASS | Modified pages (`p. 1`, `p. 8`) visually inspected |
| Lean 4 (`ZhuNqBounds.lean`, `ZhuNqGeneralBounds.lean`) | UNCHANGED | Unmodified from 1.0.2; Lean binary not installed in this build environment |

## Release candidate

- Release candidate: `1.0.6` (prior published version `1.0.5`: https://doi.org/10.5281/zenodo.25552214; concept record: https://doi.org/10.5281/zenodo.24706677)

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25602700
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
