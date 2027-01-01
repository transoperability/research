# Limiting Cubic Duality and the Exact Upper-Skewness Wall of the Pinned-Endpoint Kurtosis Minimizer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25466768](https://doi.org/10.5281/zenodo.25466768) · [All versions: 10.5281/zenodo.25466767](https://doi.org/10.5281/zenodo.25466767) · [Zenodo record](https://zenodo.org/records/25466768)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, cubic duality, upper skewness bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On a compact symmetric interval [−M, M] (M > 0) with prescribed mean absolute deviation d = 𝔼[|X|] and variance v = 𝔼[X²] (d² < v < Md), the pinned-endpoint outer kurtosis minimizer μ^(⋆) = p₁δ_(−a) + p₂δ_(b) + p₃δ_(M) is globally optimal on the parameter domain 𝒟_(M)^(pin) = {(a, b, θ): 0 < a < M/2, b_(min)(a, M) < b < min (M, a(M + 3a)/(M − a)), 0 < θ < 1}, where b_(min)(a, M):= a + 2a²/M. Its piecewise-quartic slack S₊(u) = (u − b)²(u − M)(u − r), S₋(u) = (u + a)²(u² + αu + β) has fourth root r(a, b, M) = a²(2M + b + 3a)/(M(b − a) − 2a²) > M. Here we identify the exact geometric meaning of the lower boundary b = b_(min)(a, M) where r → +∞. Dividing S_(±)(u) by r and letting b ↓ b_(min)(a, M) yields the exact piecewise-cubic slack C₊(u) = (M − u)(u − b)² on [0, M] and C₋(u) = (u + a)²(Mb²/a² − u) on [−M, 0], whose u²-matching condition is precisely M(b − a) = 2a². Consequently, every law on ℬ_(M)^(max) = {(a, b_(min)(a, M), θ): 0 < a < M/2, 0 < θ < 1} uniquely maximizes the third moment γ = 𝔼[X³] over all zero-mean laws on [−M, M] sharing (d, v). We also prove that for a < b < b_(min)(a, M), the cubic u²-gap equals (a + b)[2a² − M(b − a)]/a² > 0 and the quartic slack satisfies r < 0, S₊(0) < 0, explaining why that parameter wedge is strictly suboptimal rather than a new active-atom regime. Finally, on the upper merger boundary b = M (M/3 ≤ a < M/2), the law collapses identically to the two-point boundary {−a, M} with v = aM and γ²d² = 4v³(v − d²). All algebraic identities, limit checks, defect formulas, and negative controls are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| limiting-cubic-duality-exact-upper-skewness-reproduction-1.0.0.zip |  | `99bb5980465358a37deaa51cbc2321dec435161307994cb32fddf22eb6b1feea` | [Zenodo](https://zenodo.org/records/25466768/files/limiting-cubic-duality-exact-upper-skewness-reproduction-1.0.0.zip?download=1) |
| Jung_2026_limiting-cubic-duality-exact-upper-skewness.pdf |  | `969de7884955439be9d3b6f371db3f2b75d2a3f3891c748f0ca4806af6c9d963` | [Zenodo](https://zenodo.org/records/25466768/files/Jung_2026_limiting-cubic-duality-exact-upper-skewness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_gmax_cubic.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_gmax_cubic.py` (-ISB, -ISBO): `SUMMARY=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466768](https://doi.org/10.5281/zenodo.25466768) |

## Cite

```bibtex
@misc{jung25466767,
  author = {Jung, Henry Chan},
  title = {Limiting Cubic Duality and the Exact Upper-Skewness Wall of the Pinned-Endpoint Kurtosis Minimizer},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466768}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
