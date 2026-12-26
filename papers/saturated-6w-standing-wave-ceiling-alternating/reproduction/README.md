# SELF-W2-P01-OQ73 (Version 1.0.1)

**Title:** The Saturated $6w$ Standing-Wave Ceiling, Alternating $(3m+4, 3m-8)$ Colength Steps, and the $w=2$ $(5,7)$ Apex Parity Law on $\langle x-d, x-w, \dots, x+w \rangle$

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Changes in Version 1.0.1 (2026-12-21, post-release review)
- Section 2 (paragraph between Theorem 2 and Figure 1): aligned step-index parity prose with Theorem 2, the abstract, and Table 1 (even-index steps add `3m+4` from type `4` to type `7`; odd-index steps add `3m-8` back to type `4`).
- At a Glance box: bounded the `w=2` apex parity law explicitly to `m = 2, ..., 8` and recorded the `m = 1` exception (`colen = 1`, `t = 4`, `mu = 6`).
- Section 1 & Figure 1: clarified `(S : K_S) = S - K_S` as the dual (anti-canonical) ideal and removed the unused `y = 5` grid line from Figure 1 left panel.
- References: corrected authors of Herzog--Hibi--Stamate (`Israel J. Math.` 233 (2019), 133--165, `doi:10.1007/s11856-019-1898-y`) and removed two unverifiable references.
- Verification script: ensured non-negative argument `red(r - g + 2 * m, m)` in the `mu` loop.

## Contents
- `paper/main.pdf`: 4-page typeset US Letter manuscript (359,770 bytes)
- `paper/main.tex`: LaTeX source with native TikZ figures
- `verification/verify_self_w2_p01_oq73.py`: Standalone pure-integer verification script (`sys` only; zero floats, zero division or modulo operators, zero `assert` statements)

## Verification
Run:
```bash
python3 -I -B verification/verify_self_w2_p01_oq73.py
python3 -I -B -O verification/verify_self_w2_p01_oq73.py
python3 -I -B verification/verify_self_w2_p01_oq73.py --negative
```
Expected: standard and `-O` runs exit with code `0` and produce byte-identical output (`6/6 PASS`, 57 sub-checks); `--negative` exits with code `1` (`0/6 PASS`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25486731
