# Stability Thresholds for Colouring Reconfiguration on Bounded-Degree Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25826434](https://doi.org/10.5281/zenodo.25826434) · [All versions: 10.5281/zenodo.25820424](https://doi.org/10.5281/zenodo.25820424) · [Zenodo record](https://zenodo.org/records/25826434)

**Keywords:** colouring reconfiguration, stability threshold, reconfiguration diameter, transitive chunk compression, bounded-degree forests, paths and cycles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish four quantitative and structural advances on colouring reconfiguration stability, extending Wouter Cames van Batenburg’s paper (arXiv:2612.41364v1 [math.CO; cs.DM], 24 December 2026). First, for every Δ ≥ 6 and k ∈ {Δ + 2, …, 2Δ − 4}, we replace full-permutation Type II blocks by t-chunk parallel blocks (s₁ + … + s_(t) = k − 2, s_(i) ≥ 2) to construct connected Δ-regular n-vertex graphs with a perfect matching and diam R_k(G) ≥ ((3)/(2) + 1N_chunk)n, compressing the connectivity-threshold denominator (k = Δ + 2) from 3k Γ(k + 1) to Θ(Δ³ ⋅ 2^(Δ/2)) (13× at Δ = 6 up to 1.54 × 10¹²× at Δ = 18). Second, for every n-vertex forest T with matching number μ(T), we prove diam ℛ_(L)(T) ≤ n + μ(T) whenever |L(v)| ≥ deg_(T)(v) + 2 (removing the 2deg (v) − 1 branch of Lemma 4 in) and diam ℛ_(k)(T) ≥ n + μ(T) uniformly for all k ≥ 3, establishing exact k(𝒯₁) = 3, k(𝒯₂) = 4, and Δ + 1 ≤ k(𝒯_(Δ)) ≤ Δ + 2 for all Δ ≥ 3. Third, we determine k(P_(n)) for every path (k(P₁) = 2, k(P_(n)) = 3 for 2 ≤ n ≤ 5, k(P_(n)) = 4 for n ≥ 6). Fourth, we determine k(C_(n)) for every cycle (k(C₄) = 3, k(C_(n)) = 4 for all n ≥ 3, n ≠ 4). No prior derivation of these results was found in a limited search of OpenAlex and Zenodo (arXiv and GitHub were rate-limited). All finite BFS witnesses, chunk counts, and balance audits are verified by a standalone pure-integer Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| chunk-compression-forest-stability-bounds-exact-reproduction-1.0.1.zip |  | `024a47c134e3aeed3891c15fd5ccde3679372f6f30e7c9de74d3aa7fd6f3ed28` | [Zenodo](https://zenodo.org/records/25826434/files/chunk-compression-forest-stability-bounds-exact-reproduction-1.0.1.zip?download=1) |
| Jung_2026_chunk-compression-forest-stability-bounds-exact.pdf |  | `c06202f34e87906bce03dfb9e0476f0b422378dc9592223d058f4b99a5778bf9` | [Zenodo](https://zenodo.org/records/25826434/files/Jung_2026_chunk-compression-forest-stability-bounds-exact.pdf?download=1) |

## Machine check before release

- `verify_colouring_reconfiguration.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25826434](https://doi.org/10.5281/zenodo.25826434) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820425](https://doi.org/10.5281/zenodo.25820425) |

## Cite

```bibtex
@misc{jung25820424,
  author = {Jung, Henry Chan},
  title = {Stability Thresholds for Colouring Reconfiguration on Bounded-Degree Graphs},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826434}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
