# Diagonal S_n-Invariance of Expected Hamming Distance and Exact Importance-Sampling Efficiency of Sequential Latin Square Generation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25638203](https://doi.org/10.5281/zenodo.25638203) · [All versions: 10.5281/zenodo.25638202](https://doi.org/10.5281/zenodo.25638202) · [Zenodo record](https://zenodo.org/records/25638203)

**Keywords:** Latin squares, sequential sampling, importance sampling, Hamming distance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier finite-order analysis of row-0-fixed Latin squares ℒ₀(n) (doi:10.5281/zenodo.24781595) established that sequential row-by-row uniform generation P_(seq) diverges from the uniform measure P_(unif) for n ≥ 4, yet preserves the expected Hamming distance 𝔼[d_(H)(L₀, L)] = n(n − 2) for n ∈ {3, 4, 5}. We prove two general and quantitative results extending this phenomenon. First, for every n ≥ 2 and every probability measure P on ℒ₀(n) invariant under the diagonal S_(n)-action (π ⋅ L)_(r, c):= π(L_(r, π⁻¹(c))) (which fixes row 0 pointwise), every cell (r, c) with r ≥ 1 has uniform marginal distribution over {0, …, n − 1} {c}, yielding 𝔼_(P)[d_(H)(L₀, L)] = n(n − 2) unconditionally for all n ≥ 2. Second, we determine the exact rational tree-weight spectra, total variation distances TV(P_(seq), P_(unif)) (0, 1/6,295/2002), χ²-divergences χ²(P_(unif)∥P_(seq)) (0, 1/8,155/1176), and importance-sampling effective sample size ratios ESS /N = (1 + χ²(P_(unif)∥P_(seq)))⁻¹ (1, 8/9, 1176/1331) for n ∈ {3, 4, 5}, showing that sequential generation reweighted by exact inverse-branch-probability weights w(L) = 1/(NP_(seq)(L)) achieves > 88.3% efficiency at n = 5 with bounded weight ratio 13/6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_diagonal-s-n-invariance-expected-hamming.pdf |  | `75d2948cf8a45eb1a7dd0c65d95de98dab58dc0a6763d4414f572dff47474736` | [Zenodo](https://zenodo.org/records/25638203/files/Jung_2026_diagonal-s-n-invariance-expected-hamming.pdf?download=1) |
| diagonal-s-n-invariance-expected-hamming-reproduction-1.0.0.zip |  | `c68ede60b91be0c11cb986bd3187558decf76d2d601e73bf8e381eb2ceb9ad88` | [Zenodo](https://zenodo.org/records/25638203/files/diagonal-s-n-invariance-expected-hamming-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED_ORDERS=3 RESULTS=[(2, 0, 1, 0, 1, 1, 1), (24, 1, 6, 1, 8, 8, 9), (1344, 295, 2002, 155, 1176, 1176, 1331)]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638203](https://doi.org/10.5281/zenodo.25638203) |

## Cite

```bibtex
@misc{jung25638202,
  author = {Jung, Henry Chan},
  title = {Diagonal S_n-Invariance of Expected Hamming Distance and Exact Importance-Sampling Efficiency of Sequential Latin Square Generation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25638203}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
