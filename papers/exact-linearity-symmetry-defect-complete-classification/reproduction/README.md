# SELF-W2-P01-OQ59 (Version 1.0.1)

**Title:** Exact Linearity of the Symmetry Defect and Complete Classification of Symmetric Pairs for a Four-Generator Family

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)

**Contents:**
- `paper/main.tex` — LaTeX manuscript (US Letter, 5 pages).
- `paper/main.pdf` — Compiled PDF.
- `verification/verify_self_w2_p01_oq59.py` — Pure-integer standard-library verification script (`sys` only; zero floating-point, division, modulo, or `assert` operations).
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

**Verification commands:**
```bash
python3 -I -B verification/verify_self_w2_p01_oq59.py
python3 -I -B -O verification/verify_self_w2_p01_oq59.py
python3 -I -B verification/verify_self_w2_p01_oq59.py --negative
```

**Revision note (Version 1.0.1):** Updated following post-release review — corrected equation (4) (`d^2 p` instead of `d^2(p-1)`), replaced the `m`-term cancellation sentence with the explicit `p - s_sat = m*d + c` identity, added the exact algebraic proof of the boundary step (`s_sat = 2 -> 3`, covering both `r >= 1, m = 0 -> 1` and `r = 0, m = 1 -> 2` with the exact `-5/+5` cancellation), attached citation [1] in Section 1, and corrected the Gate 8 comment `(7,4)->3` to `(4,4)->3`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489243
