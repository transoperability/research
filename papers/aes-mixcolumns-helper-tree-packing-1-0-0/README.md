# AES MixColumns row weights and helper-tree packing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.24986462](https://doi.org/10.5281/zenodo.24986462) · [All versions: 10.5281/zenodo.24864137](https://doi.org/10.5281/zenodo.24864137) · [Zenodo record](https://zenodo.org/records/24986462)

**Keywords:** AES MixColumns, XOR circuits, row weights, linear circuit complexity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let L(M) be the minimum number of two-input XOR gates computing a binary matrix M, with unrestricted reuse. For an invertible matrix whose short row sums have sufficient Hamming weight, the output gates induce a forest on the auxiliary gate signals. Distance-four constraints on marked vertices give a component packing bound. A partition recurrence yields L(M)≥55 for the AES MixColumns matrix and L(M)≥28 for its 16-bit analogue. Exact enumeration verifies both matrices' rank and row-weight data. Lean verifies the component arithmetic and the passage from component lists to these two gate bounds. The circuit-to-forest reduction is proved by hand. For AES, Wang, Zhao, Liu and Sun's block-MDS lower bound and Jean's construction give [60,88] from those two sources. The smaller lower bounds in this note illustrate the helper-tree method.
Use of AI tools: AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_aes-mixcolumns-helper-tree-packing-1.0.0.pdf](Jung_2026_aes-mixcolumns-helper-tree-packing-1.0.0.pdf) | 97,740 | `md5:e7881553cb2cec648bb74a18345ba872` | [Zenodo](https://zenodo.org/records/24986462/files/Jung_2026_aes-mixcolumns-helper-tree-packing-1.0.0.pdf?download=1) |
| aes-mixcolumns-helper-tree-packing-1.0.1.zip | 112,043 | `md5:4df796eec4d445a7e58a69ee7e543c0f` | [Zenodo](https://zenodo.org/records/24986462/files/aes-mixcolumns-helper-tree-packing-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `GIANTS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24986462](https://doi.org/10.5281/zenodo.24986462) |
| 1.0.0 | 2026-12-07 | [10.5281/zenodo.24917865](https://doi.org/10.5281/zenodo.24917865) |

## Cite

```bibtex
@misc{jung24864137,
  author = {Jung, Henry Chan},
  title = {AES MixColumns row weights and helper-tree packing},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24986462}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
