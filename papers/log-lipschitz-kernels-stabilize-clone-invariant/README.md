# Log-Lipschitz kernels stabilize clone-invariant metric entropy across all orders

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25842097](https://doi.org/10.5281/zenodo.25842097) · [All versions: 10.5281/zenodo.25842096](https://doi.org/10.5281/zenodo.25842096) · [Zenodo record](https://zenodo.org/records/25842097)

**Keywords:** metric entropy, Leinster-Cobbold diversity, Sybil resistance, DAO decentralization, B2AGI, Transoperability, Theory of Transoperability, ToT, Leinster--Cobbold diversity, Tsallis--Leinster entropy

## Abstract

We analyze stability and Sybil-robustness of clone-invariant metric entropy measures for DAO decentralization introduced by Berriaud, Bruhin, and Wattenhofer (arXiv:2612.40031v1). First, we prove that every Λ-log-Lipschitz non-increasing kernel g: [0, ∞) → (0, 1] with g(0) = 1 (including Laplace, Cauchy, and rational kernels) makes the Leinster–Cobbold entropy H_(q)^(g) bidirectionally clone-invariant and universally (2Λ/ln 2)-Lipschitz for all q ∈ (0, ∞], independent of N and (E, d); a three-tier converse hierarchy separates truncated-linear (Θ(N/σ)), Gaussian ((√(N)/σ)), and log-Lipschitz (O(Λ/ln 2)) kernels. Second, for Tsallis–Leinster entropy S_(q)^(g), we prove a sharp q = 2 threshold: N-independent 2L_(g)-Lipschitzness for all q ≥ 2 versus Θ(L_(g)N^(2 − q)) divergence for 1 < q < 2. Third, we establish a stake-proportional indifference-diversification dichotomy separating S_(q)^(g) (2mL_(g)δ) from H₁^(g) (((1 + m)Λ/ln 2)δ, tight under the explicit limit order δ → 0⁺, then M, K → ∞, then D₀ → ∞) and minority-whale H₂^(Lap) (0 < m < 1/2). Fourth, a binary sufficient statistic collapses Shannon affinity entropy to O((log m)/m) → 0 under m-fold cloning, and we characterize the exact N ≥ 2 unweighted k = 2-means Sybil flip threshold.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| log-lipschitz-kernels-stabilize-clone-invariant-reproduction-1.0.0.zip |  | `418dacd16d49ee05043dd84b141e8e1d2ac96293e4ecc14bac42d8fc33cae65d` | [Zenodo](https://zenodo.org/records/25842097/files/log-lipschitz-kernels-stabilize-clone-invariant-reproduction-1.0.0.zip?download=1) |
| Jung_2026_log-lipschitz-kernels-stabilize-clone-invariant.pdf |  | `0545aaaeb278d16559eb61c2d03fc13650f74e9db6eeae391cdd68114e2b804f` | [Zenodo](https://zenodo.org/records/25842097/files/Jung_2026_log-lipschitz-kernels-stabilize-clone-invariant.pdf?download=1) |

## Machine check before release

- `verify_metric_entropy_sybil_dichotomy.py` (-ISB, -ISBO): `ALL_PASS_METRIC_ENTROPY_SYBIL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25842097](https://doi.org/10.5281/zenodo.25842097) |

## Cite

```bibtex
@misc{jung25842096,
  author = {Jung, Henry Chan},
  title = {Log-Lipschitz kernels stabilize clone-invariant metric entropy across all orders},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25842097}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
