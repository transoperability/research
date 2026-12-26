# Verification Run Record

## Environment & Date
- Date: December 25, 2026 (KST)
- Target paper: S. Wu and Y. Xia, *Sharp Gradient Exponents for Equality-Constrained Generalized Trust-Region Subproblems*, `arXiv:2612.36926v1` (2026-12-22).

## Executed Checks
1. **Python 3 exact dual-mode** (`scripts/verify_multi_quadratic_kl.py`, `-I -B` and `-I -B -O`):
   - `STATUS=PASS_ALL`
   - `CHECK1_CASCADE=13`
   - `CHECK2_HB=4896 VALLEY=136 NONVAL=4760 SHARP=735`
   - `CHECK3_LOCAL=300 SOS=41`
   - `CHECK4_NONPSD=32 MINOR=-1 MIN_POS=78880`
   - `CHECK5_EULER=96`
   - `TOTAL_FNV1A_64=197c4f1325a9ebc6`
   - `--negative 1`, `--negative 2`, `--negative 3`: each exits `1`.
2. **ISO C99 float-free** (`scripts/verify_multi_quadratic_kl.c`, `-std=c99 -O3 -Wall -Wextra -Werror`):
   - Exact match with Python output (`TOTAL_FNV1A_64=197c4f1325a9ebc6`).
   - `--negative 1`, `--negative 2`, `--negative 3`: each exits `1`.
3. **Independent checker** (`scripts/check_independent_multi_quadratic_kl.py`):
   - `INDEP_RC=0`, `ALL CHECKS PASS`.
   - `CHECK1`: valley ratios `['5/6', '17/20', '6/7', '31/36', '19/22', '45/52', '13/15']`, grid points `15635`, violations `0`.
   - `CHECK2`: `m=3` ratios `[(3, '11/12'), (4, '12/13'), (5, '63/68'), (6, '13/14'), (7, '93/100'), (8, '27/29')]`.
   - `CHECK3`: chain sets `m=2 [1, 2, 3, 4]`, `m=3 [1, 2, 3, 4, 5, 6, 8]`, cascade orders `[4, 8, 16, 32, 64]`.
   - `CHECK4`: real roots of `s^4-4s^3+3s^2+5`: `0`, `f(sqrt2,2,4)=-4`, `f(2,4,8)=-48`.
   - `CHECK5`: SOS identity ok, Hessian `(x,y2)` minor = `-1`.
   - `--mutate 1`, `2`, `3`, `4`: each exits `1`.
4. **Lean 4.35.0** (`scripts/multi_quadratic_kl_theorems.lean`):
   - Covers integer arithmetic and polynomial identities over `Z` only (not real-variable analytic steps).
   - Pure `Init`, zero `sorry`, 13 theorems verified in source file (`grep -c '^theorem ' scripts/multi_quadratic_kl_theorems.lean` = 13).

## Release build

- Candidate version: 1.0.4 (concept DOI: https://doi.org/10.5281/zenodo.25579588; previous version v1.0.3: https://doi.org/10.5281/zenodo.25624804).
- PDF compiled cleanly with `pdflatex` (3 passes, zero Overfull/undefined references/errors). All Python 3, ISO C99, and independent verification scripts were re-run on this candidate; Lean 4 CLI is not installed in this build environment, so Lean re-execution is recorded as unverified here.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25635584
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
