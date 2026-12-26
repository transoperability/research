# Run Record — Multi-Re-Anchored Joint Permutation Ambient Absorption (v1.0.0)

- **Date**: 2026-12-16
- **Verification Command**: `python3 verification/verify.py` & `python3 -O verification/verify.py`
- **AST Check**: `(0, 0, 0, 0, 0, 0, 0)` (zero `assert`, zero `float`)
- **APSP Cross-Check**: Dijkstra vs. Floyd–Warshall `DIFF=0` across `G1`, `T1`, and `W2`
- **9-Level Separation at `k=3` (`G1`)**: `[6, 9, 14, 18, 19, 22, 23, 24, 25]`
- **Exact Tightness (`W2`)**: `M_reanch1(1)=2`, `M_reanch2(1)=0`, `tau_reanch2=1`, `b_w(W2)=3`
- **Checks**: `6/6`, `ALL_PASS=true`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25623553
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
