# Bounded-Support Expectile Envelopes, Exact Three-Regime Stop-Loss Inversion, and the Unimodality Gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25548416](https://doi.org/10.5281/zenodo.25548416) · [All versions: 10.5281/zenodo.25303273](https://doi.org/10.5281/zenodo.25303273) · [Zenodo record](https://zenodo.org/records/25548416)

**Keywords:** Expectile, Bounded support, Moment problem, Risk envelopes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact sharp upper expectile envelope E_(max)(τ; μ, σ²) for τ ∈ (1/2, 1) and, by reflection, the sharp lower envelope E_(min)(τ; μ, σ²) for τ ∈ (0, 1/2) over all probability laws Y ∈ 𝒫([0, 1]; μ, σ²) supported on [0, 1] with prescribed mean μ ∈ (0, 1) and variance σ² ∈ (0, μ(1 − μ)), without assuming unimodality or symmetry. Reducing the expectile first-order condition to the bounded-support stop-loss transform Φ_(max)(x) = sup_(Y ∈ 𝒫([0, 1]; μ, σ²))𝔼[(Y − x)₊] yields a closed-form three-regime inversion across the left-boundary {0, b}, interior Scarf {a, b}, and right-boundary {a, 1} extremal laws, together with reflection duality E_(min)(τ; μ, σ²) = 1 − E_(max)(1 − τ; 1 − μ, σ²) for τ ∈ (0, 1/2). We also derive the exact symmetric (μ = 1/2, Yd=1-Y) expectile envelope E_(max)^(sym) and exhibit exact rational witnesses for both the symmetry gap (Δ_(E)^(sym) = 1/18 at μ = 1/2, σ² = 1/16, τ = 11/12) and the unimodality gap (Δ_(E)^(uni) = 7441/87316 at m₀ = 1/4, μ = 2/5, σ² = 39/800, τ = 1273/1328) relative to the fixed-mode unimodal bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-expectile-envelopes-exact-three-reproduction-1.0.2.zip | 120,508 | `89573ff8c78418a5857f6b84eab78740ae9627c2a7e4c75730662aeab64fd3f3` | [Zenodo](https://zenodo.org/records/25548416/files/bounded-support-expectile-envelopes-exact-three-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_bounded-support-expectile-envelopes-exact-three.pdf](Jung_2026_bounded-support-expectile-envelopes-exact-three.pdf) | 110,032 | `51c1329e055bd02fb636c0d972956f0b3c1abd108d5612945de0836eeac135cb` | [Zenodo](https://zenodo.org/records/25548416/files/Jung_2026_bounded-support-expectile-envelopes-exact-three.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `BOUNDED_EXPECTILE_PASS left=33/145 scarf=13/20 right=14/15 emin_refl=1/15 sym_gap=1/18 uni_gap=7441/87316 neg_ctrl=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25548416](https://doi.org/10.5281/zenodo.25548416) |
| 1.0.1 | 2026-12-17 | [10.5281/zenodo.25316099](https://doi.org/10.5281/zenodo.25316099) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25303274](https://doi.org/10.5281/zenodo.25303274) |

## Cite

```bibtex
@misc{jung25303273,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Expectile Envelopes, Exact Three-Regime Stop-Loss Inversion, and the Unimodality Gap},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25548416}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
