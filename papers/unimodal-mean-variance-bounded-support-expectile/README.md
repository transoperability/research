# Worst-case expectiles of bounded unimodal distributions with mode at the mean

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25722857](https://doi.org/10.5281/zenodo.25722857) · [All versions: 10.5281/zenodo.25385516](https://doi.org/10.5281/zenodo.25385516) · [Zenodo record](https://zenodo.org/records/25722857)

**Keywords:** expectile envelope, Khinchine lifting, cubic-tangency inversion, unimodal mean-variance band, elicitability, B2AGI, Transoperability, Theory of Transoperability, ToT, unimodal mean--variance band

## Abstract

We determine the exact worst-case τ-expectile envelope sup_(X ∈ 𝒰(μ, σ²))e_(τ)(X) for distributions X supported on [0, 1] that are unimodal at their mean μ ∈ (0, 1) with variance σ² ∈ (0, μ(1 − μ)/3], for all τ ∈ (1/2, 1). By Khinchine’s representation X d= μ + U Z with U ∼ Unif[0, 1] independent of Z ∈ [−μ, 1 − μ] having 𝔼[Z] = 0 and Var(Z) = 3σ², the expectile fixed-point condition (2τ − 1)𝔼[(X − t)₊] = (1 − τ)(t − μ) reduces to inverting a three-regime two-point Khinchine stop-loss envelope. Specifically, for t = μ + k > μ, the stop-loss supremum is governed by: (i) a left-anchored quadratic law (z₁ = −μ, z₂ = 3σ²/μ) when g_(k)(V_(Z)/μ) ≥ 0, (ii) an interior cubic tangency z₂³ − 3kz₂² − 3σ²z₂ − 3σ²k = 0 with z₁ = z₂(3k − z₂)/(z₂ + k) when g_(k)(V_(Z)/μ) < 0 < g_(k)(1 − μ), or (iii) a right-anchored quadratic law (z₂ = 1 − μ, z₁ = −3σ²/(1 − μ)) when g_(k)(1 − μ) ≤ 0. We establish exact regime thresholds, derive a closed-form radical formula for the interior regime sup e_(τ) = μ + s(s² − V_(Z))/(3s² + V_(Z)) with s^2 = V_Z[ + √(12 - 3 - 8^2)]/(3(1-)), construct convex quadratic majorants in all three regimes with closed-form curvature verification, and prove strict tail-risk compression relative to the general bounded-support mean–variance expectile envelope. Building on the classical stop-loss problem with known range, mean, variance, and mode solved by De Vylder and Goovaerts (1983), we contribute the expectile fixed-point inversion, the closed-form interior radical solution, the explicit τ-regime window and outer-regime quadratics, and the quantitative compression ratio. Three exact rational witnesses (one per regime) and four negative controls are certified by a pure-rational verification script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unimodal-mean-variance-bounded-support-expectile-reproduction-1.0.7.zip |  | `21af0f734337bfee3c54fce309b22c251678ef907a9765f1c8a262621c24335a` | [Zenodo](https://zenodo.org/records/25722857/files/unimodal-mean-variance-bounded-support-expectile-reproduction-1.0.7.zip?download=1) |
| Jung_2026_unimodal-mean-variance-bounded-support-expectile.pdf |  | `cf664bc8d40e80d4a9096b040cfd76bc084afdf8df922cee87c44f000a591b11` | [Zenodo](https://zenodo.org/records/25722857/files/Jung_2026_unimodal-mean-variance-bounded-support-expectile.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL CHECKS PASSED: W1_EXP=3/5 W2_EXP=3/4_LT_73/90 W3_EXP=29/100 BIQUAD_RADICAL=OK RIGHT_RATIO=17/28 TAU_WINDOW_QUADS=OK `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25722857](https://doi.org/10.5281/zenodo.25722857) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25703361](https://doi.org/10.5281/zenodo.25703361) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25695871](https://doi.org/10.5281/zenodo.25695871) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25693592](https://doi.org/10.5281/zenodo.25693592) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25689561](https://doi.org/10.5281/zenodo.25689561) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25679355](https://doi.org/10.5281/zenodo.25679355) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25667470](https://doi.org/10.5281/zenodo.25667470) |

## Cite

```bibtex
@misc{jung25385516,
  author = {Jung, Henry Chan},
  title = {Worst-case expectiles of bounded unimodal distributions with mode at the mean},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25722857}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
