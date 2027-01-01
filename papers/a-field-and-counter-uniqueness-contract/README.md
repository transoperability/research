# A field-and-counter uniqueness contract for AES-GCM IV allocation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-09 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.24975667](https://doi.org/10.5281/zenodo.24975667) · [All versions: 10.5281/zenodo.24975666](https://doi.org/10.5281/zenodo.24975666) · [Zenodo record](https://zenodo.org/records/24975667) · [한국어](README_KO.md)

**Keywords:** AES-GCM, unique IV allocation, durable counter state, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

An injectivity proof and small exact replay for fixed-field and counter-field IV allocation in AES-GCM. With IV(d,c) = 2^64·d + c for a device field d and a counter field c, disjoint counter leases prevent IV reuse across crashes under explicit durable-state and device-identity assumptions; the included script replays the allocation schedules and rejects an overlapping lease (IV_ALLOCATION_PASS, overlap_rejected=1). This record contains no GHASH key-recovery or fixture computation.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_a-field-and-counter-uniqueness-contract.pdf](Jung_2026_a-field-and-counter-uniqueness-contract.pdf) | 39,209 | `md5:88a92ebcfde879dc164c5066d26366ec` | [Zenodo](https://zenodo.org/records/24975667/files/Jung_2026_a-field-and-counter-uniqueness-contract.pdf?download=1) |
| a-field-and-counter-uniqueness-contract-1.0.0.zip | 3,419 | `md5:8340a30e793dc19a169f5e55a9d8bb0e` | [Zenodo](https://zenodo.org/records/24975667/files/a-field-and-counter-uniqueness-contract-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verify.py`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.24975667](https://doi.org/10.5281/zenodo.24975667) |

## Cite

```bibtex
@misc{jung24975666,
  author = {Jung, Henry Chan},
  title = {A field-and-counter uniqueness contract for AES-GCM IV allocation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24975667}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
