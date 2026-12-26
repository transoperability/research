# RUN_RECORD — linear-fixed-point-multicore-rate (1.0.0)

- Date: 2026-12-16
- Verification script: `verification/verify_multicore_rate.py`
- AST hygiene: `floats=0`, `asserts=0`, `divs=0`, `eval_exec_open=0`
- Dual-mode replay: `python3 -I -B` vs `python3 -I -B -O` -> 0-byte diff, `ALL_CHECKS_PASSED`
- Verified families & theorems:
  - `M^(r)` for `r = 1..6`: `[15r+14, 7r+6, 4]`, strict indecomposability, exact `A_3 = 18r+21`, `6r+7` forced digons, `w_max = 12r+12`, exact zero-slack codimension-c compliance, rate `(7r+6)/(15r+14) -> 7/15`
  - Pure-integer cross-multiplication identities (Theorem 3.2) over 600 grid points (`r=1..10, d=1..10, delta=0..5`)
  - Exhaustive systematic multiset enumeration at `(8,4)` (`3,060` multisets, `327` with `d_min >= 3` and `1 not in C`, `0` in `L_3`) and `(9,4)` (`11,628` multisets, `3,517` with `d_min >= 3` and `1 not in C`, `0` in `L_3`)
- LaTeX build: 3-pass `pdflatex`, 0 warnings, 0 overfull/underfull boxes
