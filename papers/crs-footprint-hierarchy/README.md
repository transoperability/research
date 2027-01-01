# Footprint classes in Connectivity Request Satisfaction with budget 2n - 5

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25705249](https://doi.org/10.5281/zenodo.25705249) · [All versions: 10.5281/zenodo.25705248](https://doi.org/10.5281/zenodo.25705248) · [Zenodo record](https://zenodo.org/records/25705249)

**Keywords:** temporal graphs, connectivity request satisfaction, footprint classes, outerplanar, series-parallel, planar, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine how the static footprint class constrains realizability in Connectivity Request Satisfaction (CRS) on undirected temporal graphs at the sparse budget k = 2n − 5 introduced by Bellitto, Cauvi, Escoffier, Morawietz, and Raskin (arXiv:2612.32666v1). First, the four footprint classes—forests, outerplanar graphs, series-parallel (K₄-minor-free) graphs, and planar graphs—form a strictly increasing expressiveness hierarchy: the classical four-vertex gossip cycle C₄ separates outerplanar from forests; patterns (5), (7), (8), and (10) at n = 6, k = 7 have unique realizing footprint Θ(2, 2, 3), separating series-parallel from outerplanar (confirming Footnote 4 of the base paper); and pattern (12) at n = 7, k = 9 has a unique realizing footprint (Figure 10 of the base paper), separating planar from series-parallel. Second, both separations are minimal in n and in k. Third, we extend the 14-pattern classification: eight patterns are outerplanar for every n ≥ 6 (six already for n ≥ 5), patterns (5), (7), (8), (10) are series-parallel for every n ≥ 6 and (11) for every n ≥ 7, and exhaustive search confirms that (5) has no outerplanar footprint and (12) no series-parallel footprint for n ≤ 9. Finally, we prove a structural theorem for pattern (5) and give a repaired proof that the 12-arc blown-up 3-cycle is unrealizable at k = 2n − 6 for every n ≥ 6.

Open question. Do the two exclusions—no outerplanar footprint for pattern (5) and no series-parallel footprint for pattern (12)—hold for every n at budget 2n − 5? Does every YES-instance of CRS admit a planar realization (continuing [BCEMR], Section 6)? Start here. Let z have neighbours u and w with zu before zw. Deleting z loses nothing if uw is an edge used between zu and zw. The bad cases are when uw is used earlier or later, or is not an edge. List the bad cases among the series-parallel …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_crs-footprint-hierarchy.pdf |  | `e927b8285d1adacfbb481a5b277c2db7def8ea0a188c4835239cf2f169f6b51b` | [Zenodo](https://zenodo.org/records/25705249/files/Jung_2026_crs-footprint-hierarchy.pdf?download=1) |
| crs-footprint-hierarchy-reproduction-1.0.0.zip |  | `04a4d84fdc0533752b8ed076f51d17862ad3a7cf15f96bd11914c68d90532448` | [Zenodo](https://zenodo.org/records/25705249/files/crs-footprint-hierarchy-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `crs_enum.c` (-O0, -O3): `pattern (14):  m=6 O=1 S=0 K=0  m=7 O=1 S=1 K=0`
- `crs_footprint_hierarchy.lean`: `'CrsFootprint.T13_non_vacuous_instantiation' depends on axioms: [propext, Quot.sound]`
- `verify_crs_footprint_hierarchy.c` (-O0, -O3): `ALL CHECKS PASSED`
- `check1_tables.py` (-ISB, -ISBO): `  ((0, 3), (1, 3), (2, 3)): 1, order ((0, 3), (1, 3), (2, 3), (0, 3)), missing ((2, 1),)`
- `check2_structure.py` (-ISB, -ISBO): `4. n = 6, edges only on 0, 1, 2: LD trees of the isolated vertices 3, 4, 5: [[], [], []] (three vertices share the empty`
- `crs_core.py`: `compiled, no output`
- `verify_crs_footprint_hierarchy.py` (-ISB, -ISBO): `ALL CHECKS PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-28 | [10.5281/zenodo.25705249](https://doi.org/10.5281/zenodo.25705249) |

## Cite

```bibtex
@misc{jung25705248,
  author = {Jung, Henry Chan},
  title = {Footprint classes in Connectivity Request Satisfaction with budget 2n - 5},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25705249}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
