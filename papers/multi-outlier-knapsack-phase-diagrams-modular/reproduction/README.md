# Multi-Outlier Knapsack Phase Diagrams, Modular Complementarity, and Exact Piecewise-Linear Extremal Heights on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.0` (`doi:10.5281/zenodo.25445508`)

## Contents

- `multioutlier-knapsack-phase-diagrams.pdf` — Compiled 6-page A4 manuscript.
- `main.tex` — Complete LaTeX source.
- `fig_multioutlier_phase.pdf` — Two-panel figure illustrating the two-outlier piecewise-linear phase transition ($d = 8, U = 5$) and the three-outlier four-chamber barycentric diagram with two exact triple points ($d = 7, U = 4$).
- `verify_multioutlier_phase.py` — Standalone zero-dependency Python verifier (`fractions`, `sys` only; zero floating-point operations, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Main Results

1. **Multi-Outlier Block-Triangular Basis & Exact Piecewise-Linear Height (Lemma 2.1 & Theorem 2.2):** For arbitrary $m \ge 2$ macroscopic outliers $E_1, \dots, E_m$ carrying mass fractions $\gamma = (\gamma_1, \dots, \gamma_m) \in \Delta_m^\circ$ ($\sum_\ell \gamma_\ell < 1$) and shared composite negative modulus $G = \gcd(q_1, \dots, q_s)$ with trapped subgroup $d = \gcd(b_2, \dots, b_{t+1}, G) \ge 2$, the bounded-weight extremal height satisfies
   $$\lim_{P \to \infty} \frac{H_U^*(p, q)}{P} = \frac{1 + \Psi_U(\gamma; E, d)}{Q},$$
   where $\Psi_U(\gamma; E, d)$ is the exact modular integer-knapsack minimum over $x \in \{0, \dots, U-1\}^m$ with $\sum_\ell E_\ell x_\ell \equiv -\sum_\ell E_\ell \pmod d$. Full-dimensional phase chambers correspond bijectively to extreme points of $\operatorname{conv}(\mathcal{F}_U(E, d)) + \mathbb{R}_{\ge 0}^m$.
2. **Modular Complementarity, Sub-Threshold Unlocking, and Extreme-Point Phase Geometry (Theorem 3.1):**
   - *Collective complementarity:* Individually trapped outliers with $\sum_\ell E_\ell \equiv 0 \pmod d$ annihilate each other's traps, restoring $H_1^*/P \to 1/Q$ at $U = 1$.
   - *Sub-threshold unlocking:* Joint feasibility can arise strictly below every individual outlier's jump order $d/\gcd(d, E_\ell)$.
   - *Pareto-minimal vs. extreme-point distinction:* Degenerate Pareto-minimal solutions such as $(2, 1)$ for $d = 7, E \equiv (1, 2), U = 5$ have zero-measure chamber interior, whereas $d = 8, E \equiv (1, 3), U = 5$ exhibits three full-dimensional chambers separated at $\rho_1 = 1/3$ and $\rho_2 = 3$, and $m = 3, d = 7, E \equiv (2, 3, 5), U = 4$ decomposes into four full-dimensional chambers meeting at two exact triple points ($3:1:4$ and $5:4:2$).

## Independent Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B verify_multioutlier_phase.py
python3 -I -S -B -O verify_multioutlier_phase.py
python3 -I -S -B verify_multioutlier_phase.py --negative   # expected exit code 2
```

Expected output in both isolated and optimized isolated modes:

```text
ALL_CHECKS_PASSED: total_checks=44, full_rank_dets=14, phase_chambers=15, negative_controls=74
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445508
