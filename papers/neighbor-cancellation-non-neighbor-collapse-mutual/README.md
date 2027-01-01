# Neighbor Cancellation, Non-Neighbor Collapse, and Mutual Neighbor Veto in Multi-Hub Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25507100](https://doi.org/10.5281/zenodo.25507100) · [All versions: 10.5281/zenodo.25466266](https://doi.org/10.5281/zenodo.25466266) · [Zenodo record](https://zenodo.org/records/25507100)

**Keywords:** avg-EQ, multi-hub cluster, neighbor cancellation, mutual neighbor veto, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

In the complete join P₃ + C₄ under the average-neighborhood egalitarian (avg-EQ) hedonic game, a single heavy rim hub v₀ (p_(v₀) = 20 pendant leaves) enjoys universal local-star immunity (σ₀ = 3 > 0). Adding a second heavy hub (p = 10) at an adjacent rim vertex v₁ strictly boosts that immunity, whereas placing the same 10-leaf hub at the non-adjacent opposite vertex v₂ flips v₀’s slope to σ_(rim)(v₀) = 3 − 9 = −6 < 0; even then, common neighbors veto H_(v₀) at p_(v₀) = 25 (minimum neighbor gain −38 < 0) until p_(v₀) = 47 overcomes the veto (minimum gain +17/12 > 0; at the sample value p_(v₀) = 50, minimum gain is +83/28 > 0). Theorem 1 establishes the exact Neighbor-Cancellation and Non-Neighbor Collapse Law for any core graph C (|V(C)| = m) with arbitrary pendant leaf profile {p_(w) ≥ 1}_(w ∈ V(C)): neighbor excess leaves P_(nbr)(w) = ∑_(z ∈ N_(C)(w))(p_(z) − 1) cancel identically from the local-star slope σ(w) = σ₀(w) − P_(out)(w) and add purely positive shielding, whereas non-neighbor excess leaves P_(out)(w) = ∑_(z ∉ N_(C)[w])(p_(z) − 1) subtract linearly from σ(w), breaking even complete-join immunity once P_(out)(w) > σ₀(w). Theorem 2 exhibits multi-hub competition in two clusters: in P₃ + P₄ with equal weights p on the non-adjacent hubs v₀, v₂ (which share common neighbors), mutual neighbor veto prevents H_(v₀) and H_(v₂) from blocking V for all tested p ∈ [1, 29] (both hubs have positive self-gain from p = 17 and p = 13); in C₈ with p₀ = p₄ = p, no veto exists and blocking occurs from p = 3 (all-strict from p = 4). Common neighbors alone do not guarantee a veto (e.g., C₆ with hubs 0, 2 blocks at p = 4). All 123 checks (114 Theorem 1 identity checks and 9 Theorem 2, competition, and exhaustive SC(G) checks) are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| neighbor-cancellation-non-neighbor-collapse-mutual-reproduction-1.0.1.zip | 147,699 | `58e484a3e0bfe795cb61b413674918aa00f32b4acd4fa652bc0041e60bafc351` | [Zenodo](https://zenodo.org/records/25507100/files/neighbor-cancellation-non-neighbor-collapse-mutual-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_neighbor-cancellation-non-neighbor-collapse-mutual.pdf](Jung_2026_neighbor-cancellation-non-neighbor-collapse-mutual.pdf) | 141,645 | `34ecf0f34ab42a1bccd976c4f01cbc7a9b1a07cba9053126fba79aefff2c87cc` | [Zenodo](https://zenodo.org/records/25507100/files/Jung_2026_neighbor-cancellation-non-neighbor-collapse-mutual.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multihub_avg_eq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25507100](https://doi.org/10.5281/zenodo.25507100) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466267](https://doi.org/10.5281/zenodo.25466267) |

## Cite

```bibtex
@misc{jung25466266,
  author = {Jung, Henry Chan},
  title = {Neighbor Cancellation, Non-Neighbor Collapse, and Mutual Neighbor Veto in Multi-Hub Clusters under avg-EQ},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25507100}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
