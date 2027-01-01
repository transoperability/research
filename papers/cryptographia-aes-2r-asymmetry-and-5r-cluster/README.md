# Exact probabilities for eight two-round AES column pairs and a five-round trail prefix

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-08 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.24942218](https://doi.org/10.5281/zenodo.24942218) · [All versions: 10.5281/zenodo.24886779](https://doi.org/10.5281/zenodo.24886779) · [Zenodo record](https://zenodo.org/records/24942218) · [한국어](README_KO.md)

**Keywords:** AES, expected differential probability, differential trails, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Keliher and Sui determined the two-round AES maximum expected differential probability 53· 2^(-34) and listed column pairs attaining it. Under independent uniform round keys, we evaluate eight explicit column pairs, one of them from their list, In units of 2^(-35), the probabilities are 106 for one 1→4 pair, 49 for one 4→1 pair, and 106,81,81,81,80,80 for six 2→3 pairs, where the arrows connect the numbers of active input and output bytes. A five-round trail from the hexadecimal byte difference 73 to 7e has 26 active S-boxes and probability 2^(-170). Summing all trails with its two-round prefix and the same endpoints gives a lower bound of 863,673·2^(-177) for the expected differential probability. The column evaluations each sum over one free byte, and the prefix sum factors by column after the last S-box input difference is fixed. A program checks these evaluations in exact rational arithmetic. The six inverse 3→2 support cases and a dedicated five-round upper bound below 2^(-113.09) remain open here.
Version note. Packaging cleanup: internal working labels and file paths were removed from the replay archive and file names. The mathematical content, certificates and verification results are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_aes-2r-asymmetry-and-5r-cluster.pdf](Jung_2026_aes-2r-asymmetry-and-5r-cluster.pdf) | 115,086 | `md5:71a3de95166e5dacdeb1af821a671769` | [Zenodo](https://zenodo.org/records/24942218/files/Jung_2026_aes-2r-asymmetry-and-5r-cluster.pdf?download=1) |
| aes-2r-asymmetry-and-5r-cluster-1.0.0.zip | 135,610 | `md5:d6d66f05af978d915deaed21e7bcbb75` | [Zenodo](https://zenodo.org/records/24942218/files/aes-2r-asymmetry-and-5r-cluster-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `GIANTS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24942218](https://doi.org/10.5281/zenodo.24942218) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24886780](https://doi.org/10.5281/zenodo.24886780) |

## Cite

```bibtex
@misc{jung24886779,
  author = {Jung, Henry Chan},
  title = {Exact probabilities for eight two-round AES column pairs and a five-round trail prefix},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24942218}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
