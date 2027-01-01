# Complexity Dichotomy and Facet Extremality for Multilinear Spanning-Tree Inequalities

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25821674](https://doi.org/10.5281/zenodo.25821674) · [All versions: 10.5281/zenodo.25821673](https://doi.org/10.5281/zenodo.25821673) · [Zenodo record](https://zenodo.org/records/25821674)

**Keywords:** multilinear polytope, spanning-tree inequalities, separation complexity, Dreyfus-Wagner algorithm, NP-completeness, facet characterization, B2AGI, Transoperability, Theory of Transoperability, ToT, Dreyfus--Wagner algorithm

## Abstract

Giovanni Dettori and Silvia Di Gregorio (Spanning-tree inequalities for the multilinear polytope, arXiv:2612.45063v1, December 28, 2026; math.OC, cs.DM) introduce spanning-tree inequalities for the multilinear polytope P_(G) = conv {z ∈ {0, 1}^(V ∪ E): z_(e) = ∏_(v ∈ e)z_(v)} of a hypergraph G = (V, E), separate |F| ≤ k in O(|E|^(k + 1)) time, and give necessary facet conditions, leaving exact unrestricted separation complexity and facet characterization open. We resolve the separation complexity question on MP_(LP)(G) via a sharp dichotomy: (1) via a strongly polynomial reduction (denominator D = |R|(k + 1)) from Unweighted Steiner Tree in Graphs, exact spanning-tree separation is strongly NP-complete even when G consists of a graph plus one hyperedge and z̄ strictly satisfies every flower inequality; (2) conversely, for z̄ ∈ MP_(LP)(G) (where every directed arc cost c(u → v) = min_(x ∈ u ∩ v)z̄_(x) − z̄_(v) ≥ 0 is nonnegative; arbitrary z̄ ∉ MP_(LP)(G) is outside the scope of), bottom-up Dreyfus–Wagner arborescence dynamic programming solves exact separation over all |F| ∈ {1, …, |E|−1} simultaneously in O(3^(r)|E|² + 2^(r)|E|³) time (r = max_(f ∈ E)|f|). For facets, we prove that representative-vector extremality in 𝒫_(rep)(F) is necessary on P_(G) (producing both a pair-swap witness and an infinite k-cycle star family with codimension ≥ k passing all prior necessary conditions, with exact P_(H) ranks computed for k = 3, 4), and we prove that for |F| = 2 with e₀ ∩ e₁ ≠ ∅, the inequality defines a facet of P_(H) if and only if both e₀ and e₁ contain a private vertex in f.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_complexity-dichotomy-facet-extremality-multilinear-spanning.pdf |  | `82899da2a5f2748f9b70d460cee20ce45ec86af32c32d7f4b0de1a441b3c4d36` | [Zenodo](https://zenodo.org/records/25821674/files/Jung_2026_complexity-dichotomy-facet-extremality-multilinear-spanning.pdf?download=1) |
| complexity-dichotomy-facet-extremality-multilinear-spanning-reproduction-1.0.0.zip |  | `0111ee4b725da547487ece1c5927235f43b6b591f2e3ae6e4d36f92c2a03bacf` | [Zenodo](https://zenodo.org/records/25821674/files/complexity-dichotomy-facet-extremality-multilinear-spanning-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `MultilinearSpanningTree.lean`: `'MultilinearSpanningTree.thm20_mutant_contrast' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_multilinear_spanning_tree.c` (-O0, -O3): `SUMMARY checks=9 fails=0 neg_mode=0`
- `verify_multilinear_spanning_tree.py` (-ISB, -ISBO): `SUMMARY checks=9 fails=0 neg_mode=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821674](https://doi.org/10.5281/zenodo.25821674) |

## Cite

```bibtex
@misc{jung25821673,
  author = {Jung, Henry Chan},
  title = {Complexity Dichotomy and Facet Extremality for Multilinear Spanning-Tree Inequalities},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821674}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
