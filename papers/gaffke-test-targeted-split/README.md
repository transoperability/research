# Test-Targeted Alternative Fitting and Training-Split Separation for Gaffke Universal Inference

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25701786](https://doi.org/10.5281/zenodo.25701786) · [All versions: 10.5281/zenodo.25615609](https://doi.org/10.5281/zenodo.25615609) · [Zenodo record](https://zenodo.org/records/25701786)

**Keywords:** universal inference, Gaffke test, Bahadur rate, exponential family, data splitting, e-values, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Gaffke likelihood ratio test and universal inference (arXiv:2612.37368v1), Y. Pull and A. Ramdas establish the pointwise ordering p_(GUI) ≤ p_(SPUI) ≤ p_(SUI) across Gaffke (GUI), subsampled (SPUI), and split universal inference (SUI), and raise two questions in their Discussion: (Q1) whether fitting the alternative specifically for testing can improve power, and (Q2) whether GUI’s robustness to a misfitted alternative favors a smaller training fraction γ = m/N. Here we answer the existence part of Q1 in general for mean-matched regular exponential families, and give an exact example for Q2; the general training-fraction question remains open. First, on the population/asymptotic scale, for any regular natural exponential family 𝒬 containing p and any mean-matched alternative h that is strictly overdispersed relative to p, the population MLE satisfies q̂_(MLE) = p (zero Bahadur rate J(p; q̂_(MLE)) = 0), every θ ≠ 0 yields strictly negative SUI drift −KL(p∥q_(θ)) < 0, yet a test-targeted alternative q_(θ^(*)) ∈ 𝒬 achieves strictly positive GUI Bahadur rate J(p; q_(θ^(*))) > 0. On p = Bin(2, 1/2) vs. h_(δ) = (1/4 + δ, 1/2 − 2δ, 1/4 + δ) (δ ∈ (0, 1/4]), J(p; q_(u)) is strictly increasing on [1/2, 1] and maximized at the boundary u^(*) ∈ {0, 1}, where finite-sample GUI power at α = 1/20 under h_(1/4) reaches 37.70% (n = 10), 74.83% (n = 20), and 92.31% (n = 40) versus ≤ 5.77% for the best SUI power over the grid u ∈ {1/20, …, 19/20} (). Second, on a Bernoulli support-discovery problem (p = Bern(1/4) vs. h = Bern(9/10), α = 1/20), asymptotically GUI retains the oracle Bahadur rate even when q̂_(m) = δ₁, whereas SUI collapses; in finite samples (N = 20, 25, 30), the peak of the certified GUI power lower-bound curve sits at a training fraction γ_GUI^lb ≤ (1)/(2)γ_SUI^* (the exact GUI argmax is not certified here). All finite rational identities and finite-sample tables are verified by exact Python and ISO C99 verifiers and a pure Init Lean 4.35 formalization.

Open question. (1) General training-fraction question (Q2 in full generality): Beyond discrete support-discovery examples, under what general structural conditions on (𝒫, h, q̂_(m)) does γ_(GUI)^(*) < γ_(SUI)^(*) hold? (2) Test-targeted empirical risk minimization (GUI-ERM): Given a training fold 𝒯_(m) and composite null 𝒫, what are the minimax convergence rates of maximizing the empirical GUI objective over 𝒬 compared to standard MLE? (3) Continuous nonparametric scaling: In d-dimensional continuous density …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gaffke-test-targeted-split-reproduction-1.0.3.zip |  | `611cc08173f30af461ed49c14c97b1c6ce8b5a6e45a9a7df05bc7c3580926283` | [Zenodo](https://zenodo.org/records/25701786/files/gaffke-test-targeted-split-reproduction-1.0.3.zip?download=1) |
| Jung_2026_gaffke-test-targeted-split.pdf |  | `8c9657ac36aae8980d99b5336066096add5f8953493d4be9e0721b13d1485225` | [Zenodo](https://zenodo.org/records/25701786/files/Jung_2026_gaffke-test-targeted-split.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `gaffke_test_targeted_split_proof.lean`: `'PullRamdasGaffkeTestTargeted.thm12_exact_m1_split_dominance_N20' does not depend on any axioms`
- `verify_gaffke_test_targeted_split_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_gaffke_test_targeted_split.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25701786](https://doi.org/10.5281/zenodo.25701786) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25687250](https://doi.org/10.5281/zenodo.25687250) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25629248](https://doi.org/10.5281/zenodo.25629248) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615610](https://doi.org/10.5281/zenodo.25615610) |

## Cite

```bibtex
@misc{jung25615609,
  author = {Jung, Henry Chan},
  title = {Test-Targeted Alternative Fitting and Training-Split Separation for Gaffke Universal Inference},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25701786}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
