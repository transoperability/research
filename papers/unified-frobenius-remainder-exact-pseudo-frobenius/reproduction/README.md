# SELF-W2-P01-OQ78 (1.0.0)

**Title:** Unified Frobenius Remainder and Exact Pseudo-Frobenius Structure of the Odd-$w$ Standing Wave  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Series:** ToT Numerical Semigroup Monograph Companion Series (`SELF-W2-P01-OQ78`)  
**Status:** Release Candidate `1.0.0` (not publicly released)

## Package Contents

- `paper/main.pdf` — Typeset manuscript (US Letter, exact proofs and computations, 2-panel vector figure, 2 summary tables, `At a Glance` box, and `Open Questions`).
- `paper/main.tex` — Complete LaTeX source.
- `verification/verify_self_w2_p01_oq78.py` — Pure-integer standard-library verifier (`import sys` only; no floating-point arithmetic, no division or modulo operators, no `assert` statements; supports dual-mode `-I -B` vs. `-I -B -O` and `--negative` control).
- `SHA256SUMS.txt` — SHA-256 digests of the packaged files.

## Verification Summary

Run from the package root:

```bash
python3 -I -B verification/verify_self_w2_p01_oq78.py
python3 -I -B -O verification/verify_self_w2_p01_oq78.py
python3 -I -B verification/verify_self_w2_p01_oq78.py --negative
```

The verifier independently constructs the Apéry set $\mathrm{Ap}(S, e)$ via Dijkstra's algorithm using only integer addition, subtraction, and bit shifts, then certifies:

1. **Gate 1 (Unified Frobenius Remainder):** $r(F) = 2m(wm - w + 1) - 1$ at even-$w$ apexes ($w \in \{2,4,6,8\}$, $m \in \{2,3,4\}$) and odd-$w$ standing-wave edges and midpoints ($w \in \{3,5,7,9\}$, $m \in \{2,\dots,6\}$).
2. **Gate 2 (Odd-$w$ Edge $\mathrm{PF}(S)$):** Exact quotient $q_{F,\mathrm{edge}} = 2d + (w-2)m - \lfloor(w-5)/2\rfloor$ and exact $(w+1)$-element single-quotient set $\mathrm{PF}(S_{\mathrm{edge}}) = \{F_{\mathrm{edge}} - d + 1 + j : 0 \le j \le w - 1\} \cup \{F_{\mathrm{edge}}\}$ across $w \in \{3,5,7,9,11\}$, $m \in \{2,\dots,8\}$ (35 semigroups).
3. **Gate 3 (Odd-$w$ Midpoint $\mathrm{PF}(S)$):** Exact quotient $q_{F,\mathrm{mid}} = q_{F,\mathrm{edge}} + (m - 1)$, type $t = w\delta_m + 1$ ($\delta_m = 2 - (m \bmod 2)$), and exact consecutive lower block ending at $\mathrm{low\_last} = F_{\mathrm{mid}} - \lfloor m/2 \rfloor e - 2(\lfloor m/2 \rfloor + 1)(wm - w + 1)$ across the same 35 semigroups (including the $m = 2$ wraparound case).
4. **Gate 4 (Canonical Gap Invariance):** Edge gap $F_{\mathrm{edge}} - \min\mathrm{PF}(S_{\mathrm{edge}}) = d - 1$ independent of $e$, and midpoint canonical gap formula matching all 35 semigroups.
5. **Gate 5 (Odd-$w$ Multiplicity & Boundary Checks):** Exact generator construction and verification that $q_{F,\mathrm{edge}} = q_{F,\mathrm{mid}}$ at $m = 1$ degenerates as expected, while $m \ge 2$ exhibits exact separation $q_{F,\mathrm{mid}} - q_{F,\mathrm{edge}} = m - 1$.
6. **Gate 6 (Negative Control):** `--negative` perturbs the Frobenius remainder by $+1$ and exits with status `1`.

## License & Scope

Prepared as a working scholarly manuscript (`1.0.0`). Public distribution is not authorized under this package.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468424
