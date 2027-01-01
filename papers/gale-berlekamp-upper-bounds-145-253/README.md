# Gale–Berlekamp upper bounds at orders 145 and 253

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.24985646](https://doi.org/10.5281/zenodo.24985646) · [All versions: 10.5281/zenodo.24892544](https://doi.org/10.5281/zenodo.24892544) · [Zenodo record](https://zenodo.org/records/24985646) · [한국어](README_KO.md)

**Keywords:** Gale–Berlekamp switching game, Hadamard matrices, Sylvester construction, Farkas multipliers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the Gale–Berlekamp switching game, the minimum over boards of the maximum switching score is at most 1,751 at order 145 and 4,037 at order 253. We construct the boards by deleting three rows and columns from Propus and Sylvester Hadamard matrices. Orthogonality expresses the score as a budget for nonnegative integer residual costs, and exact Farkas certificates exclude all larger scores that fit the budget. An independent reconstruction checks both certificates for each order. The corresponding simple Hadamard norm bounds are 1,763 and 4,047 after odd-score parity.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.
Open question. The exact value of $R_{13}$ remains open. Applying the exclusion argument at order 153 (tolerance 3, budget 15, $T=1{,}901$) requires an infeasibility certificate for each sign on a specified deletion; the orders 121 and 153 thresholds ($\approx 1.00450789$ and $1.00448850$ after division by $n^{3/2}$) are upper bounds strictly below the earlier values. First challenge: order 153 with $c_0=12$: produce the sign-by-sign infeasibility certificate on the specified deletion that would push the bound below $1{,}901$ Start from: verification/verify_berlekamp_v22.py, verification/verify_farkas_independent.py, witnesses/n253_farkas_4037.json

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_gale-berlekamp-upper-bounds-145-253.pdf](Jung_2026_gale-berlekamp-upper-bounds-145-253.pdf) | 116,029 | `md5:7d08e884d5e40ced11dfd97890afe836` | [Zenodo](https://zenodo.org/records/24985646/files/Jung_2026_gale-berlekamp-upper-bounds-145-253.pdf?download=1) |
| gale-berlekamp-upper-bounds-145-253-1.0.1.zip | 131,981 | `md5:889c65b3ca91021b151cdc2a68b12abd` | [Zenodo](https://zenodo.org/records/24985646/files/gale-berlekamp-upper-bounds-145-253-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24985646](https://doi.org/10.5281/zenodo.24985646) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24892545](https://doi.org/10.5281/zenodo.24892545) |

## Cite

```bibtex
@misc{jung24892544,
  author = {Jung, Henry Chan},
  title = {Gale–Berlekamp upper bounds at orders 145 and 253},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24985646}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
