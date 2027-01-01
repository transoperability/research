# Circular-to-Linear Reduction and the Two- and Three-Puncture Hypercube Hierarchy in Randomized Littlestone Learning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25630121](https://doi.org/10.5281/zenodo.25630121) · [All versions: 10.5281/zenodo.25316695](https://doi.org/10.5281/zenodo.25316695) · [Zenodo record](https://zenodo.org/records/25630121)

**Keywords:** randomized Littlestone dimension, circular intervals, punctured hypercube, p-biased model, circular j-interval, hypercube puncture hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT, $p$-biased model, circular $j$-interval, hypercube puncture hierarchy.\endsloppypar

## Abstract

Building on the randomized Littlestone dimension RL(ℋ) of Filmus et al. and the exact deterministic interval dimensions (and exact randomized threshold dimension) of Daga and Ramu, and on the author’s single-puncture law RL(0,1^n ∖) = (n)/(2) - 2^-n, we study two exact families. We shift the underlying domain from linear orderings to the discrete cycle ℤ_(m) (circular j-intervals 𝒞_(j)(m)) and extend the hypercube puncture analysis from s = 1 to s ∈ {2, 3} under the standard maximization recursion for RL(ℋ). First, we prove an exact circular-to-linear reduction: because 𝒞_(j)(m) is self-complementary and cyclically symmetric, RL(C_j(m)) = (1)/(2) + RL(U_j(m-1)) for all j, m ≥ 1, and in the p-biased model RL_(p)(𝒞_(j)(m)) = 2p(1 − p) + (1 − p)RL_(p)(U_(j)(m − 1)) + p RL_(1 − p)(U_(j)(m − 1)). Second, we prove a universal two-puncture law: for all n ≥ 2 and every pair of distinct strings u ≠ v ∈ {0, 1}^(n), RL(0,1^n ∖, v) = (n)/(2) - 2· 2^-n independently of the Hamming distance d_(H)(u, v). Third, we prove a universal three-puncture law: for all n ≥ 3 and every P ⊂ {0, 1}^(n) with |P| = 3, RL(0,1^n ∖ P) = (n)/(2) - 3· 2^-n (and 0 for n = 2). Letting d ≥ 2 be the dimension of the minimal affine subcube containing P, every coordinate is optimal when d ≥ 3; when d = 2, only the two disagreeing coordinates are optimal for n = 3, and every coordinate is optimal for n ≥ 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_circular-linear-reduction-two-three-puncture.pdf](Jung_2026_circular-linear-reduction-two-three-puncture.pdf) | 89,023 | `2e0b21611483e154216e5b527413ab823082e06466e6744b1eeaa2b4e1420e9e` | [Zenodo](https://zenodo.org/records/25630121/files/Jung_2026_circular-linear-reduction-two-three-puncture.pdf?download=1) |
| circular-linear-reduction-two-three-puncture-reproduction-1.0.3.zip | 104,516 | `7cca7f6ab134d988aa8ab54d99e9d44bc5ee7d89e9918595161184eb42e0f7d5` | [Zenodo](https://zenodo.org/records/25630121/files/circular-linear-reduction-two-three-puncture-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CIRCULAR_PUNCTURE_PASS circ=14 p_circ=28 p2=9 p3=10 neg=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25630121](https://doi.org/10.5281/zenodo.25630121) |
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25602334](https://doi.org/10.5281/zenodo.25602334) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548457](https://doi.org/10.5281/zenodo.25548457) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25316696](https://doi.org/10.5281/zenodo.25316696) |

## Cite

```bibtex
@misc{jung25316695,
  author = {Jung, Henry Chan},
  title = {Circular-to-Linear Reduction and the Two- and Three-Puncture Hypercube Hierarchy in Randomized Littlestone Learning},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25630121}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
