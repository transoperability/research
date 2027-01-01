# Global Root Separation, Exact Pivot Invariance, and Monotone Branch Structure of the Pinned-Endpoint Kurtosis Minimizer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25466356](https://doi.org/10.5281/zenodo.25466356) · [All versions: 10.5281/zenodo.25466355](https://doi.org/10.5281/zenodo.25466355) · [Zenodo record](https://zenodo.org/records/25466356)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, intermediate value theorem, global root separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On a compact symmetric interval [−M, M] (M > 0) with prescribed mean absolute deviation d = 𝔼[|X|] ∈ (0, M) and variance v = 𝔼[X²] ∈ (d², Md), the pinned-endpoint kurtosis minimizer μ^(⋆) = p₁δ_(−a) + p₂δ_(b) + p₃δ_(M) is inverted by the single cubic polynomial R(a; d, v, γ, M):= −Md a³ + d(2v − M²)a² + [2M²v + Mdv − 2v² − (2M − d)γ]a − Md(Mv − γ) = 0. On the upper-skewness wall ℬ_(M)^(max) (b = b_(min)(a, M):= a + 2a²/M, 0 < a_(max) < M/2, 0 < θ < 1), a_(max) is an exact double root of R(a; d, v, γ_(max), M) = 0. Here we prove global real-rootedness, strict root interlacing, and branch monotonicity for every γ < γ_(max)(d, v; M) purely by the Intermediate Value Theorem—without cubic discriminants or small-gap asymptotics. The mechanism is the exact affine shift R(a; d, v, γ, M) = R(a; d, v, γ_(max), M) + (γ_(max) − γ)[(2M − d)a − Md] together with the γ-independent pivot a_(*):= Md/(2M − d), which satisfies 0 < a_(*) < a_(max) < M/2 and R(a_(*); d, v, γ, M) < 0 identically for all γ ∈ ℝ. By Vieta’s formula, the negative wall root satisfies a₁(γ_(max)) = 2v/M − M − 2a_(max) = −M − 2a_(max)θ(M − 2a_(max))(M + a_(max))/M² < −M, and ∂_(γ)R(a_(max)) = −a_(max)θ(M − 2a_(max)) < 0. Consequently, every γ < γ_(max)(d, v; M) admits exactly three distinct real roots ordered as a₁(γ) < a₁(γ_(max)) < −M < 0 < a_(*) < a₂(γ) < a_(max) < a₃(γ), with a₂ strictly increasing and a₃ strictly decreasing in γ. Above the wall (γ > γ_(max)), R(a) < 0 everywhere on [a_(*), ∞), ruling out any pinned-endpoint root there. All identities, sign brackets, and negative controls are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_global-root-separation-exact-pivot-invariance.pdf](Jung_2026_global-root-separation-exact-pivot-invariance.pdf) | 122,096 | `6f56d958ded0f379f07495b1cfc6250517f386d940c0ac4c208ec7698edc6bca` | [Zenodo](https://zenodo.org/records/25466356/files/Jung_2026_global-root-separation-exact-pivot-invariance.pdf?download=1) |
| global-root-separation-exact-pivot-invariance-reproduction-1.0.0.zip | 147,539 | `dfcd8b321a4a2f5dc5087722ce3f896a784ca89e7442cd99e7720d7a7405c625` | [Zenodo](https://zenodo.org/records/25466356/files/global-root-separation-exact-pivot-invariance-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_global_ivt.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_global_ivt.py` (-ISB, -ISBO): `SUMMARY=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466356](https://doi.org/10.5281/zenodo.25466356) |

## Cite

```bibtex
@misc{jung25466355,
  author = {Jung, Henry Chan},
  title = {Global Root Separation, Exact Pivot Invariance, and Monotone Branch Structure of the Pinned-Endpoint Kurtosis Minimizer},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466356}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
