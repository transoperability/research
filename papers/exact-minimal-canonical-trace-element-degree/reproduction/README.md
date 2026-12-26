# Exact Minimal Canonical Trace Element and Degree-Two Threshold for <x, x-d, x-1, x+1>

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Date: December 20, 2026

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled PDF (US Letter, 4 pages).
- `verification/verify_self_w2_p01_oq64.py` — Standalone pure-integer Python verifier (standard library `sys` only; zero floating-point arithmetic, zero divisions, zero assertions).
- `SHA256SUMS.txt` — SHA-256 checksum manifest for all files in this archive.

## Reproduction

```bash
python3 -I -B verification/verify_self_w2_p01_oq64.py
python3 -I -B -O verification/verify_self_w2_p01_oq64.py
python3 -I -B verification/verify_self_w2_p01_oq64.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25624763
