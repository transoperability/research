# Crossover-Surface Inversion and Fiber Ordering for Pinned-Endpoint Kurtosis Minimizers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25774409](https://doi.org/10.5281/zenodo.25774409) · [All versions: 10.5281/zenodo.25466397](https://doi.org/10.5281/zenodo.25466397) · [Zenodo record](https://zenodo.org/records/25774409)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, crossover surface, quadratic inversion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On a compact symmetric interval [−M, M] (M > 0) with prescribed mean absolute deviation d = 𝔼[|X|] ∈ (0, M) and variance v = 𝔼[X²] ∈ (d², Md), the pinned-endpoint kurtosis minimizer μ^(⋆) = p₁δ_(−a) + p₂δ_(b) + p₃δ_(M) acts on 𝒟_(M)^(pin) = {(a, b, θ): 0 < a < M/2, b_(min)(a, M) < b < min (M, b_(cross)(a, M)), 0 < θ < 1}, where b_(min)(a, M):= a + 2a²/M and b_(cross)(a, M):= a(M + 3a)/(M − a). Having previously inverted the upper-skewness wall ℬ_(M)^(max) (b = b_(min), r = +∞) via the quadratic Q_(max)(a; d, v, M) = 0 and proved global root separation of the inversion cubic R(a; d, v, γ, M) = 0, we here give the symmetric closed-form inversion of the lower crossover surface ℬ_(M)^(cross) (b = b_(cross), 0 < a < M/3, 0 < θ < 1). Along ℬ_(M)^(cross), the quartic slack satisfies r = M identically so S₊(u) = (u − b)²(u − M)² becomes a perfect square on [0, M], while the negative-half quadratic factor has strictly negative discriminant Δ₋ = −16a(M + a)²/(M − a) < 0. Eliminating θ collapses the moment system to the exact quadratic Q_(cross)(a; d, v, M):= (3M − d)a² + (M² − 2Md − v)a + M(v − Md) = 0 with strictly positive discriminant, unique positive root a_(cross)(d, v; M), and explicit crossover skewness γ_(cross)(d, v; M) = [(M² − Ma_(cross) + 4a_(cross)²)v − Ma_(cross)²(M + 3a_(cross))]/(M − a_(cross)). Moreover, Q_(cross)(a) − Q_(max)(a) = a(Ma − v) proves the exact equivalence 0 < a_(cross)(d, v; M) < a_(max)(d, v; M) ⇔ Ma_(max) > v (holding in particular on every fiber meeting ℬ_(M)^(max) or ℬ_(M)^(cross)), confining the monotone branch a₂(γ) of the pinned-endpoint minimizer to max (a_(*), a_(cross)) < a₂(γ) < a_(max) on γ_(cross) < γ < γ_(max) whenever the fiber meets both walls. At a = M/3, b_(cross)(M/3, M) = M joins smoothly to the two-point merger wall b = M (M/3 ≤ a < M/2). All identities, ordering inequalities, and negative controls are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-crossover-surface-quadratic-lower-boundary.pdf |  | `4fbc4229486cd183a81ceae2523fc5af1af647595e2592b66d826ff59b62cf93` | [Zenodo](https://zenodo.org/records/25774409/files/Jung_2026_exact-crossover-surface-quadratic-lower-boundary.pdf?download=1) |
| exact-crossover-surface-quadratic-lower-boundary-reproduction-1.0.4.zip |  | `10da4a375bf06fd321561774ec563ed0b61c59b1b41fa3a4df7eb4ca6cecffbd` | [Zenodo](https://zenodo.org/records/25774409/files/exact-crossover-surface-quadratic-lower-boundary-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_cross_bound.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_cross_bound.py` (-ISB, -ISBO): `SUMMARY=6/6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25774409](https://doi.org/10.5281/zenodo.25774409) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25772862](https://doi.org/10.5281/zenodo.25772862) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489837](https://doi.org/10.5281/zenodo.25489837) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466398](https://doi.org/10.5281/zenodo.25466398) |

## Cite

```bibtex
@misc{jung25466397,
  author = {Jung, Henry Chan},
  title = {Crossover-Surface Inversion and Fiber Ordering for Pinned-Endpoint Kurtosis Minimizers},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25774409}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
