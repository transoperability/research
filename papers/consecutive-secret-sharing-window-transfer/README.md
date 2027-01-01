# Fixed-window entropy bounds for consecutive secret sharing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-06 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.24888581](https://doi.org/10.5281/zenodo.24888581) · [All versions: 10.5281/zenodo.24888580](https://doi.org/10.5281/zenodo.24888580) · [Zenodo record](https://zenodo.org/records/24888581) · [한국어](README_KO.md)

**Keywords:** secret sharing, consecutive access structures, entropy inequalities, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the consecutive access structures of Herranz and Sáez, the information ratio is at least 17/9 for runs of three on circles of length at least nine and at least 7/4 for runs of four from length eight. Their Theorem 10 gives 5/3 for runs of three from circle length seven and for runs of four at circle length eight. Eleven-position windows raise the lower bounds to 61/31, 79/36, and 101/48 from circle length twelve for runs of three, four, and six, respectively. The first two bounds also hold for the limiting line ratios. For a line of length n≥8 with runs of three, the window bound is 68(n-7)/(36n+487). Direct entropy sums give lower bounds 24929/10288 and 6679/2734 for runs of five on circles of lengths eleven and twelve, and 127/64 for runs of eight at length twelve. Averaging over rotations and reflections transfers the window sums to circles. On lines, telescoping bounds the endpoint terms. Python checked the explicit sums in exact arithmetic, and the Lean 4 kernel checked the denominator-cleared window arithmetic. Herranz and Sáez give 5/3 for three-consecutive circles from length seven. Whether the information ratio for these circles tends to 2 remains open.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_consecutive-secret-sharing-window-transfer.pdf](Jung_2026_consecutive-secret-sharing-window-transfer.pdf) | 121,297 | `md5:ddd197b972cf654dbe70a1b223c80648` | [Zenodo](https://zenodo.org/records/24888581/files/Jung_2026_consecutive-secret-sharing-window-transfer.pdf?download=1) |
| consecutive-secret-sharing-window-transfer-1.0.0.zip | 142,829 | `md5:0a4cc482cbca104720e1c7660015dc30` | [Zenodo](https://zenodo.org/records/24888581/files/consecutive-secret-sharing-window-transfer-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `shift_farkas_exact.json`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24888581](https://doi.org/10.5281/zenodo.24888581) |

## Cite

```bibtex
@misc{jung24888580,
  author = {Jung, Henry Chan},
  title = {Fixed-window entropy bounds for consecutive secret sharing},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24888581}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
