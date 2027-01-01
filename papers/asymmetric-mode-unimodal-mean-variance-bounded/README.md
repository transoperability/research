# Asymmetric-Mode Unimodal Mean–Variance Bounded-Support Expectile Envelopes: Mode-Shifted Cubic Tangency, Reflection Inversion, and Strict Compression

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25620457](https://doi.org/10.5281/zenodo.25620457) · [All versions: 10.5281/zenodo.25537767](https://doi.org/10.5281/zenodo.25537767) · [Zenodo record](https://zenodo.org/records/25620457)

**Keywords:** expectiles, unimodal distributions, bounded support, Khinchine representation, cubic tangency, moment problems, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact upper worst-case τ-expectile envelope sup_(X ∈ 𝒰(μ, σ², m₀))e_(τ)(X) for distributions X supported on [0, 1] that are unimodal at an arbitrary prescribed mode m₀ ∈ [0, 1] (CDF convex on [0, m₀] and concave on [m₀, 1], allowing a point mass at m₀) with mean μ ∈ [m₀/2, (1 + m₀)/2] and variance σ² ∈ ((μ − m₀)²/3, σ_(max)²(μ, m₀)], for all τ ∈ (1/2, 1) (lower envelopes follow by reflection 1 − e_(1 − τ)(1 − X); the deterministic uniform boundary V_(Z) = 0 is excluded). Using Khinchine’s representation X d= m_0 + U Z with U ∼ Unif[0, 1] independent of Z ∈ [−m₀, 1 − m₀] having mean m_(Z) = 2(μ − m₀), variance V_(Z) = 3σ² − (μ − m₀)² > 0, and second moment q_(Z) = V_(Z) + m_(Z)² = 3(σ² + (μ − m₀)²), the expectile fixed-point condition reduces to inverting a mode-shifted stop-loss envelope. When the worst-case expectile satisfies t^(*) > m₀ (always true for μ ≥ m₀, and for τ > τ_(cross) when μ < m₀), setting k = t^(*) − m₀ > 0 yields a three-regime two-point Khinchine law governed by the mode-shifted cubic g_(k)(z) = z³ − 3kz² − (q_(Z) − 4m_(Z)k)z − q_(Z)k: (i) a left-anchored law (z₁ = −m₀, z₂ = z_(L):= m_(Z) + V_(Z)/(m_(Z) + m₀)) when z_(L) > k and g_(k)(z_(L)) ≥ 0, (ii) an interior cubic tangency (z₂ the unique root of g_(k) in (k, ∞), z₁ = z₂(3k − z₂)/(z₂ + k)) when g_(k)(1 − m₀) > 0 and either z_(L) ≤ k or g_(k)(z_(L)) < 0, or (iii) a right-anchored law (z₂ = 1 − m₀) when g_(k)(1 − m₀) ≤ 0. When μ < m₀ and τ < τ_(cross), the expectile satisfies t^(*) ∈ (μ, m₀) and is determined via reflection Y = 1 − X by S_asym(1-t^*; 1-μ, σ^2, 1-m_0) = ()/(2-1)(t^* - μ). We prove strict compression relative to the general bounded-support mean–variance class 𝒫(μ, σ²) across the full feasible range including τ = τ_(cross), σ² = σ_(max)²(μ, m₀), and m₀ ∈ {0, 1}. Four exact rational witnesses, the algebraic equivalence factorizations, and three negative controls are checked by a pure-rational verification script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_asymmetric-mode-unimodal-mean-variance-bounded.pdf |  | `45fb5d401601ed969e9f497d750d3d65c62b1fdfa386d8c40c9602f14cb9354d` | [Zenodo](https://zenodo.org/records/25620457/files/Jung_2026_asymmetric-mode-unimodal-mean-variance-bounded.pdf?download=1) |
| asymmetric-mode-unimodal-mean-variance-bounded-reproduction-1.0.3.zip |  | `d98be21198e0d6357bcfd2509e183457d9c321b60db68e8fe4db61e1a03e17c2` | [Zenodo](https://zenodo.org/records/25620457/files/asymmetric-mode-unimodal-mean-variance-bounded-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_ast.py` (-ISB, -ISBO): `AST_AUDIT: divs=0 floats=0 asserts=0 evals=0`
- `verify_release.py` (-ISB, -ISBO): `ALL CHECKS PASSED: W1_EXP=3/10 W2_EXP=11/20 W3_EXP=1/4 W4_EXP=3/5 FACTORS=OK GEN_W2=9/164 VARGAP_BD=16/16 THREE_ROOT=OK `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25620457](https://doi.org/10.5281/zenodo.25620457) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25561628](https://doi.org/10.5281/zenodo.25561628) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25552680](https://doi.org/10.5281/zenodo.25552680) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25537768](https://doi.org/10.5281/zenodo.25537768) |

## Cite

```bibtex
@misc{jung25537767,
  author = {Jung, Henry Chan},
  title = {Asymmetric-Mode Unimodal Mean–Variance Bounded-Support Expectile Envelopes: Mode-Shifted Cubic Tangency, Reflection Inversion, and Strict Compression},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25620457}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
