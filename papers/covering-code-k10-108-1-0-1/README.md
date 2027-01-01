# The binary covering code K(10,1) has at least 108 words

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-09 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.24983831](https://doi.org/10.5281/zenodo.24983831) · [All versions: 10.5281/zenodo.24640229](https://doi.org/10.5281/zenodo.24640229) · [Zenodo record](https://zenodo.org/records/24983831)

**Keywords:** binary covering codes, covering radius, Hamming cube, integer certificates, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The binary covering number K(10,1) is the minimum number of radius-one Hamming balls needed to cover the binary 10-cube. We prove K(10,1) ≥ 108. A hypothetical 107-word cover yields one of 154 finite cases. The proof excludes them using counting identities, packing bounds and exact integer certificates. We also prove that 128 is the minimum for coverings invariant under a translation subspace of dimension at least three.
This record contains the paper, sources, Lean reduction and an indexed replay kit. The Lean reduction uses the published packing bound and the exclusion of the 154 cases as premises. The separate certificate dataset contains the large detached files needed to retrace the exclusions.
AI tools. AI tools were used for code, computation, literature search and editing. The author is responsible for the paper and its claims.
Version 1.0.1 clarifies the certificate verification and replay instructions.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.
Use of AI tools: AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.
Version note. Packaging cleanup: internal working notes and non-essential identifiers were removed from the replay archive. The mathematical content, certificates and verification results are unchanged. File names keep the original package label.
Open question. The paper proves $K(10,1)\ge 108$ and leaves the upper bound 120 unchanged, so $K(10,1)\in[108,120]$; the covering value is open for $n\ge 10$ except $n=2^k,2^k-1$, and length ten is the first open case. Theorem 2 restricts any improvement below 128 to coverings whose translation symmetry group has dimension at most two. Section 8 states what is not formalised: the cell exclusion of Section 5 is machine-checked by integer certificates but not in Lean, and the checks of the 231 direct certificates share their preparation. First challenge: a 108- or 109-word covering of $\mathbb{F}_2^{10}$, or a proof that 108 is optimal; by Theorem 2 any covering with fewer than 128 words carries a translation symmetry group of dimension $\le 2$ Start from: evidence/cells.tsv, evidence/parity-50-57/README.md, evidence/quotient/

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_covering-code-k10-108-1.0.1.pdf](Jung_2026_covering-code-k10-108-1.0.1.pdf) | 162,150 | `md5:f87bfb924e9e2bf111cc7fd3ba962441` | [Zenodo](https://zenodo.org/records/24983831/files/Jung_2026_covering-code-k10-108-1.0.1.pdf?download=1) |
| covering-code-k10-108-1.0.3.zip | 5,384,038 | `md5:1832bdd6309c60d3c3979e049d491634` | [Zenodo](https://zenodo.org/records/24983831/files/covering-code-k10-108-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `added`, `check_full.py`, `release`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-09 | [10.5281/zenodo.24983831](https://doi.org/10.5281/zenodo.24983831) |
| 1.0.2 | 2026-12-08 | [10.5281/zenodo.24947577](https://doi.org/10.5281/zenodo.24947577) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24917875](https://doi.org/10.5281/zenodo.24917875) |

## Cite

```bibtex
@misc{jung24640229,
  author = {Jung, Henry Chan},
  title = {The binary covering code K(10,1) has at least 108 words},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24983831}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
