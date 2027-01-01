# Bounded-Support Mean–MAD–Variance Target Shortfall Envelopes: Exact Quadratic Certificates, Variance Tightening, and the 5× Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25619836](https://doi.org/10.5281/zenodo.25619836) · [All versions: 10.5281/zenodo.25452954](https://doi.org/10.5281/zenodo.25452954) · [Zenodo record](https://zenodo.org/records/25619836)

**Keywords:** target shortfall, lower partial moment, mean absolute deviation, variance, semivariance, quadratic duality, unimodal, Khintchine representation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a random variable Y ∈ [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = 𝔼[(Y − μ)²] (𝒫_(MMV)(μ, d, v) ≠ ∅), we give the sharp upper envelope of the first-order target shortfall LPM₁(Y; μ − δ) = 𝔼[(μ − δ − Y)₊] for δ ∈ (0, L) (L = μ, R = 1 − μ) in the linear MAD regime and, under an explicit dual-validity condition, in the variance-tightened regime, together with the elementary lower bound ((d)/(2)-δ)_+ and a necessary condition for LPM₁ = 0 to be attainable. While the linear MAD bound (L-δ)/(L)(d)/(2) is tight whenever the downside semivariance cap 𝒰_(SV)(1 − μ, d, v) reaches (Ld)/(2) (we prove that p₋ + p₊ ≤ 1 and x₊^(⋆) ≤ R then hold automatically from feasibility), variance tightening strictly lowers the envelope whenever U_SV(1-μ,d,v) < (Ld)/(2) and the quadratic dual Q(z) = a + bz + c|z|+ez² satisfies e(t − x₋^(⋆))² ≥ δ − t on [0, δ] (e.g., (1)/(15) < (3)/(40) at ((2)/(3),(1)/(5),(1)/(16)) with δ=(1)/(6)). Outside this valid range, Q fails nonnegativity on [0, δ] and p₋(x₋^(⋆) − δ) is in general only a lower bound (at ((2)/(3),(1)/(5),(1)/(16)), δ=(2)/(5), a three-point law attains (1)/(40) > (1)/(50); the exception is x₊^(⋆) = R, where the two-point law is unique). Under μ-unimodality (CDF convex on [0, μ] and concave on [μ, 1], allowing an atom at μ) via Khintchine’s representation Y = μ + UX (U ∼ Unif[0, 1]), we derive the exact shortfall kernel LPM₁ = 𝔼[(X₋ − δ)₊²/(2X₋)] and the bound _uniLPM_1≤((L-δ)^2 d)/(2L^2), a universal factor (L)/(L-δ) below the linear MAD bound (L-δ)/(L) d2; it is therefore a (L)/(L-δ)× separation from the MMV supremum whenever that bound is attained (5× at (12,15,116), δ=25; 3/2× vs. Unif[0, 1] at (12,14,112), δ=16). In the variance-tightened regime the factor can be smaller.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-mean-mad-variance-target-reproduction-1.0.5.zip |  | `d420de3a2e5d7f0acc9b73b1e34f7ee4f87b804bc9f3417331069c6b23616e26` | [Zenodo](https://zenodo.org/records/25619836/files/bounded-support-mean-mad-variance-target-reproduction-1.0.5.zip?download=1) |
| Jung_2026_bounded-support-mean-mad-variance-target.pdf |  | `3dbfc5ec08c04d45dc3d8d3fe80447c369c739d49892beb12d7e8f1dee5e152e` | [Zenodo](https://zenodo.org/records/25619836/files/Jung_2026_bounded-support-mean-mad-variance-target.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_target_shortfall_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_target_shortfall_envelopes.py` (-ISB, -ISBO): `SUMMARY=11/11`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25619836](https://doi.org/10.5281/zenodo.25619836) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25560677](https://doi.org/10.5281/zenodo.25560677) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25556998](https://doi.org/10.5281/zenodo.25556998) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25543468](https://doi.org/10.5281/zenodo.25543468) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509017](https://doi.org/10.5281/zenodo.25509017) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25452955](https://doi.org/10.5281/zenodo.25452955) |

## Cite

```bibtex
@misc{jung25452954,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Target Shortfall Envelopes: Exact Quadratic Certificates, Variance Tightening, and the 5× Unimodal Separation},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25619836}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
