# Explicit Algebraic Inversion and Fold Bifurcation of the Pinned-Endpoint Kurtosis Minimizer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25491963](https://doi.org/10.5281/zenodo.25491963) · [All versions: 10.5281/zenodo.25466786](https://doi.org/10.5281/zenodo.25466786) · [Zenodo record](https://zenodo.org/records/25491963)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, fold bifurcation, algebraic inversion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On a compact symmetric interval [−M, M] (M > 0) with (d, v) in the (d, v)-image of ℬ_(M)^(max) (i.e., a_(max) < M/2 and a_(max)²(M + 2a_(max))/M < v < Ma_(max) inside d ∈ (0, M), v ∈ (d², Md)), the pinned-endpoint outer kurtosis minimizer μ^(⋆) = p₁δ_(−a) + p₂δ_(b) + p₃δ_(M) acts on the parameter domain 𝒟_(M)^(pin) = {(a, b, θ): 0 < a < M/2, b_(min)(a, M) < b < min (M, a(M + 3a)/(M − a)), 0 < θ < 1}, where b_(min)(a, M):= a + 2a²/M. Its lower boundary ℬ_(M)^(max) (b = b_(min)(a, M)) is the exact upper-skewness wall γ = γ_(max)(d, v; M) certified by limiting piecewise-cubic duality. Here we invert the forward moment map Ψ_(M)^(pin)(a, b, θ) = (d, v, γ) algebraically in closed form. First, on ℬ_(M)^(max), the moment system collapses to the exact quadratic equation Q_(max)(a):= (2M − d)a² + M(M − 2d)a + M(v − Md) = 0 with strictly positive discriminant Δ_(max)(d, v; M) = M(M³ + 4M²d − 8Mv + 4dv) > 0, yielding the unique positive root a_(max)(d, v; M) and the explicit algebraic wall γ_(max)(d, v; M) = [(M² + 2a_(max)²)v − Ma_(max)²(M + 2a_(max))]/M. Second, throughout 𝒟_(M)^(pin), eliminating θ and b yields the single cubic inversion polynomial R(a; d, v, γ, M) = 0, which satisfies the exact factorization identities R(a; d,v,γ_max(a,v,M), M) = (2a(Ma-v))/(M)Q_max(a) and _a R(a; d,v,γ_max(a,v,M), M) = (2(Ma-v))/(M)Q_max(a). Hence (a_(max), γ_(max)) is an exact double root (fold bifurcation) where the unique optimal 𝒟_(M)^(pin) root a₂ < a_(max) coalesces with its suboptimal wedge twin a₃ > a_(max) (a₃ < b₃ < b_(min)(a₃, M)). Given any root a, both b and θ are recovered rationally without radicals, and the optimal branch is uniquely selected by M(b − a) > 2a². All algebraic identities, rational test cases, fold conditions, and negative controls are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| explicit-algebraic-inversion-fold-bifurcation-pinned-reproduction-1.0.1.zip | 147,911 | `387c129c0e7b9775da7794aee6d2918e84e03def0ec9704fdacfef9c783a4903` | [Zenodo](https://zenodo.org/records/25491963/files/explicit-algebraic-inversion-fold-bifurcation-pinned-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_explicit-algebraic-inversion-fold-bifurcation-pinned.pdf](Jung_2026_explicit-algebraic-inversion-fold-bifurcation-pinned.pdf) | 122,959 | `8f6444f35a78c6238f0d2c2b2b21bb654e8cf318c7b1a73099cd27e96ff95d4d` | [Zenodo](https://zenodo.org/records/25491963/files/Jung_2026_explicit-algebraic-inversion-fold-bifurcation-pinned.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_fold_inv.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_fold_inv.py` (-ISB, -ISBO): `SUMMARY=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25491963](https://doi.org/10.5281/zenodo.25491963) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466787](https://doi.org/10.5281/zenodo.25466787) |

## Cite

```bibtex
@misc{jung25466786,
  author = {Jung, Henry Chan},
  title = {Explicit Algebraic Inversion and Fold Bifurcation of the Pinned-Endpoint Kurtosis Minimizer},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25491963}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
