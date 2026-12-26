# Exact All-Height Type-Dimension Extremality for Every Apéry Drop d >= 5

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version**: 1.0.0 (`doi:10.5281/zenodo.25472286`)
- **License**: CC-BY-4.0

## Main Results

1. **Residue-Involution Closure and Unconditional All-Height Ceiling (Lemma 2.1, Theorem 2.2)**:
   For every numerical semigroup $S \neq \mathbb{N}$ and every $m \in S \setminus \{0\}$ with Apéry drop $d = d_m(S)$ and $\delta_m = \mathbf{1}_{m \in \mathrm{MinGen}(S)}$,
   $$t(S) - e(S) \le d - 1 - \delta_m \quad (1 \le d \le 5), \qquad t(S) - e(S) \le \left\lfloor\frac{d^2 - 4d + 2}{2}\right\rfloor + (1 - \delta_m) \quad (d \ge 5).$$
2. **Complete Resolution of the Universal Super-Linear Threshold (Corollary 2.3)**:
   At $d = 5$ and every minimal generator $m \in \mathrm{MinGen}(S)$, $t(S) - e(S) \le 3 = d - 2$, proving that super-linear excess ($t(S) - e(S) > d - 2$) is attainable if and only if $d \ge 6$.
3. **Exact Odd-$d$ Extremality via Zero-Shift Height-3 Family $\mathcal{Z}_3^{\mathrm{odd}}(B_q, K)$ (Lemma 3.1, Theorem 3.3)**:
   At $C^* = 6m$, attains $t(S) - e(S) = 2q^2 - 2q - 1 = (d^2 - 4d + 1)/2$ for every odd $d = 2q + 1 \ge 5$ and every $K \ge 0$ (all-$K$ lifting $m \mapsto m + 2$).
4. **Exact Even-$d$ Extremality via Unit-Shift Height-3 Family $\mathcal{Z}_3^{\mathrm{even}}(B_q, K)$ and Height-3 Exact Universality (Theorem 4.3, Corollary 4.4)**:
   At $C^* = 6m + 1$ with $H(1) = 1$ (scale $3$), attains $t(S) - e(S) = 2q^2 - 1 = (d^2 - 4d + 2)/2$ for every even $d = 2q + 2 \ge 6$ and every $K \ge 0$ (and $t - e = 1 > 0$ at $q = 1, d = 4$). Together with Theorem 2.2 and Theorem 3.3, this proves $T_{\max}^{\mathrm{mult}}(d) = T_{\max}^{\mathrm{mingen}}(d) = T_{\max}^{(3),\mathrm{mult}}(d) = \lfloor(d^2 - 4d + 2)/2\rfloor$ for every integer $d \ge 5$.

## Reproducibility

```bash
python3 -I -S -B verify_exactalld.py
python3 -O -I -S -B verify_exactalld.py
python3 -I -S -B verify_exactalld.py --full
python3 -I -S -B verify_exactalld.py --negative   # expected exit code 2
sha256sum -c SHA256SUMS.txt
```

## Package Contents

- `exactalld_1.0.0.pdf`: Compiled manuscript (3-pass `pdflatex`)
- `main.tex`, `make_fig_exactalld.py`, `fig_exactalld.pdf`: LaTeX and vector figure sources
- `verify_exactalld.py`: Standalone zero-floating-point rational/integer verifier (`fractions`, `sys` only)
- `README.md`, `CITATION.cff`, `LICENSE`, `SHA256SUMS.txt`: Metadata, license, and checksums

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25472286
