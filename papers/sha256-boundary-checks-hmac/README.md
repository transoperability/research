# SHA-256 Boundary Checks and HMAC Message Authentication

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.24984164](https://doi.org/10.5281/zenodo.24984164) · [All versions: 10.5281/zenodo.24869388](https://doi.org/10.5281/zenodo.24869388) · [Zenodo record](https://zenodo.org/records/24984164) · [한국어](README_KO.md)

**Keywords:** SHA-256, HMAC, message authentication, padding, standards, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We check SHA-256 stream consistency and length padding for every byte length from zero through 200. Standard HMAC-SHA-256 matches RFC 4231 test case 1, and the verifier rejects a changed message under the old tag in each of 201 tests. A Lean file verifies the byte-padding arithmetic.Version note. The title-page author block now uses the standard affiliation line (B2AGI · TRANSOPERABILITY) and a linked ORCID, as in our other records. The text, proofs and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_sha256-boundary-checks-hmac.pdf](Jung_2026_sha256-boundary-checks-hmac.pdf) | 44,117 | `md5:714231eafee74cc5cb8fb85a02d936d4` | [Zenodo](https://zenodo.org/records/24984164/files/Jung_2026_sha256-boundary-checks-hmac.pdf?download=1) |
| sha256-boundary-checks-hmac-1.0.1.zip | 48,110 | `md5:f372924ecbcf49191ead950226d9c955` | [Zenodo](https://zenodo.org/records/24984164/files/sha256-boundary-checks-hmac-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984164](https://doi.org/10.5281/zenodo.24984164) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24869390](https://doi.org/10.5281/zenodo.24869390) |

## Cite

```bibtex
@misc{jung24869388,
  author = {Jung, Henry Chan},
  title = {SHA-256 Boundary Checks and HMAC Message Authentication},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24984164}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
