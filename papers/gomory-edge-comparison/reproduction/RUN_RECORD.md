# Run Record — math-gomory-corner-edges-4n (1.0.4)

- **Date**: 2026-12-13
- **Baseline**: Zenodo `10.5281/zenodo.24981850` (`v1.0.2`)
- **Python Verifier**: `python3 -I -B verification/verify_gomory_edges_4n.py` and `python3 -I -B -O verification/verify_gomory_edges_4n.py`
  - Output: `VERIFIED_GOMORY_4N checks=11 fails=0 instances2d=10550 positive3d=5 boundary_checks=4 ratio_n10_L100=4permille`
  - Dual-mode diff: `DIFF_EXIT=0`
  - AST check: `divs=0, asserts=0, floats=0, imports=['fractions', 'json', 'os']`
- **Lean 4.35.0 (`verification/GomoryCornerEdges4N.lean`)**: Preserved byte-for-byte from `v1.0.2`; not re-run in this container (`LEAN_NOT_INSTALLED`).

## Release verification, 15 December 2026
The archived Lean source was checked with Lean 4.35.0. Both Python replay modes gave identical output. The checksum manifest covers all files except itself.
