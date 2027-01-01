# Message-length and label checks for RSAES-OAEP

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-09 · Preprint · 1 pages

[Version DOI: 10.5281/zenodo.24967520](https://doi.org/10.5281/zenodo.24967520) · [All versions: 10.5281/zenodo.24967517](https://doi.org/10.5281/zenodo.24967517) · [Zenodo record](https://zenodo.org/records/24967520) · [한국어](README_KO.md)

**Keywords:** RSAES-OAEP, conformance testing, public-key encryption, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A local conformance replay of RSAES-OAEP with a fresh 2048-bit test key, SHA-256 and MGF1-SHA-256. Three valid lengths including the 190-byte boundary round-trip. A mismatched label is rejected for each ciphertext and a 191-byte plaintext is rejected. No test keys are retained in the archive.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_rsaes-oaep-length-label.pdf](Jung_2026_rsaes-oaep-length-label.pdf) | 50,050 | `md5:6a42a578dad08071bffeb43819de9b27` | [Zenodo](https://zenodo.org/records/24967520/files/Jung_2026_rsaes-oaep-length-label.pdf?download=1) |
| rsaes-oaep-length-label-1.0.0.zip | 3,554 | `md5:e5396ca349419676fe246f94ee7ee43f` | [Zenodo](https://zenodo.org/records/24967520/files/rsaes-oaep-length-label-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verify.py`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.24967520](https://doi.org/10.5281/zenodo.24967520) |

## Cite

```bibtex
@misc{jung24967517,
  author = {Jung, Henry Chan},
  title = {Message-length and label checks for RSAES-OAEP},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24967520}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
