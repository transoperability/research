# Run record — version 1.0.4, 24 December 2026

| Step | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 19/19 OK (see `SHA256SUMS`) |
| `python3 -I -B verification/verify_equidistant_cover_v40.py` vs `-I -B -O` | PASS | `order=40 edges=60 deleted_checks=820 witness=0,1,2,25 pairs=26 bisector0=28 covered_25=9872 covered_26=9880 control_25pairs_incomplete=True` (0-byte diff) |
| `python3 -I -B verification/verify_v40_planar_faces.py` vs `-I -B -O` | PASS | `V40_PLANAR_3CONN_DIM4_OK faces=4+18 euler=2 deleted_checks=820 triples=9880` (0-byte diff; assert-free) |
| `python3 -I -B verification/verify_fullerene_metric_dim_v3.py` vs `-I -B -O` | PASS | `FULLERENE_CERT_PASS conn3_16=16 v40_exact_dim=4 conn2_v16_exact_dim=4 ob0_b2_24=23 neg_controls=2` (0-byte diff; `conn2_v16` is historical label for `G(0,2,0)` of order 12) |
| `python3 -I -B verification/verify_v20_46_fullerene.py` vs `-I -B -O` | PASS | `V20_46_FULLERENE_DIM4_OK faces=6+6 euler=2 deleted_checks=210 pairs=190 triples=1140 witness=1,2,8,12` (0-byte diff; assert-free) |
| `pdflatex main.tex` (3 passes) | PASS | 0 errors, 0 warnings, 0 overfull boxes, 0 undefined references, 16 pages (343903 bytes) |
| `verification/Fullerene40_kernel_v2.lean` | PRESERVED | Unchanged from 1.0.0–1.0.3 (`propext` only; `lean` binary absent in authoring VM) |

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25602277
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
