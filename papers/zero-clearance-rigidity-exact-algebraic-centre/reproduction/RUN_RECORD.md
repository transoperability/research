# Run Record

- **Manuscript:** `paper/main.tex` -> `paper/main.pdf` (3 pages, US Letter `612 x 792 pts`, 3-pass `pdflatex`)
- **Verifier:** `evidence/verify.py` (Python 3.9+ stdlib only, exact `int` and `Fraction` arithmetic, zero floats, zero divisions, zero assertions)
- **Dual-Mode Execution:** `python3 -I -B evidence/verify.py` == `python3 -I -B -O evidence/verify.py` (0-byte diff, exit 0)
- **Summary Output:** `SHRINKAGE_RIGIDITY_PASS poses=24 par_pass=672 par_fail=32 nonpar_pass=1356 nonpar_fail=124 par_pairs=4/72/4 nonpar_pairs=16/284/20 pos_ctrl=3 neg_ctrl=3 sharpness=2 failures=0`
