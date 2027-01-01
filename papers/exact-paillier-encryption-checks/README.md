# Exact integer checks of Paillier encryption at a 121-bit modulus

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-06 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.24914497](https://doi.org/10.5281/zenodo.24914497) · [All versions: 10.5281/zenodo.24914496](https://doi.org/10.5281/zenodo.24914496) · [Zenodo record](https://zenodo.org/records/24914497) · [한국어](README_KO.md)

**Keywords:** Paillier encryption, additive homomorphism, composite residuosity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For Pascal Paillier's EUROCRYPT 1999 cryptosystem, an explicit benchmark at one 121-bit modulus gives 20 exact decryption round trips, 20 plaintext sums from ciphertext products, and 20 plaintext scalar multiples from ciphertext powers. Ten encryptions of a fixed plaintext give pairwise distinct ciphertexts that all decrypt to that plaintext. The binomial identity modulo the square of the modulus explains the expected addition and scaling laws for the generator one greater than the modulus. A Python 3.9 program checks each outcome by integer arithmetic and evaluates three negative controls. Paillier established the addition law, and Damgård and Jurik later extended the construction to higher powers of the modulus. The finite checks concern the correctness of integer identities.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_exact-paillier-encryption-checks.pdf](Jung_2026_exact-paillier-encryption-checks.pdf) | 93,124 | `md5:d93f2d99b8af7067873641f61b6ca2d8` | [Zenodo](https://zenodo.org/records/24914497/files/Jung_2026_exact-paillier-encryption-checks.pdf?download=1) |
| exact-paillier-encryption-checks-1.0.0.zip | 97,656 | `md5:37c07e4ba5883f8dfd8d93d50930fe9e` | [Zenodo](https://zenodo.org/records/24914497/files/exact-paillier-encryption-checks-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24914497](https://doi.org/10.5281/zenodo.24914497) |

## Cite

```bibtex
@misc{jung24914496,
  author = {Jung, Henry Chan},
  title = {Exact integer checks of Paillier encryption at a 121-bit modulus},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24914497}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
