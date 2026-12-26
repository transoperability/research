# Variational Optimality of the Coset-Floor Barrier and Breaking the Plus-Eight Even-Redundancy Wall via Adaptive Parity Cutoffs

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID `0009-0007-6512-3326`)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1 (Previous version: https://doi.org/10.5281/zenodo.25398041)

## Overview

This repository bundles the manuscript (`main.tex`, `main.pdf`), 2-panel vector figure (`fig1_variational_plus_seven.pdf`), and pure-integer, zero-float verification suite (`verify_variational_plus_seven.py`) proving three main results for the three-case degree-cutoff sieve on binary linear covering codes of even redundancy $r = 2m$ and covering radius $R = 3$:

1. **Theorem 1.1 (Global Variational Optimality of $C_3 = 42$):** Under the coset-floor constraint $a_{x_j} \ge 2k$, completing the square in $\lambda$ yields the pointwise lower bound $P_{\mathrm{CF}}(x, \lambda)/x \ge -1 - \frac{16}{3}x + \frac{4}{3}x^2$ for every real $\lambda$ and $x \in (0,1)$, proving $C_3(\lambda) \ge 42$ without any differentiability assumption (and exact slope cancellation $\lim_{x \to 0^+} P_{\mathrm{CF}}(x, \lambda(x))/x = -1$ for differentiable $\lambda$). The elementary linear weight $\lambda^*(x) = 1 - x$ achieves $P_{\mathrm{CF}}(x, 1-x)/x = -1 - 4x \le -1$ globally ($C_3(\lambda^*) = 42$).
2. **Theorem 1.2 (Exact $1/3$ Parameter-Space Measure at $+7$):** A two-level $t$-adaptive parity cutoff on $n \equiv 0 \pmod{4}$ ($D(n) = (n-4)/4$ at even $t = n$, stepping to $D(t) = n/4$ for all $t \ge n+1$) triples the certified $n \equiv 0 \pmod{4}$ fractional-part ceiling from $1/6$ to $1/2$, lifting the exact parameter-space measure on $\mathbb{Z}/4\mathbb{Z} \times [0,1)$ from $5/24$ (naive static) and $1/4$ (optimal static) to $1/3$, with uniform pure-integer shifted-polynomial certification for all $n \ge 150$ ($m \ge 8$) at margin $\delta = 1/12$.
3. **Theorem 1.3 (First Seven Unconditional $+7$ Finite Records & Static Impossibility):** Exact all-$t \ge n$ pure-integer certificates prove $n_0(2m) \le k_m + 7$ for $7/24$ ($29.2\%$) of $m \in \{7, \dots, 30\}$: $m \in \{10, 14, 16, 21, 23, 27, 30\}$, with $m = 16$ ($n = 37844$) and $m = 27$ ($n = 77490648$) provably uncertifiable by any static cutoff $D \in \mathbb{Z}$.

## Quick Verification

```bash
python3 -I -S -B verify_variational_plus_seven.py
python3 -I -S -B -O verify_variational_plus_seven.py
sha256sum -c SHA256SUMS.txt
```

Expected output: `ALL_VERIFICATION_CHECKS_PASSED=317` and `FINAL_STATUS=PASS` (byte-identical across `-I -S -B` and `-I -S -B -O`).

## Build Record (Version 1.0.1)

- **Compiler:** `pdflatex` (`pdfTeX-1.40.24`, 3 passes, 0 warnings, 0 overfull/underfull boxes)
- **CreationDate:** `2026-12-21T20:21:10Z`
- **Pages / Size:** 7 pages (A4), 605,060 bytes
- **PDF SHA-256:** `b13c5ff65e9a9b769aa378e9497a514d2f87300fa14465bb11d500bd12dc7892`
- **Verifier SHA-256 (unchanged from v1.0.0):** `580fe9947ca7d860a97ea097268225f8419eec89ce8835d40e399f5354c0384d`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510032
