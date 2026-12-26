# Monotone Multi-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25064290`
- **Version**: `1.0.0` (December 16, 2026)

## Overview
This package provides the manuscript and pure-integer dual-solver verification suite for **Monotone Multi-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning**, establishing:
1. Bi-monotonicity of $M_\pi^{(q)}(k)$ in both $k \ge 0$ and $q \ge 0$.
2. The complete nine-level pointwise dominance chain:
   $$M_\pi^{(2)}(k) \le M_\pi^{(1)}(k) \le M_\pi^{\mathrm{joint}}(k) \le M_\pi^{\mathrm{perm}}(k) \le M_\pi^{\mathrm{cross}}(k) \le M_\pi^{\mathrm{pipe}}(k) \le M_\pi^{\mathrm{hyb}}(k) \le M_\pi^{\mathrm{tree}}(k) \le H_\pi(k).$$
3. Soundness $b_w(G) \le c_r + \min_k(k + M_\pi^{(q)}(k))$ for all $q \ge 0$.
4. Simultaneous 9-level strict separation on a 30-vertex witness ($6 < 9 < 14 < 18 < 19 < 22 < 23 < 24 < 25$) and exact burning-number tightness on a 9-vertex witness ($b_w(W_2) = 3$).

## Reproducing Verification
```bash
python3 verification/verify.py
python3 -O verification/verify.py
```
Both modes must exit `0` with identical JSON output (`CHECKS: 6/6`, `ALL_PASS: true`, `ast: [0,0,0,0,0,0,0]`, Dijkstra vs. Floyd-Warshall `DIFF=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623553
