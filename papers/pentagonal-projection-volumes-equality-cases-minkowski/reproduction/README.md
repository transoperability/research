# Pentagonal Projection Volumes: Equality Cases and Minkowski Deformations

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.1  
**Previous version:** doi:10.5281/zenodo.25387506  

## Overview

This bundle accompanies the paper *Pentagonal Projection Volumes: Equality Cases and Minkowski Deformations* (`main.pdf`, 12 pages) and its six-script pure-rational verification suite.

Starting from the cyclic $4$-simplex $S = \operatorname{conv}\{v_0, \dots, v_4\} \subset \mathbb{R}^5$ realizing $C_5(2)$ ($E_i = 8/3$, $D_i = 4/3$, $T_i = 2$), the paper establishes:
1. **Theorem 2.3 (First- and Second-Order Minkowski Barrier):** $G(0) = 0$, $G'(0) \ge 0$, $G'(0) = 0 \Rightarrow G''(0) \ge 0$, with simultaneous vanishing iff $B$ is a singleton or (up to translation and positive scaling) $B \subseteq H = \operatorname{conv}(S, 0, \tfrac{1}{3}\mathbf{1})$ meets all ten edges of $S$, collapsing all ten $3$-projections to $V(K_t) = (1 + 3t + 3t^2)V(S) + t^3 V(B)$.
2. **Proposition 3.1 (Vertex-Localized Deficits & Global Weighted Identity):** Additive tangent-cone deficit decomposition, $\sum D_i D_{i-1}(2 - T_i) = \sum D_{i+2}(D_{i+1} + D_{i+3} - E_i)$, an explicit $B \subseteq H$ witness with $E_0 - D_1 - D_3 = 1/48 > 0$ yet $\min T_i < 2$, and the product-divergence barrier ($\prod T_i \to \infty$ while $\min T_i \le 1$).
3. **Theorem 4.1 (Long-Axis Weighted Cancellation):** $\min_i T_i \le 2$ under equal $4$-axis lengths $0 \le \lambda_i \le 2$ with non-inversion $\lambda_i + \lambda_j \le 2$ ($i \ne j$).
4. **Theorem 5.1 (Asymmetric $4$-Axis Pair-Dominance Barrier):** Explicit $5$D polytope witness with $(a,b,c,d)=(1/4,1/4,1,1)$ where both symmetric two-surplus pairs vanish on one side while $f_1 + f_4 - e_2 = 4 > 0$, yet total four-surplus equals $68$ and $\min_i T_i = 253125/130304 < 2$.
5. **Theorem 6.1 (Four-Surplus Global Cancellation):** $\min_i T_i \le 2$ via $d_i > 4$ and four-surplus sum $\ge 2\delta$ for both paired-axis $(\alpha,\alpha,\beta,\beta)$ sources and arbitrary compact fixed-$(A,C)$ slices.
6. **Theorem 7.1 (Axis-Swap Conditional Maximality & Nonlinear Error Control):** Under four independent axis lengths $(a,b,c,d)$, arbitrary varying $(A,C)$, mixed-sign $s$, and only the single $e_2$-generation condition, a compatible linear height relation forces $e_2(B) \ge f_1(B) + f_4(B)$ and $\min_i T_i \le 2$; without linear height, $f_1(B) + f_4(B) - e_2(B) \le \min(a,b)\min(c,d)\varepsilon$.

## Contents

- `main.pdf` — Compiled manuscript (12 pages, US Letter).
- `main.tex` — Complete LaTeX source.
- `fig_theorem23_bipyramid.pdf` — Vector figure for Theorem 2.3.
- `scripts/verify_01_minkowski_barrier.py` — Theorem 2.3 verifier.
- `scripts/verify_02_vertex_deficits_cap.py` — Proposition 3.1 verifier.
- `scripts/verify_03_long_axis_cancellation.py` — Theorem 4.1 & product-divergence verifier.
- `scripts/verify_04_asym_axis_barrier.py` — Theorem 5.1 verifier.
- `scripts/verify_05_slice_four_surplus.py` — Theorem 6.1 verifier.
- `scripts/verify_06_axis_swap_maximality.py` — Theorem 7.1 & Example 7.2 verifier.
- `RUN_RECORD.txt` — Reproducible dual-mode verification and PDF inspection log.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all bundle files.

## Reproducing the Exact Verification

```bash
for s in scripts/verify_*.py; do
  python3 -I -B "$s"
  python3 -I -B -O "$s"
done
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25439930
