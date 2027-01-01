# Bipartite Cut Bijection and Cubic-Time Realization for Distance 2-Range Trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25817296](https://doi.org/10.5281/zenodo.25817296) · [All versions: 10.5281/zenodo.25801075](https://doi.org/10.5281/zenodo.25801075) · [Zenodo record](https://zenodo.org/records/25817296)

**Keywords:** distance 2-range realization, bipartite cut bijection, non-majority closure, disjoint-twin 2SAT, cubic-time tree realization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bar-Noy, Kalinichev, Peleg, Ran, and Rawitz (arXiv:2612.41155v1, 24 December 2026) prove that unweighted distance 2-range realization by trees (DRR_(tree)(2)) is solvable in O(n⁶) time, while noting that a faster algorithm can be obtained by fine-tuning their procedures. This note establishes five results with exact attribution to both arXiv:2612.41155v1 and the prior public disclosure in GitHub issue #3342 (the-omega-institute/trureturing-requests, 25 December 2026, citing Research #363). First (), we prove an exact bijection c ↦ (V, E_(M)(c)) between anchored valid bipartitions and realizing trees for every n ≥ 2, a 1-minority clique characterization, and a maj₃ non-majority-closure obstruction on K_(n) (n ≥ 4) ruling out any single unconditioned 2-SAT encoding over vertex colors. Second (), independently re-deriving the n − 1 excess-child budget announced in issue #3342, we show |CC^(base)| ≤ |𝒱^(base)| ≤ n and ∑Δ_(i)⁺ ≤ n − 1, both exact on G_(M) = K_(n). Third (), Property P.4 yields pairwise-disjoint twin exteriors and O(n²)-per-base portal 2-SAT (≤ 2n² checks). Fourth (), independently re-deriving the cubic decision/construction bound of issue #3342, we decide DRR_(tree)(2) and build a realizing tree in O(n³) Θ(log n)-bit word-RAM operations. Fifth (), we certify Figure 4 gadget scaling (pair_ops(t) = 2(t − 1)(t + 3)) and an UNSAT distance-3 triangle alongside byte-identical Python and ISO C99 engines and a 16-theorem Lean 4 spine.

Open question. Open: (1) Can bipartite-cut structure amortize across CC^(base) to decide DRR_(tree)(2) in o(n³) or input-optimal O(n²) time? (2) Does Theorem (in the paper)’s 2-SAT implication graph map bijectively onto the parity-contraction tree announced in issue #3342 to yield O(n³)-word exact counting (#DRR_tree(2))? Start here: Reproduce the Figure 4 and P4/P5 benchmarks with python3 -I -B verify_drr_tree_2.py starting at n = 7 (Suite P4,200 cases) and inspect splits vs. pair_ops on G_(M) = K_(n).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bipartite-cut-bijection-cubic-time-realization-reproduction-1.0.2.zip |  | `477f27947f0ef7c671bc2e2f9126dbfb9848751fb81e702c74fafc2512ec8cc7` | [Zenodo](https://zenodo.org/records/25817296/files/bipartite-cut-bijection-cubic-time-realization-reproduction-1.0.2.zip?download=1) |
| Jung_2026_bipartite-cut-bijection-cubic-time-realization.pdf |  | `91bdb473471da01ec953fae98d588cc1cba7f5cd446c26b6c7f7e70527ffb32f` | [Zenodo](https://zenodo.org/records/25817296/files/Jung_2026_bipartite-cut-bijection-cubic-time-realization.pdf?download=1) |

## Machine check before release

- `DrrTree2.lean`: `'AlphaPkg217.t16_cubic_speedup_over_n6' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_drr_tree_2.c` (-O0, -O3): `ALL_5_PARTS_VERIFIED PASS`
- `verify_drr_tree_2.py` (-ISB, -ISBO): `ALL_5_PARTS_VERIFIED PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25817296](https://doi.org/10.5281/zenodo.25817296) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25804815](https://doi.org/10.5281/zenodo.25804815) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25801076](https://doi.org/10.5281/zenodo.25801076) |

## Cite

```bibtex
@misc{jung25801075,
  author = {Jung, Henry Chan},
  title = {Bipartite Cut Bijection and Cubic-Time Realization for Distance 2-Range Trees},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25817296}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
