# Global Strict Convexity on Z>=2 and the Hyperbola (c-2)(d-2)=36 for Defect-Ratio Log-Convexity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25460795](https://doi.org/10.5281/zenodo.25460795) · [All versions: 10.5281/zenodo.25460794](https://doi.org/10.5281/zenodo.25460794) · [Zenodo record](https://zenodo.org/records/25460795)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, defect ratio convexity, unimodality, log-convexity, hyperbola classification, inclusion switching, exact rational arithmetic

## Abstract

For integers d ≥ 2 and a ≥ 2, let W(d, a) = C(a + d − 1, a) − d be the uniform blow-up defect weight, with consecutive ratio g_(k)(a) = W(k + 1, a)/W(k, a) and inclusion ratio f_(d, c)(a) = W(d, a)/W(c, a) (2 ≤ d < c). Recent work established that every normalized defect ratio R(a)=1+g_c(a)+∑_d=2^c-1α_d f_d,c(a) (α_(d) ≥ 0, c ≥ 3) is strictly convex and strictly unimodal on ℤ_(≥ 3) by proving log-concavity of g_(k) on ℤ_(≥ 3), while observing that log-concavity of g_(k) fails at a = 2 for 8 ≤ k ≤ 40. Here we resolve the a = 2 boundary completely in closed form, with zero case splits. Using the exact factorizations W(d,2)=(1)/(2)d(d-1), W(d,3)=(1)/(6)d(d-1)(d+4), and W(d,4)=(1)/(24)d(d-1)(d^2+7d+18), we prove that for all integers 2 ≤ d < c, Δ^2 f_d,c(2)=(d(d-1)(c-d)((c+4)(c-1-d)+12))/(c(c-1)(c+4)(c^2+7c+18))>0, Δ^2 g_c(2)=(2(c-2)(c+1))/((c-1)(c+4)(c^2+7c+18))>0 (c≥ 3).As a quadratic in d, the numerator of Δ²f_(d, c)(2) has exact discriminant (c − 8)² and roots d = c andd=c-1+{12}{c+4}, leaving a uniform positive cushion of at least 12 on all integer pairs 2 ≤ d ≤ c − 1. Consequently, every normalized defect ratio R(a) (α_(d) ≥ 0, c ≥ 3)—including both isolated degree-2 inclusion-switching ratios R₁^((h, c)) and R₂^((h, c))—is strictly convex and strictly unimodal on all of ℤ_(≥ 2). Finally, we prove the exact hyperbola lawf_d,c(2)f_d,c(4)-f_d,c(3)^2=(d^2(d-1)^2(c-d)(36-(c-2)(d-2)))/(c^2(c-1)^2(c+4)^2(c^2+7c+18)), showing that log-convexity of f_(d, c) at a = 2 has exactly four integer ties (d, c) ∈ {(3, 38), (4, 20), (5, 14), (6, 11)} and fails whenever (c − 2)(d − 2) > 36, while g_(k)(3)² − g_(k)(2)g_(k)(4) has sign 36 − (k − 1)(k − 2)—proving unconditionally that g_(k) is strictly log-concave at a = 2 iff 2 ≤ k ≤ 7 and fails for every integer k ≥ 8.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-strict-convexity-z-2-hyperbola-reproduction-1.0.0.zip |  | `07620bda231112ce22d00c95cc32f7d9f1221f5c64c8dee4c05f96a6b4cb9810` | [Zenodo](https://zenodo.org/records/25460795/files/global-strict-convexity-z-2-hyperbola-reproduction-1.0.0.zip?download=1) |
| Jung_2026_global-strict-convexity-z-2-hyperbola.pdf |  | `447d7fc299ae2c995ed67a08458242742cd319395a80bf9db72cf6404b37de67` | [Zenodo](https://zenodo.org/records/25460795/files/Jung_2026_global-strict-convexity-z-2-hyperbola.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h128.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h128.py` (-ISB, -ISBO): `[PASS] 14_monotone_lift_a2_to_a3: 414 ascending cases`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25460795](https://doi.org/10.5281/zenodo.25460795) |

## Cite

```bibtex
@misc{jung25460794,
  author = {Jung, Henry Chan},
  title = {Global Strict Convexity on Z>=2 and the Hyperbola (c-2)(d-2)=36 for Defect-Ratio Log-Convexity},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25460795}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
