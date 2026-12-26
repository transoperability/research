# Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.0` (`doi:10.5281/zenodo.25445473`)

## Contents

- `fibonacci-chamber-complexity.pdf` — Compiled 6-page A4 manuscript.
- `main.tex` — Complete LaTeX source.
- `fig_fibonacci_chamber.pdf` — Two-panel figure showing the exact Fibonacci Klein-sail extreme points ($K = 4, 5$) and the exact chamber staircase $K_{\max}(2, d, d)$ for $2 \le d \le 60$ against $\max\{K : F_{2K} \le d\}$.
- `verify_fibonacci_chamber.py` — Standalone zero-dependency Python verifier (`fractions`, `sys` only; zero floating-point operations, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Main Results

1. **Exact Fibonacci Lower Bounds via Klein-Sail Unimodularity (Theorem 2.1):** For any two-outlier modular knapsack problem $E_1 u_1 + E_2 u_2 \equiv 0 \pmod d$ ($1 \le u_1, u_2 \le U$) possessing $K$ full-dimensional phase chambers, the ordered extreme points $u^{(0)}, \dots, u^{(K-1)}$ satisfy $u_1^{(j)} \ge F_{2j+1}$, $u_2^{(j)} \ge F_{2(K-1-j)+1}$,
   $$d \ge F_{2K}, \qquad U \ge F_{2K-1}.$$
   This resolves Open Problem 1 of the multi-outlier phase-diagram study for $m = 2$, proving exact logarithmic complexity $\frac{\log \min(d, \varphi U)}{2\log \varphi} + O(1)$ and ruling out any polynomial $d^{2/3}$ growth.
2. **Exact Sharpness & Closed-Form Fibonacci Family (Theorem 2.2 & Corollary 2.3):** For every $K \ge 1$, the modulus $d = F_{2K}$ with $(E_1, E_2) \equiv (1, F_{2K-2}) \pmod{F_{2K}}$ and $U \ge F_{2K-1}$ achieves exactly $K$ full-dimensional phase chambers with extreme points $u^{(j)} = (F_{2j+1}, F_{2(K-j)-1})$, unimodular edges ($\det = F_{2K}$), Klein-sail recurrence $u^{(j-1)} + u^{(j+1)} = 3u^{(j)}$, and critical slopes $\rho_j = F_{2(K-j)-2}/F_{2j+2}$. Hence $d_{\min}(K) = F_{2K}$ and $U_{\min}(K) = F_{2K-1}$ identically. While $d_{\min}(K)$ is strictly increasing, $d \mapsto K_{\max}(2, d, d)$ is non-monotone (e.g., $K_{\max}(2, 8, 8) = 3 > K_{\max}(2, 9, 9) = 2$).
3. **Full-Rank Realization & Higher-$m$ Polylogarithmic Lower Bound (Theorem 3.1):** All chambers of the Fibonacci benchmarks $d = 8, 21, 55$ admit exact full-rank cut-cone realizations, and Chinese Remainder pairing for $m \ge 4$ yields $K_{\max}(m, d, d) = \Omega((\log d)^{\lfloor m/2 \rfloor})$.

## Independent Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B verify_fibonacci_chamber.py
python3 -I -S -B -O verify_fibonacci_chamber.py
python3 -I -S -B verify_fibonacci_chamber.py --negative   # expected exit code 2
```

Expected output in both isolated and optimized isolated modes:

```text
ALL_CHECKS_PASSED: total_checks=85, full_rank_dets=12, fib_families=8, negative_controls=75
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445473
