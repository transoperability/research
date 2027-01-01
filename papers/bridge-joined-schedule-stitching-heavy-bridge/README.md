# Bridge-Joined Schedule Stitching and Heavy-Bridge Separation in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25820719](https://doi.org/10.5281/zenodo.25820719) · [All versions: 10.5281/zenodo.25653087](https://doi.org/10.5281/zenodo.25653087) · [Zenodo record](https://zenodo.org/records/25820719)

**Keywords:** weighted graph burning, bridge decomposition, schedule stitching, re-anchoring budget, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study re-anchored weighted graph burning on a bridge-joined graph G = (G₁, G₂; e^(*), W) formed from two disjoint connected weighted graphs G₁ = (V₁, E₁, w₁) and G₂ = (V₂, E₂, w₂) joined by a single bridge e^(*) = {u₁, u₂} of positive integer weight W. We prove two complementary results: (i) Bridge-Joined Stitching Subadditivity—concatenating any valid schedules B₁ ∈ ℬ_(L₁)(G₁) and B₂ ∈ ℬ_(L₂)(G₂) yields B₁‖B₂ ∈ ℬ_(L₁ + L₂)(G), giving b_(w)(G) ≤ b_(w)(G₁) + b_(w)(G₂) and q_(G, 𝒜_(cat)(k₁, k₂))^(*)(0) ≤ q_(G₁, 𝒜₁)^(*)(k₁) + q_(G₂, 𝒜₂)^(*)(k₂) for concatenated prefixes 𝒜_(cat)(k₁, k₂):= 𝒜₁(k₁)‖𝒜₂(k₂); and (ii) Heavy-Bridge Separation and Exact Equality—whenever L ≤ W and the points of each set S_(i) ⊆ V_(i) have pairwise distances at least 2L − 1, every L-round schedule uses at least |S_(i)| coordinates in V_(i), yielding b_(w)(G) ≥ min (L + 1, |S₁|+|S₂|) and the summed deficit lower bound q_(G, X)^(*)(0) ≥ max (0, |S₁|−n₁(X)) + max (0, |S₂|−n₂(X)). (Both the dependence on L rather than W and the factor 2L − 1 rather than L are necessary: K₂–K₂ with unit edges, W = 10, L = 1 gives b_(w)(G) = 3 < 4, and two 4-vertex stars of edge weight 2 joined at their centers by a bridge of weight W = 4 give b_(w)(G) ≤ 4 < 5 at L = 4.) When G₁ = S_(m₁) and G₂ = S_(m₂) (stars on m₁, m₂ vertices) have uniform edge weight W ≥ m₁ + m₂, both b_(w)(G) = b_(w)(G₁) + b_(w)(G₂) = m₁ + m₂ and the additive missing-support formula hold on L ∈ [m₁ + m₂, W]. For two unweighted paths P_(m) joined by a bridge of weight W ≥ L_(m) between arbitrary endpoints, we also settle the large-W burning number exactly as b_(w)(G) = L_(m), where L₂ = 3 and L_m=⌈√(2m)⌉ for m ≥ 3. Pure-integer dual-solver verification checks 4 stitching pairs, a nontrivial q^(*) stitching case (q₁ = q₂ = 2, q_(G) = 0), 6 heavy-bridge star instances, both counterexample controls, and 60 random bridged trees for the (2L − 1)-separation bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bridge-joined-schedule-stitching-heavy-bridge.pdf |  | `607a6d2725e9adc24b284a0384b2a9e8f609f9b6f95a253e6af7ae36c88b5b1e` | [Zenodo](https://zenodo.org/records/25820719/files/Jung_2026_bridge-joined-schedule-stitching-heavy-bridge.pdf?download=1) |
| bridge-joined-schedule-stitching-heavy-bridge-reproduction-1.0.2.zip |  | `5b768cc87bc9041201ce5f6deb1bf068da050cbb8cc3b0911ed3dab011140d87` | [Zenodo](https://zenodo.org/records/25820719/files/bridge-joined-schedule-stitching-heavy-bridge-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25820719](https://doi.org/10.5281/zenodo.25820719) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25673247](https://doi.org/10.5281/zenodo.25673247) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25653088](https://doi.org/10.5281/zenodo.25653088) |

## Cite

```bibtex
@misc{jung25653087,
  author = {Jung, Henry Chan},
  title = {Bridge-Joined Schedule Stitching and Heavy-Bridge Separation in Weighted Graph Burning},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820719}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
