# Total Two-Dimensional Asynchronous Certification and Parallel Diameter Compression in the Magic Photo Cube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25400448](https://doi.org/10.5281/zenodo.25400448) · [All versions: 10.5281/zenodo.25289219](https://doi.org/10.5281/zenodo.25289219) · [Zenodo record](https://zenodo.org/records/25400448)

**Keywords:** Magic Photo Cube, bivariate Bernstein, asynchronous kinematics, diameter compression, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior asynchronous analysis of the eight-cube Magic Photo Cube proved that all 156 colliding quarter-turn tuples (out of 2,184 endpoint-valid tuples across the 24 poses) fail along the diagonal barrier θ₁ + θ₂ = π/2 for every continuous schedule and every half-width h ∈ (0, 1], while certifying the 156 passing same-line counter-rotations globally on [0, π/2]² and the 32 passing two-distinct-line turns on the two boundary sequential paths. Two structural questions remained open: (1) whether the 32 passing two-distinct-line turns are collision-free across the entire two-dimensional parameter square [0, π/2]², and (2) whether multi-component moves are required for reachability or strictly compress the 24-pose transition graph. Using exact integer bivariate Bernstein polynomials on [0, 1]², we prove that all 32/32 two-distinct-line turns are globally collision-free across [0, π/2]² at subdivision depth 0, completing a 100% (2,028/2,028) global asynchronous dichotomy. We further prove that all 156/156 passing same-line counter-rotations sequentialize in both single-component orders, and that although single-component moves alone (64 directed non-self-loop edges) already span all 24 poses, parallel multi-component execution synergistically compresses the graph diameter from 8 (single-component, or 8 with two-line moves alone, or 6 with counter-rotations alone) down to 5 (128 edges).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_total-two-dimensional-asynchronous-certification-parallel.pdf](Jung_2026_total-two-dimensional-asynchronous-certification-parallel.pdf) | 83,050 | `489c021484dd98702ae0af7191be86cb5a657123cc09d92413194a54ef63c0b1` | [Zenodo](https://zenodo.org/records/25400448/files/Jung_2026_total-two-dimensional-asynchronous-certification-parallel.pdf?download=1) |
| total-two-dimensional-asynchronous-certification-parallel-reproduction-1.0.1.zip | 93,870 | `dfcf8e01c1187abd1f8b677fb7396e4d25fe44189e9fa3cf5d3ac49692e45b06` | [Zenodo](https://zenodo.org/records/25400448/files/total-two-dimensional-asynchronous-certification-parallel-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `async-2d-magic-cube-1.0.1.tex`, `evidence`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `MAGIC_H4_OVERALL=PASS biv2d=32/32 seq_counter=32/124 diam=(8,6,8,5) edges=(64,96,96,128) failures=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-19 | [10.5281/zenodo.25400448](https://doi.org/10.5281/zenodo.25400448) |
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25289220](https://doi.org/10.5281/zenodo.25289220) |

## Cite

```bibtex
@misc{jung25289219,
  author = {Jung, Henry Chan},
  title = {Total Two-Dimensional Asynchronous Certification and Parallel Diameter Compression in the Magic Photo Cube},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25400448}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
