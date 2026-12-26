# Run Record

- **Timestamp (UTC)**: 2026-12-16T13:08:00Z
- **Verifier**: `verification/verify.py`
  - `AST_PURITY`: `(0, 0, 0, 0, 0, 0, 0)` (zero Assert, FloatConst, RandomImport, TimeImport, FractionImport, DecimalImport, FloatCall)
  - `MODE=exact` (Dijkstra): `CHECKS=3`
  - `MODE=alt` (Floyd-Warshall): `CHECKS=3`
  - `DIFF=0`
- **Witness Summary**:
  - `G1`: `tau_perm*=2 < tau_cross*=3 < tau_pipe*=4`, `b_w(G1)=3 = 1 + tau_perm*`
  - `G2` (`k=4`): `M_perm(4)=0 < M_cross(4)=1 < M_pipe(4)=3 < M_hyb(4)=4 < M_tree(4)=5 < H(4)=8` (`best_perm=[5, 12, 8, 10]`)
  - `G3`: `tau_perm*=3 < tau_cross*=4 < tau_pipe*=6`, `b_w(G3)=3 <= 1 + tau_perm*`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25623475
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
