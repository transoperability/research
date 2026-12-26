# Run Record

- **Release:** `1.0.0`
- **Date (UTC):** `2026-12-15T13:34:00Z`
- **Parent Concept DOI:** `10.5281/zenodo.24736977` (v1.0.1: `10.5281/zenodo.24980961`)
- **Verification Mode:** `EXACT` (pure Python 3.9+ stdlib `Fraction` + `math.isqrt`, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `assert`, zero `try/except`)
- **Dual-Mode Replay:** `/usr/bin/python3 -I -B evidence/verify.py` vs `/usr/bin/python3 -I -B -O evidence/verify.py` -> `0`-byte diff (`VERIFY_REPORT_SHA256=752fa863ab15d1c1663e10a2f3e7d6a8d6662d4e574e7f806cc1eda9fcf9d1e2`)
- **PDF Build:** 3-pass `pdflatex`, US Letter (`612 x 792 pts`), 5 pages, 0 warnings/overfulls, `NONZERO_BORDERS=0` at 150 DPI
