# Bounded-support Value-at-Risk moment envelopes and coincidence with conditional value-at-risk

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25396477](https://doi.org/10.5281/zenodo.25396477) · [All versions: 10.5281/zenodo.25396476](https://doi.org/10.5281/zenodo.25396476) · [Zenodo record](https://zenodo.org/records/25396477)

**Keywords:** value-at-risk, conditional value-at-risk, moment envelope, bounded support, B2AGI, Transoperability, Theory of Transoperability, ToT, \\ value-at-risk

## Abstract

For a loss Y supported on [0, 1] with prescribed mean μ ∈ (0, 1) and variance σ² ∈ (0, μ(1 − μ)), when does the worst-case Value-at-Risk VaR_β^+(μ,σ^2) coincide with the worst-case Conditional Value-at-Risk CVaR_β(μ,σ^2), and what are the exact upper and lower VaR moment envelopes across all β ∈ (0, 1)? proves that VaR_β^+(μ,σ^2) splits (0, 1) at β₋ = σ²/(μ² + σ²) and β₊ = (1 − μ)²/((1 − μ)² + σ²) into three exact regimes: a rational bounded-support branch (μ(1 − μ) − σ²)/(1 − β − μ) on (0, β₋] attained by a three-point law on {0, x, 1}, the Cantelli curve μ+σ√(β/(1-β)) on [β₋, β₊], and 1 on [β₊, 1). Remarkably, for β < min (β₋, σ²/μ), VaR_β^+(μ,σ^2)<μ. obtains the exact three-regime lower envelope VaR_β^-(μ,σ^2) by reflection Y ↦ 1 − Y and establishes the VaR ambiguity spread Δ_(β)^(VaR). Corollary proves that VaR_β^+=CVaR_β identically on [β₋, 1) and VaR_β^+<CVaR_β strictly on (0, β₋), whereas VaR_β^-<CVaR_β strictly on all of (0, 1) with _β→ 1^-VaR_β^-=μ+σ^2/μ. A pure-integer rational script verifies all bounds, witnesses, and controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-value-at-risk-moment-reproduction-1.0.0.zip | 119,287 | `7e53009d522ec519f6da51184f735172dc82e6da9ea803a9680a107dd454dc31` | [Zenodo](https://zenodo.org/records/25396477/files/bounded-support-value-at-risk-moment-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_bounded-support-value-at-risk-moment.pdf](Jung_2026_bounded-support-value-at-risk-moment.pdf) | 110,657 | `bb358dd17b838864d1ada2fe92de6c4bdd94f597847cc7ba9da22f42584a445e` | [Zenodo](https://zenodo.org/records/25396477/files/Jung_2026_bounded-support-value-at-risk-moment.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `RELEASE_REPLAY_PASS var_upper=7 var_lower=5 spread=9 table1=7 pos_ctrl=6 neg_ctrl=6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25396477](https://doi.org/10.5281/zenodo.25396477) |

## Cite

```bibtex
@misc{jung25396476,
  author = {Jung, Henry Chan},
  title = {Bounded-support Value-at-Risk moment envelopes and coincidence with conditional value-at-risk},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25396477}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
