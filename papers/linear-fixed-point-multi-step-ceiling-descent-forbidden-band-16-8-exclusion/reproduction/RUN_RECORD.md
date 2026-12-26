# Build and Verification Run Record

- **Date:** 2026-12-16
- **Package Version:** 1.0.0
- **Verifier:** `verification/verify_multi_step_ceiling_descent.py`
  - AST Audit: `floats=0, asserts=0, divs=0, eval_exec_open=0`
  - Dual-mode replay: `python3 -I -B` vs. `python3 -I -B -O` -> 0-byte diff, `ALL_CHECKS_PASSED`
- **Typesetting:** 3-pass `pdflatex` on `paper/main.tex` -> 0 warnings, 0 overfull boxes, 6 pages A4, visually inspected at 150 dpi.
- **Integrity:** Sealed via single root `SHA256SUMS` and audited via clean-room unzip replay.
