# Minimum seed spaces for square binary Toeplitz hashing through matrix size 14

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25003096](https://doi.org/10.5281/zenodo.25003096) · [All versions: 10.5281/zenodo.24864732](https://doi.org/10.5281/zenodo.24864732) · [Zenodo record](https://zenodo.org/records/25003096) · [한국어](README_KO.md)

**Keywords:** Toeplitz hashing, Hankel matrices, irreducible polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Krawczyk's irreducible recurrences give exactly the linear seed spaces of dimension d for which a square binary Toeplitz hash of size d gives uniform output on every nonzero input difference, for 2≤ d≤14. We express uniformity as exclusion of polynomial products from the annihilator of the seed space and enumerate its echelon bases by discarding extensions that contain a forbidden product. The replay enumerates sizes 2 through 9 in Python and sizes 10 through 14 in C, checking recurrence form and obtaining 1,161 spaces at size 14. Meshulam's Hankel rank construction gives spaces of the corresponding dimension whose nonzero matrices are invertible. The supplied lists at sizes 15 and 16 match the 2,182 and 4,080 degree-specific irreducibles. The archive replay exhausts sizes through 14. The converse in arbitrary dimension remains open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_square-binary-toeplitz-seeds.pdf](Jung_2026_square-binary-toeplitz-seeds.pdf) | 96,037 | `md5:2daf4b3d4d10976f24052ab3ace3c516` | [Zenodo](https://zenodo.org/records/25003096/files/Jung_2026_square-binary-toeplitz-seeds.pdf?download=1) |
| square-binary-toeplitz-seeds-1.0.1.zip | 131,035 | `md5:bcc5a89d1a725725617f064ec23aa032` | [Zenodo](https://zenodo.org/records/25003096/files/square-binary-toeplitz-seeds-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `GIANTS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.25003096](https://doi.org/10.5281/zenodo.25003096) |
| 1.0.0 | 2026-12-05 | [10.5281/zenodo.24864733](https://doi.org/10.5281/zenodo.24864733) |

## Cite

```bibtex
@misc{jung24864732,
  author = {Jung, Henry Chan},
  title = {Minimum seed spaces for square binary Toeplitz hashing through matrix size 14},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25003096}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
