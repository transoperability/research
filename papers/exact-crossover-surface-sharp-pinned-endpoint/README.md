# Crossover Surfaces and Pinned-Endpoint Duality for Compact-Support Kurtosis Minimizers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25707219](https://doi.org/10.5281/zenodo.25707219) · [All versions: 10.5281/zenodo.25466744](https://doi.org/10.5281/zenodo.25466744) · [Zenodo record](https://zenodo.org/records/25707219)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, duality, crossover surface, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On the full real line ℝ, the outer-regime kurtosis minimizer family {−a, b, x} with x = a(3a + b)/(b − a) maps bijectively onto the open positive-skewness outer moment cone 𝒞_(out) = {(d, v, γ): d > 0, v > d², γ > 0, γ²d² > 4v³(v − d²)} for fixed mean absolute deviation d = 𝔼[|X|], variance v = 𝔼[X²], and third moment γ = 𝔼[X³]. When the random variable is additionally restricted to a compact symmetric interval [−M, M] (v < Md), the rightmost atom x cannot exceed M. Here we solve the crossover and pinned-endpoint duality problem exactly. First, on the part of the surface lying in 𝒞_(out) (the complementary part is excluded by the converse negative control in Section 3), we prove that the cubic cancellation at x = M collapses the crossover condition to the explicit quadratic K(a):= (3M − d)a² + (M² − 2Md − v)a + M(v − Md) = 0, which admits a unique root a_(M)(d, v) ∈ (0, d) and yields the closed-form crossover surface γ_(cross)(d, v; M) = (v² − 3dva_(M) + 3va_(M)² − da_(M)³)/(d − a_(M)), where a_(M) < M/3 ⇔ 3v + 3M² > 8Md keeps the intermediate atom inside the active three-point region (b < M and b < 3a_(M)). Second, when x is pinned at M, we prove that every three-point law μ^(⋆) = p₁δ_(−a) + p₂δ_(b) + p₃δ_(M) on 𝒟_(M)^(pin) = {(a, b, θ): 0 < a < M/2, a + 2a²/M < b < min (M, a(M + 3a)/(M − a)), 0 < θ < 1} is the unique global kurtosis minimizer on [−M, M], certified by the piecewise-quartic slack S₊(u) = (u − b)²(u − M)(u − r) and S₋(u) = (u + a)²(u² + αu + β) with closed-form fourth root r(a, b, M) = a²(2M + b + 3a)/(M(b − a) − 2a²) > M and exact factorization r − M = (M + a)[a(3a + b) − M(b − a)]/[M(b − a) − 2a²]. Third, we show that for a < b < a + 2a²/M, the matched root satisfies r < 0 and the slack turns strictly negative at the origin (S₊(0) = b²Mr < 0), terminating the pinned three-point certificate. All identities, witnesses, and negative controls are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

Open question. The exact global kurtosis minimizer in the slack-failure wedge a < b < a + 2a²/M (where an origin atom 0 or left endpoint −M becomes active) and global bijectivity of the forward moment map on 𝒟_(M)^(pin) onto the region between γ_(cross) and b = b_(min) remain open. Start here. Begin with the boundary point F1 (a = 1, b = 3/2, M = 2, θ = 1/2) in verify_kurt_pinned_crossover.py and test inserting an atom at u = 0 with exact rational coefficients.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-crossover-surface-sharp-pinned-endpoint.pdf |  | `583e2b4cf4a612e4d0fe3f6a5332126a9a5e91655b073c866d9202c9a9186e30` | [Zenodo](https://zenodo.org/records/25707219/files/Jung_2026_exact-crossover-surface-sharp-pinned-endpoint.pdf?download=1) |
| exact-crossover-surface-sharp-pinned-endpoint-reproduction-1.0.4.zip |  | `ac735d348013e2692e9c1afddfa41d293666d7de7299e6569f6ecbcf69bc276e` | [Zenodo](https://zenodo.org/records/25707219/files/exact-crossover-surface-sharp-pinned-endpoint-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_pinned_crossover.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_pinned_crossover.py` (-ISB, -ISBO): `SUMMARY=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25707219](https://doi.org/10.5281/zenodo.25707219) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25649129](https://doi.org/10.5281/zenodo.25649129) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552844](https://doi.org/10.5281/zenodo.25552844) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25501556](https://doi.org/10.5281/zenodo.25501556) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466745](https://doi.org/10.5281/zenodo.25466745) |

## Cite

```bibtex
@misc{jung25466744,
  author = {Jung, Henry Chan},
  title = {Crossover Surfaces and Pinned-Endpoint Duality for Compact-Support Kurtosis Minimizers},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25707219}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
