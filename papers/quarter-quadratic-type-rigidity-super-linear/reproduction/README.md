# Quarter-Quadratic Type Rigidity ($\liminf_{d\to\infty} T_{\max}(d)/d^2 \ge 1/4$), Super-Linear Excess for All $d \ge 7$, and Unbounded-Embedding-Dimension Lifting at Fixed Apéry Drop

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)
- **Version**: `1.0.0` | **DOI**: `10.5281/zenodo.25468032` | **License**: `CC-BY-4.0`
- **Direct Published Predecessor**: `doi:10.5281/zenodo.25457758`

## Main Results
1. **Theorem 1 ($W_{h,b,\ell}$ Complementary Modular $2$-Basis Family)**: For $h \ge 2$, $b \ge 2h - 1$, $\ell \ge 2$, and $m = (2h+1)b + 4h + 1$, the wrap/no-wrap blocks separate cleanly modulo $2h+1$ ($R_2^- = m - R_2^+$), yielding $e = d_m = 2h + b + 1$, $t = 2h(b+1)$, unique optimal shift $\delta = m(4\ell + 1)$, and $t - e = (2h-1)b - 1$.
2. **Theorem 2 ($\liminf \ge 1/4$ & All $d \ge 7$ Super-Linear)**: Choosing $h = \lfloor d/4 \rfloor$, $b = d - 2h - 1$ realizes every integer $d \ge 8$ with $t - e = (d^2 - 4d - (d \bmod 4)^2)/4 > d - 2$, establishing $1/4 \le \liminf_{d\to\infty} T_{\max}(d)/d^2 \le \limsup_{d\to\infty} T_{\max}(d)/d^2 \le 1/2$ and $T_{\max}(d) > d - 2$ for every $d \ge 7$.
3. **Theorem 3 ($K$-Fold Height-$(3,5,8)$ Lifting)**: For any symmetric complementary $2$-basis $(m_0, R_1)$, $\mathcal{L}_K(m_0, R_1)$ increases $e$ and $t$ by $p = (K-1)m_0/2 \to \infty$ while keeping both $d_M = d_0$ and $t - e = t_0 - d_0$ strictly invariant (unique $\delta = 13M$).

## Reproducible Verification (Zero Floating-Point)
Requires Python 3 standard library only (`fractions.Fraction`, `heapq`, `json`):

```bash
python3 -I -S -B verify_quarterquad.py
python3 -O -I -S -B verify_quarterquad.py
python3 -I -S -B verify_quarterquad.py --negative   # exits with status 2
python3 -I -S -B verify_quarterquad.py --full
```

## Release Package Contents
- `quarterquad_1.0.0.pdf` — Compiled manuscript (PDF)
- `quarterquad_1.0.0.zip` — Complete source, figure, metadata, verifier, and inner `SHA256SUMS.txt`
- `verify_quarterquad.py` — Standalone 4-mode pure-rational verifier
- `README.md` — Package overview and reproduction commands
- `SHA256SUMS.txt` — Outer SHA-256 manifest

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468032
