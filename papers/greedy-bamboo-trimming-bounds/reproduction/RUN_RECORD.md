# Verification Run Record

**Manuscript:** Greedy Bamboo Garden Trimming: Stronger Lower Bounds, a 23-Bamboo Witness Above 2.076, and Formal n <= 3 Optimality  
**Version:** 1.1.1  
**Date:** 2026-12-25

## 1. Verifier of Record (`check_staircase_independent.py`)

- `python3 -I -S -B -W error check_staircase_independent.py`: exit `0`, stderr `0` bytes, `CHECKS 25 PASSED 25 FAILED 0`.
- `python3 -O -I -S -B -W error check_staircase_independent.py`: exit `0`, stderr `0` bytes, byte-identical stdout.
- Byte-identical stdout SHA-256: `ee9f79daa40a811320007939642e94cb97a5a7a01b61530f6f03dfb6806e92d7`.
- Unexpected CLI argument guard (`python3 -I -S -B -W error check_staircase_independent.py --bogus`): exit `2`.

## 2. Paired Python and C99 Verifier (`verify_bamboo_staircase.py`, `verify_bamboo_staircase.c`)

- Compiled with `gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic verify_bamboo_staircase.c -o verify_bamboo_staircase` (0 warnings).
- `./verify_bamboo_staircase`, `python3 -I -S -B -W error verify_bamboo_staircase.py`, and `python3 -O -I -S -B -W error verify_bamboo_staircase.py` all exit `0` with `0` bytes on stderr and byte-identical stdout:
  - SHA-256: `25b97e8fa62d3a2893413aa8c3ef33fc89760a88a7b95dd732e0cc55fe5cb58e`
  - Summary: `SUMMARY passed=8 total=8 status=PASS_ALL`, `FNV1A_64=af03b225995653ce`
- Negative controls `--negative 1..4`: exit `1` (all 4 fail as designed).
- Mutation controls `--mutate 1..4`: exit `1` (all 4 fail as designed).
- Invalid CLI flag `--bogus`: exit `2`.

## 3. Auxiliary Small-n Exhaustive Check (`small_n_exhaustive.c`)

- `gcc -O2 small_n_exhaustive.c -o small_n_exhaustive && ./small_n_exhaustive ex 3 60`: `N=3 runs=12290 over2=0 best=116/60=1.933333 rates: 58 1 1`.

## 4. Lean 4 Formalization (`BambooGreedySlingshot.lean`)

- Pure `Init` Lean 4.35 (`16` theorems, `0` `sorry`, standard axioms only). Formally proves $n \le 3$ optimality (`T02`--`T04`) and verifies `inst18` (`T10`) and `inst23` (`T12`) in the kernel; `k5` and `k6` are verified by exact integer simulation only. (Unchanged from Version 1.1.0.)

## 5. Manuscript Build

- 3-pass deterministic `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (with `SOURCE_DATE_EPOCH=1798156800`, `FORCE_SOURCE_DATE=1`): 0 errors, 0 warnings, 0 overfull boxes, byte-identical across two clean builds, 9 pages A4.

## Release build

- Released version: 1.1.1, https://doi.org/10.5281/zenodo.25650808
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
