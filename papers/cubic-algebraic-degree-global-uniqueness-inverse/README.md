# Cubic Algebraic Degree and Global Uniqueness of the Inverse Moment Map for Outer-Regime Kurtosis Minimizers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25466714](https://doi.org/10.5281/zenodo.25466714) · [All versions: 10.5281/zenodo.25466713](https://doi.org/10.5281/zenodo.25466713) · [Zenodo record](https://zenodo.org/records/25466714)

**Keywords:** kurtosis, skewness, mean absolute deviation, moment problem, inverse map, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The outer-regime global kurtosis minimizer family on ℝ for zero-mean laws with prescribed mean absolute deviation d = 𝔼[|X|], variance v = 𝔼[X²], and positive skewness S = γ/v^(3/2) (S² > 4(v − d²)/d²) is parameterized forwardly by Ψ(a, b, θ) = (d, v, γ) on 𝒟 = {(a, b, θ): 0 < a < b < 3a, θ ∈ (0, 1)}, with support {−a, b, x} where x = a(3a + b)/(b − a). Here we resolve the inverse problem: determining the exact algebraic degree and proving global uniqueness of Ψ⁻¹. Eliminating s₁ = b + x and s₂ = bx = a(s₁ + 3a) reduces the moment equations to two linear identities, v = s₁(d − a) + 2ad − 3a² and γ = s₁(v − ad) − 2a²d, and a single cubic equation P(a) = da³ − 3va² + (3dv − γ)a + (dγ − v²) = 0 on (d/2, d). Because P^(″)(t) = 6(dt − v) < 0 on [0, d], P is strictly concave there; furthermore, −P^(′)(a) is a strictly concave quadratic in d taking strictly positive endpoint values ab(b − a) > 0 and ax(x − a) > 0 at the two-point limits θ ∈ {0, 1}. Consequently P^(′)(a) < 0 everywhere on 𝒟, which forces a—and hence (b, x, p₁, p₂, p₃, θ)—to be globally unique. All identities, endpoint certificates, and exact round-trip inversions are verified in Python’s standard-library fractions.Fraction.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cubic-algebraic-degree-global-uniqueness-inverse.pdf |  | `9903481bd31b2d7aaf8a63aee9099075b0db671ffade0bf27029b97a1236e23b` | [Zenodo](https://zenodo.org/records/25466714/files/Jung_2026_cubic-algebraic-degree-global-uniqueness-inverse.pdf?download=1) |
| cubic-algebraic-degree-global-uniqueness-inverse-reproduction-1.0.0.zip |  | `d2193cf20d640a08241c7b201b8a668d320c0412628a49cd28c61fdb71a4b33b` | [Zenodo](https://zenodo.org/records/25466714/files/cubic-algebraic-degree-global-uniqueness-inverse-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_outer_inverse.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_outer_inverse.py` (-ISB, -ISBO): `SUMMARY=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466714](https://doi.org/10.5281/zenodo.25466714) |

## Cite

```bibtex
@misc{jung25466713,
  author = {Jung, Henry Chan},
  title = {Cubic Algebraic Degree and Global Uniqueness of the Inverse Moment Map for Outer-Regime Kurtosis Minimizers},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466714}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
