# SELF-W2-P01-OQ75 (1.0.0)

**Title:** *The Even-$w$ Type Staircase Theorem, Exact Two-Element Canonical-Gap Law, and the $w = 7$ Odd-Width Standing Wave on $\langle x-d, x-w, \dots, x+w \rangle$*

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 20, 2026

## Contents

- `paper/main.tex` — LaTeX manuscript source (4 US Letter pages, with a two-panel TikZ figure and two summary tables).
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq75.py` — Standalone pure-integer verifier (imports only `sys`; zero floating-point operations, zero division or modulo operators, zero `assert` statements; supports standard, `-O`, and `--negative` modes).
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Verification Gates

Run from the package root:

```sh
python3 -I -B verification/verify_self_w2_p01_oq75.py
python3 -I -B -O verification/verify_self_w2_p01_oq75.py
python3 -I -B verification/verify_self_w2_p01_oq75.py --negative
```

- **Gate 1:** Even-$w$ type staircase law and constant mirror sum $t(k)+t(T_h-k)=2w+2$ across $w=2$ ($m=2\dots 5$), $w=4$ ($m=2\dots 6$), $w=6$ ($m=2\dots 4$), and $w=8$ ($m=2$).
- **Gate 2:** Exact two-element canonical-gap law $F - q_0 = (m/2 - 1)e + m(wm - w + 1)$ at the even-$w$, even-$m$ apex ($k=m$) for 13 pairs across $w=2,4,6,8,10$.
- **Gate 3:** Odd-$w$ standing-wave, type, and step laws at $w = 7$, $m = 1 \dots 6$.
- **Gate 4:** Odd-$w$ midpoint formula $7m^2 - 5m + \{13, -1\}$ at $w = 7$, $m = 1 \dots 6$.
- **Gate 5:** Palindromy of $\operatorname{colen}(k)$ and $\mu(k)$ alongside exact anti-palindromic type sum $t(k)+t(T_h-k)=2w+2$ across $w=4$ ($m=2\dots 5$) and $w=6$ ($m=2\dots 4$).
- **Gate 6:** Block-boundary parity check confirming $t(m) = 2$ (even $m$) and $t(m) = w + 2$ (odd $m$) lie in block $b = 0$ across $w=2,4,6,8,10$.

## Scope

This package records exact computational certifications on finite parameter ranges together with algebraic deductions between the stated invariants. All files are self-contained and reproducible using only standard Python 3 and LaTeX.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468327
