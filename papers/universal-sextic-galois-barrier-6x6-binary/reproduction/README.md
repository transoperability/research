# Universal Sextic Galois Barrier in 6x6 Binary Walsh Submatrices and Pure-Z S6, S7 Spectral Releases in F5^2

This release package contains the manuscript and standalone pure-integer verification script for two results on Walsh and Chrestenson--Walsh submatrix spectra:

1. **Universal 6x6 Binary Sextic Galois Classification (Theorem 1):** Across all ambient dimensions $n \ge 1$, every $\mathbb{Q}$-irreducible sextic characteristic polynomial of a $6\times 6$ pointed binary Walsh Gram matrix reduces to canonical representatives in $\mathbb{F}_2^3, \mathbb{F}_2^4, \mathbb{F}_2^5$. Exhausting all $126 + 9{,}009 + 169{,}911 = 179{,}046$ canonical pairs yields zero irreducible sextics in ranks $\le 4$ and **exactly six** $\mathbb{Q}$-irreducible sextics overall: four with $S_6$, one with $S_3 \wr S_2$, and one with $S_2 \wr S_3$. Consequently, $A_6$, $PGL_2(5)\cong S_5$, $PSL_2(5)\cong A_5$, and the remaining $13$ transitive sextic groups never occur for any $n \ge 1$.
2. **Pure-$\mathbb{Z}$ $S_6$ and $S_7$ Releases in $\mathbb{F}_5^2$ (Theorem 2):** Explicit pointed pairs $(A_{5,6}, B_{5,6})$ and $(A_{5,7}, B_{5,7})$ in $\mathbb{F}_5^2$ realize pure-$\mathbb{Z}$ $S_6$ and $S_7$ spectra at the minimum subset sizes $k=6,7$.

## Verification

```bash
python3 -I -B evidence/verify.py
```

The verifier uses pure-integer arithmetic (zero floats, zero `/` or `//` divisions, zero assertions, zero external imports).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25321121
