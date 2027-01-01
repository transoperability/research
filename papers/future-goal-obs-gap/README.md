# Exact pair cover for fixed observations and Petersen forts

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.24985277](https://doi.org/10.5281/zenodo.24985277) · [All versions: 10.5281/zenodo.24839573](https://doi.org/10.5281/zenodo.24839573) · [Zenodo record](https://zenodo.org/records/24985277) · [한국어](README_KO.md)

**Keywords:** Teaching dimension, Test Cover, Hamming loss, zero forcing forts, Petersen graph, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Goldman and Kearns's teaching dimension measures how many coordinates identify a specified binary state. If a class on n coordinates realizes every coordinate pair as the exact difference set of two states, any fixed observation set with Hamming loss at most one has size at least n-1, where loss is the maximum Hamming distance between states with the same observation trace. Two states differing exactly on an omitted pair have identical observations and Hamming distance two. For weight-one states with n≥ 2, the worst-case teaching dimension is 1, and the observation minimum is n-1 at both zero and unit loss. The Lean 4 kernel checks the omission bound in coordinate form and that one coordinate identifies a weight-one target; the cardinal bounds and the exclusion of the empty teaching set are drawn by hand. A finite computation shows that the 20 inclusion-minimal forts of the 10-vertex Petersen graph are pairwise at Hamming distance at least four, so this family has no exact pair cover. Exhaustive search gives an observation minimum of 5 at losses zero, one and two, and a worst-case teaching dimension of 3. The six-cycle also lacks exact pair cover and needs 3 observations at zero loss. At zero loss the fixed observation condition is the separation condition of Test Cover. This paper leaves the classification of exact pair cover among minimal-fort families of sparse symmetric graphs unresolved.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_future-goal-obs-gap.pdf](Jung_2026_future-goal-obs-gap.pdf) | 105,107 | `md5:64038fab17328e0aed916bd29bd78bd4` | [Zenodo](https://zenodo.org/records/24985277/files/Jung_2026_future-goal-obs-gap.pdf?download=1) |
| future-goal-obs-gap-1.0.1.zip | 118,180 | `md5:94c8902e4ad9847032ba7dcb807e464a` | [Zenodo](https://zenodo.org/records/24985277/files/future-goal-obs-gap-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24985277](https://doi.org/10.5281/zenodo.24985277) |
| 1.0.0 | 2026-12-05 | [10.5281/zenodo.24839574](https://doi.org/10.5281/zenodo.24839574) |

## Cite

```bibtex
@misc{jung24839573,
  author = {Jung, Henry Chan},
  title = {Exact pair cover for fixed observations and Petersen forts},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24985277}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
