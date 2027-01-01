# Hypergraph Extensions of Node-Stable Graph Projections: One Adaptation, One Lower Bound, and One Counterexample

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25715321](https://doi.org/10.5281/zenodo.25715321) · [All versions: 10.5281/zenodo.25613796](https://doi.org/10.5281/zenodo.25613796) · [Zenodo record](https://zenodo.org/records/25715321)

**Keywords:** node differential privacy, hypergraph, co-degree, Lipschitz extension, node-stable projection, sunflower lower bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Aden-Ali, Sealfon, Smith, Steinke, and Ullman introduce node-stable graph projections for node differential privacy and note in footnote 1 (PDF p. 4, printed p. 2) that extending their results to hypergraphs is open. This short research note documents three modest extensions under an explicit hypergraph node-deletion model (deleting a vertex removes all incident hyperedges, with degree bound D and pairwise co-degree bound c). First, on a promised public class of linear rank-r hypergraphs (c = 1, |e| ≤ r), adapting Algorithm 1 of (with fixed threshold τ = (D + D̂)/2, Laplace-noise flag detectors with parameter ε̃, and a deterministic fallback) yields an (ε, δ)-distributionally node-stable projection only inside the promised linear class (unlike the unconditional graph guarantee of), with sparsity at most (r − 1)D̂ in the concurrent-composition analysis, almost-sure factor-r edge preservation relative to any D-bounded subhypergraph, and slack scaling O((rn^r/δ)(r-1)D(1/δ)/ε); no D̂-independent slack constant is proved, and a two-edge non-linear example shows linearity is needed for the single-change-per-vertex coupling. Second, on hypergraphs of maximum pairwise co-degree c, a K-petal sunflower construction implies that any (ε, δ)-distributionally node-stable projection (ε ≤ 1/8, δ ≤ ε/4) requires 8(D̂ − D) ≥ (3K − 8)c with K = ⌊1/(2ε)⌋ + 1, and in particular D̂ − D > c/(16ε), reducing at c = 1 to a star bound for graphs; asymptotic separation from graph projections requires D ≫ λ_(n)² (where λ_(n) is the polylogarithmic slack factor of), and no matching upper bound is established for c > 1. Third, the natural hypergraph analogue of the sorted-greedy Lipschitz extension (Algorithm 3 of) is not D-Lipschitz for any r ≥ 3: on an explicit linear hypertree T_(r, D, L), the change upon deleting the root satisfies Δ = D(1 + (−1)^(L)(r − 1)^(L + 1))/r (yielding Δ ∈ {0, D} for r = 2). We also give an elementary two-line proof that the fractional D-matching LP relaxation remains D-Lipschitz on general hypergraphs, and we record the exact scope and limits of our computational checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_hypergraph-extensions-node-stable-graph-projections.pdf |  | `5acc788a26c1f8e75930e4fdf7fa4a2a19069a662a87f2f83f183e3790b9c362` | [Zenodo](https://zenodo.org/records/25715321/files/Jung_2026_hypergraph-extensions-node-stable-graph-projections.pdf?download=1) |
| hypergraph-extensions-node-stable-graph-projections-reproduction-1.0.3.zip |  | `19ed5f5454cd1389a92044babc1b166f2263901e0c2d995829a079fd7b624a9b` | [Zenodo](https://zenodo.org/records/25715321/files/hypergraph-extensions-node-stable-graph-projections-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`HypergraphNodeDP.lean`, `HypergraphNodeDP.lean.out`, `SHA256SUMS`, `check_independent_hyperdp.out`, `check_independent_hyperdp.py`, `paper.tex`, `verify_hypergraph_node_dp.c`, `verify_hypergraph_node_dp.c.out`, `verify_hypergraph_node_dp.py`, `verify_hypergraph_node_dp.py.out`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `HypergraphNodeDP.lean`: `'HypergraphNodeDP.thm16_graph_vs_hypergraph_separation' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_hypergraph_node_dp.c` (-O0, -O3): `STATUS: PASS_ALL`
- `check_independent_hyperdp.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `verify_hypergraph_node_dp.py` (-ISB, -ISBO): `STATUS: PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25715321](https://doi.org/10.5281/zenodo.25715321) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675203](https://doi.org/10.5281/zenodo.25675203) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618279](https://doi.org/10.5281/zenodo.25618279) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25613797](https://doi.org/10.5281/zenodo.25613797) |

## Cite

```bibtex
@misc{jung25613796,
  author = {Jung, Henry Chan},
  title = {Hypergraph Extensions of Node-Stable Graph Projections: One Adaptation, One Lower Bound, and One Counterexample},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25715321}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
