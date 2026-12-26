# Exact Polylogarithmic Exponent for Multi-Outlier Modular Knapsack Phase Diagrams via Totally Real Unit Lattices

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, https://www.transoperability.com/ · https://www.transoperability.org/, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.1` | **DOI:** `10.5281/zenodo.25505534` | **Previous version:** `doi:10.5281/zenodo.25445823`

## Overview

This release package contains the revised manuscript (Version 1.0.1), LaTeX source, vector figure, and standalone exact rational verification script establishing the exact polylogarithmic chamber-complexity exponent for $m$-outlier modular knapsack phase diagrams on the Lorentz cut-cone boundary of two-plane gravitational lensing:

$$\limsup_{d \to \infty} \frac{\log K_{\max}(m, d, d)}{\log \log d} = m - 1 \qquad (\forall m \ge 2).$$

Specifically, we prove:

1. **Total Positivity & Möbius-Perturbation Cyclicity (Lemma 2.1):** For any degree-$m$ totally real number field $K = \mathbb{Q}(\alpha)$ with increasingly ordered positive conjugates $0 < \sigma_1(\alpha) < \dots < \sigma_m(\alpha)$ and totally positive Vandermonde Minkowski embedding $\Phi$, elementary induction via Möbius inclusion-exclusion yields cyclic integer approximations $T_p \in \mathbb{Z}^{m \times m}$ ($\|T_p - p\Phi\|_\infty \le p^{1/4} + 1$ in the entrywise maximum norm, $\mathbb{Z}^m / T_p \mathbb{Z}^m \cong \mathbb{Z}/d_p\mathbb{Z}$, $d_p = (\det \Phi + O(p^{-3/4})) p^m > 0$, with $E \in \{1, \dots, d_p - 1\}^m$) for every sufficiently large prime $p$.
2. **Totally Real Unit Lower Bound (Theorem 2.2):** Using the rank-$(m-1)$ totally positive unit group $\mathcal{O}_K^{\times, +}$ inside the log-box $|\log \sigma_i(\xi)| \le \frac{1}{4m}\log p$ and the exact integer trace gap $\operatorname{Tr}_{K/\mathbb{Q}}(\xi/\xi_0) \ge m + 1$ for every totally positive $\xi \in \mathcal{O}_K \setminus \{\xi_0\}$, every unit in the box maps to a strict extreme point of $\operatorname{conv}(\mathcal{U}_{d_p}(E, d_p)) + \mathbb{R}_{\ge 0}^m$, proving $K_{\max}(m, d_p, d_p) \ge c_m (\log d_p)^{m-1}$.
3. **Exact Polylogarithmic Exponent via HNF–CHKM Upper Bound (Theorem 2.3):** Hermite Normal Form reduction of $\Lambda(E, d)$ combined with Cook–Hartmann–Kannan–McDiarmid (1992) proves $K_{\max}(m, d, U) \le C_m (\log \max(d, U))^{m-1}$ for all $d \ge 2, U \ge 1$, pinning down the exact exponent $m - 1$ and strictly improving the prior Chinese Remainder exponent $\lfloor m/2 \rfloor$ for all $m \ge 3$.
4. **Explicit Three-Outlier Benchmarks & Full-Rank Realizations (Theorem 3.1):** Certifies exact cyclic $m = 3$ benchmarks ($d = 9, 14, 83, 183, 436, 845$, reaching $K = 16$ at $d = 845$ versus the $m = 2$ Fibonacci ceiling $7$) with exact integer separating normals and full-rank cut-cone realizations across all 6 chambers of $d = 9$ and all 7 chambers of $d = 14$ (13 exact Bareiss determinants).

## Changes from Version 1.0.0

Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25445823`):
- Reordered the positive conjugates in (5) increasingly ($0 < \sigma_1(\alpha) < \dots < \sigma_m(\alpha)$) so that $\Phi$ is genuinely totally positive with $\det \Phi > 0$ and every $k \times k$ minor strictly positive.
- Clarified the entrywise maximum norm in Lemma 2.1(a), stated the induced $\ell_\infty$ constant $C_1$ explicitly in Theorem 2.2, and proved in Lemma 2.1(c) that no residue $E_i$ vanishes modulo $d_p$ for sufficiently large $p$.
- Standardized Table 1, Figure 1, and Theorem 3.1(a) to report the two-outlier Fibonacci ceiling $K_{\mathrm{Fib}}(d) = \max\{K : F_{2K} \le d\}$ uniformly across all six rows (while noting the strict non-monotone dip $K_{\max}(2, 9, 9) = 2 < 3 = K_{\mathrm{Fib}}(9)$).
- Updated author URLs, version/DOI metadata, and PDF keywords; `fig_polylog_phase.pdf` and `verify_polylog_phase.py` are byte-identical to Version 1.0.0.

## Contents

- `polylog-phase-complexity_1.0.1.pdf` — Compiled 8-page A4 manuscript
- `main.tex` — Complete LaTeX source
- `fig_polylog_phase.pdf` — Vector figure (Figure 1, unchanged from 1.0.0)
- `verify_polylog_phase.py` — Standalone zero-dependency exact rational verifier (`fractions`, `sys` only; zero floats; zero asserts; unchanged from 1.0.0)
- `CITATION.cff` — Machine-readable citation metadata
- `SHA256SUMS.txt` — Integrity manifest

## Build Record

- Compiler: `pdflatex` (3 passes, zero warnings, zero overfull/underfull boxes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Mon Dec 21 18:02:38 2026 UTC`
- Pages: `8` (A4, `595.276 x 841.89 pts`)
- Size: `518291` bytes
- PDF SHA-256: `5308029ecf5a1ba7264965b318e7cce5e202fc904a21a9f0680c540a0e555f02`

## Verification

Run the standalone verifier in normal, optimized, and negative-control modes:

```bash
python3 -I -S -B verify_polylog_phase.py
python3 -I -S -B -O verify_polylog_phase.py
python3 -I -S -B verify_polylog_phase.py --negative
```

Expected outputs:
- Normal and `-O` modes exit `0` with identical stdout (`ALL_CHECKS_PASSED: total_checks=72, trace_gap_units=48, full_rank_dets=13, negative_controls=3`) and empty stderr.
- `--negative` exits `2` confirming that weight-cap truncation $U = 6 < 7$ collapses $d = 9, E = (1, 4, 7)$ from $K = 6$ to $K = 3$ chambers.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25505534 (previous version: https://doi.org/10.5281/zenodo.25445823)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25505534
