# Three-Coordinate Re-Anchored Joint Permutation Absorption and Exact Burning-Number Convergence

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25064290`
- **Version**: `1.0.0` (December 16, 2026)

## Overview
This package provides the manuscript and bitmask-accelerated pure-integer dual-solver verification suite for **Three-Coordinate Re-Anchored Joint Permutation Absorption and Exact Burning-Number Convergence**, establishing:
1. Bi-monotonicity of $M_\pi^{(q)}(k)$ in $(k, q)$ and the ten-level pointwise dominance chain:
   $$M_\pi^{(3)}(k) \le M_\pi^{(2)}(k) \le M_\pi^{(1)}(k) \le M_\pi^{\mathrm{joint}}(k) \le M_\pi^{\mathrm{perm}}(k) \le M_\pi^{\mathrm{cross}}(k) \le M_\pi^{\mathrm{pipe}}(k) \le M_\pi^{\mathrm{hyb}}(k) \le M_\pi^{\mathrm{tree}}(k) \le H_\pi(k).$$
2. Exact Burning-Number Threshold Theorem: $M_\pi^{(c_r+k)}(k) = 0 \iff b_w(G) \le c_r + k$.
3. Simultaneous 10-level strict separation on a 37-vertex witness ($10 < 12 < 16 < 21 < 25 < 26 < 29 < 30 < 31 < 32$) and exact burning-number tightness on a 10-vertex witness ($b_w(W_2) = 3$).

## Reproducing Verification
```bash
python3 verification/verify.py
python3 -O verification/verify.py
```
Both modes must exit `0` with identical JSON output (`CHECKS: 6/6`, `ALL_PASS: true`, `ast: [0,0,0,0,0,0,0]`, Dijkstra vs. Floyd-Warshall `DIFF=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623597
