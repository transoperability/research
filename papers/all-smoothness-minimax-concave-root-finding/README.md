# All-Smoothness Minimax Concave Root Finding and K-Point Memory Optimality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25831546](https://doi.org/10.5281/zenodo.25831546) · [All versions: 10.5281/zenodo.25822414](https://doi.org/10.5281/zenodo.25822414) · [Zenodo record](https://zenodo.org/records/25831546)

**Keywords:** root finding, monotone concave functions, inverse Hermite interpolation, minimax complexity, Holder smoothness, order three barrier, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Wang, Chen, and Xia (arXiv:2612.46638v1), who determined the minimax error rates 𝒱_(n)(s) of first-order root finding for monotone concave functions with Hölder-s inverses on s ∈ [1, 4], we extend the minimax theory to all real s ∈ (1, ∞) and arbitrary finite memory K ≥ 1. isolates the unique characteristic exponent p_(s) ∈ (1, 3) with sharp rational ceiling sandwich 2/3^(K) < 3 − p_(2K) < 1/3^(K − 1) (K ≥ 2). constructs an (m + 1)-scale smooth bump series proving 𝒱_(n)(s) ≥ exp (−Cp_(s)^(n)) for all s ∈ (1, ∞). proves that for any fixed K ≥ 2, safeguarded K-point inverse Hermite interpolation converges uniformly and at least geometrically on ℱ₁ (preserving 𝒱_(n)(1) ≤ exp (−nlog n + O(n)) for K = 2) and attains 𝒱_(n)(s) ≤ exp (−cp_(s)^(n)) uniformly across all s ∈ (1, 2K] without knowing s. establishes that for every K ≥ 1 and s > 1, the method is minimax-optimal on ℱ_(s) if and only if s ≤ 2K. Finally, shows that the growing-memory schedule K_(k):= ⌊log₂(k + 2)⌋ + 1 achieves 𝒱_(n)(s) = exp (−Θ(p_(s)^(n))) for every finite s > 1 without an a priori upper bound on s, while leaving higher-order (q ≥ 2) derivative oracle hierarchies open for s ∈ (q, (q + 1)K].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| all-smoothness-minimax-concave-root-finding-reproduction-1.0.1.zip |  | `9e25baf05118808a0a51e1af03e4adda8876eb596d27bd6b69b50d8408a4256d` | [Zenodo](https://zenodo.org/records/25831546/files/all-smoothness-minimax-concave-root-finding-reproduction-1.0.1.zip?download=1) |
| Jung_2026_all-smoothness-minimax-concave-root-finding.pdf |  | `35d00efc58b06cb735423c8677735be4c40dbed8825b81d89473323a81575082` | [Zenodo](https://zenodo.org/records/25831546/files/Jung_2026_all-smoothness-minimax-concave-root-finding.pdf?download=1) |

## Machine check before release

- `verify_concave_root_minimax.py` (-ISB, -ISBO): `VERDICT=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831546](https://doi.org/10.5281/zenodo.25831546) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822415](https://doi.org/10.5281/zenodo.25822415) |

## Cite

```bibtex
@misc{jung25822414,
  author = {Jung, Henry Chan},
  title = {All-Smoothness Minimax Concave Root Finding and K-Point Memory Optimality},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25831546}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
