# SELF-W2-P01-OQ80 (1.0.0)

**Title:** The Odd-$w$ Boundary Bridge Theorem: Exact Colength-($m+1$) Troughs, Type Duality, and Complete Pseudo-Frobenius Structure at $j\in\{-2,-1,2m-1,2m\}$  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Series:** ToT Numerical Semigroup Monograph Companion Series (`SELF-W2-P01-OQ80`)  
**Status:** Release Candidate `1.0.0` (not publicly released)

## Package Contents

- `paper/main.pdf` — Typeset manuscript (US Letter, 3 pp., 2-panel vector figure, 2 summary tables, `At a Glance` box, and `Open Questions`).
- `paper/main.tex` — Complete LaTeX source.
- `verification/verify_self_w2_p01_oq80.py` — Pure-integer standard-library verifier (`import sys` only; zero floats, zero division or modulo operators, zero `assert` statements; supports dual-mode `-I -B` vs. `-I -B -O` and `--negative` control).
- `SHA256SUMS.txt` — SHA-256 digests of packaged files.

## Verification Summary

Run from the package root:

```bash
python3 -I -B verification/verify_self_w2_p01_oq80.py
python3 -I -B -O verification/verify_self_w2_p01_oq80.py
python3 -I -B verification/verify_self_w2_p01_oq80.py --negative
```

Certifies across $w \in \{3,5,7,9\}$, $m \in \{2,3,4,5\}$ (16 `(w, m)` pairs = 64 boundary semigroups):

1. **Gate 1 (`G1_INNER_BRIDGE`):** Exact $\mathrm{F}$, full $\mathrm{PF}(S)$, type $(2w+1, 2)$, $\mu = 2w+2$, and $\mathrm{colen} = m+1$ at $j=-1$ and $j=2m-1$ (16/16 pairs).
2. **Gate 2 (`G2_OUTER_BOUNDARY`):** Exact $\mathrm{F}$, full $\mathrm{PF}(S)$, type $(w-1, w+3)$, $\mu = 2w+2$, and $\mathrm{colen} = (w-1)(m-1)+1$ at $j=-2$ and $j=2m$ (16/16 pairs).
3. **Gate 3 (`G3_QUOTIENT_PLATEAU`):** Exact Frobenius quotient plateaus $q_{\mathrm{F}}(-2)=q_{\mathrm{F}}(-1)=q_{\mathrm{F},\mathrm{edge}}-1$ and $q_{\mathrm{F}}(2m)=q_{\mathrm{F}}(2m-1)=q_{\mathrm{F},\mathrm{edge}}+2m-1$, plus constant remainder $R(w,m)=m(d-w)-1$ (16/16 pairs).
4. **Gate 4 (`G4_TYPE_COLEN_DUALITY`):** Mirror sums $t(-2)+t(2m)=2w+2$, equal colengths at inner and outer pairs, and exact step $\mathrm{colen}(0)-\mathrm{colen}(-2)=2m-2$ (16/16 pairs).
5. **Negative Control (`--negative`):** Perturbs the Frobenius remainder by $+1$ and exits with status `1`.

## License & Scope

Prepared as a working scholarly manuscript (`1.0.0`). Public distribution is not authorized under this package.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468511
