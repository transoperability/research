# Unimodal Joint Mean–MAD–Variance Bounded-Support Risk Envelopes: Khinchine Lifting, Cubic-Linear Tangency, and Tail-Regime Dominance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25547818](https://doi.org/10.5281/zenodo.25547818) · [All versions: 10.5281/zenodo.25315008](https://doi.org/10.5281/zenodo.25315008) · [Zenodo record](https://zenodo.org/records/25547818)

**Keywords:** moment problem, unimodal distributions, mean absolute deviation, variance, CVaR, expectile, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact joint feasible region and sharp stop-loss, expectile, and Conditional Value-at-Risk (CVaR) envelopes in the regimes treated below over the class 𝒫_(MMV)^(uni)([0, 1]; μ, d, σ²) of all unimodal probability laws supported on [0, 1] with mode m₀ = μ ∈ (0, 1), mean 𝔼[Y] = μ, mean absolute deviation (MAD) d = 𝔼|Y − μ|, and variance σ² = 𝔼[(Y − μ)²]. Via Khinchine’s representation Y = μ + U(T − μ) (U ∼ Unif[0, 1] independent of T ∈ [0, 1]), we show that Y ∈ 𝒫_(MMV)^(uni)([0, 1]; μ, d, σ²) if and only if the mixing law satisfies T ∈ 𝒫_(MMV)([0, 1]; μ, 2d, 3σ²). This lifting yields the exact unimodal feasible region 0 < d ≤ μ(1 − μ) and σ_(min, uni)²(μ, d) ≤ σ² ≤ d/3, tightening both endpoints relative to the general MMV class. For x ∈ [μ, 1), integrating out U transforms the stop-loss objective into 𝔼[ψ_(x)(T)] with ψ_(x)(t) = (t − x)₊²/(2(t − μ)). Above the right-tail threshold σ_crit,R,uni^2(μ,d)=(d(1-μ)^2)/(3(1-μ-d)), the unimodal Mean–MAD envelope holds unattenuated; below it (when 2d < 1 − μ and 3σ² ≥ 2d − μ(1 − μ)), congruent-parabola duality yields three exact regimes—a two-point mixture {a₀, b₀}, an interior three-point tangent mixture {μ − δ, μ + δ, μ + u} governed by a cubic equation in u that is linear in Δ = x − μ, and a right-boundary mixture {μ − δ₂, μ + δ₂, 1}. In the extreme tail, CVaR_max^MMV,uni(β)=1-((1-μ)(1-β))/(2p_1)<1 strictly dominates all three prior bounded-support benchmarks simultaneously.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unimodal-joint-mean-mad-variance-bounded-reproduction-1.0.1.zip | 111,293 | `0ff227b035ec2a400f407e8b944e3d7cbabe65205c103b6b5445a24e95612dc3` | [Zenodo](https://zenodo.org/records/25547818/files/unimodal-joint-mean-mad-variance-bounded-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_unimodal-joint-mean-mad-variance-bounded.pdf](Jung_2026_unimodal-joint-mean-mad-variance-bounded.pdf) | 101,072 | `f0f01b39baee0d5fe3665d0004b645b186da85db58ee2cc1ba3d75a44b20594b` | [Zenodo](https://zenodo.org/records/25547818/files/Jung_2026_unimodal-joint-mean-mad-variance-bounded.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED divs=0 floats=0 asserts=0 evals=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547818](https://doi.org/10.5281/zenodo.25547818) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25315009](https://doi.org/10.5281/zenodo.25315009) |

## Cite

```bibtex
@misc{jung25315008,
  author = {Jung, Henry Chan},
  title = {Unimodal Joint Mean–MAD–Variance Bounded-Support Risk Envelopes: Khinchine Lifting, Cubic-Linear Tangency, and Tail-Regime Dominance},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547818}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
