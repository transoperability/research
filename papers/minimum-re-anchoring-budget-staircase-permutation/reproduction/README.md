# Minimum Re-Anchoring Budget Staircase and Permutation--Hamming Duality in Weighted Graph Burning

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25064290`
- **Version**: `1.0.0` (December 16, 2026)

## Overview
This package provides the manuscript and pure-integer dual-solver verification suite for **Minimum Re-Anchoring Budget Staircase and Permutation--Hamming Duality in Weighted Graph Burning**, establishing:
1. Threshold--Budget Duality: $q^*(k) < \infty \iff b_w(G) \le c_r + k$.
2. Permutation--Hamming Duality: $q^*(k) = \min_{B \in \mathcal{B}_m(G)} d_H^{\mathrm{perm}}(\mathcal{A}(k), B)$.
3. Monotonicity $q^*(k+1) \le q^*(k)$ and Pareto soundness $b_w(G) \le c_r + \Lambda_\pi(\alpha, \beta)$.
4. Exact verification of the strict descending staircase $q^*(0)=\infty, \, q^*(1)=3 > q^*(2)=2 > q^*(3)=1 > q^*(4)=0$ on a 10-vertex weighted graph.

## Reproducing Verification
```bash
python3 verification/verify.py
python3 -O verification/verify.py
```
Both modes must exit `0` with identical JSON output (`CHECKS: 6/6`, `ALL_PASS: true`, `ast: [0,0,0,0,0,0,0]`, Dijkstra vs. Floyd-Warshall `DIFF=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623617
