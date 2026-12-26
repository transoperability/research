# Run Record (`1.0.2`)

- **Verifier:** `verify_mmv_lpm2_envelopes.py` (pure Python 3 stdlib `fractions.Fraction`, `sys`; zero floats, zero asserts/AssertionError, zero division operators).
- **Dual-mode execution:** `python3 -I -B` vs `python3 -I -B -O` -> 0-byte diff, exit code 0:
  `ALL_CHECKS_PASSED`
  `CASE1_SUP_1_500 CASE1_UNI_1_3750 CASE1_SEP_15_2X`
  `CASE2_SUP_1_36 CASE2_UNI_1_81 CASE2_SEP_9_4X`
  `CASE3_SUP_4_125 CASE4_SUP_4_125`
- **Manuscript build:** 3-pass `pdflatex` on `paper.tex` -> 2 pages (A4).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25548306
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
