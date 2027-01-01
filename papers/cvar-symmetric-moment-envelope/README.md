# Symmetric bounded-support moment envelopes for conditional value-at-risk

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25857083](https://doi.org/10.5281/zenodo.25857083) · [All versions: 10.5281/zenodo.25290556](https://doi.org/10.5281/zenodo.25290556) · [Zenodo record](https://zenodo.org/records/25857083)

**Keywords:** conditional value-at-risk, symmetric distribution, moment envelope, bounded support, B2AGI, Transoperability, Theory of Transoperability, ToT, \\ conditional value-at-risk

## Abstract

When a bounded loss Y ∈ [0, 1] of variance σ² ∈ (0, 1/4] is additionally symmetric about 1/2, how much do its sharp upper and lower conditional value-at-risk envelopes CVaR_β^sym(1/2,σ^2) and CVaR_β^sym(1/2,σ^2) tighten relative to the asymmetric moment envelopes on [0, 1]? By reducing every symmetric law Y=(1)/(2)+X to the half-range radius Z = |X| ∈ [0, 1/2] with 𝔼[Z²] = σ², proves that three thresholds 2σ² ≤ 1/2 ≤ 1 − 2σ² split (0, 1) into four exact regimes for CVaR_β^sym(1/2,σ^2), attained by explicit three- and four-point symmetric laws (and the Bernoulli law when β = 1/2). proves that two thresholds σ ≤ 1 − σ split (0, 1) into three exact regimes for CVaR_β^sym(1/2,σ^2), attained by the symmetric two-point law on {1/2 − σ, 1/2 + σ} and the three-point law on {0, 1/2, 1}. For every σ < 1/2, symmetry strictly tightens the upper envelope on (σ²/(1/4 + σ²), 1 − σ²/(1/4 + σ²)) {1/2} and strictly lifts the lower envelope on (1/2, 1), while at the Bernoulli endpoint σ² = 1/4 all five thresholds coalesce at 1/2. A pure-integer rational script verifies all bounds, witnesses, and controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| cvar-symmetric-moment-envelope-reproduction-1.0.1.zip | 108,018 | `c0bb49d52c2d57eaa25b66d1b5a8ef77eec0c5ce060e10bb7e89ad3f3906f557` | [Zenodo](https://zenodo.org/records/25857083/files/cvar-symmetric-moment-envelope-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_cvar-symmetric-moment-envelope.pdf](Jung_2026_cvar-symmetric-moment-envelope.pdf) | 98,943 | `06f68ff52592acafd9f4bbe72173935f6fe28f06771d9cb616bf1bd5f9364417` | [Zenodo](https://zenodo.org/records/25857083/files/Jung_2026_cvar-symmetric-moment-envelope.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `RELEASE_REPLAY_PASS sym_upper=7 sym_lower=7 pos_ctrl=10 neg_ctrl=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25857083](https://doi.org/10.5281/zenodo.25857083) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25290557](https://doi.org/10.5281/zenodo.25290557) |

## Cite

```bibtex
@misc{jung25290556,
  author = {Jung, Henry Chan},
  title = {Symmetric bounded-support moment envelopes for conditional value-at-risk},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25857083}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
