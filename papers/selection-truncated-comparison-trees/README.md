# Selection lower bounds from truncated comparison trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25233310](https://doi.org/10.5281/zenodo.25233310) · [All versions: 10.5281/zenodo.24704754](https://doi.org/10.5281/zenodo.24704754) · [Zenodo record](https://zenodo.org/records/25233310)

**Keywords:** comparison selection, decision trees, partial orders, Fussenegger--Gabow weight, lower bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Truncating a comparison tree gives a sequence of lower bounds for selection. We formulate an exact recurrence for the first depth at which a comparison budget is rejected and describe certificates for rejection and survival. The recurrence is proved in the paper. Lean checks the tree inequalities and selected integer comparisons.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_selection-truncated-comparison-trees.pdf](Jung_2026_selection-truncated-comparison-trees.pdf) | 163,497 | `2e786d453f4e699da71351b14dee51bf8e0d92142fdf6633e72366dc00af8c3a` | [Zenodo](https://zenodo.org/records/25233310/files/Jung_2026_selection-truncated-comparison-trees.pdf?download=1) |
| selection-truncated-comparison-trees-reproduction-1.0.3.zip | 199,438 | `5e6b765a0168279ae1f8bdd2c98e82491f5be51f9d90e714f52238bbe4558c68` | [Zenodo](https://zenodo.org/records/25233310/files/selection-truncated-comparison-trees-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `DepthWeightedSelectionLB.lean`: `'DepthWeightedSelectionLB.remark9_and_r16_arithmetic' does not depend on any axioms`
- `verify_v8_selection_v1.py` (-ISB, -ISBO): `VERIFIED_OK E16_8=4473040 E7_4_k4=INF R16_8_red=(1161,1214,1298)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25233310](https://doi.org/10.5281/zenodo.25233310) |

## Cite

```bibtex
@misc{jung24704754,
  author = {Jung, Henry Chan},
  title = {Selection lower bounds from truncated comparison trees},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25233310}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
