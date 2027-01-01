# Zero-Radical Rational Bounds for Bounded Fourth Central Moments and Kurtosis Under Fixed Mean Absolute Deviation and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25429947](https://doi.org/10.5281/zenodo.25429947) · [All versions: 10.5281/zenodo.25429946](https://doi.org/10.5281/zenodo.25429946) · [Zenodo record](https://zenodo.org/records/25429947)

**Keywords:** fourth central moment, kurtosis, mean absolute deviation, bounded support, Stieltjes dual, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a centered random variable Y ∈ [−L, R] (L, R > 0, L + R = 1) with fixed mean absolute deviation d = 𝔼|Y| and fixed variance v = 𝔼[Y²], we derive completely radical-free, pure-rational bounds for the fourth central moment 𝔼[Y⁴] and kurtosis κ = 𝔼[Y⁴]/v². First, splitting Y = Y₊ − Y₋ and applying the exact half-line Stieltjes lower bound 𝔼[Y_(±)⁴] ≥ 4(𝔼[Y_(±)²])³/d² yields the exact global minimum L_4(L,d,v) = _ ∈ P(L,d,v) E_[Y^4] = (4)/(d^2)((v-w^*)^3 + (w^*)^3), w^* = clamp ((v)/(2), v-(Rd)/(2), (Ld)/(2)),attained by the three-point law −2w^(*)/d, 0, 2(v − w^(*))/d. On the symmetric branch (v ≤ dmin (L, R)) this reduces to L₄ = v³/d², yielding κ ≥ v/d² ≥ 1; on the boundary-pinned branches it strictly exceeds v³/d². Second, setting M = max (L, R), the exact quartic-minus-quadratic majorant (M − |t|)(|t|−x)²(|t|+M + 2x) ≥ 0 has its optimal node at x^(*) = (Md − v)/(M − d), producing the universal rational upper boundU_4^sym(M,d,v) = (M^4(v-d^2) + (Md-v)^4/(M-d)^2)/(M^2 - 2Md + v). This bound is exact on every symmetric interval (L = R = 1/2, attained by {−1/2, −x^(*), +x^(*), +1/2}) and strictly improves the support-variance cap M²v across all 1,230/1,230 feasible grid points (maximum drop 224/225 = 99.56%). Pure-Fraction verification confirms 10/10 checks with zero radicals and zero floating-point literals, including 1,230/1,230 exact L₄ witnesses, 246/246 exact symmetric four-point U₄ witnesses, 503/503 pinned points strictly exceeding v³/d², and a peak kurtosis floor κ ≥ 6483/464 ≈ 13.97.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-radical-rational-bounds-bounded-fourth-reproduction-1.0.0.zip |  | `0ff4a46fc6bac3a60cd7668a79ced60d3ec5b5defb24fda7738d019cfe949738` | [Zenodo](https://zenodo.org/records/25429947/files/zero-radical-rational-bounds-bounded-fourth-reproduction-1.0.0.zip?download=1) |
| Jung_2026_zero-radical-rational-bounds-bounded-fourth.pdf |  | `a249f9796a33da0d9d258e32446de0f4f66a2d0a0999caab833c10f4f0f644c4` | [Zenodo](https://zenodo.org/records/25429947/files/Jung_2026_zero-radical-rational-bounds-bounded-fourth.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_kurtosis_stieltjes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_kurtosis_stieltjes.py` (-ISB, -ISBO): `PASSED=10 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25429947](https://doi.org/10.5281/zenodo.25429947) |

## Cite

```bibtex
@misc{jung25429946,
  author = {Jung, Henry Chan},
  title = {Zero-Radical Rational Bounds for Bounded Fourth Central Moments and Kurtosis Under Fixed Mean Absolute Deviation and Variance},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25429947}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
