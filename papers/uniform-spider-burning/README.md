# Surviving arms and finite covers in uniformly weighted spider burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25236694](https://doi.org/10.5281/zenodo.25236694) · [All versions: 10.5281/zenodo.24795527](https://doi.org/10.5281/zenodo.24795527) · [Zenodo record](https://zenodo.org/records/25236694)

**Keywords:** graph burning, vertex weights, spiders, path forests, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Counting the arms that survive an initial ignition at the head gives a bound for uniform vertex delays. A 32-vertex example defeats the head-first strategy. Delaying that ignition proves the square-root bound for spiders with two unit arms and one long arm.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_uniform-spider-burning.pdf](Jung_2026_uniform-spider-burning.pdf) | 107,692 | `8ce6d0a1870dbcff3343ce901482287b56fc44dbcd4dbc6646f2a0723944ab04` | [Zenodo](https://zenodo.org/records/25236694/files/Jung_2026_uniform-spider-burning.pdf?download=1) |
| uniform-spider-burning-reproduction-1.0.2.zip | 120,234 | `0a0ed727baa92d9642a7091c6930b7bef3deb023ecb133836aaed468b5c44431` | [Zenodo](https://zenodo.org/records/25236694/files/uniform-spider-burning-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `WeightedSpiderBurning.lean`: `'WeightedSpiderBurning.spider_remaining_legs_lt_R' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_spider_rescue_20261213.py` (-ISB, -ISBO): `SPIDER_RESCUE_VERIFIED: n32_offhead_burned=32/32 direct_pairs=45 delayed_pairs=2319 total=2364 PASS`
- `verify_spider_checked.py` (-ISB, -ISBO): `SUMMARY: spiders=28035 fails=0 cap_checks=864/864 neg_ok=True PASS`
- `verify_spider_20261204.py` (-ISB, -ISBO): `SUMMARY: spiders=28035 fails=0 cap_checks=864/864 neg_ok=True PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25236694](https://doi.org/10.5281/zenodo.25236694) |

## Cite

```bibtex
@misc{jung24795527,
  author = {Jung, Henry Chan},
  title = {Surviving arms and finite covers in uniformly weighted spider burning},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25236694}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
