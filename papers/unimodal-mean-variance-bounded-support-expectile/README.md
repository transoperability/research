# Unimodal Mean–Variance Bounded-Support Expectile Envelopes: Khinchine Lifting, Cubic-Tangency Three-Regime Inversion, and General-Law Compression

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-18 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25385517](https://doi.org/10.5281/zenodo.25385517) · [All versions: 10.5281/zenodo.25385516](https://doi.org/10.5281/zenodo.25385516) · [Zenodo record](https://zenodo.org/records/25385517)

**Keywords:** expectile envelope, Khinchine lifting, cubic-tangency inversion, unimodal mean-variance band, elicitability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact worst-case τ-expectile envelope sup_(X ∈ 𝒰(μ, σ²))e_(τ)(X) for distributions X supported on [0, 1] that are unimodal at their mean μ ∈ (0, 1) with variance σ² ∈ (0, μ(1 − μ)/3], for all τ ∈ (1/2, 1). By Khinchine’s representation X d= μ + U Z with U ∼ Unif[0, 1] independent of Z ∈ [−μ, 1 − μ] having [Z]=0 and (Z) = 3σ^2, the expectile fixed-point condition (2 - 1)[(X-t)_+] = (1-)(t-μ) reduces to inverting a three-regime two-point Khinchine stop-loss envelope. Specifically, for t = μ + k > μ, the stop-loss supremum is governed by: (i) an interior cubic tangency z₂³ − 3kz₂² − 3σ²z₂ − 3σ²k = 0 with z₁ = z₂(3k − z₂)/(z₂ + k), (ii) a left-anchored quadratic law (z₁ = −μ, z₂ = 3σ²/μ), or (iii) a right-anchored quadratic law (z₂ = 1 − μ, z₁ = −3σ²/(1 − μ)). We establish exact regime thresholds and prove strict tail-risk compression relative to the general bounded-support mean–variance expectile envelope. Three exact rational witnesses (one per regime) and three negative controls are certified by a pure-rational verification script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unimodal-mean-variance-bounded-support-expectile-reproduction-1.0.0.zip | 97,586 | `2cf170f4ed472247adaad446ff43db12c936547f93773709ef0c94df0b26fb51` | [Zenodo](https://zenodo.org/records/25385517/files/unimodal-mean-variance-bounded-support-expectile-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_unimodal-mean-variance-bounded-support-expectile.pdf](Jung_2026_unimodal-mean-variance-bounded-support-expectile.pdf) | 91,892 | `26661f2339d5fe69b180370e27ba538f1259bbceb77e76e23b464b7db679de09` | [Zenodo](https://zenodo.org/records/25385517/files/Jung_2026_unimodal-mean-variance-bounded-support-expectile.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL CHECKS PASSED: W1_EXP=3/5 W2_EXP=3/4_LT_73/90 W3_EXP=9/20 NC1_NC2_NC3=OK`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25385517](https://doi.org/10.5281/zenodo.25385517) |

## Cite

```bibtex
@misc{jung25385516,
  author = {Jung, Henry Chan},
  title = {Unimodal Mean–Variance Bounded-Support Expectile Envelopes: Khinchine Lifting, Cubic-Tangency Three-Regime Inversion, and General-Law Compression},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25385517}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
