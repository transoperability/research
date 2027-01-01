# Global Bijection of the Outer-Regime Kurtosis Minimizer onto the Entire Positive-Skewness Moment Cone

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25466732](https://doi.org/10.5281/zenodo.25466732) · [All versions: 10.5281/zenodo.25466731](https://doi.org/10.5281/zenodo.25466731) · [Zenodo record](https://zenodo.org/records/25466732)

**Keywords:** kurtosis, skewness, mean absolute deviation, moment cone, global bijection, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For zero-mean real random variables with prescribed mean absolute deviation d = 𝔼[|X|] > 0, variance v = 𝔼[X²] > d², and positive skewness S = γ/v^(3/2) (γ = 𝔼[X³] > 0), the origin-atom law {−a, 0, x} attains the sharp global kurtosis minimum Kurt(X) ≥ v/d^2 + (3)/(4)S^2 precisely on the inner regime S² ≤ 4(v − d²)/d². Beyond that boundary, the piecewise-quartic outer-regime minimizer family Ψ(a, b, θ) = (d, v, γ) is defined on 𝒟 = {(a, b, θ): 0 < a < b < 3a, 0 < θ < 1} with support {−a, b, x}, x = a(3a + b)/(b − a), and weights p₂ = θa/(a + b), p₃ = (1 − θ)a/(a + x), p₁ = 1 − p₂ − p₃. Here we prove that Ψ: 𝒟 → 𝒞_(out) is a global bijection onto the entire open outer moment cone 𝒞_(out) = {(d, v, γ): d > 0, v > d², γ > 0, γ²d² > 4v³(v − d²)} with no interior folds, no missing regions, and no extra semialgebraic walls. On the two-point boundary γ_bdry = 2v^3/2√(v-d^2)/d, the lower atom a_bdry = (v - √(v(v-d^2)))/d ∈ (d/2, d) satisfies P(a_(bdry); γ_(bdry)) = 0 and Q₁(a_(bdry)) = 9a_(bdry)² − 8da_(bdry) + v ≥ 0. Raising γ > γ_(bdry) lifts P(a_(bdry); γ) = (d − a_(bdry))(γ − γ_(bdry)) > 0 while P(d; γ) = −(v − d²)(v + d²) < 0, trapping a unique root a ∈ (a_(bdry), d) that automatically satisfies s₁(a) > 6a, 0 < a < b < 3a < x, and p₂, p₃ > 0 via the exact identity (2a − d)²q(m) = 2a(da² − 2va + dv) < 0. All algebraic identities, boundary limits, and surjectivity brackets are certified in exact rational arithmetic using Python’s standard-library fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-bijection-outer-regime-kurtosis-minimizer-reproduction-1.0.0.zip |  | `1fb6be52dda61eea23a2cec8a1986af58088f3eb426054c1d3c45a6847a36e9e` | [Zenodo](https://zenodo.org/records/25466732/files/global-bijection-outer-regime-kurtosis-minimizer-reproduction-1.0.0.zip?download=1) |
| Jung_2026_global-bijection-outer-regime-kurtosis-minimizer.pdf |  | `e9acc7def2224f23d6ae82ec25fcb606edecc3eb18fb3ad8ef6c28ad7570bf40` | [Zenodo](https://zenodo.org/records/25466732/files/Jung_2026_global-bijection-outer-regime-kurtosis-minimizer.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_outer_bijection.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_outer_bijection.py` (-ISB, -ISBO): `SUMMARY=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466732](https://doi.org/10.5281/zenodo.25466732) |

## Cite

```bibtex
@misc{jung25466731,
  author = {Jung, Henry Chan},
  title = {Global Bijection of the Outer-Regime Kurtosis Minimizer onto the Entire Positive-Skewness Moment Cone},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466732}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
