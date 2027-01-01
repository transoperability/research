# The smallest ((3,6))-fullerene of metric dimension greater than (3)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-24 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25602277](https://doi.org/10.5281/zenodo.25602277) · [All versions: 10.5281/zenodo.24705087](https://doi.org/10.5281/zenodo.24705087) · [Zenodo record](https://zenodo.org/records/25602277) · [한국어](README_KO.md)

**Keywords:** metric dimension, resolving sets, fullerene graphs, Cayley sum graphs, equidistant bisector, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Akhter and Farooq’s conjecture that every (3, 6)- and (4, 6)-fullerene has metric dimension 3 fails for a 3-connected (3, 6)-fullerene on 40 vertices, which has metric dimension 4. Four vertices distinguish all vertices by their distances, and every triple gives equal distance vectors for some pair. The Lean 4 kernel checked the shortest-path distances and both dimension bounds for this graph. A breadth-first census through order 100 places the minimum order of a (3, 6) counterexample at 40 and finds 16 counterexamples among the 108 graphs of that class. The conjecture also fails for square faces: a (4, 6)-fullerene on 20 vertices has metric dimension 4. Akhter and Farooq established dimension 3 for four (3, 6)-fullerene families and three (4, 6)-fullerene families. The (4, 6) class is not classified here. An independent 26-pair equidistant-bisector certificate also covers all 9,880 vertex triples of the order-40 graph without enumerating them individually.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| alchemica-fullerene-metric-dim-reproduction-1.0.4.zip | 238,424 | `16a6c2f0710a60d35d1b9eb3a79701178396d02be9a51b8cdda581f21c1ebfae` | [Zenodo](https://zenodo.org/records/25602277/files/alchemica-fullerene-metric-dim-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_alchemica-fullerene-metric-dim.pdf](Jung_2026_alchemica-fullerene-metric-dim.pdf) | 165,283 | `e95211c2e36c9840adba4fc2ac8be6b655d8faa367ab574acec519a96a00f24b` | [Zenodo](https://zenodo.org/records/25602277/files/Jung_2026_alchemica-fullerene-metric-dim.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Fullerene40_kernel_v2.lean`: `'all_triples_covered' does not depend on any axioms`
- `verify_equidistant_cover_v40.py` (-ISB, -ISBO): `order=40 edges=60 deleted_checks=820 witness=0,1,2,25 pairs=26 bisector0=28 covered_25=9872 covered_26=9880 control_25pa`
- `verify_fullerene_metric_dim_v3.py` (-ISB, -ISBO): `FULLERENE_CERT_PASS conn3_16=16 v40_exact_dim=4 conn2_v16_exact_dim=4 ob0_b2_24=23 neg_controls=2`
- `verify_v20_46_fullerene.py` (-ISB, -ISBO): `V20_46_FULLERENE_DIM4_OK faces=6+6 euler=2 deleted_checks=210 pairs=190 triples=1140 witness=1,2,8,12`
- `verify_v40_planar_faces.py` (-ISB, -ISBO): `V40_PLANAR_3CONN_DIM4_OK faces=4+18 euler=2 deleted_checks=820 triples=9880`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-24 | [10.5281/zenodo.25602277](https://doi.org/10.5281/zenodo.25602277) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25548367](https://doi.org/10.5281/zenodo.25548367) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25257855](https://doi.org/10.5281/zenodo.25257855) |

## Cite

```bibtex
@misc{jung24705087,
  author = {Jung, Henry Chan},
  title = {The smallest ((3,6))-fullerene of metric dimension greater than (3)},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602277}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
