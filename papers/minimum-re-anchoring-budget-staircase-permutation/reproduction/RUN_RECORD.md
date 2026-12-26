# Run Record — Minimum Re-Anchoring Budget Staircase & Hamming Duality (v1.0.0)

- **Date**: 2026-12-16
- **Verification Command**: `python3 verification/verify.py` & `python3 -O verification/verify.py`
- **AST Check**: `(0, 0, 0, 0, 0, 0, 0)` (zero `assert`, zero `float`)
- **APSP Cross-Check**: Dijkstra vs. Floyd–Warshall `DIFF=0`
- **Staircase (`n=10, c_r=2, b_w=3`)**: `q*(0)=None, q*(1)=3, q*(2)=2, q*(3)=1, q*(4)=0`
- **Hamming Duality Cross-Check (`k=0..2`)**: Exact match
- **Checks**: `6/6`, `ALL_PASS=true`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25623617
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
