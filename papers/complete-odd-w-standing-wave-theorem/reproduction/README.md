# SELF-W2-P01-OQ79 (Version 1.0.1)

**Title:** The Odd-$w$ Standing-Wave Structure: Full Pseudo-Frobenius Set, Type, Trace-Ideal Generators, and Colength  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Series:** ToT Numerical Semigroup Monograph Companion Series (`SELF-W2-P01-OQ79`)  
**Prior DOI:** `10.5281/zenodo.25468474` (Version 1.0.0)  
**Version:** `1.0.1` (December 22, 2026)

## Revision Note (post-release review)

- Corrected the definition of $\mu(j)$ and $\mathrm{colen}(j)$ to refer explicitly to the trace ideal $Q(S_j) = K(S_j) + (S_j - K(S_j))$ of the canonical ideal $K(S_j)$, distinguishing $\mu(Q(S_j))$ from $\mu(K(S_j)) = t(j)$.
- Relabeled the main unproved formulas as Conjectures 1 and 2 (verified on $w \in \{3,5,7,9\}$, $2 \le m \le 6$ for $\mathrm{PF}(S_j)$ and wraparound, and $2 \le m \le 5$ for $(t, \mu, \mathrm{colen})$), with Corollary 1 explicitly conditional on Conjecture 1.
- Clarified the typesetting of $q_{\mathrm{F},\mathrm{edge}} = 2d + (w-2)m - (w-5)/2$.

## Package Contents

- `paper/main.pdf` — Typeset manuscript (US Letter, 2-panel vector figure, 2 summary tables, `At a Glance` box, and `Open Questions`).
- `paper/main.tex` — Complete LaTeX source.
- `verification/verify_self_w2_p01_oq79.py` — Pure-integer standard-library verifier (`import sys` only; zero floats, zero division or modulo operators, zero `assert` statements; supports dual-mode `-I -B` vs. `-I -B -O` and `--negative` control).
- `SHA256SUMS.txt` — SHA-256 digests of packaged files.

## Verification Summary

Run from the package root:

```bash
python3 -I -B verification/verify_self_w2_p01_oq79.py
python3 -I -B -O verification/verify_self_w2_p01_oq79.py
python3 -I -B verification/verify_self_w2_p01_oq79.py --negative
```

1. **Gate 1 (`G1_FULL_WAVE_PF`):** 140/140 PASS (`w in {3,5,7,9}`, `m in {2..6}`).
2. **Gate 2 (`G2_WRAPAROUND_COROLLARY`):** 140/140 PASS (`w in {3,5,7,9}`, `m in {2..6}`).
3. **Gate 3 (`G3_TYPE_MU_COLEN_WAVE`):** 96/96 PASS (`w in {3,5,7,9}`, `m in {2..5}`), trace ideal $Q(S_j)$.
4. **Gate 4 (`G4_EDGE_MIDPOINT_REDUCTION`):** 20/20 PASS.
5. **Negative Control (`--negative`):** exits with status `1` (`0/140`, `0/140`, `0/96`, `0/20`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25506113
