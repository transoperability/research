# Exact Global Kurtosis Minimizers Beyond the Origin-Mass Boundary via Rational Quartic Duality on R

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25467105](https://doi.org/10.5281/zenodo.25467105) · [All versions: 10.5281/zenodo.25467104](https://doi.org/10.5281/zenodo.25467104) · [Zenodo record](https://zenodo.org/records/25467105)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, rational quartic duality, exact global kurtosis minimizers beyond the origin-mass boundary via rational quartic duality on r, moment problems, extremal distributions, exact rational certificates

## Abstract

For zero-mean real random variables with prescribed mean absolute deviation d = 𝔼[|X|] > 0, variance v = 𝔼[X²] > d², and skewness S = γ/v^(3/2) (γ = 𝔼[X³]), the origin-atom three-point law {−a, 0, x} attains the exact global kurtosis minimum Kurt(X) ≥ v/d^2 + (3)/(4)S^2 precisely on the inner regime S² ≤ 4(v − d²)/d². Here we resolve the outer regime S² > 4(v − d²)/d², where the origin weight becomes negative and the sharp minimizer splits off the origin onto {−a, b, x} with 0 < a < b < x. We show that the global piecewise-quartic duality condition reduces to a perfect square yielding the single rational relation bx = a(3a + b + x), or equivalently x = a(3a + b)/(b − a) for 0 < a < b < 3a. The resulting closed-form dual polynomial Φ₄(t) = α₀ + α₁t + β|t|+α₂t² + α₃t³ satisfies β = 2a(s₁ + 2a)² > 0 and α₁ = −2a²(s₁ + 4a) < 0 (s₁ = b + x), majorized strictly everywhere on ℝ by t⁴ with exact zero set {−a, b, x}. Every generated three-point law lies strictly in the outer regime S² > 4(v − d²)/d² and strictly improves Pearson’s classical bound 1 + S², merging continuously with the two-point boundary {−a, 3a} as b → 3a⁻. All identities, slack evaluations, and boundary limits are certified in exact rational arithmetic using Python’s standard-library fractions.Fraction.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-global-kurtosis-minimizers-beyond-origin-reproduction-1.0.0.zip |  | `0a722978b59ac74a7fcc01520559458dd70db7e08a3f3356032889e4cfe572d9` | [Zenodo](https://zenodo.org/records/25467105/files/exact-global-kurtosis-minimizers-beyond-origin-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-global-kurtosis-minimizers-beyond-origin.pdf |  | `cfa9e69da11bcf0ffb212f862f5d91d859ee73982a260bd45705ff4986fe93ee` | [Zenodo](https://zenodo.org/records/25467105/files/Jung_2026_exact-global-kurtosis-minimizers-beyond-origin.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_outer.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_outer.py` (-ISB, -ISBO): `SUMMARY=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467105](https://doi.org/10.5281/zenodo.25467105) |

## Cite

```bibtex
@misc{jung25467104,
  author = {Jung, Henry Chan},
  title = {Exact Global Kurtosis Minimizers Beyond the Origin-Mass Boundary via Rational Quartic Duality on R},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467105}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
