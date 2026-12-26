# Run Record — Three-Coordinate Re-Anchored Absorption & Threshold Convergence (v1.0.0)

- **Date**: 2026-12-16
- **Verification Command**: `python3 verification/verify.py` & `python3 -O verification/verify.py`
- **AST Check**: `(0, 0, 0, 0, 0, 0, 0)` (zero `assert`, zero `float`)
- **APSP Cross-Check**: Dijkstra vs. Floyd–Warshall `DIFF=0` across `G1`, `T1`, and `W2`; bitmask vs. set-based `DIFF=0`
- **10-Level Separation at `k=3` (`G1`)**: `[10, 12, 16, 21, 25, 26, 29, 30, 31, 32]`
- **Exact Tightness (`W2`)**: `M_reanch2(1)=1`, `M_reanch3(1)=0`, `tau_reanch3=1`, `b_w(W2)=3`
- **Checks**: `6/6`, `ALL_PASS=true`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25623597
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
