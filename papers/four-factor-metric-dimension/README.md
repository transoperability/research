# The metric dimension of K_a x K_b x K_c x K_d: a table of 114 cells and three regimes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-16 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25262066](https://doi.org/10.5281/zenodo.25262066) · [All versions: 10.5281/zenodo.24581186](https://doi.org/10.5281/zenodo.24581186) · [Zenodo record](https://zenodo.org/records/25262066)

**Keywords:** metric dimension, Cartesian product, Hamming graph, static Mastermind, resolving sets, Lean 4, DRAT, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We tabulate f(a,b,c,d)=(K_a K_b K_c K_d), the least number of questions in static black-peg Mastermind with four pegs of a ≤ b ≤ c ≤ d colours, for 114 selected cells with 14 ≤ a + b + c + d ≤ 22. Twenty-nine of the 114 values already follow from published results: 28 from Cáceres et al. (Lemma 5.2 and Theorem 5.3) combined with the three-factor values of Jäger–Drewes and Gledel–Jäger, and f(4, 4, 4, 4) = 7 from Bailey. Upper bounds are resolving sets checked by the Lean 4 kernel (114 cells). The table splits into three regimes: the largest peg decides (39 cells, f = d − 1), the hardest three-factor sub-product decides (67 cells, f = μ > d − 1), and eight cells need one question more than any proper sub-product (f = μ + 1). This 114-cell regime partition (39 + 67 + 8) is distinct from the lower-bound provenance: 106 lower bounds follow from the sub-product bound of Cáceres et al. and cited three-factor values, one (K_4^ 4) follows from Bailey, and the remaining seven non-Bailey cells of the μ + 1 regime are new lower bounds established here. By verification scope, all 114 cells have drat-trim acceptance logs, but only 12 cells (5 new lower bounds and 7 replays of established bounds) have retained CNF/DRAT certificate files supporting direct proof re-checking; the other 102 cells have archived execution logs and CNF digests only (proof bytes not retained, inputs regenerable). In addition, (3, 3, 4, 5) and (3, 3, 3, 6) have a hand proof and a direct exhaustive check, respectively. Each three-peg projection of (3, 3, 4, 5) can be resolved with five questions. No single list of five works for all four projections. Six suffice. For the equal-alphabet cells, we reproduce Bailey's f(4, 4, 4, 4) = 7 and add a matching lower bound to the known upper bound f(5, 5, 5, 5) ≤ 8.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_four-factor-metric-dimension.pdf](Jung_2026_four-factor-metric-dimension.pdf) | 129,935 | `md5:064bd34afb988263d88e77209da18ee6` | [Zenodo](https://zenodo.org/records/25262066/files/Jung_2026_four-factor-metric-dimension.pdf?download=1) |
| four-factor-metric-dimension-reproduction-1.0.4.zip | 223,593 | `md5:790e30479ca0c65949ebfaa9ff7788b4` | [Zenodo](https://zenodo.org/records/25262066/files/four-factor-metric-dimension-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `CLAIM_STATUS.md`, `LICENSE`, `README.md`, `REPLAY_SCOPE.md`, `REPRODUCE.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TRUST_BASE.md`, `code`, `data` …). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-16 | [10.5281/zenodo.25262066](https://doi.org/10.5281/zenodo.25262066) |
| 1.0.3 | 2026-12-09 | [10.5281/zenodo.24983755](https://doi.org/10.5281/zenodo.24983755) |
| 1.0.2 | 2026-12-08 | [10.5281/zenodo.24942310](https://doi.org/10.5281/zenodo.24942310) |
| 1.0.1 | 2026-11-29 | [10.5281/zenodo.24641598](https://doi.org/10.5281/zenodo.24641598) |
| 1.0.0 | 2026-11-27 | [10.5281/zenodo.24581187](https://doi.org/10.5281/zenodo.24581187) |

## Cite

```bibtex
@misc{jung24581186,
  author = {Jung, Henry Chan},
  title = {The metric dimension of K_a x K_b x K_c x K_d: a table of 114 cells and three regimes},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25262066}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
