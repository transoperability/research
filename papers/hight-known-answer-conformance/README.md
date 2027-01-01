# Byte Order and Inverse Replay for the Public HIGHT Known-Answer Tests

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-09 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25007506](https://doi.org/10.5281/zenodo.25007506) · [All versions: 10.5281/zenodo.25007505](https://doi.org/10.5281/zenodo.25007505) · [Zenodo record](https://zenodo.org/records/25007506) · [한국어](README_KO.md)

**Keywords:** HIGHT, known-answer tests, byte order, reference conformance, reproducibility, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

This reproducibility note verifies the two public full-round HIGHT known-answer vectors under an explicit byte convention. It derives the inverse from modular byte addition, bitwise exclusive-or and a lane rotation. Exact replay checks both encryption and decryption for the published vectors, rejects two altered expected ciphertexts, and checks 256 deterministic round trips. These are elementary conformance tests for the stated vectors and implementation.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_hight-known-answer-conformance.pdf](Jung_2026_hight-known-answer-conformance.pdf) | 40,993 | `md5:96ff943bd3d0b1b9136cea5fc8d2698e` | [Zenodo](https://zenodo.org/records/25007506/files/Jung_2026_hight-known-answer-conformance.pdf?download=1) |
| hight-known-answer-conformance-1.0.0.zip | 44,344 | `md5:7ced2b20a528a91a94f22ac0ad267251` | [Zenodo](https://zenodo.org/records/25007506/files/hight-known-answer-conformance-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.25007506](https://doi.org/10.5281/zenodo.25007506) |

## Cite

```bibtex
@misc{jung25007505,
  author = {Jung, Henry Chan},
  title = {Byte Order and Inverse Replay for the Public HIGHT Known-Answer Tests},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25007506}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
