# Minimum orders of empty strict cores in altruistic hedonic games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 18 pages

[Version DOI: 10.5281/zenodo.25237086](https://doi.org/10.5281/zenodo.25237086) · [All versions: 10.5281/zenodo.24705093](https://doi.org/10.5281/zenodo.24705093) · [Zenodo record](https://zenodo.org/records/25237086)

**Keywords:** altruistic hedonic games, strict core, friendship graphs, clique reductions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A three-vertex path and a five-vertex butterfly give the minimum orders for empty strict cores under minimum equal and minimum altruistic treatment, respectively. Isolated vertices extend each obstruction to larger orders.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| minimum-empty-strict-cores-reproduction-1.0.2.zip | 189,745 | `368ad5bb2780ed22c80e7b48585ca903c966dc2e1d292a6619d0772f8f27afd1` | [Zenodo](https://zenodo.org/records/25237086/files/minimum-empty-strict-cores-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_minimum-empty-strict-cores.pdf](Jung_2026_minimum-empty-strict-cores.pdf) | 162,123 | `2527b1c49f33e4c819c46cebb4830dfe241361bf29bcbaf4f0ed39cee6b3c9c1` | [Zenodo](https://zenodo.org/records/25237086/files/Jung_2026_minimum-empty-strict-cores.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AhgStrictCore.lean`: `'butterfly_n5_min_al_strict_core_empty' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_ahg_strict_core_v1.py` (-ISB, -ISBO): `ALL_VERIFIED n3_7_graphs=1249 p3_parts=5 fly_parts=52 n7_minAL=35 n7_minEQ=471 sf_strict_winners=20`
- `verify_isolated_extension_v1.py` (-ISB, -ISBO): `ALL_VERIFIED n_max=101 p3_orders=99 p3_checks=495 fly_orders=97 fly_checks=5044`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25237086](https://doi.org/10.5281/zenodo.25237086) |

## Cite

```bibtex
@misc{jung24705093,
  author = {Jung, Henry Chan},
  title = {Minimum orders of empty strict cores in altruistic hedonic games},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25237086}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
