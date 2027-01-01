# Unimodal Mean–MAD Bounded-Support Risk Envelopes: Universal Mixture Extremality and Tail-Regime Shrinkage

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25681142](https://doi.org/10.5281/zenodo.25681142) · [All versions: 10.5281/zenodo.25623244](https://doi.org/10.5281/zenodo.25623244) · [Zenodo record](https://zenodo.org/records/25681142)

**Keywords:** Expectile, Bounded support, Mean absolute deviation, Unimodal distributions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact sharp stop-loss, expectile, and Conditional Value-at-Risk (CVaR) envelopes over all unimodal probability laws Y ∈ 𝒫_(MAD)^(uni)([0, 1]; μ, d) supported on [0, 1] with mode m₀ = μ ∈ (0, 1), mean 𝔼[Y] = μ, and mean absolute deviation (MAD) d = 𝔼|Y − μ| ∈ (0, μ(1 − μ)). Using Khinchine’s unimodal representation Y = μ + U(T − μ) (U ∼ Unif[0, 1] independent of T ∈ [0, 1]), we show that the MAD constraint lifts directly to 𝔼[T] = μ and 𝔼|T − μ| = 2d, yielding a single universal extremal mixture Y^(⋆) = p_(0, T)Unif[0, μ] + p_(μ, T)δ_(μ) + p_(1, T)Unif[μ, 1] with p_(0, T) = d/μ and p_(1, T) = d/(1 − μ). On [μ, 1), unimodality shrinks the general MAD stop-loss envelope by the exact linear factor (1 − x)/(1 − μ), turning the expectile equation quadratic and strictly lowering the upper expectile envelope while preserving reflection duality. Across probability levels β ∈ (0, 1), CVaR_(max)^(MAD, uni)(β; μ, d) exhibits three regimes: it coincides with the general MAD envelope on the central plateau [p_(0, T), 1 − p_(1, T)], and strictly improves upon it in both the left regime (0, p_(0, T)) and the extreme tail (1 − p_(1, T), 1), where it remains strictly below 1 for every β < 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_unimodal-mean-mad-bounded-support-risk.pdf |  | `f5ec85cd6900a6dc2b296247a562b8a4949a21ed9fe4e9549addd0e9cf9d3238` | [Zenodo](https://zenodo.org/records/25681142/files/Jung_2026_unimodal-mean-mad-bounded-support-risk.pdf?download=1) |
| unimodal-mean-mad-bounded-support-risk-reproduction-1.0.2.zip |  | `d7c5c197aced16c56d691440e9c56df3c91dc1246a69630f048db05872176d2a` | [Zenodo](https://zenodo.org/records/25681142/files/unimodal-mean-mad-bounded-support-risk-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `UNIMODAL_MAD_PASS phi_uni=3/128 emax_uni=3/4 emax_gap=1/12 emin_uni=1/4 left_gap=3/128 cvar1=11/18 cvar2=11/16 cvar3=7/8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25681142](https://doi.org/10.5281/zenodo.25681142) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668730](https://doi.org/10.5281/zenodo.25668730) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623245](https://doi.org/10.5281/zenodo.25623245) |

## Cite

```bibtex
@misc{jung25623244,
  author = {Jung, Henry Chan},
  title = {Unimodal Mean–MAD Bounded-Support Risk Envelopes: Universal Mixture Extremality and Tail-Regime Shrinkage},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25681142}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
