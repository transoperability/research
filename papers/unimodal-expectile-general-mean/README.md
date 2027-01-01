# Unimodal Bounded-Support Expectile Envelopes with Fixed Mode and General Mean

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-23 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25546615](https://doi.org/10.5281/zenodo.25546615) · [All versions: 10.5281/zenodo.25316424](https://doi.org/10.5281/zenodo.25316424) · [Zenodo record](https://zenodo.org/records/25546615)

**Keywords:** Expectiles, Unimodal distributions, Moment envelopes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We derive exact upper expectile envelopes E_(max)(τ), τ ∈ (1/2, 1), and by reflection lower envelopes E_(min)(τ), τ ∈ (0, 1/2), over 𝒰_([0, 1])(m₀, μ, σ²) of unimodal probability distributions on [0, 1] with fixed mode m₀ ∈ [0, 1], general mean μ, and variance σ² in the non-degenerate case v_(T) > 0: all branches where the envelope lies above the (possibly reflected) mode, and the interior regime where it lies below. Using the asymmetric least-squares identity E[(X - x)_+] = (1-)/(2-1)(x - μ) for τ ∈ (1/2, 1) and Khintchine’s representation X d= m_0 + U(T - m_0), we reduce the upper expectile bound to a fixed-point intersection for the stop-loss envelope Φ_(max)(x):= sup 𝔼[(X − x)₊]. In sharp contrast to the four-branch CVaR and five-branch VaR envelopes, the stop-loss kernels ψ_(x)(t) (for x > m₀) and ψ_(x)^(<)(t) (for x < m₀) are convex on [0, 1] (strictly on their active intervals), so each extremal value is certified by an explicit convex quadratic majorant and no separate concave-majorant formula is needed: above the mode, Φ_(max)(x) has three branches: {a, b} (interior), {0, b₀} (boundary), and {a₁, 1} (tail, x ≥ x_(*)). Below the mode (μ < x < m₀), in the interior regime, it is governed by the complementary convex majorant {a, b} with a < x < m₀ < b. Reflection X ↦ 1 − X yields E_(min)(τ; m₀, μ, σ²) = 1 − E_(max)(1 − τ; 1 − m₀, 1 − μ, σ²). At m₀ = μ = 1/2, the asymmetric unimodal stop-loss bound strictly exceeds the symmetric unimodal bound (1/52 versus 1/72 at σ² = 1/27, x = 3/4), giving E_(max)(14/15) = 3/4 > E_(max)^(sym)(14/15). All branches, duality identities, and negative controls are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unimodal-expectile-general-mean-reproduction-1.0.3.zip | 104,200 | `ba253547b8962a9cd304318036298a84dac33a8d9b250cdbb416a4d0633f54b6` | [Zenodo](https://zenodo.org/records/25546615/files/unimodal-expectile-general-mean-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_unimodal-expectile-general-mean.pdf](Jung_2026_unimodal-expectile-general-mean.pdf) | 91,922 | `66a9d020fd4833569ec07413d3874f41a0b6457089635e1d47f3aa604421f259` | [Zenodo](https://zenodo.org/records/25546615/files/Jung_2026_unimodal-expectile-general-mean.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `UNIMODAL_EXPECTILE_GENMEAN_PASS u_ab=70337/157640@3721733/6077065 u_0b=21/100@13755739/21665522 phi_0b=7909783/146148900`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25546615](https://doi.org/10.5281/zenodo.25546615) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25510807](https://doi.org/10.5281/zenodo.25510807) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25421789](https://doi.org/10.5281/zenodo.25421789) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25316425](https://doi.org/10.5281/zenodo.25316425) |

## Cite

```bibtex
@misc{jung25316424,
  author = {Jung, Henry Chan},
  title = {Unimodal Bounded-Support Expectile Envelopes with Fixed Mode and General Mean},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25546615}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
