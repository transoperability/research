# Asymmetric-Mode Unimodal Mean–MAD Bounded-Support Risk Envelopes: Mode-Shifted Khinchine Lifting, Positive MAD Floor, and Universal Two-Point Extremality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25648781](https://doi.org/10.5281/zenodo.25648781) · [All versions: 10.5281/zenodo.25315023](https://doi.org/10.5281/zenodo.25315023) · [Zenodo record](https://zenodo.org/records/25648781)

**Keywords:** unimodal distributions, mode-shifted Khinchine lifting, mean absolute deviation, bounded-support risk envelopes, expectile, CVaR, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For m₀ < μ with ν:= 2μ − m₀ < 1 (the case m₀ > μ follows by reflection Y ↦ 1 − Y), we determine the exact feasible MAD range and the sharp stop-loss envelope over the class 𝒫_(MAD)^(uni)([0, 1]; μ, d, m₀) of all unimodal probability laws supported on [0, 1] with prescribed mean 𝔼[Y] = μ ∈ (0, 1), mean absolute deviation (MAD) d = 𝔼|Y − μ|, and asymmetric mode m₀ ≠ μ on [a₊, 1) in the low-MAD regime, on [μ, 1) in the high-MAD regime, and on [m₀, μ) in the lower half, together with the induced tail expectile comparison and tail Conditional Value-at-Risk (CVaR) branches. The intermediate window x ∈ (μ, a₊) in the low-MAD regime remains open. Under Khinchine’s representation Y = m₀ + U(T − m₀) (U ∼ Unif[0, 1] independent of T ∈ [0, 1]), the mean constraint lifts to 𝔼[T] = ν, while for m₀ < μ the MAD constraint lifts to 𝔼[ψ_(μ)(T)] = d/2 with ψ_μ(t)=((t-μ)_+^2)/(2(t-m_0)). Unlike the symmetric-mode case m₀ = μ, any mode–mean gap enforces a strictly positive MAD floor d_min(μ,m_0)=(|μ-m_0|)/(2), attained by Unif[m₀, 2μ − m₀] when ν ∈ (0, 1). On [μ, 1) and for m₀ < μ, a critical mode-shift threshold d_crit(μ,m_0)=((μ-m_0)(1-μ))/(1-m_0) separates two regimes: for d_(crit) ≤ d < d_(max) the upper-half stop-loss and expectile envelopes do not depend on m₀ and agree with the m₀ = μ formula, whereas for d_(min) < d < d_(crit) they are strictly smaller than that formula for every x ∈ (μ, 1) and every τ ∈ (1/2, 1) (at x = μ both equal d/2); for x ∈ [a₊, 1) the stop-loss envelope is attained by the two-point mixing law {a₊, 1}. On [m₀, μ), a complementary universal two-point mixing law {0, b₋} governs the lower-half envelope.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| asymmetric-mode-unimodal-mean-mad-bounded-reproduction-1.0.3.zip | 124,295 | `85b1bd30e7716a75482592c1f477ca51fc4d717e913c6ecc484b2587da1941b6` | [Zenodo](https://zenodo.org/records/25648781/files/asymmetric-mode-unimodal-mean-mad-bounded-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_asymmetric-mode-unimodal-mean-mad-bounded.pdf](Jung_2026_asymmetric-mode-unimodal-mean-mad-bounded.pdf) | 110,836 | `ad58fe47e55674cecce50737471f28fb93c961377ad02ba87a7131d22d778693` | [Zenodo](https://zenodo.org/records/25648781/files/Jung_2026_asymmetric-mode-unimodal-mean-mad-bounded.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED cvar_h12=323/350 cvar_mid=13/20 thm3_gamma=484/417 negative_controls=3/3 divs=0 floats=0 asserts=0 eva`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25648781](https://doi.org/10.5281/zenodo.25648781) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25551087](https://doi.org/10.5281/zenodo.25551087) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25315024](https://doi.org/10.5281/zenodo.25315024) |

## Cite

```bibtex
@misc{jung25315023,
  author = {Jung, Henry Chan},
  title = {Asymmetric-Mode Unimodal Mean–MAD Bounded-Support Risk Envelopes: Mode-Shifted Khinchine Lifting, Positive MAD Floor, and Universal Two-Point Extremality},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648781}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
