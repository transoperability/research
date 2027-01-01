# Explicit Third-Derivative Formula and Certified Rational Interval Enclosure of the Boundary-Locking Curvature

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25548970](https://doi.org/10.5281/zenodo.25548970) · [All versions: 10.5281/zenodo.25493265](https://doi.org/10.5281/zenodo.25493265) · [Zenodo record](https://zenodo.org/records/25548970)

**Keywords:** stretched-exponential scaling, boundary-locking exponents, exact rational interval arithmetic, curvature enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work reduced global unimodality of the overshooting boundary-locking exponent γ_(over)(m₀) and uniqueness of the crossing m_(cross) ≈ 34.325 to a single sign change of L''(s) = (d^2)/(ds^2)γ_over(s^2) from positive to negative at s_min = m_min ≈ 8.414283, relying on finite-difference evaluations of L^(″)(s). We eliminate finite differences completely by deriving the exact closed-form triangular system for all partial derivatives of the defining equation f(m, θ) = mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 through third order. Because f is affine in q = (1 − θ)^(m), every pure θ-derivative collapses to a single factored expression, notably f_(θθ) = 2m + m(m + 1)(mθ − 1)r²q and f_(θθθ) = m(m² − 1)(2 − mθ)r³q with r = (1 − θ)⁻¹. Evaluating the resulting exact formulas for c^(‴)(m) and L''(√(m)) inside pure standard-library rational interval arithmetic (fractions.Fraction, zero floats) certifies c^(‴)(m) > 0 at every tested node, L''(√(m)) > 0 across m ∈ {2, 4, 9, 16, 25, 34, 50, 65, 70}, and L''(√(m)) < 0 across m ∈ {71, 75,100,144,225,400,484}. In particular, an inflection point is rigorously trapped inside m ∈ (70, 71), with L''(√(70)) ∈ [+6.32, +6.33]× 10^-5 > 0 and L''(√(71)) ∈ [-1.54, -1.53]× 10^-5 < 0.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_explicit-third-derivative-formula-certified-rational.pdf](Jung_2026_explicit-third-derivative-formula-certified-rational.pdf) | 229,708 | `2f2ce12c95c03a3f4a6eb1c1f0af04931a50cec4f4cc866defd43a59a3d0ca4e` | [Zenodo](https://zenodo.org/records/25548970/files/Jung_2026_explicit-third-derivative-formula-certified-rational.pdf?download=1) |
| explicit-third-derivative-formula-certified-rational-reproduction-1.0.1.zip | 363,458 | `8d4c069920930185dc67527dfb63372aa857fdfd8bd56f42856c5989054152e2` | [Zenodo](https://zenodo.org/records/25548970/files/explicit-third-derivative-formula-certified-rational-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_third_derivative_enclosure.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_third_derivative_enclosure.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548970](https://doi.org/10.5281/zenodo.25548970) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25493266](https://doi.org/10.5281/zenodo.25493266) |

## Cite

```bibtex
@misc{jung25493265,
  author = {Jung, Henry Chan},
  title = {Explicit Third-Derivative Formula and Certified Rational Interval Enclosure of the Boundary-Locking Curvature},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25548970}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
