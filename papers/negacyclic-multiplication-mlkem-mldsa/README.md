# Exact checks of negacyclic multiplication for ML-KEM and ML-DSA

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-06 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.24961819](https://doi.org/10.5281/zenodo.24961819) · [All versions: 10.5281/zenodo.24961818](https://doi.org/10.5281/zenodo.24961818) · [Zenodo record](https://zenodo.org/records/24961819) · [한국어](README_KO.md)

**Keywords:** number-theoretic transforms, negacyclic convolution, ML-KEM, ML-DSA, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the degree-256 polynomial rings specified by the National Institute of Standards and Technology in FIPS 203 for ML-KEM and FIPS 204 for ML-DSA, the computed number-theoretic transform products agree coefficient by coefficient with schoolbook negacyclic convolution on ten specified input pairs per ring. FIPS 203 uses seven transform layers followed by multiplication modulo 128 quadratic factors, and FIPS 204 uses eight layers followed by 256 pointwise products. A Python program checks the products against one schoolbook routine, recovers the left input of every pair by a forward–inverse round trip, and passes three negative controls. Trial division establishes primality of 3,329 and 8,380,417, and modular powers give orders 256 and 512 for 17 and 1,753 in the respective fields. Earlier work by Hwang et al. verifies NTT multiplication routines for Kyber, SABER, and NTRU. Direct polynomial evaluation independently checks the forward coordinates and both operands and products in transform space. The scope is functional arithmetic.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_negacyclic-multiplication-mlkem-mldsa.pdf](Jung_2026_negacyclic-multiplication-mlkem-mldsa.pdf) | 93,154 | `md5:87a754b74991b3856d63497e23810b7f` | [Zenodo](https://zenodo.org/records/24961819/files/Jung_2026_negacyclic-multiplication-mlkem-mldsa.pdf?download=1) |
| negacyclic-multiplication-mlkem-mldsa-1.0.0.zip | 100,807 | `md5:795ff6370cfa560069a8f69b59a3ab84` | [Zenodo](https://zenodo.org/records/24961819/files/negacyclic-multiplication-mlkem-mldsa-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24961819](https://doi.org/10.5281/zenodo.24961819) |

## Cite

```bibtex
@misc{jung24961818,
  author = {Jung, Henry Chan},
  title = {Exact checks of negacyclic multiplication for ML-KEM and ML-DSA},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24961819}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
