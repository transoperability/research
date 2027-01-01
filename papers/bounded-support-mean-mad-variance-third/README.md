# Bounded-Support Mean–MAD–Variance Third Central Moment Envelopes: Exact Quadratic Certificates, Support Clipping, and the 8× Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25452913](https://doi.org/10.5281/zenodo.25452913) · [All versions: 10.5281/zenodo.25452912](https://doi.org/10.5281/zenodo.25452912) · [Zenodo record](https://zenodo.org/records/25452913)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, bounded-support mean–mad–variance third central moment envelopes, exact quadratic certificates, support clipping

## Abstract

Given a random variable Y ∈ [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|], and variance v = 𝔼[(Y − μ)²], we determine the sharp upper and lower envelopes of the third central moment μ₃(Y) = 𝔼[(Y − μ)³] (and hence standardized skewness γ₁(Y) = μ₃(Y)/v^(3/2)). Using piecewise-quadratic dual certificates Q(z) = a + bz + c|z|+ez² on [−L, R] with L = μ and R = 1 − μ, we obtain exact closed-form rational bounds across three extremal support regimes: two-point endpoint laws {−x₋, R}, three-point zero-atom laws {−x₋, 0, R}, and three-point positive-split laws {−x₋, x₊, R} with x₊ = x₋(R + 2x₋)/R. By reflection Y ↦ 1 − Y, the lower envelope satisfies inf μ₃(Y) = −sup μ₃(1 − Y), which can enforce a strictly positive skewness floor (inf μ₃ = 1/128 > 0 at ((1)/(3),(1)/(4),(3)/(32))). For μ-unimodal distributions on [0, 1], Khintchine’s representation Y = μ + UX rescales the moment triple to (0, 2d, 3v) with μ_3(Y) = (1)/(4)E[X^3], yielding an exact 8× unimodal separation (3/128 vs. 3/1024) at ((1)/(2),(1)/(5),(1)/(16)) and complete unimodal collapse (μ₃ ≡ 0 vs. ±1/36) at ((1)/(2),(1)/(4),(1)/(12)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-mean-mad-variance-third-reproduction-1.0.0.zip |  | `663ce20400f785465b858a0021eae65448a1c690b8cf9a33b31e7f2f953d2843` | [Zenodo](https://zenodo.org/records/25452913/files/bounded-support-mean-mad-variance-third-reproduction-1.0.0.zip?download=1) |
| Jung_2026_bounded-support-mean-mad-variance-third.pdf |  | `af3072382366122a3d6180c926d6cd5bddbaff350f89fa716ec8c9f09d3d53c3` | [Zenodo](https://zenodo.org/records/25452913/files/Jung_2026_bounded-support-mean-mad-variance-third.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper.tex`, `verify_mmv_third_moment_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_third_moment_envelopes.py` (-ISB, -ISBO): `CASE4_INF_1_128 CASE4_SUP_49_1152`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25452913](https://doi.org/10.5281/zenodo.25452913) |

## Cite

```bibtex
@misc{jung25452912,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Third Central Moment Envelopes: Exact Quadratic Certificates, Support Clipping, and the 8× Unimodal Separation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25452913}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
