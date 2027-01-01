# Exact Primal Boundary and Analytic Hermite Proof for Asymmetric Three-Point Universal Maximizers Under Fixed Support, MAD, Variance, and Skewness

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25677578](https://doi.org/10.5281/zenodo.25677578) · [All versions: 10.5281/zenodo.25448035](https://doi.org/10.5281/zenodo.25448035) · [Zenodo record](https://zenodo.org/records/25677578)

**Keywords:** moment problem, mean absolute deviation, variance, skewness, universal maximizer, Hermite duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For zero-mean random variables Y on [−M, M] with fixed mean absolute deviation d = 𝔼[|Y|], variance v = 𝔼[Y²], and signed third moment γ = 𝔼[Y³], prior work established a skewness-insensitive four-point universal simultaneous maximizer on {−M, −c, c, M} across the convex-derivative cone 𝒢_(inc) = {g ∈ C²([0, M]): g^(″) strictly increasing} whenever |γ| ≤ γ_(crit)(M, d, v). We characterize completely when a strictly positive zero-mean law Y supported on {−a, x, M} (0 < a < x < M) maximizes every objective in 𝒢_(inc) (closed cone, g^(″) nondecreasing) over the fixed moment fiber 𝒫(M, d, v, γ). Setting D(M, a, x):= 2a² − M(x − a), we prove that the 5 × 5 piecewise-cubic Hermite dual determinant factors as det A(M, a, x) = 2(M − x)²(a + x)D(M, a, x), and that primal universal maximization holds if and only if D(M, a, x) ≥ 0. For D > 0, an explicit full-interval analytic Hermite certificate proves uniqueness across the strict cone 𝒢_(inc) (removing both the s = x gap and any finite-grid reliance). At D = 0, transferring the skewness majorant slack from the companion manuscript proves that the four-moment fiber is a singleton consisting solely of Y. For D < 0, an implicit-function perturbation against the smooth objective g(u) = u³ yields a feasible four-atom competitor strictly improving 𝔼[|Y|³] at every such triple, complemented by an exact rational four-atom competitor at (M,a,x)=(1,(3)/(10),(49)/(100)) with gain (124407)/(500000000)>0. All identities, full-branch certificates, and witnesses are verified in pure exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-algebraic-dual-criterion-asymmetric-three-reproduction-1.0.2.zip |  | `fd30db3c8d959a6c16b33132d6b3fa1d19debd9798f62784330a01930183800c` | [Zenodo](https://zenodo.org/records/25677578/files/exact-algebraic-dual-criterion-asymmetric-three-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-algebraic-dual-criterion-asymmetric-three.pdf |  | `ed4b25aca10987781a0ced39cd692e3f3109913f854fc99eaaacfe394b62cdce` | [Zenodo](https://zenodo.org/records/25677578/files/Jung_2026_exact-algebraic-dual-criterion-asymmetric-three.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_asym_max.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asym_max.py` (-ISB, -ISBO): `SUMMARY=9/9`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677578](https://doi.org/10.5281/zenodo.25677578) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25466596](https://doi.org/10.5281/zenodo.25466596) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25448036](https://doi.org/10.5281/zenodo.25448036) |

## Cite

```bibtex
@misc{jung25448035,
  author = {Jung, Henry Chan},
  title = {Exact Primal Boundary and Analytic Hermite Proof for Asymmetric Three-Point Universal Maximizers Under Fixed Support, MAD, Variance, and Skewness},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677578}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
