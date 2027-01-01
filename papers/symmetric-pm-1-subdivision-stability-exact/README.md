# Symmetric pm 1 Subdivision Stability and Exact Horizon Shifts in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25789373](https://doi.org/10.5281/zenodo.25789373) · [All versions: 10.5281/zenodo.25648023](https://doi.org/10.5281/zenodo.25648023) · [Zenodo record](https://zenodo.org/records/25789373)

**Keywords:** weighted graph burning, edge subdivision, isometric embedding, subdivision stability, re-anchoring budget, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate how subdividing a single edge e^(*) = {u, v} ∈ E of weight w(e^(*)) = w₁ + w₂ (w₁, w₂ ∈ ℤ_(≥ 1)) into a degree-2 path u–s–v of weights (w₁, w₂) affects weighted graph burning and re-anchored Galois horizons on G_(s). Although G embeds isometrically into G_(s) (d_(G_(s))|_(V) = d_(G)), the burning number and re-anchored schedules satisfy a Symmetric ±1 Subdivision Stability: (i) prepending (s) to any L-round schedule on G yields b_(w)(G_(s)) ≤ b_(w)(G) + 1, q_(G_(s), 𝒜)^(*)(k + 1) ≤ q_(G, 𝒜)^(*)(k) + 1, and k_(G_(s), 𝒜)^(*)(q + 1) ≤ k_(G, 𝒜)^(*)(q) + 1; while (ii) replacing the first occurrence of s by the consecutive pair (u, v) (or (v, u)) and every later s by u yields b_(w)(G) ≤ b_(w)(G_(s)) + 1, q_(G, 𝒜)^(*)(k + 1) ≤ q_(G_(s), 𝒜)^(*)(k) + 1, and k_(G, 𝒜)^(*)(q + 1) ≤ k_(G_(s), 𝒜)^(*)(q) + 1 for every spine–schedule pair 𝒜 = (U, π) on V. We also deduce an iterated subdivision bound for r edges, a zero-rise condition q_(G, 𝒜)^(*)(k + 1) ≤ q_(G_(s), 𝒜)^(*)(k) whenever the next spine entry lies in {u, v}, and a necessary condition for −1 drops (every optimal schedule on G_(s) must contain s). Both directions are tight: +1 upward across weighted paths P₄(1, 1, W) (W ≥ 2), where b_(w)(G) = 2, b_(w)(G_(s)) = 3, k_(G, 𝒜)^(*)(0) = 0, and k_(G_(s), 𝒜)^(*)(0) = 1; and −1 downward on the 6-vertex weighted tree T^(*) when subdividing its edge {1, 2} of weight 2 into (1, 1), which lowers b_(w) from 4 to 3. Pure-integer dual-solver verification confirms 503 checks across 4 subdivision pairs, the T^(*) tightness witness, and 3 exactness instances.

Open question. Characterize all connected weighted graphs G and edges e^(*) for which subdividing e^(*) strictly decreases b_(w)(G) by 1. By Corollary (in the paper)(3), every optimal schedule on G_(s) must contain s and lose at least one round when mapped back to G.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| symmetric-pm-1-subdivision-stability-exact-reproduction-1.0.1.zip |  | `a9847f42927250995f932aac6aa139e5f97bc845c8a0f3fa91b8d0186c0e0df3` | [Zenodo](https://zenodo.org/records/25789373/files/symmetric-pm-1-subdivision-stability-exact-reproduction-1.0.1.zip?download=1) |
| Jung_2026_symmetric-pm-1-subdivision-stability-exact.pdf |  | `328a8aaabababa63bd753b07eed15705a877fd0431585471e1c646addb5341f9` | [Zenodo](https://zenodo.org/records/25789373/files/Jung_2026_symmetric-pm-1-subdivision-stability-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SUBDIVISION_STABILITY_REPLAY_PASS checks=503 failures=0 negative_control=1/1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25789373](https://doi.org/10.5281/zenodo.25789373) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25648024](https://doi.org/10.5281/zenodo.25648024) |

## Cite

```bibtex
@misc{jung25648023,
  author = {Jung, Henry Chan},
  title = {Symmetric pm 1 Subdivision Stability and Exact Horizon Shifts in Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25789373}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
