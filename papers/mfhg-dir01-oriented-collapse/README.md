# Isolated singletons and sink cycles in strongly popular partitions of binary modified fractional hedonic games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25231174](https://doi.org/10.5281/zenodo.25231174) · [All versions: 10.5281/zenodo.24777568](https://doi.org/10.5281/zenodo.24777568) · [Zenodo record](https://zenodo.org/records/25231174)

**Keywords:** modified fractional hedonic games, strong popularity, directed graphs, oriented graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In an oriented binary modified fractional hedonic game, a strongly popular partition isolates each singleton and makes each directed triangle a sink. Small counterexamples show how bidirected pairs change these conclusions. We also derive a necessary sink condition for partitions into one-way pairs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mfhg-dir01-oriented-collapse-reproduction-1.0.3.zip | 137,695 | `0f301fda23dc85afdb61fbaa92e3b65a17831f151ee15209ee9f41ff2b9a3da2` | [Zenodo](https://zenodo.org/records/25231174/files/mfhg-dir01-oriented-collapse-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_mfhg-dir01-oriented-collapse.pdf](Jung_2026_mfhg-dir01-oriented-collapse.pdf) | 119,724 | `1a4b004bce16b6bd57cc7954e9a0f02e0c5a9ae7763cf5b51a9f6cbd1b385cd0` | [Zenodo](https://zenodo.org/records/25231174/files/Jung_2026_mfhg-dir01-oriented-collapse.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Dir01OrientedCollapse.lean`: `'Dir01Oriented.grand_coalition_sink_necessity' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_dir01_oriented.py` (-ISB, -ISBO): `DIR01_ORI_VERIFIED n4_sp=2223/4096 ori5_122=1020 ori5_c32=1080 d2d2_n4=17/256 c3d2_n5=27/729 k2_singleton_n3=6/16 k2_c3_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25231174](https://doi.org/10.5281/zenodo.25231174) |

## Cite

```bibtex
@misc{jung24777568,
  author = {Jung, Henry Chan},
  title = {Isolated singletons and sink cycles in strongly popular partitions of binary modified fractional hedonic games},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25231174}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
