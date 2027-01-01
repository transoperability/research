# Convex-hull exclusion for 135 rounded Hinge vectors in the Enoch feature release

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-08 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.24976649](https://doi.org/10.5281/zenodo.24976649) · [All versions: 10.5281/zenodo.24704746](https://doi.org/10.5281/zenodo.24704746) · [Zenodo record](https://zenodo.org/records/24976649) · [한국어](README_KO.md)

**Keywords:** Dead Sea Scrolls, manuscript dating, Hinge features, convex hull, semiorder, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a JSON feature file extracted from the code and feature release of the Enoch dating study of Popović et al. all 135 query vectors lie outside the convex hull of 62 reference vectors after a 20-component principal-component projection and rounding. The JSON file is the operative dataset; its keys are not cross-walked to the published tables. Hinge features record pairs of angles along ink-trace contours. Each query has a linear score strictly greater than every reference score in its separating direction. A Python program checked all 135 separators in integer arithmetic. The Lean 4 kernel checked the scaled-rational exclusion implication, a Temple Scroll instance on embedded vectors, and the strict partial-order properties of a common gap rule for integer dates. Popović et al. obtained validation mean absolute errors of 30.7 years and 27.9 years, the latter with minor peaks omitted, using angular and allographic handwriting features. Whether additional radiocarbon-dated manuscripts can bring the Temple Scroll and other queries into the interior of a Hinge reference hull remains open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_historia-enoch-dating-resolution.pdf](Jung_2026_historia-enoch-dating-resolution.pdf) | 106,943 | `md5:3abcad88439e702364ce6b20ecbd9d35` | [Zenodo](https://zenodo.org/records/24976649/files/Jung_2026_historia-enoch-dating-resolution.pdf?download=1) |
| historia-enoch-dating-resolution-1.0.2.zip | 374,412 | `md5:b3734ee7e3cda4d164858f3c38bb6378` | [Zenodo](https://zenodo.org/records/24976649/files/historia-enoch-dating-resolution-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `proof_files`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-08 | [10.5281/zenodo.24976649](https://doi.org/10.5281/zenodo.24976649) |
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24942435](https://doi.org/10.5281/zenodo.24942435) |
| 1.0.0 | 2026-12-01 | [10.5281/zenodo.24704747](https://doi.org/10.5281/zenodo.24704747) |

## Cite

```bibtex
@misc{jung24704746,
  author = {Jung, Henry Chan},
  title = {Convex-hull exclusion for 135 rounded Hinge vectors in the Enoch feature release},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24976649}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
