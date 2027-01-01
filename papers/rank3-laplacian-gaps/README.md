# Rank-3 Extremal Complementary Normalized Laplacian Gaps: Split, Crossover, and Scope

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25771147](https://doi.org/10.5281/zenodo.25771147) · [All versions: 10.5281/zenodo.25771146](https://doi.org/10.5281/zenodo.25771146) · [Zenodo record](https://zenodo.org/records/25771147)

**Keywords:** normalized Laplacian gap, Nordhaus-Gaddum inequality, random-walk Laplacian, spectral graph theory, cone graphs, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

Building on Xianhao Meng and Zhiyuan Zhang (arXiv:2612.41195v1), who determined the first two distinct values of the complementary normalized Laplacian gap sum S(G)=γ(G)+γ(G) and maximum M(G)=maxγ(G),γ(G) at every order n ≥ 2, we extend the classification to Rank 3 under the same distinct-value convention (with γ(G) = 0 when G is disconnected) and with explicit scope separation. For S(G), our classification is complete over all n-vertex simple graphs at n = 6, every odd n ≥ 7, and every even n ≥ 12, while at n ∈ {8, 10} we certify the cone crossover comparison only (no exhaustive graph census is claimed at n = 8, 10). For M(G), our classification is complete over all graphs at n ∈ {6, 7}, over all disconnected-complement pairs at every odd n ≥ 7 and every even n ≥ 12, and over all graphs for every n ≥ 3860 via Schubr’s lower bound; the intermediate both-connected range 8 ≤ n ≤ 3859 remains open. Within these boundaries we establish an exact Rank-3 split at n = 6 (M_6^(3)=(7-√(17))/6 < 1/2 = S_6^(3), with S and M re-merging at n = 7), the unique odd-order minimizer B_(2m + 1)^(shift) for all odd n ≥ 7, the sharp even-order crossover from B_(n)^(−−, adj) (n = 6, 8, 10) to B_(2m)^(small−) (all even n ≥ 12), and degree-3 cubic reductions for η_(n) = γ(B_(n)⁻). A limited search of arXiv, Zenodo, and public preprint indexes (December 30, 2026) found no prior work with this exact Rank-3 classification and scope.

Open question. Does M(G) > θ_(n) hold for every both-connected pair at every 8 ≤ n ≤ 3859, making n = 6 the unique order n ≥ 6 where S and M diverge at Rank 3?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rank3-laplacian-gaps-reproduction-1.0.0.zip |  | `0d5ee568abad8c56134e50f3ffb826274a3488a7e7749bbe689bf96e5352da16` | [Zenodo](https://zenodo.org/records/25771147/files/rank3-laplacian-gaps-reproduction-1.0.0.zip?download=1) |
| Jung_2026_rank3-laplacian-gaps.pdf |  | `23729c28d25d2a91b09586b4bbc8620bc2a353160eb8927546474553703f2ea7` | [Zenodo](https://zenodo.org/records/25771147/files/Jung_2026_rank3-laplacian-gaps.pdf?download=1) |

## Machine check before release

- `rank3_laplacian_gaps_certificates.lean`: `'MengZhangRank3_236.thm16_negative_control_m5_crossover_reversal' does not depend on any axioms`
- `verify_rank3_laplacian_gaps_c99.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_rank3_laplacian_gaps.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-30 | [10.5281/zenodo.25771147](https://doi.org/10.5281/zenodo.25771147) |

## Cite

```bibtex
@misc{jung25771146,
  author = {Jung, Henry Chan},
  title = {Rank-3 Extremal Complementary Normalized Laplacian Gaps: Split, Crossover, and Scope},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25771147}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
