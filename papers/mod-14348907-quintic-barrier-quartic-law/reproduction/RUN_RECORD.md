# Run Record

- Date: 2026-12-19 (19:30 KST / 10:30 UTC (rc2 pre-flight cleanup))
- Version: 1.0.0
- Status: Archived
- Verifier: `verification/verify_mod14348907_quartic.py`
  - Imports: `fractions`, `sys` (standard library only; zero float, zero assert, zero file writes)
  - Execution: `59/59 PASS` in `1.861 s`
  - Dual-mode (`python3 -I -B` vs `python3 -I -B -O`): `DIFF=0`
  - Stdout SHA-256: `61077de3425cd0760b182fcb3a09e8225b81e93d2469c6517aed667e97aa219d`
  - Adversarial mutations: 3/3 cleanly aborted with exit code 1
    1. Zeroing `T_15` -> `FAIL: T_15 mod 14348907`
    2. Reverting quartic coeff `23 -> 5` -> `FAIL: mod-14348907 quartic law vs direct Hensel 0<=k<120`
    3. Swapping `w_1(4..6)` with `w_1(7..9)` -> `FAIL: d3=1 block t=4 q'=370 k=809557`
- PDF: `paper/main.pdf` (3 pages, A4, 0 warnings, 0 errors, 0 Overfull boxes; visually inspected all 3 pages)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25415413
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
