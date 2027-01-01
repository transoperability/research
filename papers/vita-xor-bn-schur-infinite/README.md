# One-node control of directed degree-five XOR networks at every odd order at least eleven

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.24984991](https://doi.org/10.5281/zenodo.24984991) · [All versions: 10.5281/zenodo.24790014](https://doi.org/10.5281/zenodo.24790014) · [Zenodo record](https://zenodo.org/records/24984991) · [한국어](README_KO.md)

**Keywords:** Boolean networks, controllability, circulant matrices, matching splits, polynomial resultants, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the regular XOR Boolean networks of Fok, Wong and Ching, we construct a directed degree-five network controllable from one node at every odd order n≥11. Splitting five edges of a circulant reduces the controllability test to two bivariate resultants in each odd congruence class, together with cofactor checks and a zero-root check in each class. The Lean 4 kernel checks the resultant arithmetic, and exact determinants handle the small orders. Fok, Wong and Ching establish one-node control at degree four for every order greater than four and at degree n-1 for odd n≥3. For degrees divisible by four, paired circulant shifts separate the values at the roots of x^r+1 and give a derivative cancellation identity checked in Lean 4. Exact polynomial gcd tests establish full rank for explicit degree-k circulants at orders 2r, for k=4,8,12 and odd k+1≤ r≤499. Uniform matching splits at higher odd degrees and a bound on the least successful shift for odd r with arbitrarily many small cyclotomic prime factors remain open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_vita-xor-bn-schur-infinite.pdf](Jung_2026_vita-xor-bn-schur-infinite.pdf) | 134,945 | `md5:32a921ee6a593f7765b7ae49fbd4ac13` | [Zenodo](https://zenodo.org/records/24984991/files/Jung_2026_vita-xor-bn-schur-infinite.pdf?download=1) |
| vita-xor-bn-schur-infinite-1.0.2.zip | 154,776 | `md5:06ea6ed1510b89c0e87c3b34411e44f2` | [Zenodo](https://zenodo.org/records/24984991/files/vita-xor-bn-schur-infinite-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24984991](https://doi.org/10.5281/zenodo.24984991) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24940314](https://doi.org/10.5281/zenodo.24940314) |
| 1.0.0 | 2026-12-04 | [10.5281/zenodo.24790015](https://doi.org/10.5281/zenodo.24790015) |

## Cite

```bibtex
@misc{jung24790014,
  author = {Jung, Henry Chan},
  title = {One-node control of directed degree-five XOR networks at every odd order at least eleven},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24984991}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
