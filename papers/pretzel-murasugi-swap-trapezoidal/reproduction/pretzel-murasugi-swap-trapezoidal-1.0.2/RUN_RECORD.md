# Verification Run Record

## Environment
- Date: 2026-12-26 (KST)
- Compilers/tools executed in v1.0.2: `python3`, `gcc -std=c99 -O3 -Wall -Wextra -Werror`, `pdflatex` (3-pass), `pdfinfo`, `pdftotext`.
- Tools not available in this environment: `lean` CLI (so `verification/SwapTrapezoidal.lean` is bundled verbatim and was not re-compiled here).

## Changes Made in v1.0.2
- Updated `verify_swap_trapezoidal.py` and `verify_swap_trapezoidal.c` to enforce `good_here >= 4` and emit `THM3_PRETZEL3_GE4_GOOD=4096/4096` (matching Theorem 1(3)).
- Added `flush=True` on milestone prints in `verification/independent_check.py` so partial progress is visible immediately.
- Updated `paper/main.tex` Proposition 2 (`a_3`, `b_3`, `d_S` definitions, one-line pairwise proof, conditional determinant-decrease identification), bibliography (`Fox62`, `AJK24`, `Stang26`, `CFHKT26` date `23 Dec 2026`, downgraded `Inst26`), metadata/author URLs, and Table 1 layout.

## Results (v1.0.2, executed 2026-12-26)
- `python3 -I -S -B -W error verification/verify_swap_trapezoidal.py`: exit `0`, stderr empty.
- `python3 -I -S -B -O -W error verification/verify_swap_trapezoidal.py`: exit `0`, stderr empty, 0-byte diff vs. non-`-O` run.
- `gcc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_swap_trapezoidal.c -o /tmp/verify_swap_trapezoidal_v102 && /tmp/verify_swap_trapezoidal_v102`: exit `0`, stderr empty, 0-byte diff vs. Python run.
- Negative modes `--negative 1..4`: all exit `1`.
  - Mode 1: `FAIL_THM1_BURAU_MATCH at ell=4`
  - Mode 2: `NEG2_DETECTED: P_2 has plateau length 3 != 1`
  - Mode 3: `FAIL_THM2_TYPE2_MATCH`
  - Mode 4: `NEG4_DETECTED: L10a140 bad swap diff=[0, 0, -1, 0, 0]`
- Invalid flag `--bogus`: exit `2`.
- Key verified counts:
  - `THM1_BURAU_MATCH=15/15`, `THM1_BINOM_CLOSED_FORM=25/25`, `THM1_TRAPEZOIDAL=27/27`, `THM1_STRICT_UNIMODAL_GE5=24/24`, `THM1_LOG_CONCAVE=27/27`, `THM1_DIAG_LAW=25/25`, `THM1_P26_PEAK=7083830648`
  - `THM2_BRAID3_ALL6_SWAPS=1296/1296`, `THM2_BRAID3_LOG_CONCAVE=1296/1296`, `THM2_B_SLOPE_PREFIX=858/858`
  - `THM3_PRETZEL3_LINKS=4096/4096`, `THM3_PRETZEL3_FORMULA=24576/24576`, `THM3_PRETZEL3_GE4_GOOD=4096/4096`, `THM3_PRETZEL3_INDIV_GOOD=22560`, `THM3_PRETZEL3_INDIV_BAD=2016`, `THM3_EX317_L10A140_GOOD_BAD=4/2`
  - `TRACE_DIGEST_64=98231525ba4d6a1a`
- `verification/independent_check.py`: not re-run to full completion in this v1.0.2 build turn (full run exceeded 280 s in reviewer environment; milestone `flush=True` was added in v1.0.2 for streaming progress).
- `pdflatex` 3-pass compile of `paper/main.tex`: exit `0`, 8 pages A4, 0 warnings, 0 Overfull/Underfull boxes, 0 undefined references.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25646580
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
