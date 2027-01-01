# Symmetric pm 1 Subdivision Stability and Exact Horizon Shifts in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25648024](https://doi.org/10.5281/zenodo.25648024) · [All versions: 10.5281/zenodo.25648023](https://doi.org/10.5281/zenodo.25648023) · [Zenodo record](https://zenodo.org/records/25648024)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, edge subdivision, isometric embedding

## Abstract

We investigate how subdividing a single edge e^(*) = {u, v} ∈ E of weight w(e^(*)) = w₁ + w₂ (w₁, w₂ ∈ ℤ_(≥ 1)) into a degree-2 path u–s–v of weights (w₁, w₂) affects weighted graph burning and re-anchored Galois horizons on G_(s). Although G embeds isometrically into G_(s) (d_(G_(s))|_(V) = d_(G)), the burning number and re-anchored schedules satisfy a Symmetric ±1 Subdivision Stability: (i) prepending (s) to any L-round schedule on G yields b_(w)(G_(s)) ≤ b_(w)(G) + 1, q_(G_(s), 𝒜)^(*)(k + 1) ≤ q_(G, 𝒜)^(*)(k) + 1, and k_(G_(s), 𝒜)^(*)(q + 1) ≤ k_(G, 𝒜)^(*)(q) + 1; while (ii) replacing the first occurrence of s by the consecutive pair (u, v) and every later s by u yields b_(w)(G) ≤ b_(w)(G_(s)) + 1, q_(G, 𝒜)^(*)(k + 1) ≤ q_(G_(s), 𝒜)^(*)(k) + 1, and k_(G, 𝒜)^(*)(q + 1) ≤ k_(G_(s), 𝒜)^(*)(q) + 1 for every spine–schedule pair 𝒜 = (U, π) on V. Both directions are tight: +1 upward across weighted paths P₄(1, 1, W) (W ≥ 2), where b_(w)(G) = 2, b_(w)(G_(s)) = 3, k_(G, 𝒜)^(*)(0) = 0, and k_(G_(s), 𝒜)^(*)(0) = 1; and −1 downward on the 6-vertex weighted tree T^(*) when subdividing its edge {1, 2} of weight 2 into (1, 1), which lowers b_(w) from 4 to 3. Pure-integer dual-solver verification confirms all bounds across 4 subdivision pairs, the T^(*) tightness witness, and 3 exactness instances.

Open question. Characterize all connected weighted graphs G and edges e^(*) for which subdividing e^(*) strictly decreases b_(w)(G) by 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| symmetric-pm-1-subdivision-stability-exact-reproduction-1.0.0.zip | 109,182 | `8085d5de5ff59948074294af893eb1985f0560c1629e83107d14ed6792cb4eb0` | [Zenodo](https://zenodo.org/records/25648024/files/symmetric-pm-1-subdivision-stability-exact-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_symmetric-pm-1-subdivision-stability-exact.pdf](Jung_2026_symmetric-pm-1-subdivision-stability-exact.pdf) | 102,343 | `5125ba46ea438b54601f4df315f6147b60ec9500c8a2ed6980b280e5b93548a7` | [Zenodo](https://zenodo.org/records/25648024/files/Jung_2026_symmetric-pm-1-subdivision-stability-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25648024](https://doi.org/10.5281/zenodo.25648024) |

## Cite

```bibtex
@misc{jung25648023,
  author = {Jung, Henry Chan},
  title = {Symmetric pm 1 Subdivision Stability and Exact Horizon Shifts in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648024}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
