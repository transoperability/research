# SELF-W2-P01-OQ76 (1.0.0)

**Title:** *Closed-Form Palindromic Generator Law and Exact Two-Element Pseudo-Frobenius Formulas at Even Width on $\langle x-d, x-w, \dots, x+w \rangle$*

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 20, 2026

## Contents

- `paper/main.tex` — LaTeX manuscript source (4 US Letter pages, with a two-panel TikZ figure and two summary tables).
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq76.py` — Standalone pure-integer verifier (imports only `sys`; zero floating-point operations, zero division or modulo operators, zero `assert` statements; supports standard, `-O`, and `--negative` modes).
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Verification Gates

Run from the package root:

```sh
python3 -I -B verification/verify_self_w2_p01_oq76.py
python3 -I -B -O verification/verify_self_w2_p01_oq76.py
python3 -I -B verification/verify_self_w2_p01_oq76.py --negative
```

- **Gate 1:** Closed-form palindromic $\mu(k)$ law for $w = 2$ ($m = 2 \dots 6$).
- **Gate 2:** Closed-form palindromic $\mu(k)$ law for $w = 4$ ($m = 2 \dots 6$).
- **Gate 3:** Closed-form palindromic $\mu(k)$ law for $w = 6$ ($m = 2 \dots 5$).
- **Gate 4:** Closed-form palindromic $\mu(k)$ law for $w = 8$ ($m = 2 \dots 4$).
- **Gate 5:** Exact integer $\F(S_{w,2}) = 3de + 2\colen(m) - 1$ and $q_0 = (3d - m/2 + 1)e + \colen(m) - 1$ formulas at 13 even-$m$ apexes ($w = 2, 4, 6, 8, 10$).
- **Gate 6:** Peak value $\max_k \mu(k) = 4w - 1$ for $w \ge 4, m \ge 3$ and exact $6w$ intra-block duality check across blocks.

## Scope

This package records exact computational certifications on finite parameter ranges together with algebraic deductions between the stated invariants. All files are self-contained and reproducible using only standard Python 3 and LaTeX.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468350
