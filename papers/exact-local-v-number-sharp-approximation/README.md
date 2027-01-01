# Exact Local v-Number and Sharp Approximation Dichotomy for Block Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25820025](https://doi.org/10.5281/zenodo.25820025) · [All versions: 10.5281/zenodo.25820024](https://doi.org/10.5281/zenodo.25820024) · [Zenodo record](https://zenodo.org/records/25820025)

**Keywords:** binomial edge ideal, local v-number, block graph, forest incidence, approximation dichotomy, commutative algebra, B2AGI, Transoperability, Theory of Transoperability, ToT, local $v$-number, ToT.\endcenter

## Abstract

For any finite block graph G and cut set T ∈ 𝒞(G), Das, Kumar, and Kushwaha (arXiv:2612.41228v1) established an upper bound B_(3.8)(G, T) on the local v-number v_(T)(J_(G)) of the binomial edge ideal J_(G), proving equality when cut vertices in T̃ have pairwise disjoint neighborhoods and leaving overlapping neighborhoods open. Here we prove an exact, characteristic-free formula v_(T)(J_(G)) = Λ(G, T) valid for every block graph G, every cut set T ∈ 𝒞(G), and every base field 𝕂, by reducing the problem to a forest incidence graph B(G, T) with unique blocked contacts and a determinantal degree-vector lemma. Using Λ(G, T), we prove a sharp approximation dichotomy: the worst-case bound of Theorem 3.8 satisfies the strict inequality B_(3.8)^(worst)(G, T) < 2 v_(T)(J_(G)) whenever v_(T)(J_(G)) > 0 (approaching 2 asymptotically on hub trees H_(d, M) without attaining it at finite order), while the optimal witness and best-selection bounds satisfy opt_3.5(G, T) ≤ B_3.8^best(G, T) ≤ (3)/(2) v_T(J_G) (attained with equality on H_(d, M) and approached on star trees M_(k)). We also audit Example 3.10 of arXiv:2612.41228v1, showing that equality holds on Figure 2 under the paper’s E(t) definition and supplying minimal strict-gap witnesses M₂ (4 < 5) and G_(gap) (4 < 5 < 6). To our knowledge, these exact results were not found in a limited search of prior literature.

Open question. Connected-graph diagonal realization (Question 1.1 of [cited in the paper]): Does there exist a connected non-block graph with v(J_(G)) = reg (S/J_(G)) = ν for every ν ≥ 7?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-local-v-number-sharp-approximation.pdf |  | `c617b43d689e02aada864006f327227ae60ecb777aefeb9a7e03e077d38b3f03` | [Zenodo](https://zenodo.org/records/25820025/files/Jung_2026_exact-local-v-number-sharp-approximation.pdf?download=1) |
| exact-local-v-number-sharp-approximation-reproduction-1.0.0.zip |  | `6a597abbd74b4ffe19d0482e3e25f9eaaf28a6eb42e5eb3df3dcacd5148b6de6` | [Zenodo](https://zenodo.org/records/25820025/files/exact-local-v-number-sharp-approximation-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_block_graph_vnumber.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_block_graph_vnumber.lean`: `'BlockGraphLocalVNumber.thm16_dp_matches_bruteforce_benchmarks' depends on axioms: [propext]`
- `verify_block_graph_vnumber.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820025](https://doi.org/10.5281/zenodo.25820025) |

## Cite

```bibtex
@misc{jung25820024,
  author = {Jung, Henry Chan},
  title = {Exact Local v-Number and Sharp Approximation Dichotomy for Block Graphs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820025}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
