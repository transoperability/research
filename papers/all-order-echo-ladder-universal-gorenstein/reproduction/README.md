# SELF-W2-P01-OQ82 (1.0.0)

**Title:** The All-Order Echo Ladder and Universal Gorenstein Law at $k^*=(w-1)/2$  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Series:** ToT Numerical Semigroup Monograph Companion Series (`SELF-W2-P01-OQ82`)  
**Status:** Release Candidate `1.0.0` (not publicly released)

## Package Contents

- `paper/main.tex` — LaTeX source (3 pages, self-contained TikZ colength-ladder figure, certified tables, open questions)
- `paper/main.pdf` — Compiled PDF
- `verification/verify_self_w2_p01_oq82.py` — Standalone pure-integer verifier (`sys` only; zero floats, zero division/modulo operators, zero `assert` statements; dual-mode `-I -B` vs `-I -B -O` identical; `--negative` exits 1)
- `SHA256SUMS.txt` — SHA-256 digests of all package files

## Verification Summary

Run from the package root:

```bash
python3 -I -B verification/verify_self_w2_p01_oq82.py
python3 -I -B -O verification/verify_self_w2_p01_oq82.py
python3 -I -B verification/verify_self_w2_p01_oq82.py --negative
```

- `G1_SUBCRITICAL_LADDER`: PASS (40/40)
- `G2_UNIVERSAL_GORENSTEIN`: PASS (16/16)
- `G3_POSTCRITICAL_REFLECT`: PASS (16/16)
- `G4_DUALITY_AND_LAG`: PASS (40/40)
- Dual-mode (`-I -B` vs `-I -B -O`): byte-identical outputs (`DUAL_MODE_DIFF=0`)
- `--negative`: all 4 gates FAIL, exit status 1

## License & Scope

Prepared as a working scholarly manuscript (`1.0.0`). Public distribution is not authorized under this package.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468589
