# Explicit Algebraic Inversion and Fold Bifurcation of the Pinned-Endpoint Kurtosis Minimizer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25774327](https://doi.org/10.5281/zenodo.25774327) · [All versions: 10.5281/zenodo.25466786](https://doi.org/10.5281/zenodo.25466786) · [Zenodo record](https://zenodo.org/records/25774327)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, fold bifurcation, algebraic inversion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On a compact symmetric interval [−M, M] (M > 0) with (d, v) in the (d, v)-image of ℬ_(M)^(max) (i.e., a_(max) < M/2 and a_(max)²(M + 2a_(max))/M < v < Ma_(max) inside d ∈ (0, M), v ∈ (d², Md)), assuming the kurtosis optimality of μ^(⋆) = p₁δ_(−a) + p₂δ_(b) + p₃δ_(M) proved in companion manuscripts, we study its parameter domain 𝒟_(M)^(pin) = {(a, b, θ): 0 < a < M/2, b_(min)(a, M) < b < min (M, a(M + 3a)/(M − a)), 0 < θ < 1}, where b_(min)(a, M):= a + 2a²/M. Its lower boundary ℬ_(M)^(max) (b = b_(min)(a, M)) is the exact upper-skewness wall γ = γ_(max)(d, v; M) certified by limiting piecewise-cubic duality. Here we invert the forward moment map Ψ_(M)^(pin)(a, b, θ) = (d, v, γ) algebraically in closed form. First, on ℬ_(M)^(max), the moment system collapses to the exact quadratic equation Q_(max)(a):= (2M − d)a² + M(M − 2d)a + M(v − Md) = 0 with strictly positive discriminant Δ_(max)(d, v; M) = M(M³ + 4M²d − 8Mv + 4dv) > 0, yielding the unique positive root a_(max)(d, v; M) and the explicit algebraic wall γ_(max)(d, v; M) = [(M² + 2a_(max)²)v − Ma_(max)²(M + 2a_(max))]/M. Second, throughout 𝒟_(M)^(pin), eliminating θ and b yields the single cubic inversion polynomial R(a; d, v, γ, M) = 0, which satisfies the exact factorization identities R(a; d,v,γ_max(a,v,M), M) = (2a(Ma-v))/(M)Q_max(a) and _a R(a; d,v,γ_max(a,v,M), M) = (2(Ma-v))/(M)Q_max(a). Hence (a_(max), γ_(max)) is an exact double root (fold bifurcation) where the unique optimal 𝒟_(M)^(pin) root a₂ < a_(max) coalesces with its suboptimal wedge twin a₃ > a_(max) (a₃ < b₃ < b_(min)(a₃, M)). Given any root a, both b and θ are recovered rationally without radicals, and the optimal branch is uniquely selected by M(b − a) > 2a². All algebraic identities, rational test cases, fold conditions, and negative controls are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| explicit-algebraic-inversion-fold-bifurcation-pinned-reproduction-1.0.3.zip |  | `eb35429d665d89aa3a26735a258c893efbe5cd50f6e76a09594f4e9387eebd58` | [Zenodo](https://zenodo.org/records/25774327/files/explicit-algebraic-inversion-fold-bifurcation-pinned-reproduction-1.0.3.zip?download=1) |
| Jung_2026_explicit-algebraic-inversion-fold-bifurcation-pinned.pdf |  | `57df753e755977740969c7d8e8dbd9c77bcad60d6a61df39e4b42a082d9140a7` | [Zenodo](https://zenodo.org/records/25774327/files/Jung_2026_explicit-algebraic-inversion-fold-bifurcation-pinned.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_fold_inv.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_fold_inv.py` (-ISB, -ISBO): `SUMMARY=6/6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25774327](https://doi.org/10.5281/zenodo.25774327) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25768900](https://doi.org/10.5281/zenodo.25768900) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25491963](https://doi.org/10.5281/zenodo.25491963) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466787](https://doi.org/10.5281/zenodo.25466787) |

## Cite

```bibtex
@misc{jung25466786,
  author = {Jung, Henry Chan},
  title = {Explicit Algebraic Inversion and Fold Bifurcation of the Pinned-Endpoint Kurtosis Minimizer},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25774327}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
