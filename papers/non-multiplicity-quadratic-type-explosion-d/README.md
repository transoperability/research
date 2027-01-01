# Non-Multiplicity Quadratic Type Explosion (liminfd→∞ Tmax^(non-mult)(d)/d^2 ≥ 1/8), Super-Linear Excess for All d ≥ 18, and All-K Height-(0,1,2) Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25648187](https://doi.org/10.5281/zenodo.25648187) · [All versions: 10.5281/zenodo.25467411](https://doi.org/10.5281/zenodo.25467411) · [Zenodo record](https://zenodo.org/records/25648187)

**Keywords:** numerical semigroups, Apery set, Cohen-Macaulay type, embedding dimension, non-multiplicity generator, height lifting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a primitive numerical semigroup S with minimal generating set G(S), embedding dimension e(S) = |G(S)|, and Cohen–Macaulay type t(S), let d_(m)(S) ≥ 1 denote the positive syzygy-box Apéry drop at m ∈ G(S). Define the non-multiplicity extremal type excess T_(max)^(non-mult)(d):= sup {t(S) − e(S): S primitive, m ∈ G(S), m > min G(S), d_(m)(S) = d}. Previous work established the universal quadratic ceiling T_max(d) ≤ (1)/(2)d^2 - (3)/(2)d (d ≥ 5) and proved liminf_(d → ∞)T_(max)(d)/d² ≥ 1/4 using multiplicity generators m = min G(S), while non-multiplicity extremizers were previously known only in the linear regime (d ∈ {2, 3}), leaving open whether quadratic type explosion persists at a non-multiplicity minimal generator m > min G(S). We answer this question affirmatively in full generality. First, for every h ≥ 4 and b ≥ 2h − 1, we introduce the height-drop family N_(h, b) on modulus m = (h + 1)(b + 1) obtained by lowering the single generator m + (m − 1) to height 0 as the multiplicity g₀ = m − 1 < m. The identity 2g₀ = m + (m − 2) eliminates m + (m − 2) from G(N_(h, b)), while the remaining h − 1 upper-block elements of R₁^((h, b)) join 2m + R₂ as maximal Apéry elements. We prove e(N_(h, b)) = 2h + b, t(N_(h, b)) = hb − 1, g_(F)(N_(h, b)) = 2m − h − 2, and d_(m)(N_(h, b)) = 2h + b + 1 = e + 1, attained at the unique optimal shift δ = 4m. Setting h = ⌊d/4⌋ and b = d − 2h − 1 realizes every integer d ≥ 16 with exact non-multiplicity excess t(N_h,b) - e(N_h,b) = (d^2 - 10d - r^2 + 2r)/(8) (r = d 4),proving T_(max)^(non-mult)(d) > d − 2 for every d ≥ 18 and establishing(1)/(8) ≤ liminf_d→∞ T_max^non-mult(d)d^2 ≤ limsup_d→∞ T_max^non-mult(d)d^2 ≤ (1)/(2). Second, we prove an all-K height-(0, 1, 2) lifting theorem: for every integer K ≥ 1 (without parity restriction), the lifted semigroup ℒ_(K)^(nm)(N_(h, b)) on M = Km with multiplicity M − K < M increases both e and t by (K − 1)(m − 1) → ∞ while keeping both d_(M) = d₀ and the quadratic excess t − e strictly invariant at unique optimal shift δ = 4M. The constructions are audited on finite ranges (20 semigroups by default, 31 in the extended sweep) by a standalone zero-floating-point Python verifier over ℚ; the universal statements are proved in the text, and the upper bound limsup ≤ 1/2 uses the ceiling cited from.

Open question. Closing the non-multiplicity constant gap [1/8, 1/2]. Can a non-multiplicity family match the multiplicity lower bound liminf T_(max)(d)/d² ≥ 1/4 of [cited in the paper], or does the presence of a height-0 generator enforce a strictly smaller asymptotic constant? Within N_(h, b) optimizing b/h already caps the leading constant at 1/8, whereas generalizing the height-0 generator to m − k (k ≥ 2) alters upper-block maximality and generator elimination and offers a natural testbed toward 1/4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| non-multiplicity-quadratic-type-explosion-d-reproduction-1.0.3.zip | 476,498 | `1038e189fc0cd9e675bb213f6367ead438d4f595f8346037324b381d1ae377ad` | [Zenodo](https://zenodo.org/records/25648187/files/non-multiplicity-quadratic-type-explosion-d-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_non-multiplicity-quadratic-type-explosion-d.pdf](Jung_2026_non-multiplicity-quadratic-type-explosion-d.pdf) | 179,352 | `eac9dd367f3b4723a7f602c00f99e0f22e2fe06e861247f6db61abd8b4921cbf` | [Zenodo](https://zenodo.org/records/25648187/files/Jung_2026_non-multiplicity-quadratic-type-explosion-d.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_nonmultquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonmultquad.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25648187](https://doi.org/10.5281/zenodo.25648187) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25547662](https://doi.org/10.5281/zenodo.25547662) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511196](https://doi.org/10.5281/zenodo.25511196) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467412](https://doi.org/10.5281/zenodo.25467412) |

## Cite

```bibtex
@misc{jung25467411,
  author = {Jung, Henry Chan},
  title = {Non-Multiplicity Quadratic Type Explosion (liminfd→∞ Tmax^(non-mult)(d)/d^2 ≥ 1/8), Super-Linear Excess for All d ≥ 18, and All-K Height-(0,1,2) Lifting},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648187}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
