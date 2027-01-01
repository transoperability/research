# AES MixColumns branch numbers and finite XOR exclusion margins

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.24985662](https://doi.org/10.5281/zenodo.24985662) · [All versions: 10.5281/zenodo.24971234](https://doi.org/10.5281/zenodo.24971234) · [Zenodo record](https://zenodo.org/records/24985662) · [한국어](README_KO.md)

**Keywords:** AES, MixColumns, binary branch number, XOR circuits, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

This research note computes exact binary branch numbers for AES MixColumns and smaller-field analogues and checks a finite XOR exclusion-margin recurrence against eight endpoints published by Wang, Zhao, Liu and Sun. The dimension-32 arithmetic stops at 65. The implication from the binary branch hypotheses to a 65-gate circuit lower bound remains open. The cited work proves a 60-gate lower bound. The archive supplies Python and Lean replay commands with a scoped description of the formal checks.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_aes-mixcolumns-branch-numbers.pdf](Jung_2026_aes-mixcolumns-branch-numbers.pdf) | 93,300 | `md5:84b917d7dd75e18dd1ad029f852ffc39` | [Zenodo](https://zenodo.org/records/24985662/files/Jung_2026_aes-mixcolumns-branch-numbers.pdf?download=1) |
| aes-mixcolumns-branch-numbers-1.0.1.zip | 22,213 | `md5:a69615d41d9eb47494cd7de2b20615e5` | [Zenodo](https://zenodo.org/records/24985662/files/aes-mixcolumns-branch-numbers-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `evidence_minors_and_gf4_circuit.py`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24985662](https://doi.org/10.5281/zenodo.24985662) |
| 1.0.0 | 2026-12-08 | [10.5281/zenodo.24971235](https://doi.org/10.5281/zenodo.24971235) |

## Cite

```bibtex
@misc{jung24971234,
  author = {Jung, Henry Chan},
  title = {AES MixColumns branch numbers and finite XOR exclusion margins},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24985662}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
