# SELF-W2-P01-OQ81 (1.0.3)

**Title:** The First Outer Echo Theorem and $w=3$ Gorenstein Emergence: Exact Pseudo-Frobenius Structure at $j\in\{-(2m+2),\,4m\}$  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Series:** Numerical Semigroup Monograph Companion Series (`SELF-W2-P01-OQ81`)  
**Status:** Version `1.0.3` (post-release review revision, December 24, 2026)

## Package Contents

- `paper/main.tex` — LaTeX source (4 pages, direct Apéry-set proof of $w=3$ Gorenstein emergence, self-contained TikZ figure, exact tables, open questions)
- `paper/main.pdf` — Compiled PDF
- `verification/verify_self_w2_p01_oq81.py` — Standalone pure-integer verifier (`sys` only; zero floats, zero division/modulo operators, zero `assert` statements; dual-mode `-I -B` vs `-I -B -O` identical; `--negative` exits 1)
- `CHANGELOG.md` — Revision history
- `RUN_RECORD.txt` — Verification and post-release review revision summary
- `SHA256SUMS` — SHA-256 digests of all package files

## Verification Summary

Run from the package root:

```bash
python3 -I -B verification/verify_self_w2_p01_oq81.py
python3 -I -B -O verification/verify_self_w2_p01_oq81.py
python3 -I -B verification/verify_self_w2_p01_oq81.py --negative
```

- `G1_ECHO_LEFT`: PASS (12/12)
- `G2_ECHO_RIGHT`: PASS (12/12)
- `G3_W3_SYMMETRIC`: PASS (5/5)
- `G4_SHIFT_DUALITY`: PASS (12/12)
- Dual-mode (`-I -B` vs `-I -B -O`): byte-identical outputs (`DUAL_MODE_DIFF=0`)
- `--negative`: all 4 gates FAIL, exit status 1

## License & Scope

Prepared as a working scholarly manuscript (`1.0.3`). Updated following post-release review.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25553715

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25604599
