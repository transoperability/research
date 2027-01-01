# Lower bounded-support moment envelopes and four-regime ambiguity spreads for conditional value-at-risk

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25290502](https://doi.org/10.5281/zenodo.25290502) · [All versions: 10.5281/zenodo.25290501](https://doi.org/10.5281/zenodo.25290501) · [Zenodo record](https://zenodo.org/records/25290502)

**Keywords:** conditional value-at-risk, lower moment envelope, ambiguity spread, bounded support, B2AGI, Transoperability, Theory of Transoperability, ToT, \\ conditional value-at-risk

## Abstract

Given only the mean μ ∈ (0, 1) and variance σ² ∈ (0, μ(1 − μ)] of a loss Y supported on [0, 1], what is the exact best-case conditional value-at-risk CVaR_β(μ,σ^2)=_Y_[0,1](μ,σ^2)CVaR_β(Y) across all confidence levels β ∈ (0, 1), and what is the resulting worst-case-to-best-case ambiguity spread Δ_β(μ,σ^2)=CVaR_β(μ,σ^2)-CVaR_β(μ,σ^2)? Complementing the three-regime upper envelope of the companion revision (10.5281/zenodo.24961794), proves that CVaR_β(μ,σ^2) splits (0, 1) at the single variance-independent threshold β_(*) = 1 − μ into two exact regimes: μ+(σ^2)/(1-μ)(β)/(1-β) on (0, 1 − μ] and μ + σ²/μ on [1 − μ, 1), attained across each entire regime by a universal β-independent two-point law. Combining the upper and lower envelopes partitions (0, 1) at 0 < β₋ ≤ 1 − μ ≤ β₊ < 1 into four exact regimes for the ambiguity spread Δ_(β)(μ, σ²), collapsing identically to zero at the Bernoulli endpoint σ² = μ(1 − μ). Whereas unbounded support collapses inf CVaR_(β) trivially to the unattained value μ, support on [0, 1] lifts the infimum strictly above μ and forces attainment. A pure-integer rational script verifies all lower-envelope values, four-regime spreads, two-point witnesses, and controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cvar-lower-moment-envelope.pdf |  | `fed9eb3238525b7974b62be3ee8ab61673bf4d9ab578e2fbd12e9917f3887849` | [Zenodo](https://zenodo.org/records/25290502/files/Jung_2026_cvar-lower-moment-envelope.pdf?download=1) |
| cvar-lower-moment-envelope-reproduction-1.0.0.zip |  | `0c423f7f46325814dc119fe899be150eb647f7f8d7c21612e127e9b25c30cf2e` | [Zenodo](https://zenodo.org/records/25290502/files/cvar-lower-moment-envelope-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `RELEASE_REPLAY_PASS lower=10 spread=9 pos_ctrl=9 neg_ctrl=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25290502](https://doi.org/10.5281/zenodo.25290502) |

## Cite

```bibtex
@misc{jung25290501,
  author = {Jung, Henry Chan},
  title = {Lower bounded-support moment envelopes and four-regime ambiguity spreads for conditional value-at-risk},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25290502}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
