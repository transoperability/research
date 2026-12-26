# Run Record — Joint Spine-and-Schedule Permutation Ambient Absorption (v1.0.0)

- **Date**: 2026-12-16
- **Verification Command**: `python3 verification/verify.py` & `python3 -O verification/verify.py`
- **AST Check**: `(0, 0, 0, 0, 0, 0, 0)` (zero `assert`, zero `float`)
- **APSP Cross-Check**: Dijkstra vs. Floyd–Warshall `DIFF=0` across `G1`, `T1`, and `W2`
- **7-Level Separation at `k=3` (`G1`)**: `[1, 5, 6, 9, 10, 11, 12]`
- **Exact Tightness (`W2`)**: `M_perm(1)=4`, `M_joint(1)=0`, `tau_joint=1`, `b_w(W2)=3`
- **Checks**: `6/6`, `ALL_PASS=true`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25626670
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
