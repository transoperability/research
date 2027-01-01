# Infinitesimal angle bases and a reflection ambiguity in planar Laman frameworks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25226187](https://doi.org/10.5281/zenodo.25226187) · [All versions: 10.5281/zenodo.24706292](https://doi.org/10.5281/zenodo.24706292) · [Zenodo record](https://zenodo.org/records/25226187)

**Keywords:** Laman graphs, angle rigidity, angle fixability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How can two sets of 36 angles on the same 19-sensor graph have the same full infinitesimal rank yet behave differently on a pair of placements? Exchanging one triple admits a rational alternative that is not related to the original by a similarity. Exactly five of the 98 admissible triples distinguish this pair. This does not settle global uniqueness for the original set. The archive includes exact rank and signed cosine checks, and distinguishes those results from bounded numerical searches.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_angle-bases-laman-reflection.pdf](Jung_2026_angle-bases-laman-reflection.pdf) | 123,543 | `d7d31444a635861ecb01f05d89ea99296672323974bc374fc8b20145917d6149` | [Zenodo](https://zenodo.org/records/25226187/files/Jung_2026_angle-bases-laman-reflection.pdf?download=1) |
| angle-bases-laman-reflection-reproduction-1.0.3.zip | 180,894 | `18df83afcf68e2925b6d793684552179af4fe4153205ce0916b0d19b37c2593c` | [Zenodo](https://zenodo.org/records/25226187/files/angle-bases-laman-reflection-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `techne_angle_rigidity.py` (-IB, -IBO): `n=7: graphs=70, all rank==(2n-4=10)? fail=0, |T_G| in [24,35], giant |T_bar|=19`
- `techne_analytic_k4e.py` (-IB, -IBO): `Random generic K4-e distribution of realization count for 4 angles [(1,0,2),(1,0,3),(0,1,2),(2,1,3)]: {1: 494, 2: 506}`
- `techne_gar_n6.py` (-IB, -IBO): `K4-e among 4 two-triangle angle choices: unique-4 exists=891, fails=95`
- `check_techne_witnesses_v3.py` (-IB, -IBO): `WITNESS_V3_OK L_19 n=19 E=35 iar=34/34 adv36_rank=34/34 adv36_spurious=0 adv_families={'edge_vflip': (595, 221, 0, 374),`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25226187](https://doi.org/10.5281/zenodo.25226187) |

## Cite

```bibtex
@misc{jung24706292,
  author = {Jung, Henry Chan},
  title = {Infinitesimal angle bases and a reflection ambiguity in planar Laman frameworks},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25226187}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
