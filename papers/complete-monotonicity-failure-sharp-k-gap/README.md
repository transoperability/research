# Complete-Monotonicity Failure and Sharp k-Gap Curvature Thresholds for Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25795404](https://doi.org/10.5281/zenodo.25795404) · [All versions: 10.5281/zenodo.25461831](https://doi.org/10.5281/zenodo.25461831) · [Zenodo record](https://zenodo.org/records/25795404)

**Keywords:** complete monotonicity, Hausdorff moment criterion, blow-up defect ratios, forward differences, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and a ≥ 2, define the defect multiplicity W(d, a) = C(d + a − 1, a) − d, the defect ratios f_(d, c)(a) = W(d, a)/W(c, a) and g_(c)(a) = W(c + 1, a)/W(c, a), and the normalized reciprocal h_(c)(a) = (a − 1)/W(c, a). This note resolves two structural questions on higher-order forward differences of these ratios in the parameter a. First, we establish a sharp dichotomy for complete monotonicity of h_(c)(a) (and hence of the higher differences Δ^(m)g_(c)(a) for m ≥ 2): for c = 3, h₃(a) = 2/(a + 4) is strictly completely monotone with (-1)^mΔ^m h_3(a)=2m!/_j=0^m(a+4+j)>0 for all m ≥ 0 and a ≥ 2; for c = 4, h₄(a) = 6/((a + 7/2)² + 23/4) fails complete monotonicity at every a ≥ 2 by Hausdorff’s moment criterion, with exact minimal witness (−1)¹⁴Δ¹⁴h₄(2) = −213619175/153923114999952 < 0. Exact minimal failure orders m^(*)(c) are computed for 4 ≤ c ≤ 12, dropping from 14 to 10 (6 ≤ c ≤ 9) and rising to 11 (10 ≤ c ≤ 12), yet m^(*)(c) → ∞ as c → ∞ (in the extended sense, with m^(*)(c) = ∞ if there is no failure at a = 2) and m^*(4,a)/a→ e^2π/√(23)-1≈ 2.7067. Second, for third-order differences at a = 2, we prove that the critical weight α = 1/k is both necessary (asymptotically as c → ∞) and sufficient (for all finite c ≥ k + 2) for Δ³(g_(c) + αf_(c − k, c))(2) < 0 to hold uniformly in c. The finite-c proof reduces to a bivariate integer polynomial P(k, c) of bidegree (5, 5) with 26 nonzero terms whose unimodular shift P(v + 1, u + v + 3) has all 37 coefficients strictly positive and constant term P(1, 3) = 5760. At the critical weight α = 1/k, the c⁻² leading term cancels identically and c^3Δ^3(g_c+(1)/(k)f_c-k,c)(2)→ -(k+1)(k+4). All identities and exact rational witnesses are verified by a standalone pure-standard-library script using exact integer and rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_complete-monotonicity-failure-sharp-k-gap.pdf |  | `d4602a42f1a146c4d5e238c375d8610f76c09add787076932d52fe0a0ed65323` | [Zenodo](https://zenodo.org/records/25795404/files/Jung_2026_complete-monotonicity-failure-sharp-k-gap.pdf?download=1) |
| complete-monotonicity-failure-sharp-k-gap-reproduction-1.0.3.zip |  | `6a77191436af34a03abe06a983d07468ab9b2066eab62f4165db3ec0bfa1fa24` | [Zenodo](https://zenodo.org/records/25795404/files/complete-monotonicity-failure-sharp-k-gap-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h130.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h130.py` (-ISB, -ISBO): `SUMMARY: 14/14 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25795404](https://doi.org/10.5281/zenodo.25795404) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25788612](https://doi.org/10.5281/zenodo.25788612) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25484325](https://doi.org/10.5281/zenodo.25484325) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25461832](https://doi.org/10.5281/zenodo.25461832) |

## Cite

```bibtex
@misc{jung25461831,
  author = {Jung, Henry Chan},
  title = {Complete-Monotonicity Failure and Sharp k-Gap Curvature Thresholds for Blow-Up Defect Ratios},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25795404}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
