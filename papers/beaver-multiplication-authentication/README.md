# Three-party Beaver multiplication and SPDZ-style authentication over a 61-bit prime field

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-06 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.24914456](https://doi.org/10.5281/zenodo.24914456) · [All versions: 10.5281/zenodo.24914455](https://doi.org/10.5281/zenodo.24914455) · [Zenodo record](https://zenodo.org/records/24914456) · [한국어](README_KO.md)

**Keywords:** secure multiparty computation, Beaver triples, SPDZ, message authentication, prime fields, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Beaver's multiplication triples and a variant of the authentication representation of Damgård, Pastro, Smart and Zakarias give exact products with valid message authentication codes (MACs) in 20 deterministic three-party instances over the Mersenne prime field F_2^(61)-1. Two masked differences supply the terms needed to reconstruct the product and its MAC. A Python 3.9 verifier checks all 20 products and MACs by integer arithmetic, rejects one prescribed output-share change in each instance, and checks three negative controls. Beaver gives the multiplication reduction, and the SPDZ chapter establishes linear online communication in the number of parties and describes a three-party 64-bit multiplication benchmark. The verifier takes authenticated triples as input and checks the online share arithmetic and the output authentication equation.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_beaver-multiplication-authentication.pdf](Jung_2026_beaver-multiplication-authentication.pdf) | 85,682 | `md5:caf5fc451e103b92a355768f0f24cacb` | [Zenodo](https://zenodo.org/records/24914456/files/Jung_2026_beaver-multiplication-authentication.pdf?download=1) |
| beaver-multiplication-authentication-1.0.0.zip | 91,259 | `md5:ed4551db8bf6d668ed11f01a575fbccd` | [Zenodo](https://zenodo.org/records/24914456/files/beaver-multiplication-authentication-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24914456](https://doi.org/10.5281/zenodo.24914456) |

## Cite

```bibtex
@misc{jung24914455,
  author = {Jung, Henry Chan},
  title = {Three-party Beaver multiplication and SPDZ-style authentication over a 61-bit prime field},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24914456}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
