# Discriminant-Free Global Dual Admissibility for Asymmetric Bounded Fourth Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-28 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25696430](https://doi.org/10.5281/zenodo.25696430) · [All versions: 10.5281/zenodo.25431750](https://doi.org/10.5281/zenodo.25431750) · [Zenodo record](https://zenodo.org/records/25696430)

**Keywords:** fourth central moment, higher absolute moments, dual admissibility, discriminant-free proof, Hermite interpolation, moment problem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work proved that the asymmetric bounded fourth central moment supremum U₄(L, d, v) = sup {𝔼[Y⁴]: Y ∈ [−s, M], 𝔼Y = 0, 𝔼|Y| = d, 𝔼Y² = v} (s = min (L, R) < M = max (L, R), s + M = 1) falls into three rational regimes—(B) {−s, x, M}, (S) {−x, x, M}, and (C) {−s, −y, M}—separated by the elementary curves v_(low)(s, d) = d − sM and v_(high)(M, d) = M²d/(2M − d). However, global non-negativity of the opposite-side piecewise-quadratic dual majorant ϕ(t) = a₀ + a₂t² + a₁t₊ + b₁t₋ ≥ t⁴ previously relied on evaluating a cubic discriminant gate P² ≥ 4D³ point by point. Here we eliminate the cubic discriminant entirely with three short, purely elementary theorems valid universally across the entire parameter domain: (1) in regime (B) (s < x < M), the quotient cubic q_(B)(u) is strictly decreasing on [0, s] and its endpoint value factors as a positive-coefficient polynomial in t = x − s > 0; (2) in regime (C) (0 < y < s < M), ϕ₊(u) − u⁴ is non-negative on [0, s] by direct dominance with Δ_(C) = a₁ − b₁ > 0 and strictly concave on [s, M] with ϕ₊(s) − s⁴ > 0 and ϕ₊(M) − M⁴ = 0; and (3) in regime (S) (0 < x ≤ s < M), the margin simplifies identically to (M − s)(M + s + 2x) > 0. Furthermore, we prove () that the exact same three-point phase laws uniquely maximize 𝔼[F(|Y|)] for every F ∈ C²([0, M]) with F^(‴) > 0 on (0, M)—including every higher absolute moment 𝔼[|Y|^(p)] (p > 2) and every higher even central moment 𝔼[Y^(2k)] (k ≥ 3)—extending four-point impossibility universally (including phase seams). On finite exact-rational test sets (81 parameter triples per regime, 1,881 interior (s, d, v) sweep points, and 833 phase laws including 104 seam inputs with 4,165 Hermite certificates for p ∈ {3, 4, 6, 8, 12}), verification passes 13/13 checks; the full-domain and general F^(‴) > 0 claims rest on the analytic proofs in the text.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| discriminant-free-global-dual-admissibility-asymmetric-reproduction-1.0.6.zip |  | `8e899a531993234dbd60cab41dc06678902a12c0e08c7e826581f5c491e61086` | [Zenodo](https://zenodo.org/records/25696430/files/discriminant-free-global-dual-admissibility-asymmetric-reproduction-1.0.6.zip?download=1) |
| Jung_2026_discriminant-free-global-dual-admissibility-asymmetric.pdf |  | `c8401856d75f198823e84fd3ab298304c0dd9344450aaee92cc0ac4f615ff2b0` | [Zenodo](https://zenodo.org/records/25696430/files/Jung_2026_discriminant-free-global-dual-admissibility-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_mmv_discriminant_free.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_discriminant_free.py` (-ISB, -ISBO): `WIT_C: s=3/10 M=7/10 y=7/110 delta_c=1736/6655 f_s=2604/33275 fpp_s=-2418/3025`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25696430](https://doi.org/10.5281/zenodo.25696430) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25681065](https://doi.org/10.5281/zenodo.25681065) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25668178](https://doi.org/10.5281/zenodo.25668178) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25649102](https://doi.org/10.5281/zenodo.25649102) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552812](https://doi.org/10.5281/zenodo.25552812) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25432919](https://doi.org/10.5281/zenodo.25432919) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25431751](https://doi.org/10.5281/zenodo.25431751) |

## Cite

```bibtex
@misc{jung25431750,
  author = {Jung, Henry Chan},
  title = {Discriminant-Free Global Dual Admissibility for Asymmetric Bounded Fourth Central Moments},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25696430}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
