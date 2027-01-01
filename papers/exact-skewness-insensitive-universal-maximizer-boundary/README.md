# Exact Skewness-Insensitive Universal Maximizer and Boundary Failure of Minimum Universality Under Fixed Support, Mean Absolute Deviation, and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25460657](https://doi.org/10.5281/zenodo.25460657) · [All versions: 10.5281/zenodo.25460656](https://doi.org/10.5281/zenodo.25460656) · [Zenodo record](https://zenodo.org/records/25460657)

**Keywords:** moment problem, mean absolute deviation, variance, skewness, universal extremizer, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For zero-mean random variables Y supported on [−M, M] with fixed mean absolute deviation d = 𝔼[|Y|], variance v = 𝔼[Y²], and third moment (unnormalized skewness) γ = 𝔼[Y³], prior work established an interior three-point universal simultaneous minimizer Y_(*)^(γ) over the third-order cone 𝒢_(conv2) whenever 4d²v³ ≤ 4v⁴ − d²γ² (equivalently |γ|≤γ_0:=(2v)/(d)√(v(v-d^2))). This note resolves the complementary maximization and boundary questions. First, defining c:= (Md − v)/(M − d), q₁:= (v − d²)/(M² − 2Md + v), q₂:= 1 − q₁, and γ_(crit):= min (M(M² − c²)q₁, c(M² − c²)q₂), we prove that for every |γ| ≤ γ_(crit) the unique four-point law Y_(max)^(γ) on {−M, −c, c, M} simultaneously maximizes 𝔼[g(|Y|)] across the entire convex-derivative cone 𝒢_(inc):= {g ∈ C²([0, M]): g^(″) strictly increasing}, with sharp value q₁g(M) + q₂g(c) completely independent of γ. Second, we prove via an explicit exact rational witness at (M,d,v,γ)=(3,(144)/(143),(3)/(2),(11)/(4))—certified by a factored piecewise-cubic dual ψ₃(t) ≤ |t|³ and a strictly better feasible law Y_(B) for u⁴—that minimum universality collapses even on {u³, u⁴} ⊂ 𝒢_(conv2) once |γ| > γ₀, while γ < γ_(crit) keeps the universal maximizer active (a strict one-sided universality window).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-skewness-insensitive-universal-maximizer-boundary-reproduction-1.0.0.zip | 175,029 | `4c05bac868f6fba6d21927cd25469d283916a0cb53a2b43b75ca378715c310d5` | [Zenodo](https://zenodo.org/records/25460657/files/exact-skewness-insensitive-universal-maximizer-boundary-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-skewness-insensitive-universal-maximizer-boundary.pdf](Jung_2026_exact-skewness-insensitive-universal-maximizer-boundary.pdf) | 137,552 | `8781baffe414dcf15bab3fc07cf0a97c52cf7a1f33516d668dc51be59e53caac` | [Zenodo](https://zenodo.org/records/25460657/files/Jung_2026_exact-skewness-insensitive-universal-maximizer-boundary.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_skew_boundary.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_skew_boundary.py` (-ISB, -ISBO): `SUMMARY=10/10`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25460657](https://doi.org/10.5281/zenodo.25460657) |

## Cite

```bibtex
@misc{jung25460656,
  author = {Jung, Henry Chan},
  title = {Exact Skewness-Insensitive Universal Maximizer and Boundary Failure of Minimum Universality Under Fixed Support, Mean Absolute Deviation, and Variance},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25460657}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
