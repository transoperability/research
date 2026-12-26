# Quadratic Type Explosion ($t - e = \Theta(d^2)$), Drop-4 Sharpness ($t = e + 2$), and Non-Multiplicity Type-Extremizer Families on Positive Syzygy Boxes

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)
- **Version**: `1.0.0` | **DOI**: `10.5281/zenodo.25468009` | **License**: `CC-BY-4.0`
- **Direct Published Predecessor**: `doi:10.5281/zenodo.25457758`

## Main Results
1. **Theorem 1 (Exact Drop-4 Sharpness)**: $J_{k,\ell}$ ($k \ge 6, \ell \ge 1$) attains $e = k$, $t = k + 2 = e + 2$, and $d_{2k+2}(J_{k,\ell}) = 4$ with unique optimal shift $\delta = 3(2k+2)\ell$.
2. **Theorem 2 (Quadratic Type Explosion)**: $Q_{k,\ell}$ ($k \ge 4, \ell \ge 2$, $m = 2k^2$) attains $e = d_{2k^2} = 4k - 2$, $t = 2(k-1)^2 + k$, and $t - e = \frac{1}{8}d^2 - \frac{5}{4}d + 1$, establishing $\limsup_{d\to\infty} T_{\max}(d)/d^2 \in [1/8, 1/2]$.
3. **Theorem 3 (Super-Linear Witness at $d = 7$)**: $M_\ell$ ($\ell \ge 2$, $m = 21$) attains $e = d_{21} = 7$ and $t = 14$, breaching $t - e \le d - 2$ ($7 > 5$).
4. **Theorem 4 (Non-Multiplicity Drop-2 and Drop-3 Extremizers)**: $N_k$ ($k \ge 5$) at $m_{\max} = 6k - 4$ attains $e = t = k, d_{6k-4} = 2$; $H_{k,1}$ ($k \ge 4$) at $m_{\max} = 3k + 1$ attains $e = k, t = k + 1, d_{3k+1} = 3$.

## Reproducible Verification (Zero Floating-Point)
Requires Python 3 standard library only (`fractions.Fraction`, `heapq`, `json`):

```bash
python3 -I -S -B verify_quadtypeexpl.py
python3 -O -I -S -B verify_quadtypeexpl.py
python3 -I -S -B verify_quadtypeexpl.py --negative   # exits with status 2
python3 -I -S -B verify_quadtypeexpl.py --full
```

## Release Package Contents
- `quadtypeexpl_1.0.0.pdf` — Compiled manuscript (PDF)
- `quadtypeexpl_1.0.0.zip` — Complete source, figure, metadata, verifier, and inner `SHA256SUMS.txt`
- `verify_quadtypeexpl.py` — Standalone 4-mode pure-rational verifier
- `README.md` — Package overview and reproduction commands
- `SHA256SUMS.txt` — Outer SHA-256 manifest

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468009
