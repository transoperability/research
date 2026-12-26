# All-m Algebraic Proof of L-Shaped Apery-Set Decomposition, Uniform Eviction Drops, and Unbounded Envelope-Jump Attainment

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Date: December 20, 2026
Status: Pre-release research package

## Contents
- `paper/main.tex` — Complete 4-page US Letter LaTeX source (including TikZ diagram of the L-shaped Apery set and three corner reductions).
- `paper/main.pdf` — Compiled 4-page US Letter PDF (0 warnings, 0 errors, 0 overfulls).
- `verification/verify_self_w2_p01_oq52.py` — Standalone strict pure-integer dual-mode verifier (Python stdlib `sys` only; zero floats, zero `/`, `//`, `%`, zero `assert`).
- `README.md` — Package overview and verification instructions.
- `SHA256SUMS` — SHA-256 checksums for all payload files.

## Verification
```bash
python3 -I -B verification/verify_self_w2_p01_oq52.py
python3 -I -B -O verification/verify_self_w2_p01_oq52.py
python3 -I -B verification/verify_self_w2_p01_oq52.py --negative
```
Expected results:
- Normal / `-O`: `SUMMARY: 8 passed / 0 failed`, exit code `0`, `DUAL_MODE_DIFF=0`.
- `--negative`: `SUMMARY: 7 passed / 1 failed`, exit code `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25431234
