# Unbounded Far-Vertex Sets and Infinite 4-Critical Certificates in Minimal Prime Graph Complements

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25822271](https://doi.org/10.5281/zenodo.25822271) · [All versions: 10.5281/zenodo.25822270](https://doi.org/10.5281/zenodo.25822270) · [Zenodo record](https://zenodo.org/records/25822271)

**Keywords:** minimal prime graph complements, far vertices, 4-critical triangle-free graphs, twin-free core, graph theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Thomas Michael Keller’s Vertices of degree three in minimal prime graph complements (arXiv:2612.46338v1, December 29, 2026; math.CO, math.GR), we resolve two finiteness questions from Section 8. First, for every integer m ≥ 2, we construct an explicit false-twin-free minimal prime graph complement F_(m) on 10 + 3m vertices and 17 + 9m + m² edges with minimum degree 3, degree-3 vertices {u₀, w₀}, S_(φ)(w₀) = ∅, and exact far-vertex set S_(φ)(u₀) = Z of size m (independent of the proper 3-coloring φ), resolving Question 3 in the negative. Second, for every integer r ≥ 1, we construct a triangle-free 4-critical double odd-path expansion K_(r) of the Gr "otzsch graph on 11 + 4r vertices and 20 + 8r edges satisfying Hypothesis (H) of Keller’s Theorem A4 with parameter Y = {u₄}. Third, for every r ≥ 3, every triangle-free supergraph—and hence every MPGC saturation—of a triangle-free 3-colorable extension H_(r) of the canonical Theorem A4 seed S_(r) = (K_(r) − u₀w₁) + t has twin-free core of size at least 3r + 4. Concrete deterministic saturations at r = 3, 4, 5 attain core sizes 21, 24, 27. All structural theorems are verified by pure-integer Python, ISO C99, and pure Init Lean 4.35.0 companions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unbounded-far-vertex-sets-infinite-4-reproduction-1.0.0.zip |  | `3cd815f225138dcd3b951a38166bfbe0e9168b03e63d2e41ce9204450331c838` | [Zenodo](https://zenodo.org/records/25822271/files/unbounded-far-vertex-sets-infinite-4-reproduction-1.0.0.zip?download=1) |
| Jung_2026_unbounded-far-vertex-sets-infinite-4.pdf |  | `19d70bb0aa9c00574c3c24f8421a266db3dd01e369f4b7d0e4ec3cb9eac67695` | [Zenodo](https://zenodo.org/records/25822271/files/Jung_2026_unbounded-far-vertex-sets-infinite-4.pdf?download=1) |

## Machine check before release

- `verify_mpgc_deg3_far_2612_46338.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_mpgc_deg3_far_2612_46338.lean`: `'Keller261246338.thm20_near_miss_mutant_and_baseline' depends on axioms: [propext, Quot.sound]`
- `verify_mpgc_deg3_far_2612_46338.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822271](https://doi.org/10.5281/zenodo.25822271) |

## Cite

```bibtex
@misc{jung25822270,
  author = {Jung, Henry Chan},
  title = {Unbounded Far-Vertex Sets and Infinite 4-Critical Certificates in Minimal Prime Graph Complements},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25822271}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
