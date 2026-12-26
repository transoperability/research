# The smallest \((3,6)\)-fullerene of metric dimension greater than \(3\)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: metric dimension, resolving sets, fullerene graphs, Cayley sum graphs, equidistant bisector, B2AGI, Transoperability, Theory of Transoperability, ToT

- `paper/main.pdf` — the paper (`Version 1.0.4`).
- `paper/main.tex` — LaTeX source.
- `certificates/fullerene_metric_dim_proof.md`
- `certificates/fullerene_metric_dim_proof_v2.md`
- `certificates/fullerene_metric_dim_proof_v3.md`
- `raw/fullerene_cpsat.log`
- `verification/Fullerene40_kernel_v2.lean`
- `verification/mapping_fullerene40_kernel.md`
- `verification/verify_fullerene_metric_dim_v3.py` — pure-Python standard-library certificate verifier for `witnesses/fullerene_witnesses.json`, `G(1,4,0)` exact dimension 4, `G(0,2,0)` (order 12; stdout label `conn2_v16` is historical), and `(0,b,0)` witnesses (`2 <= b <= 24`).
- `verification/verify_v40_planar_faces.py` — assert-free pure-Python verifier (active under `-O`).
- `verification/verify_v20_46_fullerene.py` — assert-free pure-Python verifier for the order-20 `(4,6)`-fullerene counterexample (`dim = 4`).
- `verification/verify_equidistant_cover_v40.py` — pure-Python standard-library verifier for the 26-pair equidistant-bisector cover of `G(1,4,0)`.
- `witnesses/fullerene_witnesses.json`
- `witnesses/v40_spherical_faces.json`
- `witnesses/v20_46_spherical_faces.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_equidistant_cover_v40.py`
- `python3 -I -B -O verification/verify_equidistant_cover_v40.py`
- `python3 -I -B verification/verify_v40_planar_faces.py`
- `python3 -I -B -O verification/verify_v40_planar_faces.py`
- `python3 -I -B verification/verify_v20_46_fullerene.py`
- `python3 -I -B -O verification/verify_v20_46_fullerene.py`
- `python3 -I -B verification/verify_fullerene_metric_dim_v3.py`
- `lean verification/Fullerene40_kernel_v2.lean`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602277
