# Bounded-Support Mean–MAD–Variance Tail-Variance Share Envelopes: Exact Quadratic Certificates and the 27/19 Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25397746](https://doi.org/10.5281/zenodo.25397746) · [All versions: 10.5281/zenodo.25397745](https://doi.org/10.5281/zenodo.25397745) · [Zenodo record](https://zenodo.org/records/25397746)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, bounded-support mean–mad–variance tail-variance share envelopes, exact quadratic certificates

## Abstract

We determine exact closed-form rational lower and upper envelopes for the tail-variance contribution V_(≥ δ)(Y) = 𝔼[(Y − μ)²1_(|Y − μ| ≥ δ)] (equivalently, the core-variance retention V_(< δ)(Y) = σ² − V_(≥ δ)(Y)) over all distributions supported on [0, 1] with prescribed mean μ ∈ (0, 1/2], mean absolute deviation d = 𝔼[|Y − μ|], and variance v = σ² = 𝔼[(Y − μ)²]. For the lower envelope (Theorem 1), three support-aware convex quadratic certificates (c₃ > 0) and a reverse-Cantelli floor for d > δ govern the exact infimum, with sharpness attained by explicit 4-point rational distributions. For the upper envelope (Theorem 2), V_(≥ δ)(Y) ≤ v for δ ≤ μ while for μ < δ ≤ 1 − μ the tail variance is capped by the upward semivariance envelope min((1-μ)d)/(2), (v+√(v(v-d^2)))/(2). Finally, at (μ, d, σ², δ) = (1/2, 1/4, 1/12, 1/3), the MMV supremum places 100% of variance in the tail (1/12) whereas Uniform[0, 1] (the unique mode-1/2 unimodal law matching (μ, d, σ²)) carries only 19/324, yielding an exact 27/19 unimodal separation (Theorem 3). All certificates and extremal laws are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-mean-mad-variance-tail-reproduction-1.0.0.zip |  | `b9293607ec8676bc931c1ad69b4eab3425a1d3b426d64878b51fd74306670988` | [Zenodo](https://zenodo.org/records/25397746/files/bounded-support-mean-mad-variance-tail-reproduction-1.0.0.zip?download=1) |
| Jung_2026_bounded-support-mean-mad-variance-tail.pdf |  | `ada5bb4796e95b1dbb86116e738cf4ce9e26b6c5a0fa48171f2ba398d4449a2d` | [Zenodo](https://zenodo.org/records/25397746/files/Jung_2026_bounded-support-mean-mad-variance-tail.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper.tex`, `verify_mmv_tail_variance_share.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_tail_variance_share.py` (-ISB, -ISBO): `CASE1_INF_2_75 CASE2_INF_3_100 CASE3_INF_11_100 CASE4_UNIMODAL_SEP_27_19`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397746](https://doi.org/10.5281/zenodo.25397746) |

## Cite

```bibtex
@misc{jung25397745,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Tail-Variance Share Envelopes: Exact Quadratic Certificates and the 27/19 Unimodal Separation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25397746}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
