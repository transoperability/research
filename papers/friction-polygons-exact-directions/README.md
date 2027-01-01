# Friction Polygons That Keep Chosen Directions Exact: Optimal Placement of the Remaining Facets

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25547618](https://doi.org/10.5281/zenodo.25547618) · [All versions: 10.5281/zenodo.25524317](https://doi.org/10.5281/zenodo.25524317) · [Zenodo record](https://zenodo.org/records/25547618)

**Keywords:** friction cone, polygonal approximation, contact mechanics, Adams apportionment, min-max integer allocation, linear complementarity, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When replacing an isotropic Coulomb friction disc by an inscribed convex polygon of at most m edges, a standard regular m-gon maximizes the worst-case radial capacity cos (π/m) but generally discards full capacity along preferred tangential force directions. We study the constrained inner-approximation problem in which k ≥ 3 chosen unit directions must remain exact (with cyclic angular gaps g_(i) ∈ (0, π) summing to 2π). We prove that the maximum origin-centered inscribed radius over all convex polygons inside the unit disc with at most m ≥ k edges containing the k prescribed points is R_(m) = cos (T_(m)/2), where T_(m) = min {max_(i)g_(i)/n_(i): n_(i) ∈ ℤ_(≥ 1), ∑_(i)n_(i) = m}. Equivalently, T_(m) is the least t > 0 satisfying ∑_i=1^k ⌈ g_i/t⌉ ≤ m, which occurs within the finite candidate set {g_(i)/j: 1 ≤ i ≤ k, 1 ≤ j ≤ m − k + 1} and coincides with Adams’ smallest-divisors apportionment rule. As a corollary, preserving the four cardinal axes produces a plateau R_(m) = cos (π/(4⌊m/4⌋)) in which m = 5, 6, 7 add no worst-case guarantee over m = 4; a regular hexagon achieves cos (π/6) only by omitting at least one cardinal axis. For a dimensionless facet-row penalty J_(m)(c) = 1 − R_(m) + cm (c > 0), we give the exact optimal edge-count partition over all c > 0 (yielding m^(*) = 8 uniquely at c = 1/50). All finite allocation identities on the tested grid (k ∈ {3, 4, 5}, m ∈ [k, k + 6]), cardinal plateaus (m = 4, …, 24), radical brackets, and worked asymmetric allocations (m = 3, …, 9) are checked by a pure exact-rational script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| friction-polygons-exact-directions-reproduction-1.0.1.zip |  | `ca7e68c7f53bb4a0b747f621089efb1116ac9cf56716b8cb0b572ab3bbaa3bfe` | [Zenodo](https://zenodo.org/records/25547618/files/friction-polygons-exact-directions-reproduction-1.0.1.zip?download=1) |
| Jung_2026_friction-polygons-exact-directions.pdf |  | `c7837b60e37b0bd30567cca34c32b8602c81385c3fe8239c345a44360bdd4a74` | [Zenodo](https://zenodo.org/records/25547618/files/Jung_2026_friction-polygons-exact-directions.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_friction_polygons.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_friction_polygons.py` (-ISB, -ISBO): `SUMMARY PASSED=7 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547618](https://doi.org/10.5281/zenodo.25547618) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25524318](https://doi.org/10.5281/zenodo.25524318) |

## Cite

```bibtex
@misc{jung25524317,
  author = {Jung, Henry Chan},
  title = {Friction Polygons That Keep Chosen Directions Exact: Optimal Placement of the Remaining Facets},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547618}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
