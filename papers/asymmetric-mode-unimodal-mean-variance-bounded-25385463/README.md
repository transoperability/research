# Asymmetric-Mode Unimodal Mean–Variance Bounded-Support Risk Envelopes: Mode-Shifted Variance Floor, Two-Point Khinchine Extremality, and Quadratic-Root CVaR

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25549017](https://doi.org/10.5281/zenodo.25549017) · [All versions: 10.5281/zenodo.25385463](https://doi.org/10.5281/zenodo.25385463) · [Zenodo record](https://zenodo.org/records/25549017)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, asymmetric-mode unimodal mean–variance bounded-support risk envelopes, mode-shifted variance floor, two-point khinchine extremality

## Abstract

We determine the exact feasible region, worst-case stop-loss envelope, and worst-case Conditional Value-at-Risk (CVaR_(α)) for distributions X supported on [0, 1] that are unimodal at a prescribed mode m₀ ∈ [0, 1] with fixed mean μ and variance σ², without assuming m₀ = μ. Using Khinchine’s representation X d= m_0 + U Z with U ∼ Unif[0, 1] independent of Z ∈ [−m₀, 1 − m₀], we show that the auxiliary variable Z has mean m_(Z) = 2(μ − m₀) and variance V_(Z) = 3σ² − (μ − m₀)². Non-negativity of V_(Z) yields an exact positive variance floor σ² ≥ σ_(min)²(μ, m₀) = (μ − m₀)²/3 whenever m₀ ≠ μ, achieved uniquely by a uniform law between m₀ and 2μ − m₀. For any strike t > m₀, we prove via a quadratic majorant Q(z) = c(z − z₁)² that the worst-case stop-loss sup 𝔼[(X − t)₊] is attained by a two-point Khinchine law {z₁, z₂} ⊂ [−m₀, 1 − m₀] across three regimes: left-anchored (z₁ = −m₀), interior tangency (z₁ = z₂(3k − z₂)/(z₂ + k) where k = t − m₀), and right-anchored (z₂ = 1 − m₀), while t < m₀ reduces to t > m₀ by the reflection X ↦ 1 − X. Optimizing CVaR_(α) over two-point Khinchine laws yields a closed-form quadratic equation 3V_Z w^2 + 2m_Z w - (1+α)/(1-α) = 0 for w = (m_(Z) − z₁)⁻¹, giving an explicit radical formula that becomes purely rational whenever m_Z^2 + 3V_Z (1+α)/(1-α) is a rational square. All bounds and three negative controls are certified by a pure-rational verification script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_asymmetric-mode-unimodal-mean-variance-bounded.pdf](Jung_2026_asymmetric-mode-unimodal-mean-variance-bounded.pdf) | 114,261 | `71b1d575b77ba241b61f18fa65ce28e88333bf39ebdbb5a9a2fbcaf72b326613` | [Zenodo](https://zenodo.org/records/25549017/files/Jung_2026_asymmetric-mode-unimodal-mean-variance-bounded.pdf?download=1) |
| asymmetric-mode-unimodal-mean-variance-bounded-reproduction-1.0.1.zip | 125,130 | `da79beb61cda09c6bf89b82b4a381e30875e9945f9f4f9efd288b9025901429d` | [Zenodo](https://zenodo.org/records/25549017/files/asymmetric-mode-unimodal-mean-variance-bounded-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL CHECKS PASSED: W1_CVAR=103/180 W2_CVAR=5651/6400 W3_SL=27/1000 COR42_REFLECT=1/2+19*sqrt(19)/2700 NC1_NC2_NC3=OK`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25549017](https://doi.org/10.5281/zenodo.25549017) |
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25385464](https://doi.org/10.5281/zenodo.25385464) |

## Cite

```bibtex
@misc{jung25385463,
  author = {Jung, Henry Chan},
  title = {Asymmetric-Mode Unimodal Mean–Variance Bounded-Support Risk Envelopes: Mode-Shifted Variance Floor, Two-Point Khinchine Extremality, and Quadratic-Root CVaR},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25549017}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
