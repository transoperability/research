# Bounded-Support Mean–MAD–Variance Second-Order Shortfall Envelopes: Exact Quadratic Certificates, Semivariance Clipping, and Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25548306](https://doi.org/10.5281/zenodo.25548306) · [All versions: 10.5281/zenodo.25314079](https://doi.org/10.5281/zenodo.25314079) · [Zenodo record](https://zenodo.org/records/25548306)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, bounded-support mean–mad–variance second-order shortfall envelopes, exact quadratic certificates, semivariance clipping

## Abstract

Given a random variable Y ∈ [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|], and variance v = 𝔼[(Y − μ)²], we give sharp values of the second-order lower partial moment LPM₂(Y; μ − δ) = 𝔼[((μ − δ − Y)₊)²] in explicit regimes (L = μ, R = 1 − μ, δ ∈ (0, L)): the supremum equals ((L-δ)^2 d)/(2L) when U_SV(1-μ,d,v) = (Ld)/(2) (with d > 0, attained by Z = −L with probability (d)/(2L), Z=s=(2v)/(d)-L ∈ (0,R] with probability (d)/(2s), and Z = 0 otherwise), and equals p₋(x₋^(⋆) − δ)² when δ ≤ x₊^(⋆) < x₋^(⋆) ≤ L, x₊^(⋆) ≤ R, and p₋ + p₊ = 1; the infimum equals 0 when 2ℒ_(SV)(1 − μ, d, v)/d ≤ δ, where L_SV = max - Rd/2, (v - √(v(v-d^2)))/2. In all cases, (((d)/(2)-δ)_+)^2 ≤ LPM_2(Y;μ-δ) ≤ ((L-δ)^2)/(L^2)U_SV(1-μ,d,v). We derive exact piecewise-quadratic dual certificates Q(z) = a + bz + c|z|+ez² with e = ((x_-^)^2 - δ^2)/((x_-^)^2 - (x_+^)^2) ≥ 1 whenever δ ≤ x₊^(⋆) < x₋^(⋆) ≤ L, x₊^(⋆) ≤ R, and (d)/(2x_-^)+(d)/(2x_+^)=1, yielding exact attainment (4)/(125) at ((2)/(3),(1)/(5),(1)/(16)) and ((1)/(2),(1)/(5),(1)/(16)) with δ=(1)/(10). Under μ-unimodality via Khintchine’s representation Y = μ + UX (U ∼ Unif[0, 1]), we derive the cubic shortfall kernel 𝔼[(X₋ − δ)₊³/(3X₋)], proving an exact (15)/(2)× unimodal separation ((1)/(500) vs. (1)/(3750)) at ((1)/(2),(1)/(5),(1)/(16)), δ=(2)/(5) and an exact (9)/(4)× separation ((1)/(36) vs. (1)/(81) for Unif[0, 1]) at ((1)/(2),(1)/(4),(1)/(12)), δ=(1)/(6). Keywords: B2AGI; Transoperability; Theory of Transoperability; ToT.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_bounded-support-mean-mad-variance-second.pdf](Jung_2026_bounded-support-mean-mad-variance-second.pdf) | 115,409 | `60f927ce385f07c8c330fee666d7b162e8fbcdb4a8a7586e08d496da7053be42` | [Zenodo](https://zenodo.org/records/25548306/files/Jung_2026_bounded-support-mean-mad-variance-second.pdf?download=1) |
| bounded-support-mean-mad-variance-second-reproduction-1.0.2.zip | 119,929 | `ac80a28379127f0ef511707d75c6bfa190ffe5a436057c192ef1a2e3c7800b7b` | [Zenodo](https://zenodo.org/records/25548306/files/bounded-support-mean-mad-variance-second-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper.tex`, `verify_mmv_lpm2_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_lpm2_envelopes.py` (-ISB, -ISBO): `CASE3_SUP_4_125 CASE4_SUP_4_125`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25548306](https://doi.org/10.5281/zenodo.25548306) |
| 1.0.1 | 2026-12-17 | [10.5281/zenodo.25314080](https://doi.org/10.5281/zenodo.25314080) |

## Cite

```bibtex
@misc{jung25314079,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Second-Order Shortfall Envelopes: Exact Quadratic Certificates, Semivariance Clipping, and Unimodal Separation},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25548306}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
