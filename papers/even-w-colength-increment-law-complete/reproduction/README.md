# SELF-W2-P01-OQ77 (Version 1.0.1)

**Title:** *The Even-$w$ Colength Increment Law and Complete Odd-$m$ Apex Pseudo-Frobenius Structure on $\langle x-d, x-w, \dots, x+w \rangle$*

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 21, 2026

## Contents

- `paper/main.tex` — LaTeX manuscript source (3 US Letter pages, with a two-panel TikZ figure and two summary tables).
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq77.py` — Standalone pure-integer verifier (imports only `sys`; zero floating-point operations, zero division or modulo operators, zero `assert` statements; supports standard, `-O`, and `--negative` modes).
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Verification Gates

Run from the package root:

```sh
python3 -I -B verification/verify_self_w2_p01_oq77.py
python3 -I -B -O verification/verify_self_w2_p01_oq77.py
python3 -I -B verification/verify_self_w2_p01_oq77.py --negative
```

- **Gate 1:** Even-$w$ colength increment law $\Delta\colen(k)$ for $w = 2$ ($m = 2 \dots 6$).
- **Gate 2:** Even-$w$ colength increment law $\Delta\colen(k)$ for $w = 4$ ($m = 2 \dots 6$).
- **Gate 3:** Even-$w$ colength increment law $\Delta\colen(k)$ for $w = 6$ ($m = 2 \dots 5$).
- **Gate 4:** Even-$w$ colength increment law $\Delta\colen(k)$ for $w = 8$ ($m = 2 \dots 4$).
- **Gate 5:** Exact $(w+2)$-element $\PF(S_{w,2})$ formula at 9 odd-$m$ apexes ($w = 2, 4, 6, 8, 10$).
- **Gate 6:** Universal apex Frobenius formula $\F(S_{w,2}) = 3de + 2\colen(m) - 1$ across both even and odd $m$ (12 apexes, $w = 2, 4, 6, 8$).

## Scope

This package records exact computational certifications on finite parameter ranges together with algebraic deductions between the stated invariants. All files are self-contained and reproducible using only standard Python 3 and LaTeX.

## Revision Note (Version 1.0.1)

Updated following post-release review: scoped the abstract, introduction, and At a Glance box explicitly to the certified finite grid while stating the all-even-$w$ claims as conjectures; aligned the prose description of the cusp step after Theorem 1 with the exact formula (including the $+1$ adjustment at $q = 1$ for even $m$); corrected Ref. [2] to Herzog, Hibi, and Stamate (2019) with verified DOI and removed two unverifiable references; tightened the evaluated/distinct semigroup count in Section 3 (176 evaluated, 157 distinct); and ensured non-negative argument passing to `red` inside the verifier.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25486799
