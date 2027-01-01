# Exact Third Central Moment and Skewness Envelopes Under Fixed Mean-MAD-Variance on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25401390](https://doi.org/10.5281/zenodo.25401390) · [All versions: 10.5281/zenodo.25401389](https://doi.org/10.5281/zenodo.25401389) · [Zenodo record](https://zenodo.org/records/25401390)

**Keywords:** moment problem, mean absolute deviation, skewness, unimodality, dual certificate, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a Borel random variable Y ∈ [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = 𝔼[(Y − μ)²] > 0, we determine sharp upper and lower envelopes for the third central moment μ₃(Y) = 𝔼[(Y − μ)³] and hence for the skewness γ₁(Y) = μ₃(Y)/v^(3/2). Setting L = μ and R = 1 − μ, we construct an explicit piecewise-quadratic dual certificate Q(z) = a + bz + c|z|+ez² satisfying Q(z) ≥ z³ on (−∞, R]. Its cubic tangency condition factors exactly as (x₊ + x₋)(R(x₊ − x₋) − 2x₋²) = 0, giving x₊ = x₋ + 2x₋²/R and an exact quadratic recovery equation (2 − d/R)x₋² + (R − 2d)x₋ + (v − dR) = 0 for the unique interior three-point maximizer on {μ − x₋, μ + x₊, 1}. By reflection Y ↦ 1 − Y, the lower envelope follows identically. Under μ-unimodality via Khintchine’s representation Y = μ + UX (U ∼ Unif[0, 1] independent of X), moments rescale to (0, 2d, 3v) with μ_3(Y) = (1)/(4)E[X^3], yielding exact rational unimodal separation ratios of 95/39 at ((1)/(2), (2)/(19), (11)/(684)) and 727/463 at ((1)/(3), (4)/(23), (9)/(184)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-third-central-moment-skewness-envelopes-reproduction-1.0.0.zip |  | `f7df5e9ce0c9c13b294749b1e9d3064f1cfc75b274beef0b9b8d23b99fff0f4d` | [Zenodo](https://zenodo.org/records/25401390/files/exact-third-central-moment-skewness-envelopes-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-third-central-moment-skewness-envelopes.pdf |  | `38d034a31e48e2af7f0c42402413a8ca88c0d26ceb8400c49f944a2bca19aed6` | [Zenodo](https://zenodo.org/records/25401390/files/Jung_2026_exact-third-central-moment-skewness-envelopes.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_third_moment_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_third_moment_envelopes.py` (-ISB, -ISBO): `FINAL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25401390](https://doi.org/10.5281/zenodo.25401390) |

## Cite

```bibtex
@misc{jung25401389,
  author = {Jung, Henry Chan},
  title = {Exact Third Central Moment and Skewness Envelopes Under Fixed Mean-MAD-Variance on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25401390}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
