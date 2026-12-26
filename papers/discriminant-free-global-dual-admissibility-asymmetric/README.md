# Discriminant-Free Global Dual Admissibility for Asymmetric Bounded Fourth Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25552812](https://doi.org/10.5281/zenodo.25552812) · [All versions: 10.5281/zenodo.25431750](https://doi.org/10.5281/zenodo.25431750) · [Zenodo record](https://zenodo.org/records/25552812)

**Keywords:** fourth central moment, higher absolute moments, dual admissibility, discriminant-free proof, Hermite interpolation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work proved that the asymmetric bounded fourth central moment supremum U₄(L, d, v) = sup {𝔼[Y⁴]: Y ∈ [−s, M], 𝔼Y = 0, 𝔼|Y| = d, 𝔼Y² = v} (s = min (L, R) < M = max (L, R), s + M = 1) falls into three rational regimes—(B) {−s, x, M}, (S) {−x, x, M}, and (C) {−s, −y, M}—separated by the elementary curves v_(low)(s, d) = d − sM and v_(high)(M, d) = M²d/(2M − d). However, global non-negativity of the opposite-side piecewise-quadratic dual majorant ϕ(t) = a₀ + a₂t² + a₁t₊ + b₁t₋ ≥ t⁴ previously relied on evaluating a cubic discriminant gate P² ≥ 4D³ point by point. Here we eliminate the cubic discriminant entirely with three short, purely elementary theorems valid universally across the entire parameter domain: (1) in regime (B) (s < x < M), the quotient cubic q_(B)(u) is strictly decreasing on [0, s] and its endpoint value factors as a positive-coefficient polynomial in t = x − s > 0; (2) in regime (C) (0 < y < s < M), ϕ₊(u) − u⁴ is non-negative on [0, s] by direct dominance with Δ_(C) = a₁ − b₁ > 0 and strictly concave on [s, M] with ϕ₊(s) − s⁴ > 0 and ϕ₊(M) − M⁴ = 0; and (3) in regime (S) (0 < x ≤ s < M), the margin simplifies identically to (M − s)(M + s + 2x) > 0. Furthermore, we prove () that the exact same three-point phase laws uniquely maximize 𝔼[F(|Y|)] for every F ∈ C²([0, M]) with F^(‴) > 0 on (0, M)—including every higher absolute moment 𝔼[|Y|^(p)] (p > 2) and every higher even central moment 𝔼[Y^(2k)] (k ≥ 3)—extending four-point impossibility universally. Exact pure-rational verification passes 13/13 checks across 81/81 universal parameter triples per regime, 1,881/1,881 interior (s, d, v) sweep points, and 833 phase laws (104 seam inputs, 4,165 Hermite certificates for p ∈ {3, 4, 6, 8, 12}).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| discriminant-free-global-dual-admissibility-asymmetric-reproduction-1.0.2.zip | 182,499 | `612368c017020e4eaa03f80f943b908efd9144946584e298612b09f3589b679e` | [Zenodo](https://zenodo.org/records/25552812/files/discriminant-free-global-dual-admissibility-asymmetric-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_discriminant-free-global-dual-admissibility-asymmetric.pdf](Jung_2026_discriminant-free-global-dual-admissibility-asymmetric.pdf) | 140,776 | `3b067bdc3365f44ab843a4dbf99a914cb978fdd9404f5829c97e7586d6bbe7b9` | [Zenodo](https://zenodo.org/records/25552812/files/Jung_2026_discriminant-free-global-dual-admissibility-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_mmv_discriminant_free.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_discriminant_free.py` (-ISB, -ISBO): `WIT_C: s=3/10 M=7/10 y=7/110 delta_c=1736/6655 f_s=2604/33275 fpp_s=-2418/3025`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552812](https://doi.org/10.5281/zenodo.25552812) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25432919](https://doi.org/10.5281/zenodo.25432919) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25431751](https://doi.org/10.5281/zenodo.25431751) |

## Cite

```bibtex
@misc{jung25431750,
  author = {Jung, Henry Chan},
  title = {Discriminant-Free Global Dual Admissibility for Asymmetric Bounded Fourth Central Moments},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25552812}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
