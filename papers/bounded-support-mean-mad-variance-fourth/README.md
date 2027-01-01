# Bounded-Support Mean–MAD–Variance Fourth Central Moment Envelopes: Exact Quartic–Quadratic Certificates, Support Clipping, and Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25623329](https://doi.org/10.5281/zenodo.25623329) · [All versions: 10.5281/zenodo.25623328](https://doi.org/10.5281/zenodo.25623328) · [Zenodo record](https://zenodo.org/records/25623329)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, bounded-support mean–mad–variance fourth central moment envelopes, exact quartic–quadratic certificates, support clipping, moment problems, extremal distributions, exact rational certificates

## Abstract

For a random variable Y ∈ [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|], and variance v = 𝔼[(Y − μ)²], we establish sharp envelopes for the fourth central moment μ₄(Y) = 𝔼[(Y − μ)⁴] (and hence excess kurtosis γ₂(Y) = μ₄(Y)/v² − 3). Using a quartic–quadratic dual certificate without cubic terms, we prove the exact interior floor inf μ₄(Y) = v³/d² whenever v/d ≤ min (μ, 1 − μ), attained by a three-point law on {μ − v/d, μ, μ + v/d}, together with a support-clipped semivariance upper bound L²v + (R² − L²)𝒰_(SV)(μ, d, v) for R ≥ L. In the symmetric case μ = (1)/(2), an exact quartic–quadratic upper certificate yields sup μ₄(Y) = a + cd + ev on {−R, −x, x, R} with x = (Rd − v)/(R − d). Under μ-unimodality via Khintchine’s representation Y = μ + UX (U ∼ Unif[0, 1]), μ_4(Y) = (1)/(5)E[X^4] with rescaled moments (0, 2d, 3v), yielding an exact (27)/(20)× lower separation and (65)/(47)× upper separation at ((1)/(2),(1)/(5),(1)/(16)), and unimodal collapse to μ_4 = (1)/(80) (Unif[0, 1]) at ((1)/(2),(1)/(4),(1)/(12)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_bounded-support-mean-mad-variance-fourth.pdf](Jung_2026_bounded-support-mean-mad-variance-fourth.pdf) | 88,215 | `0a1eb3db9a740ba0c2a2c71ce0db270502da0b7f066840d13e4a79f62f89019d` | [Zenodo](https://zenodo.org/records/25623329/files/Jung_2026_bounded-support-mean-mad-variance-fourth.pdf?download=1) |
| bounded-support-mean-mad-variance-fourth-reproduction-1.0.0.zip | 90,641 | `de30aded3ccf3d19c0b4d3ff50c3b45342b27223e7f0ee441ab38413484b93ba` | [Zenodo](https://zenodo.org/records/25623329/files/bounded-support-mean-mad-variance-fourth-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper.tex`, `verify_mmv_fourth_moment_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_fourth_moment_envelopes.py` (-ISB, -ISBO): `CASE3_INF_1_135 CASE4_INF_1_320`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623329](https://doi.org/10.5281/zenodo.25623329) |

## Cite

```bibtex
@misc{jung25623328,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Fourth Central Moment Envelopes: Exact Quartic–Quadratic Certificates, Support Clipping, and Unimodal Separation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623329}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
