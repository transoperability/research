# Run Record — INTAKE-FLAG-10 (1.0.0)

- **Date (KST):** 2026-12-17
- **Job / Version:** `INTAKE-FLAG-10` · `1.0.0` (promoted from repaired `HARV-1196 1.0.0`; single flagship paper)
- **Python Exact-Rational Verifier (`verify_flag10_oikos15.py`):**
  - Pure standard-library imports only (`argparse`, `csv`, `fractions`, `pathlib`, `sys`; zero `os`, `numpy`, `scipy`, `subprocess`).
  - AST hygiene: `div=0 assert=0 float=0 forbidden_imports=0`.
  - Dual-mode (`-I -B` vs `-I -B -O`): `DUAL_MODE_DIFF=0` bytes, `PY_VERIFY_STATUS=PASS checks=14 fails=0`.
  - Negative controls (`hlmvz_t3`, `hlmvz_t4`, `nw_bad_scale`): `RC=1` (3/3 rejected).
- **C99 & Lean 4:** Unchanged verified `verify_oikos15_c99.c` (`14/14` checks, `float_ops=0`) and `Oikos15GroupedPanelHac.lean` (`22` theorems, `0 sorry`).
- **LaTeX Build:** 3-pass `pdflatex` clean, 5 pages (Letter 612 x 792 pts), zero undefined references.
- **Leak Scan (`pdftotext`):** `ZERO_LEAK_HITS=0`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25342429
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
