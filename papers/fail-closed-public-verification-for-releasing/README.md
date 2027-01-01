# Fail-closed public verification for releasing RSA-PSS signatures

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-09 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.24970828](https://doi.org/10.5281/zenodo.24970828) · [All versions: 10.5281/zenodo.24970827](https://doi.org/10.5281/zenodo.24970827) · [Zenodo record](https://zenodo.org/records/24970828) · [한국어](README_KO.md)

**Keywords:** RSA-PSS, signature verification, fail closed, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

An isolated test of a verify-before-release wrapper for RSASSA-PSS with a temporary 2048-bit key. The result is scoped to SHA-256 and a 32-byte salt and shows fail-closed behavior when verification fails: the wrapper releases a signature only after public verification succeeds, and the included script reports three accepted and five rejected cases (RSA_PSS_RELEASE_PASS accepted=3 rejected=5). The script calls OpenSSL 3.x. This record contains no fault-attack analysis, gcd argument or formal-proof computation.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_fail-closed-public-verification-for-releasing.pdf](Jung_2026_fail-closed-public-verification-for-releasing.pdf) | 37,719 | `md5:2ae7ad1a94a8eab4e9198dc8464ad92c` | [Zenodo](https://zenodo.org/records/24970828/files/Jung_2026_fail-closed-public-verification-for-releasing.pdf?download=1) |
| fail-closed-public-verification-for-releasing-1.0.0.zip | 3,399 | `md5:68e35b2265d4fc372d53a28c5ede476c` | [Zenodo](https://zenodo.org/records/24970828/files/fail-closed-public-verification-for-releasing-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verify.py`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.24970828](https://doi.org/10.5281/zenodo.24970828) |

## Cite

```bibtex
@misc{jung24970827,
  author = {Jung, Henry Chan},
  title = {Fail-closed public verification for releasing RSA-PSS signatures},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24970828}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
