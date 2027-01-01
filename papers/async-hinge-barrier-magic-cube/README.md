# Asynchronous Timing Barriers in the Magic Photo Cube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25736255](https://doi.org/10.5281/zenodo.25736255) · [All versions: 10.5281/zenodo.25621109](https://doi.org/10.5281/zenodo.25621109) · [Zenodo record](https://zenodo.org/records/25736255)

**Keywords:** Magic Photo Cube, piano hinge, asynchronous kinematics, topological barrier, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Akleman modelled the eight-cube Magic Photo Cube as an edge-connected non-manifold cell complex and reconstructed two three-stage folding routes; the same puzzle was analysed earlier as an 8R single-loop reconfigurable mechanism, with mobility, configuration enumeration, and algebraic transformation rules. The continuous rational-polynomial analysis of restricts multi-component quarter turns to synchronous execution θ₁ = θ₂ = θ ∈ [0, π/2] and finds, across the 24 reachable poses, 32 distinct colliding motions among 512 distinct endpoint-valid quarter turns (deduplicated from the baseline’s cut-enumeration tuples). A natural motion-planning question is whether relaxing synchronicity to an arbitrary continuous asynchronous schedule (θ₁(s), θ₂(s)): [0, 1] → [0, π/2]² connecting (0, 0) to (π/2, π/2)—even combined with concentric cube shrinkage to half-width h ∈ (0, 1]—rescues any colliding turn. We prove that the answer is no: zero of the 32 distinct colliding motions are rescued. Counting distinct motions (a pose together with the move assigned to each cube), there are 512 endpoint-valid quarter turns across the 24 poses: 416 single-component, 32 passing and 32 colliding same-line counter-rotations, and 32 passing two-distinct-line turns. Every one of the 32 colliding motions is a partition-complete (zero stationary cubes) same-line counter-rotation on a single hinge line L. (The cut enumeration used by the verifier counts these motions with multiplicity: 2,184 tuples in total, with the same 32 colliding motions appearing 32 times in the parallel family and 124 times in the non-parallel family, for 156 tuples.) By an exact SO(3) subgroup identity, for at least two cube pairs (i, j) of every colliding motion, the centre offset Δc_(i, j)(θ₁, θ₂) vanishes identically along the codimension-one diagonal wall θ₁ + θ₂ = π/2 in [0, π/2]², which every continuous path from (0, 0) to (π/2, π/2) must cross by the Intermediate Value Theorem. Conversely, all 32 distinct passing same-line counter-rotations and all 32 passing two-distinct-line turns remain collision-free along every asynchronous path, so asynchronous timing changes the collision verdict of none of the 512 motions. Finally, we exhibit a discrete-grid sampling trap: an 8 × 8 grid BFS in (t₁, t₂) ∈ [0, 1]² at h = 1/100 falsely certifies all 32/32 distinct colliding motions as rescued by stepping across θ₁ + θ₂ = π/2, whereas at h = 1/10 it rescues 0/32.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| async-hinge-barrier-magic-cube-reproduction-1.0.5.zip |  | `83a0f6cd79bc91169b76659a782076801ea5460e78b37b0e19646d7230dfce6c` | [Zenodo](https://zenodo.org/records/25736255/files/async-hinge-barrier-magic-cube-reproduction-1.0.5.zip?download=1) |
| Jung_2026_async-hinge-barrier-magic-cube.pdf |  | `9698dc9e7bfaf003bdb48b7ad05caf1e4c40de2447f72fc5d39eaccf80dad017` | [Zenodo](https://zenodo.org/records/25736255/files/Jung_2026_async-hinge-barrier-magic-cube.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ASYNC_BARRIER_PASS poses=24 edges=128 distinct=512 pass=480 fail=32 tuples=2184 par_fail_tuples=32 nonpar_fail_tuples=12`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25736255](https://doi.org/10.5281/zenodo.25736255) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25733051](https://doi.org/10.5281/zenodo.25733051) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25727560](https://doi.org/10.5281/zenodo.25727560) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25674474](https://doi.org/10.5281/zenodo.25674474) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25662703](https://doi.org/10.5281/zenodo.25662703) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621110](https://doi.org/10.5281/zenodo.25621110) |

## Cite

```bibtex
@misc{jung25621109,
  author = {Jung, Henry Chan},
  title = {Asynchronous Timing Barriers in the Magic Photo Cube},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25736255}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
