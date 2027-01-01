# A strict polynomial comparison for Gomory corner polyhedron edge counts

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-15 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25234152](https://doi.org/10.5281/zenodo.25234152) · [All versions: 10.5281/zenodo.24774562](https://doi.org/10.5281/zenodo.24774562) · [Zenodo record](https://zenodo.org/records/25234152)

**Keywords:** Gomory corner polyhedra, edge bounds, dyadic boxes, finite differences, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A strict polynomial comparison bounds the edge count estimate for a single dyadic box in a Gomory corner polyhedron. We give the argument for integer dimension and scale at least two, with Lean checks for the comparison, finite differences and coordinate arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gomory-edge-comparison-reproduction-1.0.4.zip | 178,167 | `e79ab2830abbcd64fb29341f308b9fffed7d7fd005d96a7ab21b6841eb548f04` | [Zenodo](https://zenodo.org/records/25234152/files/gomory-edge-comparison-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_gomory-edge-comparison.pdf](Jung_2026_gomory-edge-comparison.pdf) | 147,911 | `b846e2e83c6db1d89ab8979be8c5f29e0ba02c0f6fa5b2ffb6b793cad8798252` | [Zenodo](https://zenodo.org/records/25234152/files/Jung_2026_gomory-edge-comparison.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `GomoryCornerEdges4N.lean`: `'GomoryCornerEdges4N.u_star_strictly_beats_chirkov_universal' depends on axioms: [propext, Quot.sound]`
- `verify_gomory_edges_4n.py` (-ISB, -ISBO): `VERIFIED_GOMORY_4N checks=11 fails=0 instances2d=10550 positive3d=5 boundary_checks=4 ratio_n10_L100=4permille`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-15 | [10.5281/zenodo.25234152](https://doi.org/10.5281/zenodo.25234152) |

## Cite

```bibtex
@misc{jung24774562,
  author = {Jung, Henry Chan},
  title = {A strict polynomial comparison for Gomory corner polyhedron edge counts},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25234152}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
