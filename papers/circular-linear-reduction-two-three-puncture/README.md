# Circular-to-Linear Reduction and Punctured Hypercube Thresholds in Randomized Littlestone Learning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-28 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25699688](https://doi.org/10.5281/zenodo.25699688) · [All versions: 10.5281/zenodo.25316695](https://doi.org/10.5281/zenodo.25316695) · [Zenodo record](https://zenodo.org/records/25699688)

**Keywords:** randomized Littlestone dimension, circular intervals, punctured hypercube, p-biased model, circular j-interval, hypercube puncture hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT, $p$-biased model, circular $j$-interval, ToT.\endsloppypar

## Abstract

Building on the randomized Littlestone dimension RL(ℋ) of Filmus et al. and the exact deterministic interval dimensions (and exact randomized threshold dimension) of Daga and Ramu, and on the author’s single-puncture law RL(0,1^n ∖) = (n)/(2) - 2^-n, we study two exact families under the standard maximization recursion for RL(ℋ). First, we shift the underlying domain from linear orderings to the discrete cycle ℤ_(m) (circular j-intervals 𝒞_(j)(m)) and prove an exact circular-to-linear reduction: because 𝒞_(j)(m) is self-complementary and cyclically symmetric, RL(C_j(m)) = (1)/(2) + RL(U_j(m-1)) for all j, m ≥ 1, and in the p-biased model RL_(p)(𝒞_(j)(m)) = 2p(1 − p) + (1 − p)RL_(p)(U_(j)(m − 1)) + p RL_(1 − p)(U_(j)(m − 1)). Second, we classify the punctured hypercube hierarchy. We establish the universal two-puncture law (n ≥ 2) and universal three-puncture law (n ≥ 3), giving RL(0,1^n ∖ P) = (n)/(2) - |P|· 2^-n with exact coordinate optimality in terms of the dimension d of the minimal coordinate subcube containing P (the number of coordinates on which the strings in P do not all agree). Third, we settle the general puncture threshold question: for all n ≥ 1 and 1 ≤ s ≤ 2^(n) − 1, every s-puncture set satisfies RL(0,1^n ∖ P) ≤ (n)/(2) - s· 2^-n, equality holds for all P whenever n ≥ s, and for every s ≥ 3 this threshold n₀(s) = s is sharp because the star S_(s − 1) = {0^(s − 1), e₁, …, e_(s − 1)} at n = s − 1 achieves (n)/(2) - (s+1)· 2^-n < (n)/(2) - s· 2^-n.

Open question. The p-biased generalization (p ≠ 1/2) of the s ≥ 2 puncture laws remains open. Start here. Extend verification/verify.py to test p-biased circular-to-linear reduction for j ≥ 3 and p-biased s ≥ 2 puncture laws.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_circular-linear-reduction-two-three-puncture.pdf |  | `54e245c24475eb1ddea3ebfb8013a255f14d7233f952fd9853b7aadf8209a051` | [Zenodo](https://zenodo.org/records/25699688/files/Jung_2026_circular-linear-reduction-two-three-puncture.pdf?download=1) |
| circular-linear-reduction-two-three-puncture-reproduction-1.0.6.zip |  | `be0ce677d6b07ae46b35c94807a05bd75b106dd681cb146ceb73e830c89e046f` | [Zenodo](https://zenodo.org/records/25699688/files/circular-linear-reduction-two-three-puncture-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CIRCULAR_PUNCTURE_PASS circ=14 p_circ=28 p2=9 p3=10 stars=3 n3s4=70 n4s4=1820 sub44=64 n4s5=4368 sub45=16 neg=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25699688](https://doi.org/10.5281/zenodo.25699688) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25696533](https://doi.org/10.5281/zenodo.25696533) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25686005](https://doi.org/10.5281/zenodo.25686005) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25630121](https://doi.org/10.5281/zenodo.25630121) |
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25602334](https://doi.org/10.5281/zenodo.25602334) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548457](https://doi.org/10.5281/zenodo.25548457) |

## Cite

```bibtex
@misc{jung25316695,
  author = {Jung, Henry Chan},
  title = {Circular-to-Linear Reduction and Punctured Hypercube Thresholds in Randomized Littlestone Learning},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25699688}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
