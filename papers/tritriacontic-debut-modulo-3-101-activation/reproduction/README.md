# The Tritriacontic Debut Modulo $3^{101}$

Version 1.0.1 — Exact $3$-adic Hensel verification package for $M_Y = 3^{101}$ ($M_D = 3^{98}$) on the tested window $0 \le k \le 119$.

## Contents
- `paper/main.tex` — LaTeX manuscript source (A4)
- `paper/main.pdf` — Compiled manuscript PDF
- `paper/generate_fig.py` — Vector figure generator (`matplotlib`)
- `paper/fig1_tritriacontic_3p101.pdf` — 2x2 valuation profile plot
- `verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py` — Read-only pure-stdlib exact verifier
- `RUN_RECORD.md` — Verification execution record
- `CHANGELOG.md` — Revision history
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Canonical integrity checksums

## Reproduction
```bash
python3 -I -B verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py
python3 -I -B -O verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py
python3 -I -B verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py --mutate 1
python3 -I -B verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py --mutate 2
python3 -I -B verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py --mutate 3
python3 -I -B verification/verify_mod1546132562196033993109383389296863818106322566003_tritriacontic.py --negative
python3 -I -B paper/generate_fig.py
```
Expected: `PASSED=75 FAILED=0`, `VERIFY_STATUS=PASS`, zero-byte diff between `-I -B` and `-I -B -O` (stdout SHA-256 `93aa74011e76c9e228544c11eb9e4e398794d97087049e8dd4f2465f9bd01613`). Negative controls exit `1`; invalid arguments exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540297

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620833
