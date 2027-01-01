# Nesting bounds and configurations of triple-lens critical curves

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25814051](https://doi.org/10.5281/zenodo.25814051) · [All versions: 10.5281/zenodo.24729917](https://doi.org/10.5281/zenodo.24729917) · [Zenodo record](https://zenodo.org/records/25814051)

**Keywords:** gravitational microlensing, triple point-mass lenses, critical curves, nesting trees, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the triple point-mass critical curves classified by Daněk and Heyrovský in their 2019 Table 1, winding bounds imply that a bounded positive loop encloses at most one lens pole and that two such loops with disjoint interiors cannot both enclose poles. The argument principle gives the bound because enclosing a pole costs at least three of the four finite shear zeros, counted with multiplicity. The Lean 4 kernel checks the integer deductions and verifies that an explicit list of 24 distinct tree tags includes the eleven published types. Daněk and Heyrovský found nine types for equal masses and eleven for each of their two unequal mass ratios. A floating-point quadtree assigns the nine types to nine configurations at mass ratio 1: 0.1: 0.01 and assigns doubly nested types to four configurations with smaller third masses. Whether either doubly nested type occurs anywhere at 1: 0.1: 0.01 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| triple-lens-critical-curves-reproduction-1.0.3.zip |  | `9aa3ea4ca70572772d7b58907f3f32716620468b17b939a2270d522f1db88d88` | [Zenodo](https://zenodo.org/records/25814051/files/triple-lens-critical-curves-reproduction-1.0.3.zip?download=1) |
| Jung_2026_triple-lens-critical-curves.pdf |  | `1c3d144e33b0ead3ed0865a2d53d478093f6d80d3b292372fa229a4bb095f61c` | [Zenodo](https://zenodo.org/records/25814051/files/Jung_2026_triple-lens-critical-curves.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TripleLensSoundness.lean`: `'TripleLens.all_dh11_in_admissible24' does not depend on any axioms`
- `check_tree_catalog.py` (-ISB, -ISBO): `TRIPLE_LENS_CATALOG_PASS tags=24 poles=3 finite_zeros=4`
- `verify_triple_lens.py` (-ISB, -ISBO): `ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 c`
- `verify_triple_lens_v2.py` (-ISB, -ISBO): `ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 c`
- `verify_triple_lens_v3.py` (-ISB, -ISBO): `ASTRA TRIPLE LENS V3 VERIFIED (-O IMMUNE): catalog=24(max_depth=4,11+13) benchmarks=4/4 ref_witnesses=14/14 conquest_1_0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25814051](https://doi.org/10.5281/zenodo.25814051) |

## Cite

```bibtex
@misc{jung24729917,
  author = {Jung, Henry Chan},
  title = {Nesting bounds and configurations of triple-lens critical curves},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25814051}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
