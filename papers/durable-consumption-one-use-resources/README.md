# Durable Consumption for Concurrent One-Use Resources

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.24987721](https://doi.org/10.5281/zenodo.24987721) · [All versions: 10.5281/zenodo.24889511](https://doi.org/10.5281/zenodo.24889511) · [Zenodo record](https://zenodo.org/records/24987721) · [한국어](README_KO.md)

**Keywords:** durable state, at-most-once use, concurrency, restart safety, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A durable ready-to-consumed transition before dispatch guarantees at-most-once use of a resource when concurrent workers share a linearizable store. We prove the invariant despite failed attempts and worker restarts, describe the resulting failure windows, and exhaust a small abstract transition model.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.
Use of AI tools: AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_durable-consumption-one-use-resources.pdf](Jung_2026_durable-consumption-one-use-resources.pdf) | 47,315 | `md5:41d2bfb4540199940a1b9851c8d9ce76` | [Zenodo](https://zenodo.org/records/24987721/files/Jung_2026_durable-consumption-one-use-resources.pdf?download=1) |
| durable-consumption-one-use-resources-1.0.2.zip | 51,547 | `md5:c921cdd9d91f1f1b49de784e819089b4` | [Zenodo](https://zenodo.org/records/24987721/files/durable-consumption-one-use-resources-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24987721](https://doi.org/10.5281/zenodo.24987721) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24983510](https://doi.org/10.5281/zenodo.24983510) |
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.24889512](https://doi.org/10.5281/zenodo.24889512) |

## Cite

```bibtex
@misc{jung24889511,
  author = {Jung, Henry Chan},
  title = {Durable Consumption for Concurrent One-Use Resources},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24987721}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
