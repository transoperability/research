# Asynchronous Timing Invariance and Codimension-One Topological Collision Barriers in the Magic Photo Cube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25621110](https://doi.org/10.5281/zenodo.25621110) · [All versions: 10.5281/zenodo.25621109](https://doi.org/10.5281/zenodo.25621109) · [Zenodo record](https://zenodo.org/records/25621110)

**Keywords:** Magic Photo Cube, piano hinge, asynchronous kinematics, topological barrier, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior continuous kinematics of the eight-cube Magic Photo Cube restrict multi-component quarter turns to synchronous execution θ₁ = θ₂ = θ ∈ [0, π/2] and find 32 colliding parallel-cut tuples (out of 704) and 124 colliding non-parallel two-line cut tuples (out of 1,480) across the 24 reachable poses. A natural motion-planning question is whether relaxing synchronicity to an arbitrary continuous asynchronous schedule (θ₁(s), θ₂(s)): [0, 1] → [0, π/2]² connecting (0, 0) to (π/2, π/2)—even combined with concentric cube shrinkage to half-width h ∈ (0, 1]—rescues any colliding turn. We prove that the answer is no: zero of the 32 parallel-cut collisions and zero of the 124 non-parallel-cut collisions are rescued. Across all 2,184 endpoint-valid quarter-turn tuples, every single one of the 156 colliding tuples is a partition-complete (zero stationary cubes) same-line counter-rotation on a single hinge line L. By an exact SO(3) subgroup identity, the centre offset Δc_(i, j)(θ₁, θ₂) vanishes identically along the codimension-one diagonal wall θ₁ + θ₂ = π/2 in [0, π/2]², which every continuous path from (0, 0) to (π/2, π/2) must cross by the Intermediate Value Theorem. Conversely, all 156 passing same-line counter-rotations remain collision-free along every asynchronous path, and all 32 passing two-distinct-line turns decompose into collision-free sequential quarter turns in both orders. Finally, we exhibit a discrete-grid sampling trap: an 8 × 8 grid BFS at h = 1/100 falsely certifies 32/32 colliding parallel-cut turns as rescued by stepping across θ₁ + θ₂ = π/2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| async-hinge-barrier-magic-cube-reproduction-1.0.0.zip | 93,815 | `91219f0c7a8bdaf60b7ebaa50df61445824b3bd000567090c8d4f13dc2bef6ab` | [Zenodo](https://zenodo.org/records/25621110/files/async-hinge-barrier-magic-cube-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_async-hinge-barrier-magic-cube.pdf](Jung_2026_async-hinge-barrier-magic-cube.pdf) | 83,265 | `8f31649bd2168f0f00ee9a9c18539820c6e665d3ed45e7b1dba1450971be63df` | [Zenodo](https://zenodo.org/records/25621110/files/Jung_2026_async-hinge-barrier-magic-cube.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ASYNC_BARRIER_PASS poses=24 par_fail=32 nonpar_fail=124 diag_par_2_4=28/4 diag_nonpar_2_4=106/18 twoline_seq=32/32 false`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621110](https://doi.org/10.5281/zenodo.25621110) |

## Cite

```bibtex
@misc{jung25621109,
  author = {Jung, Henry Chan},
  title = {Asynchronous Timing Invariance and Codimension-One Topological Collision Barriers in the Magic Photo Cube},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25621110}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
