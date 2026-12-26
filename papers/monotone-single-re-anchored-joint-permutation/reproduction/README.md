# Monotone Single-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25064290`
- **Version**: `1.0.0` (December 16, 2026)

## Overview
This package provides the manuscript and pure-integer dual-solver verification suite for **Monotone Single-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning**, establishing:
1. Monotonicity of $M_\pi^{\mathrm{reanch}}(k)$ across all $k \ge 0$.
2. The complete eight-level pointwise dominance chain:
   $$M_\pi^{\mathrm{reanch}}(k) \le M_\pi^{\mathrm{joint}}(k) \le M_\pi^{\mathrm{perm}}(k) \le M_\pi^{\mathrm{cross}}(k) \le M_\pi^{\mathrm{pipe}}(k) \le M_\pi^{\mathrm{hyb}}(k) \le M_\pi^{\mathrm{tree}}(k) \le H_\pi(k).$$
3. Soundness $b_w(G) \le c_r + \min_k(k + M_\pi^{\mathrm{reanch}}(k))$.
4. Simultaneous 8-level strict separation on a 23-vertex witness ($3 < 7 < 11 < 12 < 15 < 16 < 17 < 18$) and exact burning-number tightness on an 8-vertex witness ($b_w(W_2) = 3$).

## Reproducing Verification
```bash
python3 verification/verify.py
python3 -O verification/verify.py
```
Both modes must exit `0` with identical JSON output (`CHECKS: 6/6`, `ALL_PASS: true`, `ast: [0,0,0,0,0,0,0]`, Dijkstra vs. Floyd-Warshall `DIFF=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623522
