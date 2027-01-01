# Weighted Lexicographic Products in Graph Burning: W-Scaled Clique Equivalence, Neighbor-Relay Saturation, and Module Divergence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25790707](https://doi.org/10.5281/zenodo.25790707) · [All versions: 10.5281/zenodo.25649842](https://doi.org/10.5281/zenodo.25649842) · [Zenodo record](https://zenodo.org/records/25790707)

**Keywords:** weighted graph burning, lexicographic product, graph composition, clique modules, neighbor-relay bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the weighted burning number b_(w)(G[H]_(W)) of weighted lexicographic products (graph compositions), where each vertex u of a connected base graph G is replaced by a module H_(u) and every edge {u, v} ∈ E(G) expands into a complete bipartite bundle of uniform weight W ⋅ w_(G)(u, v) (W ∈ ℤ_(≥ 1)). First, we establish an exact metric decomposition: inter-module distances equal W ⋅ d_(G)(u, v), while intra-module distances are capped by two-step reflection 2W ⋅ δ_(G)(u) through a nearest neighbor of u. Second, for unit-weight clique modules H = K_(m) (m ≥ 2), we prove immediate stabilization b_(w)(G[K_(m)]_(W)) = b_(w)(G[K₂]_(W)), the sharp sandwich b_(w)(W ⋅ G) ≤ b_(w)(G[K_(m)]_(W)) ≤ b_(w)(W ⋅ G) + 1 (attained with lower equality on C₄(1), W = 3 and upper equality on K₂(1), W = 2), and an exact equality characterization. Third, for independent modules H = K_m, we prove neighbor-relay universality b_w(G[K_m]_W) ≤ b_w(W · G) + W · δ_max(G) independent of m, finite-order saturation once m ≥ b^(*) + 1, and an exact base-graph formula b^(*) = β_(W)(G) using self-distance 2Wδ_(G)(u), alongside a general module upper bound b_(w)(W ⋅ G) + min {diam (H), Wδ_(max)(G)}. Finally, on P₃(w₀) with D = Ww₀ ≥ 3, b_(w)(P₃(w₀)[K_(m)]_(W)) = 4 for all m ≥ 2 whereas b_w(P_3(w_0)[K_m]_W) = D + 2 for m ≥ D + 2, yielding unbounded divergence D − 2 → ∞. A pure-integer dual-solver script confirms 201 checks with 0 failures.

Open question. In view of Proposition (in the paper), for which connected weighted graphs G and scales W ≥ 1 does β_(W)(G) = b_(w)(W ⋅ G) + W ⋅ δ_(max)(G) hold? (It holds with equality on K₂(1) and falls short by 1 on P₃(w₀).)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-lexicographic-products-graph-burning-w-reproduction-1.0.1.zip |  | `f63553fe0d1efacda567f9e23e3dc2d2d3e0e77ba39b9d36e3b2e869abfcd026` | [Zenodo](https://zenodo.org/records/25790707/files/weighted-lexicographic-products-graph-burning-w-reproduction-1.0.1.zip?download=1) |
| Jung_2026_weighted-lexicographic-products-graph-burning-w.pdf |  | `e2a8ce60e680b594fb91517d0c7c5935b4ec51e704112c704750de64a3e65030` | [Zenodo](https://zenodo.org/records/25790707/files/Jung_2026_weighted-lexicographic-products-graph-burning-w.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `LEX_PRODUCT_REPLAY_PASS checks=201 failures=0 negative_control=1/1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25790707](https://doi.org/10.5281/zenodo.25790707) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25649843](https://doi.org/10.5281/zenodo.25649843) |

## Cite

```bibtex
@misc{jung25649842,
  author = {Jung, Henry Chan},
  title = {Weighted Lexicographic Products in Graph Burning: W-Scaled Clique Equivalence, Neighbor-Relay Saturation, and Module Divergence},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25790707}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
