# Verification and Build Run Record

- **Date:** 2026-12-16
- **Verifier:** `verification/verify_sum_free_third_moment.py`
- **AST Policy Audit:** `floats=0`, `asserts=0`, `divs=0`, `eval_exec_open=0`
- **Dual-Mode Replay:** `python3 -I -B` vs `python3 -I -B -O` — 0-byte diff, exit code 0, `ALL_CHECKS_PASSED`.
- **LaTeX Build:** 3-pass `pdflatex -interaction=nonstopmode -halt-on-error paper/main.tex` — 0 warnings, 0 overfull/underfull hboxes.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25421619
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
