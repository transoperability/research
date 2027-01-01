# An eight-good separation for the FEF1 desire threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.24983251](https://doi.org/10.5281/zenodo.24983251) · [All versions: 10.5281/zenodo.24748684](https://doi.org/10.5281/zenodo.24748684) · [Zenodo record](https://zenodo.org/records/24983251) · [한국어](README_KO.md)

**Keywords:** fair division, feasible envy-freeness, approximation oracles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Lim and Teh's Algorithm 1 for feasible envy-freeness up to one good (FEF1) stops at utility 385 and fails FEF1 on an eight-good budget instance with oracle guarantee and desire multiplier both set to 7/8. With the same oracle and multiplier 48/49, it reaches utility 438 and satisfies FEF1. A variant oracle at multiplier 48/49 reaches utility 500 and satisfies FEF1 and 6/7-approximate feasible envy-freeness up to any good. The separation occurs because an offer worth 438 passes the desire test at utility 385 only at the larger multiplier. An exact-arithmetic replay checks the terminal outcomes by enumerating feasible subsets of the comparison targets. For m goods, Lim and Teh's Theorem 3.1 gives a polynomial update bound at oracle error 1/(2m), and their Theorem 4.7 gives an exponential query lower bound for one agent at error c/m for each fixed c above 2. The proved bounds leave a gap in (1/(2m),2/m] for two or more agents, and in (1/(m-1),2/m] for one agent once the one-call rule of Section is included. Whether query complexities strictly between polynomial and exponential occur remains open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_ethos-lex-constrained-fef1-oracle-gap.pdf](Jung_2026_ethos-lex-constrained-fef1-oracle-gap.pdf) | 109,690 | `md5:4079c83446d5b860d22b90da7c812b3f` | [Zenodo](https://zenodo.org/records/24983251/files/Jung_2026_ethos-lex-constrained-fef1-oracle-gap.pdf?download=1) |
| ethos-lex-constrained-fef1-oracle-gap-1.0.2.zip | 126,369 | `md5:964d94b6c184eecbc013d87fea1f308c` | [Zenodo](https://zenodo.org/records/24983251/files/ethos-lex-constrained-fef1-oracle-gap-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24983251](https://doi.org/10.5281/zenodo.24983251) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24937848](https://doi.org/10.5281/zenodo.24937848) |
| 1.0.0 | 2026-12-02 | [10.5281/zenodo.24748685](https://doi.org/10.5281/zenodo.24748685) |

## Cite

```bibtex
@misc{jung24748684,
  author = {Jung, Henry Chan},
  title = {An eight-good separation for the FEF1 desire threshold},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24983251}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
