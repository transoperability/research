# Branch numbers and MDS minors of the AES, Midori, and SKINNY MixColumns matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-06 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.24914500](https://doi.org/10.5281/zenodo.24914500) · [All versions: 10.5281/zenodo.24914499](https://doi.org/10.5281/zenodo.24914499) · [Zenodo record](https://zenodo.org/records/24914500) · [한국어](README_KO.md)

**Keywords:** branch number, MDS matrices, finite fields, linear diffusion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The AES MixColumns matrix of Daemen and Rijmen has differential and linear branch numbers 5, and it and its inverse each have 69 nonzero square minors over the field of order 256. The Midori matrix of Banik et al. is involutory and has both branch numbers 4 over the field of order 16. The binary SKINNY matrix of Beierle et al. is invertible and has differential branch number 2 over the fields of orders 2 and 16. An AES weight sum below 5 requires at most two active bytes on one side of the map. An exact Python check evaluates the AES minors, searches inputs of weights one and two in both directions for each AES branch number, and minimizes the differential weight sums for Midori and SKINNY over four-nibble inputs. Daemen and Rijmen use the AES value 5 in the Wide Trail Strategy. Wang et al. bound the joint XOR minimum for 4×4 MDS matrices with eight-bit blocks below by 60. The joint minimum and the fixed AES minimum remain open, with the latter bounded by [60,88] using the circuit of Jean.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_branch-numbers-mds-minors.pdf](Jung_2026_branch-numbers-mds-minors.pdf) | 100,861 | `md5:6f1eb6f7ecc9ae252fe52b29e2295a2c` | [Zenodo](https://zenodo.org/records/24914500/files/Jung_2026_branch-numbers-mds-minors.pdf?download=1) |
| branch-numbers-mds-minors-1.0.0.zip | 107,307 | `md5:8745ad444fbb4541f90958ac92d49b17` | [Zenodo](https://zenodo.org/records/24914500/files/branch-numbers-mds-minors-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24914500](https://doi.org/10.5281/zenodo.24914500) |

## Cite

```bibtex
@misc{jung24914499,
  author = {Jung, Henry Chan},
  title = {Branch numbers and MDS minors of the AES, Midori, and SKINNY MixColumns matrices},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24914500}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
