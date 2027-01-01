# Asymmetric randomized Littlestone dimension of small unions of intervals

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25643102](https://doi.org/10.5281/zenodo.25643102) · [All versions: 10.5281/zenodo.25643101](https://doi.org/10.5281/zenodo.25643101) · [Zenodo record](https://zenodo.org/records/25643102)

**Keywords:** asymmetric randomized Littlestone dimension, unions of intervals, online learning, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We introduce an asymmetric, p-biased generalization RL_(p)(H) (p ∈ (0, 1)) of the randomized Littlestone dimension RL(H) studied by Filmus, Hanneke, Mehalel, and Moran (2023) and Daga and Ramu (2026), replacing the symmetric 1/2-split maximization recurrence with the biased disagreement recurrence RL_(p)(H) = max_(x)(2p(1 − p) + (1 − p)RL_(p)(H₀(x)) + p RL_(p)(H₁(x))) (reducing identically to RL_(1/2)(H) = RL(H)). We prove three exact structural results. First, we establish a universal asymmetric single-puncture law RL_(p)({0, 1}^(n) {w}) = 2p(1 − p)n − Δ_(p)(n, k) depending only on n and the Hamming weight k = |w|₁, where Δ_(p)(n, k) = 2p^(k)(1 − p)^(n − k)min (p, 1 − p) for 1 ≤ k ≤ n − 1; specializing to 𝒰_(j)(2j + 1) yields RL_(p)(𝒰_(j)(2j + 1)) = 2p(1 − p)(2j + 1) − 2p^(j + 1)(1 − p)^(j)min (p, 1 − p) and an asymmetric root-query bifurcation at p = 1/2 for 𝒰₁(3). Second, we prove the weighted entropy upper bound RL_p(H) ≤ (2p(1-p))/(H_2(p))log_2 |H| for all finite nonempty H and p ∈ (0, 1), where H₂(p) is the binary entropy. Third, we prove exact product additivity RL_(p)(H₁ × H₂) = RL_(p)(H₁) + RL_(p)(H₂) on disjoint domains, yielding block-product lower bounds for RL_(p)(𝒰_(j)(m)) via monotonicity. Exact rational dynamic programming for p ∈ {1/3, 1/2, 2/3} and 0 ≤ m ≤ 8 reveals an endpoint-to-interior root-query shift in 𝒰₂(8): optimal first queries are {1, 8} at p = 1/3, all coordinates {1, …, 8} at p = 1/2, and {2, 3, 6, 7} at p = 2/3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_asymmetric-randomized-littlestone-dimension-small-unions.pdf](Jung_2026_asymmetric-randomized-littlestone-dimension-small-unions.pdf) | 116,612 | `c71800f17843cb4d8775f77354d015c0bb4198f98c2bf97924bdccd90fc4e56f` | [Zenodo](https://zenodo.org/records/25643102/files/Jung_2026_asymmetric-randomized-littlestone-dimension-small-unions.pdf?download=1) |
| asymmetric-randomized-littlestone-dimension-small-unions-reproduction-1.0.0.zip | 124,599 | `bf34bf30c218a1a7863f5674993c4f0392d09422c28248f5f595d86a2c7b2053` | [Zenodo](https://zenodo.org/records/25643102/files/asymmetric-randomized-littlestone-dimension-small-unions-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asymmetric_rl_unions.py` (-ISB, -ISBO): `CHECKS=450 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643102](https://doi.org/10.5281/zenodo.25643102) |

## Cite

```bibtex
@misc{jung25643101,
  author = {Jung, Henry Chan},
  title = {Asymmetric randomized Littlestone dimension of small unions of intervals},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643102}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
