# Run Record — rank3-matroid-correlation 1.0.2

- **Date:** 2026-12-25
- **Manuscript:** `rank3-matroid-correlation-1.0.2.pdf` (7 pp. A4, `369,046` bytes, `pdflatex` build, 0 errors, 0 warnings, 0 overfull hboxes)
- **PDF SHA-256:** `e85a3a386bb9dd17d5f73c38ebfcc595240fbde29dc8f5fabddbee47ea569a5a`

## Verifier Runs

1. **Python verifier** (`verify_huh_2610_rank3_correlation_6zero.py`, SHA-256 `905620010278f61e89735fb8829b5c7d8344d953d747a1ed2b061274fb66a09c`):
   - `python3 -I -B` and `python3 -I -B -O`: exit `0`, byte-identical stdout (`py_out.txt`, SHA-256 `5fc5ea610f8ccdeb0a87233886cfd39fa6c96ef99661a0909faa9b54ffb369a5`).
   - `SELF_AST_AUDIT: float_lit=0 float_name=0 div=0 assert=0 try=0 extra=0 total=0`
   - `RANK3_490_PASS: matroids=490/490 (1,2,4,9,23,68,383) bases=32840 (K9=28662) monomial_checks=2442368 viol=0 strict_x1_fails=0`
   - `VAMOS_V8_PASS: 1 basis (0,1,2,4) of 65, 5 nonclassical indecomposable cover types, monomial_checks=18080 viol=0`
   - `--negative`: exit `1`, `NEG_CONTROLS: 4/4 CAUGHT`.
   - `--bogus`: exit `2`, usage printed.

2. **ISO C99 verifier** (`verify_huh_2610_rank3_correlation.c`, SHA-256 `a2f06711dae154da0ac723fe3e34384d0a37a2194062a54609a4331bd7a81cf1`):
   - Compiled with `cc -O3 -std=c99 -Wall -Wextra -Wno-maybe-uninitialized` (0 warnings).
   - Normal run: exit `0`, stdout saved to `c_out.txt` (SHA-256 `3bff337ddbf79af139808f147f53aa6bdc43d47ff996a81b73ab87979546bfa9`).
   - `RANK3_490_C99_EXHAUSTIVE_PASS: matroids=490/490 (1,2,4,9,23,68,383) bases=32840/32840 coeff_checks_nonzero_rhs=41649801/41649801 viol=0 strict_x1_K>=4=PASS`
   - `VAMOS_V8_C99_PASS: 65/65 bases at x=1 pass r=1,m=4 and one 2+1+1 partition r=1,m=3`
   - `--negative`: exit `1`, `NEG_CONTROLS: 4/4 CAUGHT`.
   - `--bogus`: exit `2`, usage printed.

3. **Lean 4 companion** (`Huh2610Rank3MatroidCorrelation.lean`, SHA-256 `c846944967f0d8ee4a9c039518e25f987ec61bd297c24c8646c756980ad54498`):
   - Header updated to scope strictly to arithmetic fragments.
   - **Not recompiled** in this environment (Lean 4 CLI is not installed).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617198
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
