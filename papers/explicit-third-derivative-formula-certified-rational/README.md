# Explicit Third-Derivative Formula and Certified Rational Enclosure of Boundary-Locking Curvature

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25773543](https://doi.org/10.5281/zenodo.25773543) · [All versions: 10.5281/zenodo.25493265](https://doi.org/10.5281/zenodo.25493265) · [Zenodo record](https://zenodo.org/records/25773543)

**Keywords:** stretched-exponential scaling, boundary-locking exponents, exact rational interval arithmetic, curvature enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work reduced global unimodality of the overshooting boundary-locking exponent γ_(over)(m) and uniqueness of the crossing m_(cross) ≈ 34.325 to a single sign change of L''(s) = (d^2)/(ds^2)γ_over(s^2) from positive to negative at s_min = m_min ≈ 8.414283, relying on finite-difference evaluations of L^(″)(s). We eliminate finite differences completely by deriving the exact closed-form triangular system for all partial derivatives of the defining equation f(m, θ) = mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 through third order. Because f is affine in q = (1 − θ)^(m), every pure θ-derivative collapses to a single factored expression, notably f_(θθ) = 2m + m(m + 1)(mθ − 1)r²q and f_(θθθ) = m(m² − 1)(2 − mθ)r³q with r = (1 − θ)⁻¹. Evaluating the resulting exact formulas for c^(‴)(m) and L''(√(m)) inside pure standard-library rational interval arithmetic (fractions.Fraction, zero floats) certifies c^(‴)(m) > 0 at every tested node, L''(√(m)) > 0 across m ∈ {2, 4, 9, 16, 25, 34, 50, 65, 70}, and L''(√(m)) < 0 across m ∈ {71, 75,100,144,225,400,484}. Combined with an exact rational continuity certification of L''(√(m)) on m ∈ [70, 71] (f_(θ) > 16.418 > 0 and c^(′)(m) > 0), an inflection point is rigorously trapped inside m ∈ (70, 71), with L''(√(70)) ∈ [+6.32, +6.33]× 10^-5 > 0 and L''(√(71)) ∈ [-1.54, -1.53]× 10^-5 < 0.

Open question. Extending the discrete certified node grid in Table (in the paper) to a continuous subinterval-cover proof certifying L^(″)(s) > 0 on [√(2), √(70)] and L^(″)(s) < 0 on [√(71), 22] unconditionally, and proving uniqueness of the inflection point both inside (√(70), √(71)) and for s > 22. Start here. Using Corollary (in the paper) and g^(″)(m) in (in the paper), extend verify_third_derivative_enclosure.py to enclose (d)/(dm)L''(√(m))=1m^2+6g'(m)+4mg''(m) over rational subintervals of [70, 71] to certify L^(‴)(s) < 0 there …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| explicit-third-derivative-formula-certified-rational-reproduction-1.0.9.zip |  | `fd5f7e5af4883dac8f1d7c4d61be9746eaa5bd6b0276e739843ace481d1d4209` | [Zenodo](https://zenodo.org/records/25773543/files/explicit-third-derivative-formula-certified-rational-reproduction-1.0.9.zip?download=1) |
| Jung_2026_explicit-third-derivative-formula-certified-rational.pdf |  | `4a24c2f8db96b56cdcce083aec3b353a45539930171241983463a6a96413df54` | [Zenodo](https://zenodo.org/records/25773543/files/Jung_2026_explicit-third-derivative-formula-certified-rational.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_third_derivative_enclosure.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `crosscheck_cppp.py` (-ISB, -ISBO): `MAX_DIFF=2.518e-25  MIN_DIFF=5.821e-29`
- `verify_third_derivative_enclosure.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25773543](https://doi.org/10.5281/zenodo.25773543) |
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25765473](https://doi.org/10.5281/zenodo.25765473) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25749956](https://doi.org/10.5281/zenodo.25749956) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25734482](https://doi.org/10.5281/zenodo.25734482) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25728269](https://doi.org/10.5281/zenodo.25728269) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25725131](https://doi.org/10.5281/zenodo.25725131) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25719207](https://doi.org/10.5281/zenodo.25719207) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677372](https://doi.org/10.5281/zenodo.25677372) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548970](https://doi.org/10.5281/zenodo.25548970) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25493266](https://doi.org/10.5281/zenodo.25493266) |

## Cite

```bibtex
@misc{jung25493265,
  author = {Jung, Henry Chan},
  title = {Explicit Third-Derivative Formula and Certified Rational Enclosure of Boundary-Locking Curvature},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25773543}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
